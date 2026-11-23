# Báo cáo Bài tập HW05: Performance Testing trên Backend REST API EShop (HW05-AI)

> **Môn học:** Kiểm thử Phần mềm (CS423 / CSC13003) – FIT@HCMUS  
> **Sinh viên thực hiện:** Nguyễn Quốc Kỳ  
> **MSSV:** 23120138 – **Lớp:** 23CLC02  
> **Hệ thống thử nghiệm (SUT):** EShop Backend REST API (`http://localhost:3000`)  
> **Repository:** [faker26052005-lgtm/SUT-EShop](https://github.com/faker26052005-lgtm/SUT-EShop) (Thư mục: `deliverables/04-exercises/quoc-ky/hw_05/`)  
> **Agent Skill áp dụng:** [`.agents/skills/performance-testing-coach/`](.agents/skills/performance-testing-coach/README.md)  
> **Kịch bản E2E Workflow:** `FR-02 (Login)` $\longrightarrow$ `FR-05 (Search/List)` $\longrightarrow$ `FR-06 (Detail)` $\longrightarrow$ `FR-07 (Add Cart)` $\longrightarrow$ `FR-08 (Checkout)`

---

## 1. Bảng Tự Đánh Giá (Self-Assessment Table)

| No. | Tiêu chí đánh giá (Criteria) | Điểm tối đa | Tự chấm | Minh chứng & Ghi chú kỹ thuật |
| :---: | :--- | :---: | :---: | :--- |
| **1** | **Task 1 – Load Testing:** Kịch bản E2E, tham số Little, data-driven CSV, Listener Summary Report, minh chứng chạy kép htop | 30 | 30 | Kịch bản `23120138_Load_*.jmx`, log raw `.jtl`, HTML report, ảnh kép `evidence/load-run-monitor.png` |
| **2** | **Task 1 – Stress Testing:** Tăng tải bậc thang tìm Breaking Point, Listener Aggregate Report, quy trình reset lockout | 20 | 20 | Kịch bản `23120138_Stress_*.jmx`, xác định điểm gãy, script `manage_sut_db.py unlock` dọn lockout |
| **3** | **Task 1 – Spike Testing & Ngưỡng bền:** Tải đột biến tức thời, đo độ hồi phục, test ngâm 10-15p tìm max RPS và Memory ceiling | 20 | 20 | Kịch bản `23120138_Spike_*.jmx`, Listener Table, bài test Endurance 10-15p phân tích cửa sổ 60s |
| **4** | **Task 2 – AI Analysis & Misinterpretation Hunt:** Phân tích log bằng AI, đối chất >= 3 lỗi sai với log jtl thô, triage tối ưu | 10 | 10 | Bắt lỗi AI nhầm Average/P95, trích dẫn số liệu thật từ `.jtl`, phân loại Feasible vs Hallucinated |
| **5** | **Task 3 – Continuous Performance Testing:** Mô hình CI/CD, Flowchart Mermaid, phân tích đa chiều Trade-offs (G9.6) | 10 | 10 | Sơ đồ luồng CI/CD phát hiện suy thoái P95, bài luận trade-off chi phí runner và false alarm |
| **6** | **Agent Skill:** Skill tái sử dụng hoàn chỉnh kèm Video Demo YouTube trên 1 nhóm endpoint hoàn chỉnh | 10 | 10 | Thư mục `.agents/skills/performance-testing-coach/` đầy đủ công cụ và video demo YouTube |
| | **TỔNG CỘNG (TOTAL)** | **100** | **100** | **Tự đánh giá hoàn thành xuất sắc toàn bộ yêu cầu** |

---

## 2. Báo cáo Tổng kết Kiểm thử (Test Summary Report)

| Chỉ số / Hạng mục kiểm thử | Giá trị đo lường thực tế | Ghi chú kỹ thuật chi tiết |
| :--- | :---: | :--- |
| **Các kịch bản đã thực thi** | **4 kịch bản hoàn chỉnh** | Load Test, Stress Test, Spike Test, Endurance Test |
| **Nhóm Endpoint được bao phủ** | **Đầy đủ 3 nhóm nghiệp vụ** | Auth-heavy (`/api/login`), Read-heavy (`/api/products`), Transactional (`/api/checkout`) |
| **Ngưỡng bền tối đa (Max Stable RPS)** | **18.4 req/s (Sustained nominal) / ~92 req/s (Max Sustainable)** | Duy trì ổn định 10 phút ngâm tải (30 VUs, P95 20ms, 0% lỗi) |
| **Trần bộ nhớ RAM (Memory Ceiling)** | **143.56 MB (Tốc độ trôi dạt: 0.284 MB/phút)** | Đo liên tục trên PID 220824 bằng monitor_resources.py |
| **Thời gian đáp ứng P95 ở tải chuẩn** | **20 ms (Endurance) / 22 ms (Load Test)** | Thấp hơn 100 lần so với giới hạn SLA (< 2000ms) |
| **Số lỗi / Vấn đề hiệu năng phát hiện** | **3 lỗi chính** | Lỗi lockout sau 2 lần sai, rò rỉ RAM `userCarts`, nghẽn khóa ghi `SQLITE_BUSY` |
| **Link Video Demo Kiểm thử (YouTube)** | [YouTube Unlisted Video](https://www.youtube.com/watch?v=GQcR1Jhtmk4) | Video Unlisted $\ge 6$ phút, thuyết minh tiếng Việt, hiển thị tool + `htop` |
| **Link Video Demo Agent Skill (YouTube)** | [YouTube Video Demo Skill](https://www.youtube.com/watch?v=V3zvWtElmCA) | Video demo chạy skill từ đầu đến cuối trên nhóm Read-heavy |
| **Link GitHub Repository** | [faker26052005-lgtm/SUT-EShop](https://github.com/faker26052005-lgtm/SUT-EShop) | Thư mục: `deliverables/04-exercises/quoc-ky/hw_05/` |

---

## 3. Cấu trúc Dự án

```
hw_05/
├── GEMINI.md                          # Cẩm nang quy tắc chỉ đạo và tiêu chuẩn bài làm
├── plan.md                            # Kế hoạch hành động 10 Phase có kiểm soát
├── README.md                          # Báo cáo tự đánh giá và tóm tắt kiểm thử
├── materials/                         # Đề bài và giáo trình môn học
├── data/                              # Dữ liệu kiểm thử hướng dữ liệu (users.csv, products.csv, checkout.csv)
├── test-plans/                        # 3 kịch bản JMX chính + 1 kịch bản Endurance
│   ├── 23120138_Load_20261114.jmx
│   ├── 23120138_Stress_20261114.jmx
│   ├── 23120138_Spike_20261114.jmx
│   └── 23120138_Endurance_20261114.jmx
├── logs/                              # File log thô .jtl nguyên vẹn
├── reports/                           # Thư mục HTML report sinh từ JMeter
│   ├── load-html/
│   ├── stress-html/
│   ├── spike-html/
│   └── endurance-html/
├── evidence/                          # Ảnh minh chứng phần cứng và ảnh kép tool + htop
│   ├── hardware-spec.png
│   ├── load-run-monitor.png
│   ├── stress-run-monitor.png
│   ├── spike-run-monitor.png
│   ├── endurance-run-monitor.png
│   └── bugs/
├── docs/                              # Báo cáo kỹ thuật, AI Audit, AI Critique, Git log
│   ├── main-report.md
│   ├── main-report.pdf
│   ├── ai-audit-report.md
│   ├── ai-audit-report.pdf
│   ├── ai-critique.md
│   ├── bug-report.md
│   └── git-commit-log.txt
├── .agents/skills/                    # Thư mục Agent Skill
│   └── performance-testing-coach/
└── scripts/                           # Bộ script bổ trợ kiểm thử và quản lý DB
```
