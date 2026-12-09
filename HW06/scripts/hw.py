#!/usr/bin/env python3
"""Công cụ tạo GitHub Issue và danh sách bug cho HW06 (chỉ dùng thư viện chuẩn của Python 3).

Cấu trúc thư mục (đặt script ở scripts/, file bug ở bugs/):
  bugs/BUG-OC-01.md, BUG-UM-01.md, BUG_PC_01.md ...   (mỗi lỗi một file; chấp nhận cả dấu - và _)
  bugs/BUG_LIST.md                                     (được script tạo ra nếu chưa có)
  scripts/hw.py

Mã bug: BUG-<API>-<số>. UM = API 1 (PUT /api/users/me), OC = API 2 (PUT /api/orders/:id/cancel),
PC = API 3 (POST /api/products). Phạm vi lọc nhận UM, OC, PC hoặc số API (1, 2, 3).

Cách dùng (thay OWNER/REPO bằng repo của bạn):
  python scripts/hw.py check                       (kiểm tra script đọc được những file bug nào)
  python scripts/hw.py bug-list                    (tạo bugs/BUG_LIST.md nếu chưa có)
  python scripts/hw.py bug-list --force            (tạo lại từ các file bug, giữ link Issue đã ghi trong file bug)
  python scripts/hw.py issues OC --repo OWNER/REPO --dry-run   (xem trước)
  python scripts/hw.py issues OC --repo OWNER/REPO             (tạo Issue bằng GitHub CLI `gh`)
  python scripts/hw.py issues OC --repo OWNER/REPO --url       (in link mở sẵn form Issue, không cần gh)
  python scripts/hw.py set-link BUG-OC-01 https://github.com/OWNER/REPO/issues/1
                                                   (ghi link Issue vào file bug và BUG_LIST.md)
  python scripts/hw.py update BUG-OC-01 --repo OWNER/REPO      (cập nhật tiêu đề và mô tả Issue đã tạo)
  python scripts/hw.py labels OC --repo OWNER/REPO             (gắn nhãn bug, severity:<mức>, api-<n>, FR-xx)
Bỏ tham số OC để xử lý tất cả các bug.
"""
import argparse
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUGS = ROOT / "bugs"
BUG_LIST = BUGS / "BUG_LIST.md"
LIST_HEADER = (
    "# Danh sách bug\n\n"
    "| Bug ID | API | Tiêu đề | Mức độ | Test liên quan | Issue |\n"
    "| :--- | :--- | :--- | :-: | :--- | :-: |\n"
)
ID_RE = re.compile(r"BUG-([A-Z]+)-(\d+)")
API_OF = {"UM": "API 1", "OC": "API 2", "PC": "API 3"}  # mã trong tên bug -> API
CODE_OF = {"1": "UM", "2": "OC", "3": "PC"}
SEVERITIES = ("critical", "high", "medium", "low")
SKIP_ROWS = {"github issue", "screenshot", "ảnh chụp", "ảnh chụp màn hình"}  # không đưa vào mô tả Issue


def canon_id(stem):
    """BUG_PC_01 / bug-pc-01 -> BUG-PC-01."""
    return re.sub(r"[_\s]+", "-", stem.strip().upper())


def norm_scope(s):
    """Phạm vi lọc: UM, OC, PC (hoặc BUG-OC, hoặc số API 1/2/3)."""
    s = canon_id(s)
    s = re.sub(r"^BUG-", "", s)
    s = re.sub(r"^API-?", "", s)
    if s in CODE_OF:
        return CODE_OF[s]
    if re.fullmatch(r"[A-Z]+", s):
        return s
    sys.exit("Phạm vi phải là UM, OC, PC hoặc số API (1, 2, 3).")


def read(p):
    return p.read_text(encoding="utf-8")


def write(p, t):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(t, encoding="utf-8")


