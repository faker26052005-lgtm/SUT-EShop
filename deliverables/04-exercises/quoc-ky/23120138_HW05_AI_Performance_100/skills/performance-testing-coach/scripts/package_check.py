#!/usr/bin/env python3
"""Công cụ kiểm tra toàn diện cấu trúc gói nộp bài HW05 trước khi nén zip.

Kiểm tra nghiêm ngặt theo các tiêu chuẩn nộp bài của GEMINI.md:
- Định dạng tên file zip: <MSSV>_HW05_AI_Performance_<SelfAssessedGrade>.zip (ví dụ: 23120138_HW05_AI_Performance_100.zip).
- Báo cáo chính: docs/main-report.md và main-report.pdf.
- Báo cáo kiểm toán AI: docs/ai-audit-report.md và ai-audit-report.pdf.
- Đoạn phê bình AI: docs/ai-critique.md (độ dài 200–300 từ).
- File nhật ký commit: docs/git-commit-log.txt.
- Kịch bản JMX: test-plans/23120138_{Load|Stress|Spike|Endurance}_*.jmx.
- File log thô .jtl: logs/23120138_{Load|Stress|Spike|Endurance}_*.jtl.
- Thư mục báo cáo HTML: reports/{load|stress|spike|endurance}-html/index.html.
- Ảnh minh chứng: evidence/hardware-spec.png, evidence/*-run-monitor.png.
- Thư mục skill: .agents/skills/performance-testing-coach/SKILL.md.
- File README.md chứa link YouTube và Bảng tự chấm điểm.

Cách dùng:
  python package_check.py <thư-mục-gốc> <điểm-tự-chấm-0-100>
  Ví dụ: python package_check.py . 100
"""

import re
import sys
from pathlib import Path

STUDENT_ID = "23120138"
SCENARIOS = ["Load", "Stress", "Spike", "Endurance"]


def count_words(text):
    """Đếm số từ loại bỏ markdown headers, quotes, backticks."""
    cleaned = re.sub(r"[#>*`|_\-]", " ", text)
    words = cleaned.split()
    return len(words)


