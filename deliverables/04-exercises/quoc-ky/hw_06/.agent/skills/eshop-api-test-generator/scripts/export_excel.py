#!/usr/bin/env python3
"""Xuất testcases.json -> Excel (sheet Testcases + Summary).
Dùng: python export_excel.py work/<api_id>/testcases.json out.xlsx
"""
import json, sys, collections
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill

COLS = ["id", "api", "fr", "group", "technique", "sec_id", "title",
        "precondition", "method", "path", "headers", "body",
        "expected_status", "expected_body", "expected_schema",
        "spec_ref", "priority", "source", "verdict", "reviewer_note"]

def cell(v):
    if isinstance(v, (dict, list)):
        return json.dumps(v, ensure_ascii=False, indent=1)
    return "" if v is None else v

def main(src, dst):
    cases = json.load(open(src, encoding="utf-8"))
    wb = Workbook()
    ws = wb.active
    ws.title = "Testcases"
    ws.append(COLS)
    for c in ws[1]:
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor="305496")
    for tc in cases:
        ws.append([cell(tc.get(k)) for k in COLS])
    for row in ws.iter_rows():
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = "B2"

    s = wb.create_sheet("Summary")
    s.append(["Tổng số test", len(cases)])
    s.append([])
    s.append(["Nhóm", "Số lượng"])
    for k, v in collections.Counter(t["group"] for t in cases).items():
        s.append([k, v])
    s.append([])
    s.append(["Nguồn", "Số lượng"])
    for k, v in collections.Counter(t.get("source", "AI") for t in cases).items():
        s.append([k, v])
    s.append([])
    s.append(["Verdict", "Số lượng"])
    for k, v in collections.Counter(t.get("verdict") or "(chưa audit)" for t in cases).items():
        s.append([k, v])
    s.append([])
    s.append(["Ghi chú", "Cột Executed/Passed/Failed điền sau khi chạy Newman (không tự điền)."])
    wb.save(dst)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])