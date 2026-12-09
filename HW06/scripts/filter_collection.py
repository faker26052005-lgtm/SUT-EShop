#!/usr/bin/env python3
"""Loc Postman collection: bo cac test case nam trong danh sach loi da biet.

Cach dung:
  python3 HW06/scripts/filter_collection.py --in IN.json --exclude HW06/ci/known_bug_cases.txt --out OUT.json

Ho tro 2 dang collection:
1. Item/folder co ten bat dau bang ma case, vi du "TC-UM-001 ...".
2. Collection "00 RUN ALL" voi cac case dinh nghia trong script Post-response va chay qua `async function runCase(c) {`.
"""
import argparse
import json
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

ID_RE = re.compile(r"^\s*\[?(TC-[A-Z]+-\d+[a-z]?)\b")
SCRIPT_ID_RE = re.compile(r'["\']?id["\']?\s*:\s*["\'](TC-[A-Z]+-\d+[a-z]?)["\']')
RUNCASE_ANCHOR = "async function runCase(c) {"


def load_excluded(path):
    ids = set()
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.split("#", 1)[0].strip()
            if line:
                ids.add(line)
    return ids


def walk_items(items, excluded, stats):
    kept = []
    for it in items:
        m = ID_RE.match(it.get("name", ""))
        if m:
            cid = m.group(1)
            if cid in excluded:
                stats["dropped"].add(cid)
                continue
            stats["kept"].add(cid)
            kept.append(it)
            continue
        if "item" in it:
            it = dict(it)
            it["item"] = walk_items(it["item"], excluded, stats)
            if not it["item"]:
                continue
        else:
            stats["unnamed"].append(it.get("name", "?"))
        kept.append(it)
    return kept


def normalize_outer_url(it):
    req = it.get("request")
    if not isinstance(req, dict):
        return
    url = req.get("url")
    if isinstance(url, dict) and "host" not in url and isinstance(url.get("raw"), str):
        raw = url["raw"].strip()
        if raw.startswith("{{baseUrl}}/"):
            rel = raw[len("{{baseUrl}}/"):]
            url["host"] = ["{{baseUrl}}"]
            url["path"] = [p for p in rel.split("/") if p]


def patch_run_all(col, excluded):
    for it in col.get("item", []):
        normalize_outer_url(it)
        for ev in it.get("event", []):
            if ev.get("listen") != "test":
                continue
            script = ev.get("script", {})
            exec_lines = script.get("exec")
            if not isinstance(exec_lines, list):
                continue

            txt = "\n".join(exec_lines)
            if RUNCASE_ANCHOR not in txt:
                continue

            found_ids = list(dict.fromkeys(SCRIPT_ID_RE.findall(txt)))
            if not found_ids:
                continue

            dropped = [cid for cid in found_ids if cid in excluded]
            kept = [cid for cid in found_ids if cid not in excluded]

            new_exec = [
                f"const __CI_EXCLUDED = new Set({json.dumps(sorted(excluded), ensure_ascii=False)});"
            ]
            injected = False
            for line in exec_lines:
                new_exec.append(line)
                if not injected and RUNCASE_ANCHOR in line:
                    new_exec.append("  if (__CI_EXCLUDED.has(c.id)) return;")
                    injected = True

            if not injected:
                return None

            script["exec"] = new_exec
            return kept, dropped
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="src", required=True)
    ap.add_argument("--exclude", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    excluded = load_excluded(a.exclude)
    with open(a.src, encoding="utf-8-sig") as f:
        col = json.load(f)

    stats = {"kept": set(), "dropped": set(), "unnamed": []}
    filtered_items = walk_items(col.get("item", []), excluded, stats)

    if stats["kept"]:
        col["item"] = filtered_items
        kept_count = len(stats["kept"])
        dropped_count = len(stats["dropped"])
    else:
        patched = patch_run_all(col, excluded)
        if not patched:
            print(
                "LOI: khong tim thay item TC-xx-nnn hoac diem neo 'async function runCase(c) {' trong collection.",
                file=sys.stderr,
            )
            sys.exit(1)
        kept, dropped = patched
        kept_count = len(kept)
        dropped_count = len(dropped)

    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(col, f, ensure_ascii=False, indent=1)

    print(f"Giữ {kept_count} case, bỏ {dropped_count} case.")


if __name__ == "__main__":
    main()