def main(root_dir, self_grade):
    r = Path(root_dir)
    all_passed = True

    try:
        grade_num = int(self_grade)
        grade_str = f"{grade_num:03d}"
    except ValueError:
        sys.exit("LỖI: Điểm tự chấm phải là số nguyên từ 0 đến 100 (ví dụ: 100 hoặc 095).")

    expected_zip = f"{STUDENT_ID}_HW05_AI_Performance_{grade_str}.zip"
    print("\n" + "=" * 75)
    print(f" KIỂM TRA TÍNH ĐẦY ĐỦ CỦA GÓI NỘP BÀI HW05")
    print(f" Tên file zip quy định: {expected_zip}")
    print("=" * 75)

    def check(condition, desc):
        nonlocal all_passed
        if condition:
            print(f"  ✅ [ĐẠT]  {desc}")
        else:
            print(f"  ❌ [THIẾU] {desc}")
            all_passed = False

    # 1. Kiểm tra README.md
    readme_path = r / "README.md"
    check(readme_path.exists(), "File README.md tại thư mục gốc")
    if readme_path.exists():
        content = readme_path.read_text(encoding="utf-8", errors="ignore")
        check("Self-Assessment" in content or "Tự Đánh Giá" in content, "README.md có Bảng Tự Đánh Giá (Self-Assessment Table)")
        check(re.search(r"youtu(\.be|be\.com)", content), "README.md có liên kết Video Demo YouTube")
        check("Endurance" in content or "ngưỡng bền" in content.lower(), "README.md có công bố số liệu Ngưỡng bền (Endurance threshold)")

    # 2. Kiểm tra các Test Plans (.jmx)
    plans_dir = r / "test-plans"
    check(plans_dir.exists(), "Thư mục kịch bản 'test-plans/'")
    if plans_dir.exists():
        for scn in SCENARIOS:
            matched = list(plans_dir.glob(f"{STUDENT_ID}_{scn}_*.jmx"))
            check(len(matched) > 0, f"Kịch bản JMX cho {scn}: '{STUDENT_ID}_{scn}_YYYYMMDD.jmx'")

    # 3. Kiểm tra Dữ liệu Data-driven CSV
    data_dir = r / "data"
    check(data_dir.exists(), "Thư mục dữ liệu 'data/'")
    if data_dir.exists():
        csv_files = list(data_dir.glob("*.csv"))
        check(len(csv_files) >= 1, f"Có ít nhất 1 file dữ liệu CSV trong 'data/' (tìm thấy {len(csv_files)} files)")

    # 4. Kiểm tra Logs .jtl thô
    logs_dir = r / "logs"
    check(logs_dir.exists(), "Thư mục log thô 'logs/'")
    if logs_dir.exists():
        for scn in SCENARIOS:
            matched_jtl = list(logs_dir.glob(f"{STUDENT_ID}_{scn}_*.jtl")) + list(logs_dir.glob(f"*{scn}*.jtl"))
            valid_jtl = [j for j in matched_jtl if j.stat().st_size > 0]
            check(len(valid_jtl) > 0, f"File log .jtl thô không rỗng cho {scn}")

    # 5. Kiểm tra Thư mục Báo cáo HTML
    reports_dir = r / "reports"
    check(reports_dir.exists(), "Thư mục báo cáo HTML 'reports/'")
    if reports_dir.exists():
        for scn in ["load", "stress", "spike", "endurance"]:
            html_index = reports_dir / f"{scn}-html" / "index.html"
            check(html_index.exists(), f"Báo cáo HTML cho {scn}: 'reports/{scn}-html/index.html'")

    # 6. Kiểm tra Ảnh Minh chứng Phần cứng & Giám sát
    evidence_dir = r / "evidence"
    check(evidence_dir.exists(), "Thư mục minh chứng 'evidence/'")
    if evidence_dir.exists():
        check((evidence_dir / "hardware-spec.png").exists(), "Ảnh chụp thông tin phần cứng & hostname: 'evidence/hardware-spec.png'")
        for scn in ["load", "stress", "spike", "endurance"]:
            monitor_img = evidence_dir / f"{scn}-run-monitor.png"
            check(monitor_img.exists(), f"Ảnh chụp màn hình kép tool + htop: 'evidence/{scn}-run-monitor.png'")

    # 7. Kiểm tra Báo cáo Văn bản (Docs)
    docs_dir = r / "docs"
    check(docs_dir.exists(), "Thư mục tài liệu văn bản 'docs/'")
    if docs_dir.exists():
        check((docs_dir / "main-report.md").exists(), "Báo cáo kỹ thuật chính: 'docs/main-report.md'")
        check((docs_dir / "main-report.pdf").exists(), "Bản xuất PDF báo cáo chính: 'docs/main-report.pdf'")
        check((docs_dir / "ai-audit-report.md").exists(), "Báo cáo kiểm toán AI: 'docs/ai-audit-report.md'")
        check((docs_dir / "ai-audit-report.pdf").exists(), "Bản xuất PDF kiểm toán AI: 'docs/ai-audit-report.pdf'")
        check((docs_dir / "git-commit-log.txt").exists(), "Nhật ký commit Git: 'docs/git-commit-log.txt'")

        critique_path = docs_dir / "ai-critique.md"
        check(critique_path.exists(), "Đoạn văn phê bình AI: 'docs/ai-critique.md'")
        if critique_path.exists():
            words = count_words(critique_path.read_text(encoding="utf-8", errors="ignore"))
            check(190 <= words <= 320, f"Độ dài AI Critique nằm trong khoảng 200–300 từ (Hiện tại: {words} từ)")

    # 8. Kiểm tra Agent Skill
    skill_file = r / ".agents" / "skills" / "performance-testing-coach" / "SKILL.md"
    check(skill_file.exists(), "Tệp hướng dẫn Agent Skill: '.agents/skills/performance-testing-coach/SKILL.md'")

    print("=" * 75)
    if all_passed:
        print(f" KẾT QUẢ: GÓI NỘP BÀI HOÀN CHỈNH 100%! BẠN CÓ THỂ NÉN ZIP: {expected_zip}")
        sys.exit(0)
    else:
        print(" KẾT QUẢ: VẪN CÒN THÀNH PHẦN BỊ THIẾU! Hãy hoàn thiện các mục đánh dấu ❌ trước khi nén zip.")
        sys.exit(1)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit("Cách dùng: python package_check.py <thư-mục-gốc> <điểm-tự-chấm-0-100>\nVí dụ: python package_check.py . 100")
    main(sys.argv[1], sys.argv[2])
