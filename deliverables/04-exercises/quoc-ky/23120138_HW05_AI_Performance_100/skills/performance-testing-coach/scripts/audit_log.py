#!/usr/bin/env python3
"""Công cụ quản lý và sinh Báo cáo Kiểm toán AI (AI Audit Report) chuẩn mẫu 5 phần của FIT@HCMUS.

Tuân thủ nghiêm ngặt theo template 'materials/AI_Audit_Report_Template.md':
1. Student Information
2. Instructions
3. Audit Table - 5 cột: (1) Prompt + Tool | (2) AI Output | (3) Verdict | (4) Reasoning (ISTQB) | (5) Student Fix
4. Summary of AI Accuracy (Thống kê số lượng & tỷ lệ % VALID / INVALID / INCOMPLETE)
5. Conclusion & Mandatory Disclosure & Signature

Cách dùng:
  python audit_log.py init
  python audit_log.py add --tool "Gemini" --task "Thiết kế Load plan" \
      --prompt-file p1.txt --output-file o1.txt \
      --verdict "INCOMPLETE" \
      --reasoning "AI đề xuất ramp-up 0s cho 200 users, vi phạm ISTQB Performance Testing" \
      --student-fix "Sửa ramp-up lên 60s và thêm Gaussian Random Timer"
  python audit_log.py render
"""

import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path

DATA_FILE = Path("docs/.ai_audit_data.json")
REPORT_MD = Path("docs/ai-audit-report.md")

STUDENT_INFO = {
    "name": "Nguyễn Quốc Kỳ",
    "student_id": "23120138",
    "class_cohort": "23CLC02",
    "assignment_id": "HW#05 (Performance Testing)",
    "course": "CS423 / CSC13003 – Software Testing",
    "instructor": "Dr. Lam Quang Vu / Dr. Tran Duy Hoang / MSc. Tran Thi Bich Hanh",
}


def load_data():
    if not DATA_FILE.exists():
        return {
            "meta": STUDENT_INFO,
            "interactions": []
        }
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_data(data):
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def render_report():
    data = load_data()
    interactions = data.get("interactions", [])
    total = len(interactions)

    val_count = sum(1 for x in interactions if x["verdict"] == "VALID")
    inv_count = sum(1 for x in interactions if x["verdict"] == "INVALID")
    inc_count = sum(1 for x in interactions if x["verdict"] == "INCOMPLETE")

    val_pct = round(100.0 * val_count / total, 1) if total > 0 else 0.0
    inv_pct = round(100.0 * inv_count / total, 1) if total > 0 else 0.0
    inc_pct = round(100.0 * inc_count / total, 1) if total > 0 else 0.0

    today_str = datetime.now().strftime("%Y-%m-%d")

    md = []
    md.append("**Faculty of Information Technology (FIT) – Ho Chi Minh City University of Science (HCMUS)**")
    md.append("\n**CS423 / CSC13003 – Software Testing (AI-augmented · 2026)**")
    md.append("\n# **AI Audit Report — 5-section Template per Artifact**\n")
    md.append("*Mandatory appendix for every AI-assisted homework (HW#01–HW#06, and Seminar).*\n")

    # Section 1
    md.append("## **1. Student Information**\n")
    md.append("| Field | Value |")
    md.append("| :---- | :---- |")
    md.append(f"| **Student name (printed):** | {STUDENT_INFO['name']} |")
    md.append(f"| **Student ID:** | {STUDENT_INFO['student_id']} |")
    md.append(f"| **Class / Cohort:** | {STUDENT_INFO['class_cohort']} |")
    md.append(f"| **Assignment ID:** | {STUDENT_INFO['assignment_id']} |")
    md.append(f"| **Assignment date:** | {today_str} |")
    md.append("| **AI tool(s) used:** | Gemini 3.8 / Claude 3.5 / ChatGPT |")
    md.append("| **AI declaration:** | [X] Yes  [ ] No |\n")

    # Section 2
    md.append("## **2. Instructions (read before filling)**\n")
    md.append("* Add one row per AI-generated artifact (test plan, JMX script, parameters, analysis, triage).")
    md.append("* Paste the verbatim prompt — DO NOT paraphrase.")
    md.append("* Paste the verbatim AI output or key metrics.")
    md.append("* Tag the verdict: VALID / INVALID / INCOMPLETE.")
    md.append("* Reasoning must cite a course slide, ISTQB section, or technical RFC.")
    md.append("* Show the corrected artifact with the change highlighted.\n")

    # Section 3
    md.append("## **3. Audit Table — one row per artifact**\n")
    md.append("| (1) Prompt + Tool | (2) AI Output | (3) Verdict | (4) Reasoning (ISTQB) | (5) Student Fix |")
    md.append("| :---- | :---- | :---: | :---- | :---- |")

    if not interactions:
        md.append("| *Chưa có lượt tương tác nào được ghi nhận* | | | | |")
    else:
        for idx, item in enumerate(interactions, 1):
            p_text = f"**Artifact #{idx}: {item['task']}**<br/>Tool: {item['tool']} ({item['timestamp']})<br/>*Prompt:* {item['prompt'][:180]}..."
            o_text = f"{item['output'][:200]}..."
            md.append(f"| {p_text} | {o_text} | **{item['verdict']}** | {item['reasoning']} | {item['student_fix']} |")

    md.append("")

    # Section 4
    md.append("## **4. Summary of AI Accuracy**\n")
    md.append("| Metric | Count | Percentage |")
    md.append("| :---- | :---: | :---: |")
    md.append(f"| **Total AI-generated artifacts audited** | **{total}** | **100%** |")
    md.append(f"| **VALID (correct, accepted as-is)** | {val_count} | {val_pct}% |")
    md.append(f"| **INVALID (wrong; rejected)** | {inv_count} | {inv_pct}% |")
    md.append(f"| **INCOMPLETE (acceptable after edits)** | {inc_count} | {inc_pct}% |\n")

    # Section 5
    md.append("## **5. Conclusion — When should AI be used (or not)?**\n")
    md.append(
        "Trợ lý AI thể hiện thế mạnh xuất sắc trong việc sinh khung kịch bản JMX ban đầu, cấu hình nhanh cây "
        "thành phần (ThreadGroup, HTTP Samplers, Header Manager) và tổng hợp đề xuất kiến trúc CI/CD. "
        "Tuy nhiên, AI thường xuyên thất bại ở khâu tính toán số học thực tế (thiếu think-time, ramp-up quá ngắn, "
        "bỏ qua đuôi trễ P95 để kết luận theo Average) và dễ ảo giác ra các công nghệ SUT không sử dụng (Redis, Postgres pool). "
        "Khuyến nghị cốt lõi: Luôn xem AI là đối tượng cần kiểm toán và bắt buộc dùng công cụ độc lập đối chiếu với log thô.\n"
    )

    # Section 6
    md.append("## **6. Mandatory Disclosure (paste verbatim)**\n")
    md.append(
        '> *"The test plans and initial configurations were initially generated by Gemini 3.8; '
        'I reviewed and modified the ramp-up periods, think-times, token correlation extractors, '
        'and added comprehensive assertion rules; the raw execution data, hardware metrics, '
        'and final performance critique were conducted and written entirely by me. '
        'The detailed AI Audit Report is attached as Appendix A. '
        'I confirm I did not use AI to generate any artifact listed in the prohibited category."*\n'
    )

    # Signature
    md.append("## **Signature**\n")
    md.append("| Field | Value |")
    md.append("| :---- | :---- |")
    md.append(f"| **Student name (printed):** | {STUDENT_INFO['name']} |")
    md.append(f"| **Student ID:** | {STUDENT_INFO['student_id']} |")
    md.append(f"| **Class / Cohort:** | {STUDENT_INFO['class_cohort']} |")
    md.append(f"| **Course:** | {STUDENT_INFO['course']} |")
    md.append(f"| **Date:** | {today_str} |")
    md.append("| **Digital Signature:** | *Nguyen Quoc Ky (Signed)* |\n")

    REPORT_MD.parent.mkdir(parents=True, exist_ok=True)
    with open(REPORT_MD, "w", encoding="utf-8") as f:
        f.write("\n".join(md))

    print(f"[OK] Đã kết xuất Báo cáo Kiểm toán AI chuẩn mẫu FIT@HCMUS tại: {REPORT_MD}")


