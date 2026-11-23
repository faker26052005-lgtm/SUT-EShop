---
name: performance-testing
description: >-
  Quy trình kiểm thử hiệu năng bằng JMeter và phân tích log .jtl thô từ đầu đến cuối.
  Sử dụng khi cần thiết kế, sinh kịch bản, kiểm tra hợp lệ, thực thi và phân tích
  Load, Stepped Stress, Spike (Baseline-Burst-Recovery) và Endurance cho bất kỳ nhóm
  REST API endpoint nào mà không ghi đè lên các bộ test hiện có.
---

# Skill Kiểm thử Hiệu năng & Phân tích Log JTL

## Tổng quan
Skill này chuẩn hóa quy trình 6 bước kiểm thử hiệu năng có sự hỗ trợ của AI, giúp tái sử dụng nhanh chóng cho mọi nhóm endpoint mới với đầy đủ các chốt chặn Human Review và script đối chiếu `.jtl` chống ảo giác AI.

Toàn bộ artifact sinh ra được cô lập theo từng bộ test trong `tests/performance/skill-runs/<suite>/` (`data/`, `plans/`, `results/`) để không bao giờ ghi đè lên bài kiểm thử chính.

## Thực thi trọn gói bằng 1 lệnh duy nhất
Chạy từ thư mục gốc repo để tự động sinh CSV + 4 file `.jmx`, kiểm tra XML, chạy JMeter CLI và xuất báo cáo phân tích `.jtl` dạng Markdown:

```powershell
python .agent/skills/performance-testing/scripts/run_skill_e2e.py `
  --spec .agent/skills/performance-testing/examples/admin-catalog-crud.json `
  --suite admin-catalog-crud `
  --student-id 23120183 `
  --profile quick `
  --scenarios Load Stress Spike Endurance
```

## Quy trình 6 bước chi tiết

### Bước 1: Định nghĩa đặc tả nhóm Endpoint
Kiểm tra mã nguồn SUT (`server.js`, `database.js`) để xác định chính xác route, port, HTTP method, yêu cầu xác thực, trường JSON trả về và cơ chế khóa tài khoản. Tạo file JSON đặc tả theo mẫu [examples/admin-catalog-crud.json](./examples/admin-catalog-crud.json).

### Bước 2: Sinh dữ liệu CSV & 4 Test Plan JMeter
Chạy `scripts/generate_plans.py` để tạo file CSV có quote chuẩn và đủ 4 file `.jmx` (`Load`, `Stress`, `Spike`, `Endurance`):
- `--profile standard`: `Load` (`40` users / `120s`), `Stress` (`50→100→200→300` users / `120s`), `Spike` (`20` nền + `280` burst / `120s`), `Endurance` (`160` users / `600s`).
- `--profile quick`: Bản chạy nhanh `20–40s` (mức tải `80%` của `standard`: `32`, `40→240`, `16+224`, `128` users) phục vụ kiểm chứng nhanh hoặc quay video demo trực tiếp.

### Bước 3: Kiểm tra XML & Human Review
Chạy `scripts/inspect_jmx.py` để kiểm tra tính hợp lệ XML và đối chiếu cấu trúc cây với [references/human-review-checklist.md](./references/human-review-checklist.md):

```powershell
python .agent/skills/performance-testing/scripts/inspect_jmx.py tests/performance/skill-runs/admin-catalog-crud/plans
```

### Bước 4: Chạy JMeter CLI trên SUT sạch
Đảm bảo backend đang chạy trên database sạch, sau đó chạy JMeter ở chế độ CLI (`-n`) và xuất HTML Dashboard Report (`-e -o`):

```powershell
Push-Location tests/performance/skill-runs/admin-catalog-crud/plans
jmeter -n -t 23120183_Load_<YYYYMMDD>.jmx -l ../results/Load.jtl -e -o ../results/Load_html
Pop-Location
```

### Bước 5: Phân tích raw `.jtl` tự động (Chống ảo giác AI)
Chạy `scripts/analyze_jtl.py` để tính chính xác `RPS`, `Avg`, `p50`, `p90`, `p95`, `p99`, `Max`, thống kê mã HTTP và nguyên nhân lỗi SLA (tách riêng HTTP Samplers với dòng tổng hợp `TransactionController`):

```powershell
python .agent/skills/performance-testing/scripts/analyze_jtl.py `
  tests/performance/skill-runs/admin-catalog-crud/results/*.jtl `
  --out tests/performance/skill-runs/admin-catalog-crud/results/analysis_report.md
```

### Bước 6: Phản biện AI & Kiểm tra đề xuất tối ưu
Trước khi chốt báo cáo:
1. Đối chiếu mọi tỷ lệ lỗi với cột `responseCode` và `failureMessage` (không nhầm lỗi vượt SLA `DurationAssertion` với lỗi HTTP `5xx` hoặc `403`).
2. Xem xét phân vị đuôi (`p95`, `p99`) và `TransactionController` E2E thay vì chỉ nhìn `Avg`.
3. Kiểm tra chéo mọi đề xuất tối ưu của AI với mã nguồn thực tế (`server.js` / `database.js`) để phân loại rõ **khả thi (feasible)** hay **ảo giác (hallucinated)**.
