#!/usr/bin/env python3
"""Loc Postman collection: bo cac test case nam trong danh sach loi da biet.

Cach dung:
  python3 scripts/filter_collection.py --in IN.json --exclude ci/known_bug_cases.txt --out OUT.json

Quy uoc: ten folder hoac request bat dau bang ma case, vi du "TC-UM-001 ...".
Item nao co ma nam trong danh sach loai tru se bi bo. Item khac (setup, fixture) duoc giu nguyen.
"""
import argparse, json, re, sys

ID_RE = re.compile(r"^\s*\[?(TC-[A-Z]+-\d+[a-z]?)\b")

def load_excluded(path):
    ids = set()
    for line in open(path, encoding="utf-8"):
        line = line.split("#", 1)[0].strip()
        if line:
            ids.add(line)
    return ids

def walk(items, excluded, stats):
    kept = []
    for it in items:
        m = ID_RE.match(it.get("name", ""))
        if m:
            cid = m.group(1)
            if cid in excluded:
                stats["dropped"].add(cid)
                continue
            stats["kept"].add(cid)
            kept.append(it)          # giu nguyen ca folder cua case
            continue
        if "item" in it:
            it = dict(it)
            it["item"] = walk(it["item"], excluded, stats)
            if not it["item"]:
                continue
        else:
            stats["unnamed"].append(it.get("name", "?"))
        kept.append(it)
    return kept

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="src", required=True)
    ap.add_argument("--exclude", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    excluded = load_excluded(a.exclude)
    col = json.load(open(a.src, encoding="utf-8"))
    stats = {"kept": set(), "dropped": set(), "unnamed": []}
    col["item"] = walk(col["item"], excluded, stats)
    json.dump(col, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    print(f"Giu {len(stats['kept'])} case, bo {len(stats['dropped'])} case loi da biet.")
    if stats["unnamed"]:
        print(f"Luu y: {len(stats['unnamed'])} request khong co ma TC (giu nguyen): "
              + ", ".join(stats["unnamed"][:8]))
    if not stats["kept"]:
        print("LOI: khong tim thay case nao co ten bat dau bang ma TC-xx-nnn.", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