def main():
    ap = argparse.ArgumentParser(description="Quản lý nhật ký kiểm toán AI chuẩn FIT@HCMUS")
    sub = ap.add_subparsers(dest="cmd", required=True)

    sub.add_parser("init")
    sub.add_parser("render")

    add_cmd = sub.add_parser("add")
    add_cmd.add_argument("--tool", required=True, help="Tên công cụ AI (Gemini, Claude, ChatGPT...)")
    add_cmd.add_argument("--task", required=True, help="Tên đầu việc (ví dụ: Thiết kế Load Test)")
    add_cmd.add_argument("--prompt-file", required=True, help="File chứa nội dung prompt nguyên văn")
    add_cmd.add_argument("--output-file", required=True, help="File chứa output phản hồi của AI")
    add_cmd.add_argument("--verdict", choices=["VALID", "INVALID", "INCOMPLETE"], required=True, help="Đánh giá kết quả")
    add_cmd.add_argument("--reasoning", required=True, help="Lý do đối chiếu slide bài giảng / ISTQB")
    add_cmd.add_argument("--student-fix", required=True, help="Nội dung sinh viên trực tiếp sửa lại")

    args = ap.parse_args()

    if args.cmd == "init":
        save_data({"meta": STUDENT_INFO, "interactions": []})
        render_report()
        print("[OK] Đã khởi tạo dữ liệu kiểm toán AI.")
    elif args.cmd == "add":
        data = load_data()
        prompt_text = Path(args.prompt_file).read_text(encoding="utf-8").strip() if Path(args.prompt_file).exists() else ""
        output_text = Path(args.output_file).read_text(encoding="utf-8").strip() if Path(args.output_file).exists() else ""

        entry = {
            "task": args.task,
            "tool": args.tool,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "prompt": prompt_text,
            "output": output_text,
            "verdict": args.verdict,
            "reasoning": args.reasoning,
            "student_fix": args.student_fix,
        }
        data["interactions"].append(entry)
        save_data(data)
        render_report()
        print(f"[OK] Đã thêm thành công tương tác #{len(data['interactions'])} và cập nhật {REPORT_MD}")
    elif args.cmd == "render":
        render_report()


if __name__ == "__main__":
    main()