def bug_files(scope=""):
    """Các file bug trong bugs/ (BUG-XX-NN.md hoặc BUG_XX_NN.md), bỏ qua BUG_LIST.md."""
    if not BUGS.exists():
        return []
    found = []
    for p in BUGS.glob("*.md"):
        m = ID_RE.fullmatch(canon_id(p.stem))
        if not m or (scope and m.group(1) != scope):
            continue
        found.append((list(API_OF).index(m.group(1)) if m.group(1) in API_OF else 99, m.group(1), int(m.group(2)), p))
    return [p for *_k, p in sorted(found)]


def find_bug_file(bug_id):
    want = canon_id(bug_id)
    for p in bug_files():
        if canon_id(p.stem) == want:
            return p
    return None


def first_url(text):
    m = re.search(r"https?://[^\s)\]|>]+", text or "")
    return m.group(0) if m else None


def parse_bug(path, env=None):
    """Đọc một file bug. Trả về dict, hoặc None nếu không tìm thấy tiêu đề (xem lý do ở lệnh check)."""
    t = read(path)
    bid = canon_id(path.stem)
    title = None
    m = re.search(r"\*\*Tiêu đề Issue:\*\*\s*`?(.+?)`?\s*$", t, re.M)
    if m:
        title = m.group(1).strip()
    head, *secs = re.split(r"(?m)^## ", t)
    rows, link, meta = [], None, {}
    for ln in head.splitlines():
        if not ln.startswith("|"):
            continue
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(cells) < 2 or re.fullmatch(r"[:\- ]+", cells[0] or "-") and re.fullmatch(r"[:\- ]+", cells[1] or "-"):
            rows.append(ln)  # dòng kẻ bảng
            continue
        key = cells[0].strip("* ").strip()
        if key.lower() in ("github issue", "issue"):
            link = first_url(cells[1])
            continue
        if key.lower() in SKIP_ROWS:
            continue
        if title is None and key.lower() in ("tiêu đề issue", "tiêu đề", "title"):
            title = cells[1].strip("` ")
        if env and key == "Môi trường":
            ln = "| Môi trường | %s |" % env
        rows.append(ln)
        meta[key] = cells[1]
    if title is None:  # dự phòng: dòng H1, bỏ phần mã bug ở đầu
        h1 = re.search(r"(?m)^#\s+(.+)$", t)
        if h1:
            title = re.sub(r"^\[?BUG[-_ ][A-Za-z]+[-_ ]\d+\]?\s*[:\-–—.]*\s*", "", h1.group(1), flags=re.I).strip() or h1.group(1).strip()
    if not title:
        return None
    if not title.startswith("["):
        title = "[%s] %s" % (bid, title)
    parts = ["\n".join(r for r in rows if len(rows) > 2)] if len(rows) > 2 else []
    evidence = False
    for sec in secs:
        name, _, rest = sec.partition("\n")
        if name.strip().startswith(("Bằng chứng", "Screenshot", "Ảnh chụp")):
            evidence = True
            continue
        parts.append("## " + name + "\n" + rest.rstrip())
    if not secs and len(rows) <= 2:  # file không theo mẫu bảng + mục: dùng nguyên nội dung, bỏ dòng tiêu đề
        body_src = re.sub(r"(?m)^\*\*Tiêu đề Issue:\*\*.*$", "", t).strip()
        parts = [body_src]
    if evidence:
        parts.append("_Ảnh chụp minh hoạ được đính kèm trong Issue này._")
    return {"id": bid, "title": title, "body": "\n\n".join(p for p in parts if p).strip() + "\n",
            "link": link, "path": path, "meta": meta}


def meta_get(meta, *keys):
    low = {k.lower(): v for k, v in meta.items()}
    for k in keys:
        if k.lower() in low:
            return low[k.lower()]
    return ""


def severity_of(meta):
    """'Medium (chờ probe, có thể High)' -> 'medium' (lấy mức đầu tiên)."""
    m = re.search(r"critical|high|medium|low", meta_get(meta, "Mức độ", "Severity").lower())
    return m.group(0) if m else ""


