# Kế hoạch Commit Git Chuẩn Hóa (Git Commit Plan)

> **Quy định của môn học:**
> - Bắt buộc tối thiểu 1 commit cho mỗi bước công việc (người tạo: `Nguyen Quoc Ky`).
> - Định dạng theo **Conventional Commits** (Tiếng Anh, câu mệnh lệnh, $\le 72$ ký tự).
> - Tách rõ commit "bản AI sinh nháp" và commit "bản sinh viên review & fix".

---

## 1. Danh sách Commit Mẫu theo Từng Phase

```bash
# 1. Khởi tạo cấu trúc dự án và cẩm nang GEMINI.md
chore(hw05): initialize directory structure and GEMINI guidelines

# 2. Chuẩn bị dữ liệu kiểm thử hướng dữ liệu và cấu hình môi trường
test(data): seed 200 users and export CSV test datasets

# 3. Kịch bản Load Test: Bản AI sinh nháp
test(load): generate AI draft for Load Test JMX scenario

# 4. Kịch bản Load Test: Sinh viên review và sửa lỗi
fix(load): adjust realistic ramp-up time and fix token extractor

# 5. Kịch bản Stress Test: Bản AI sinh nháp
test(stress): generate AI draft for step-up Stress Test scenario

# 6. Kịch bản Stress Test: Sinh viên review và sửa lỗi
fix(stress): configure step-up thread group and add lockout handling

# 7. Kịch bản Spike Test: Bản AI sinh nháp & Review
test(spike): add Spike Test scenario with burst traffic model

# 8. Kịch bản Endurance Test: Ngâm tải 15 phút
test(endurance): configure soak testing scenario to evaluate thresholds

# 9. Thực thi và lưu trữ kết quả kiểm thử (Logs, HTML reports, Screenshots)
test(results): record raw jtl logs and HTML reports for all scenarios

# 10. Báo cáo phân tích AI và săn lỗi hiểu sai (Task 2)
docs(task2): document AI log analysis and misinterpretation hunt

# 11. Báo cáo thẩm định đề xuất tối ưu hiệu năng và phát hiện bug SUT
docs(triage): assess performance optimizations and report SUT bugs

# 12. Đề xuất mô hình Continuous Performance Testing (Task 3)
docs(task3): propose continuous performance testing pipeline with flowchart

# 13. Đóng gói Agent Skill hoàn chỉnh
feat(skill): implement performance testing coach agent skill

# 14. Hoàn thiện toàn bộ báo cáo chính, AI Audit và AI Critique
docs(report): finalize main report, AI audit appendix and AI critique
```

---

## 2. Lệnh Xuất Nhật Ký Commit Ra File Text

Sau khi hoàn tất toàn bộ các commit, chạy lệnh sau tại thư mục gốc `hw_05/`:

```bash
git log --author="Nguyen Quoc Ky" --pretty=format:"%h | %an | %ad | %s" --date=iso -- . > docs/git-commit-log.txt
```