def build_bug_list():
    rows = []
    for p in bug_files():
        b = parse_bug(p)
        if not b:
            continue
        m = b["meta"]
        code = ID_RE.fullmatch(b["id"]).group(1)
        title = re.sub(r"^\[[^\]]*\]\s*", "", b["title"])
        rows.append("| %s | %s | %s | %s | %s | %s |" % (
            b["id"], meta_get(m, "API", "Feature") or API_OF.get(code, ""), title,
            meta_get(m, "Mức độ", "Severity"), meta_get(m, "Test liên quan", "Test case", "Test_Case"),
            b["link"] or ""))
    write(BUG_LIST, LIST_HEADER + "\n".join(rows) + "\n")
    return len(rows)


def set_link(bug, url):
    t = read(bug["path"])
    pat = re.compile(r"(?mi)^\|\s*\**GitHub Issue\**\s*\|.*$")
    if pat.search(t):
        t = pat.sub(lambda _m: "| GitHub Issue | %s |" % url, t, count=1)
    else:  # file chưa có dòng link: thêm vào cuối bảng thông tin đầu tiên
        lines = t.split("\n")
        idx = [i for i, ln in enumerate(lines) if ln.startswith("|")]
        if idx:
            at = idx[0]
            while at + 1 < len(lines) and lines[at + 1].startswith("|"):
                at += 1
            lines.insert(at + 1, "| GitHub Issue | %s |" % url)
        else:  # file không có bảng: thêm một bảng nhỏ ngay sau dòng tiêu đề đầu tiên
            box = ["", "| Trường | Giá trị |", "| :--- | :--- |", "| GitHub Issue | %s |" % url, ""]
            h = next((i for i, ln in enumerate(lines) if ln.startswith("#")), -1)
            lines[h + 1:h + 1] = box
        t = "\n".join(lines)
    write(bug["path"], t)
    if not BUG_LIST.exists():
        build_bug_list()
        return
    lines = read(BUG_LIST).splitlines()
    for i, ln in enumerate(lines):
        if ln.startswith("| %s |" % bug["id"]):
            cells = ln.split("|")
            if len(cells) >= 8:
                cells[6] = " %s " % url
                lines[i] = "|".join(cells)
            write(BUG_LIST, "\n".join(lines) + "\n")
            return
    build_bug_list()  # bug mới chưa có dòng trong danh sách: dựng lại từ các file bug


def cmd_check(a):
    """Cho biết script đọc được gì từ mỗi file bug (dùng để kiểm tra trước khi tạo Issue)."""
    files = sorted(BUGS.glob("*.md")) if BUGS.exists() else []
    if not files:
        sys.exit("Không có file .md nào trong %s" % BUGS)
    ok = 0
    for p in files:
        if p.name.upper() == "BUG_LIST.MD":
            continue
        if not ID_RE.fullmatch(canon_id(p.stem)):
            print("BỎ QUA  %-14s tên file không có dạng BUG-XX-NN" % p.name)
            continue
        b = parse_bug(p)
        if not b:
            print("LỖI     %-14s không tìm thấy tiêu đề (cần dòng '**Tiêu đề Issue:** `...`' hoặc dòng '# ...')" % p.name)
            continue
        ok += 1
        todo = " | còn TODO/TỰ ĐIỀN" if re.search(r"TODO|TỰ ĐIỀN", b["body"]) else ""
        print("OK      %-14s %-10s %-8s %s%s" % (p.name, severity_of(b["meta"]) or "?", "có link" if b["link"] else "chưa có",
                                                 b["title"][:70], todo))
    print("\n%d file bug đọc được." % ok)


def cmd_bug_list(a):
    if BUG_LIST.exists() and not a.force:
        print("%s đã tồn tại (dùng --force để tạo lại từ các file bug)." % BUG_LIST.relative_to(ROOT))
        return
    n = build_bug_list()
    print("Đã tạo %s với %d bug." % (BUG_LIST.relative_to(ROOT), n))


def cmd_set_link(a):
    path = find_bug_file(a.bug_id)
    if not path:
        sys.exit("Không thấy file bug cho %s trong %s" % (a.bug_id, BUGS.relative_to(ROOT)))
    bug = parse_bug(path)
    if not bug:
        sys.exit("File bug thiếu tiêu đề (chạy `check` để xem chi tiết).")
    set_link(bug, a.url.strip())
    print("Đã ghi link cho %s." % bug["id"])


def issue_number(url):
    m = re.search(r"/issues/(\d+)", url or "")
    return m.group(1) if m else None


def cmd_import_links(a):
    src = Path(a.old_list)
    if not src.exists():
        sys.exit("Không thấy file %s" % src)
    found = {}
    for ln in read(src).splitlines():
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(cells) >= 6 and ID_RE.fullmatch(canon_id(cells[0])):
            url = first_url(cells[5])
            if url:
                found[canon_id(cells[0])] = url
    n = 0
    for bid, url in found.items():
        path = find_bug_file(bid)
        bug = parse_bug(path) if path else None
        if bug and not bug["link"]:
            set_link(bug, url)
            n += 1
    print("Tìm thấy %d link trong %s, đã ghi %d link vào các file bug (bỏ qua file đã có link hoặc không tồn tại)." % (len(found), src, n))


def cmd_update(a):
    todo = []
    for bid in a.bug_ids:
        path = find_bug_file(bid)
        bug = parse_bug(path) if path else None
        if not bug:
            sys.exit("Không thấy file bug hợp lệ cho %s." % bid)
        if not issue_number(bug["link"]):
            sys.exit("%s chưa có link Issue. Dùng set-link hoặc import-links trước." % bid)
        todo.append(bug)
    for b in todo:
        print("- %s -> Issue #%s | %s" % (b["id"], issue_number(b["link"]), b["title"]))
    print("\nLưu ý: tiêu đề và mô tả của Issue sẽ bị ghi đè bằng nội dung trong file bug.")
    print("Ảnh nằm TRONG PHẦN MÔ TẢ sẽ mất; ảnh trong bình luận không bị ảnh hưởng.")
    if a.dry_run:
        return
    if not shutil.which("gh"):
        sys.exit("Chưa cài GitHub CLI (gh). Cài từ https://cli.github.com rồi chạy `gh auth login`.")
    if not a.yes:
        if input("Sẽ cập nhật %d Issue trong %s. Gõ y để tiếp tục: " % (len(todo), a.repo)).strip().lower() != "y":
            sys.exit("Đã hủy.")
    for b in todo:
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as f:
            f.write(b["body"])
            body_path = f.name
        cmd = ["gh", "issue", "edit", issue_number(b["link"]), "--repo", a.repo,
               "--title", b["title"], "--body-file", body_path]
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
        Path(body_path).unlink(missing_ok=True)
        if r.returncode != 0:
            print("LỖI khi cập nhật %s: %s" % (b["id"], (r.stderr or r.stdout).strip()))
            continue
        print("Đã cập nhật %s -> %s" % (b["id"], b["link"]))


def bug_labels(bug):
    """Nhãn: bug, severity:<mức>, api-<n> (theo mã trong tên bug), FR-xx (lấy từ mục 'Tham chiếu spec')."""
    meta = bug["meta"]
    labels = ["bug"]
    sev = severity_of(meta)
    if sev:
        labels.append("severity:" + sev)
    code = ID_RE.fullmatch(bug["id"]).group(1)
    if code in API_OF:
        labels.append(API_OF[code].lower().replace(" ", "-"))
    ref = meta_get(meta, "Tham chiếu spec", "Feature")
    for fr in dict.fromkeys(re.findall(r"FR-\d+", ref)):
        labels.append(fr)
    return labels


def label_color(name):
    if name == "bug":
        return "d73a4a"
    if name.startswith("severity:"):
        return {"critical": "b60205", "high": "d93f0b", "medium": "fbca04", "low": "c2e0c6"}.get(name.split(":", 1)[1].lower(), "ededed")
    if name.startswith("api-"):
        return "1d76db"
    if name.startswith("FR-"):
        return "5319e7"
    return "ededed"


def cmd_labels(a):
    scope = norm_scope(a.filter) if a.filter else ""
    todo = []
    for p in bug_files(scope):
        b = parse_bug(p)
        if not b:
            continue
        num = issue_number(b["link"])
        if not num:
            print("BỎ QUA %s: chưa có link Issue." % b["id"])
            continue
        todo.append((b, num, bug_labels(b)))
    if not todo:
        sys.exit("Không có bug nào có link Issue để gắn nhãn.")
    for b, num, labels in todo:
        print("- %s -> Issue #%s | %s" % (b["id"], num, ", ".join(labels)))
    if a.dry_run:
        return
    if not shutil.which("gh"):
        sys.exit("Chưa cài GitHub CLI (gh). Cài từ https://cli.github.com rồi chạy `gh auth login`.")
    if not a.yes:
        if input("Sẽ gắn nhãn cho %d Issue trong %s. Gõ y để tiếp tục: " % (len(todo), a.repo)).strip().lower() != "y":
            sys.exit("Đã hủy.")
    made = set()
    for b, num, labels in todo:
        for l in labels:
            if l in made:
                continue
            r = subprocess.run(["gh", "label", "create", l, "--repo", a.repo, "--color", label_color(l), "--force"],
                               capture_output=True, text=True, encoding="utf-8")
            if r.returncode != 0:
                print("LỖI khi tạo nhãn %s: %s" % (l, (r.stderr or r.stdout).strip()))
            made.add(l)
        r = subprocess.run(["gh", "issue", "edit", num, "--repo", a.repo, "--add-label", ",".join(labels)],
                           capture_output=True, text=True, encoding="utf-8")
        if r.returncode != 0:
            print("LỖI khi gắn nhãn %s: %s" % (b["id"], (r.stderr or r.stdout).strip()))
            continue
        print("Đã gắn nhãn %s -> %s" % (b["id"], b["link"]))


def cmd_issues(a):
    scope = norm_scope(a.filter) if a.filter else ""
    bugs = [b for b in (parse_bug(p, a.env) for p in bug_files(scope)) if b]
    if not bugs:
        sys.exit("Không tìm thấy file bug nào trong bugs/ (tên dạng BUG-OC-01.md hoặc BUG_PC_01.md). Chạy `check` để xem chi tiết.")
    for b in bugs:
        mark = "ĐÃ CÓ LINK, sẽ bỏ qua: " + b["link"] if b["link"] else "chưa có Issue"
        print("- %s | %s | %s" % (b["id"], b["title"], mark))
    todo = [b for b in bugs if not b["link"]]
    blocked = [b for b in todo if re.search(r"TODO|TỰ ĐIỀN", b["body"]) and not a.allow_todo]
    for b in blocked:
        print("BỎ QUA %s: nội dung còn 'TODO' hoặc '[TỰ ĐIỀN]' (điền trong file, dùng --env cho mục Môi trường, hoặc --allow-todo)." % b["id"])
    todo = [b for b in todo if b not in blocked]
    if not todo:
        print("Không còn bug nào cần tạo Issue.")
        return

    if a.url:
        for b in todo:
            q = {"title": b["title"], "body": b["body"]}
            if a.labels:
                q["labels"] = a.labels
            url = "https://github.com/%s/issues/new?%s" % (a.repo, urllib.parse.urlencode(q, quote_via=urllib.parse.quote))
            warn = "  (CẢNH BÁO: link dài %d ký tự, có thể bị cắt; hãy dùng chế độ gh)" % len(url) if len(url) > 7000 else ""
            print("\n%s%s\n%s" % (b["id"], warn, url))
        print("\nMở từng link, kéo thả ảnh vào khung mô tả rồi bấm Submit. Sau đó ghi link Issue bằng lệnh:")
        print("  python scripts/hw.py set-link <BUG-ID> <link Issue>")
        return
    if a.dry_run:
        for b in todo:
            print("\n[dry-run] gh issue create --repo %s --title %r (%d ký tự nội dung)" % (a.repo, b["title"], len(b["body"])))
        return
    if not shutil.which("gh"):
        sys.exit("Chưa cài GitHub CLI (gh). Cài từ https://cli.github.com rồi chạy `gh auth login`, hoặc dùng --url.")
    if not a.yes:
        if input("Sẽ tạo %d Issue trong %s. Gõ y để tiếp tục: " % (len(todo), a.repo)).strip().lower() != "y":
            sys.exit("Đã hủy.")
    if not BUG_LIST.exists():
        build_bug_list()
        print("Đã tạo %s." % BUG_LIST.relative_to(ROOT))
    for b in todo:
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as f:
            f.write(b["body"])
            body_path = f.name
        cmd = ["gh", "issue", "create", "--repo", a.repo, "--title", b["title"], "--body-file", body_path]
        if a.labels:
            cmd += ["--label", a.labels]
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
        Path(body_path).unlink(missing_ok=True)
        if r.returncode != 0:
            print("LỖI khi tạo %s: %s" % (b["id"], (r.stderr or r.stdout).strip()))
            continue
        url = r.stdout.strip().splitlines()[-1]
        set_link(b, url)
        print("Đã tạo %s -> %s (đã ghi link vào file bug và BUG_LIST.md)" % (b["id"], url))
    print("Việc còn lại: mở từng Issue, kéo thả ảnh chụp (Screenshot) vào bình luận, và chụp trang danh sách Issues.")


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("check", help="kiểm tra script đọc được các file trong bugs/ chưa")
    s.set_defaults(f=cmd_check)
    s = sub.add_parser("bug-list", help="tạo bugs/BUG_LIST.md từ các file bug (nếu chưa có)")
    s.add_argument("--force", action="store_true", help="tạo lại dù file đã tồn tại")
    s.set_defaults(f=cmd_bug_list)
    s = sub.add_parser("issues", help="tạo GitHub Issue từ các file bug chưa có link")
    s.add_argument("filter", nargs="?", help="chỉ xử lý một API: UM, OC, PC (hoặc 1, 2, 3)")
    s.add_argument("--repo", required=True, help="repo GitHub, dạng OWNER/REPO")
    s.add_argument("--labels", help="nhãn đã tồn tại trong repo, vd bug,api-2")
    s.add_argument("--env", help="mô tả môi trường test, thay cho dòng 'Môi trường' trong file bug khi tạo Issue")
    s.add_argument("--url", action="store_true", help="in link mở sẵn form tạo Issue (không cần gh)")
    s.add_argument("--dry-run", action="store_true", help="chỉ xem trước")
    s.add_argument("--yes", action="store_true", help="không hỏi xác nhận")
    s.add_argument("--allow-todo", action="store_true", help="vẫn tạo Issue dù nội dung còn chữ TODO / TỰ ĐIỀN")
    s.set_defaults(f=cmd_issues)
    s = sub.add_parser("set-link", help="ghi link Issue vào file bug và BUG_LIST.md")
    s.add_argument("bug_id", help="vd BUG-OC-01")
    s.add_argument("url")
    s.set_defaults(f=cmd_set_link)
    s = sub.add_parser("import-links", help="lấy lại link Issue từ một BUG_LIST.md cũ")
    s.add_argument("old_list", help="đường dẫn tới BUG_LIST.md cũ (đã có cột Issue)")
    s.set_defaults(f=cmd_import_links)
    s = sub.add_parser("update", help="cập nhật tiêu đề và mô tả của các Issue đã tạo")
    s.add_argument("bug_ids", nargs="+", help="vd BUG-OC-01 BUG-OC-02")
    s.add_argument("--repo", required=True, help="repo GitHub, dạng OWNER/REPO")
    s.add_argument("--dry-run", action="store_true", help="chỉ xem trước")
    s.add_argument("--yes", action="store_true", help="không hỏi xác nhận")
    s.set_defaults(f=cmd_update)
    s = sub.add_parser("labels", help="gắn nhãn bug, severity, api-n, FR-xx cho các Issue đã tạo")
    s.add_argument("filter", nargs="?", help="chỉ xử lý một API: UM, OC, PC (hoặc 1, 2, 3)")
    s.add_argument("--repo", required=True, help="repo GitHub, dạng OWNER/REPO")
    s.add_argument("--dry-run", action="store_true", help="chỉ xem trước")
    s.add_argument("--yes", action="store_true", help="không hỏi xác nhận")
    s.set_defaults(f=cmd_labels)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
