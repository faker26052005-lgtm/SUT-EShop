# HW05 - AI-assisted Performance Testing (EShop SUT)

**Sinh viên:** HÀ QUỐC KIÊN - **MSSV:** 23120056 - **Lớp:** 23-3
**Môn:** CS423 / CSC13003 - Kiểm thử Phần mềm (FIT@HCMUS)
**Tên file nộp:** `23120056_HW05_AI_Performance_085.zip` 

## 1. Bảng tự đánh giá

Điểm tự chấm dựa trên những gì đã có bằng chứng tại thời điểm viết

| No. | Tiêu chí | Điểm tối đa | Tự chấm |
| :-: | :-- | :-: | :-: |
| 1 | Task 1 - Load testing | 30 | **26** |
| 2 | Task 1 - Stress testing | 20 | **18** |
| 3 | Task 1 - Spike testing | 20 | **17** |
| 4 | Task 2 - AI analysis + misinterpretation hunt | 10 | **9** |
| 5 | Task 3 - Continuous Performance Testing (G9.6) | 10 | **8** |
| 6 | Agent Skills | 10 | **7** |
| | **Tổng** | **100** | **85** |

## 2. Báo cáo tóm tắt kiểm thử

### 2.1. SUT và môi trường

| Mục | Giá trị |
| :-- | :-- |
| SUT | EShop (Node.js / Express / SQLite), `http://localhost:3000`, repo `ttbhanh/eshop-sut` |
| Công cụ | Apache JMeter 5.6.3 (non-GUI), PowerShell, DxDiag |
| Máy | LAPTOP-E7L1T57G, Windows 11, Intel i7-13650HX (20 luồng logic), RAM 16 GB, OpenJDK 17 |
| Bố trí | JMeter và SUT chạy chung một máy |
| Công cụ AI | Claude Sonnet 5.5 (lập kế hoạch, sinh plan, script, rà soát); Google Gemini 3.5 Pro (phân tích log) |

### 2.2. Kịch bản đã chạy

| Kịch bản | Cấu hình | Mẫu | Lỗi | Throughput | p95 | Kết quả chính |
| :-- | :-- | :-: | :-: | :-: | :-: | :-- |
| Load | 100 VU, ~330 s | 31.271 | 0 | 95,07 req/s | 12 ms | Hệ thống nhàn, mean 3,62 ms |
| Stress 1 | 1.000 VU, think 0,5-1,0 s | 359.318 | 0 | 856,49 req/s | 2 ms | Chưa bão hòa (bị giới hạn bởi think time) |
| Stress 2 | 1.500 VU, think 0-0,2 s, ramp-up 300 s | 1.309.734 (cộng từ timeline) | 0 | ~3.400 req/s | ~600 ms ở 1.500 VU | Bão hòa ở ~380 VU; p95 > 200 ms ở ~780 VU; không có điểm gãy |
| Spike | 50 VU nền + 1.500 VU đột biến | 348.232 | **2.924 (0,84%)** | ~3.300-3.500 req/s lúc đỉnh | 588-629 ms lúc đỉnh | Lỗi `Connection refused` đúng 60 s sau khi kết nối đột biến được mở; hồi phục dưới 10 s |
| Endurance | 600 VU, 14 phút | 2.690.956 | 0 | 3.395 req/s (ổn định) | 134 ms | Ổn định, RAM Node 264,3 MB, về 131 MB sau khi dừng |

### 2.3. Nhóm endpoint được bao phủ

Workflow chung cho cả ba plan: `POST /api/login` → `GET /api/users/me` → `GET /api/orders/my-orders` → `POST /api/cart` → `POST /api/apply-coupon`.

| Nhóm | Endpoint |
| :-- | :-- |
| Auth-heavy | `POST /api/login` |
| Read-heavy | `GET /api/users/me`, `GET /api/orders/my-orders` |
| Transactional | `POST /api/cart`, `POST /api/apply-coupon` |

Dữ liệu điều khiển: `users.csv` (100 tài khoản), `products.csv`, `coupons.csv`. Ba loại báo cáo: Aggregate Report (Load), Summary Report (Stress), View Results Tree (Spike).

### 2.4. Ngưỡng Endurance (số cụ thể)

| Chỉ số | Giá trị |
| :-- | :-- |
| RPS ổn định tối đa | **~3.395 req/s** (14 phút, 0 lỗi) |
| p95 / p99 | ~134 ms / ~144 ms |
| Điểm bão hòa | ~380 VU, ~3.300-3.400 req/s |
| RAM Node: trần | **264,3 MB**; tăng ~4,5 MB/phút; về 131,4 MB sau khi dừng (không kết luận rò rỉ) |
| CPU Node | ~5,3% tổng (một nhân đầy trên 20 luồng logic) |
| RAM OpenJDK (JMeter) | ~925 MB ổn định, đỉnh 994,5 MB |

### 2.5. Bug và vấn đề hiệu năng

Tổng cộng **4**: 2 bug chức năng và 2 vấn đề hiệu năng.

| ID | Loại | Mức độ | Tóm tắt | Issue |
| :-- | :-- | :-: | :-- | :-- |
| API-BUG-01 | Chức năng | High | `apply-coupon` giảm giá phần trăm trả `discount_amount` âm | [#192](https://github.com/faker26052005-lgtm/SUT-EShop/issues/192) |
| API-BUG-02 | Chức năng | Low | `POST /api/cart` thêm cùng sản phẩm tạo dòng mới thay vì tăng số lượng | [#193](https://github.com/faker26052005-lgtm/SUT-EShop/issues/193) |
| PERF-BUG-01 | Hiệu năng | Medium | 2.924 lỗi `Connection refused` khi spike 1.550 VU | [#194](https://github.com/faker26052005-lgtm/SUT-EShop/issues/194) |
| PERF-BUG-02 | Hiệu năng | Low | Bão hòa ~3.400 req/s do Node dùng đầy một nhân CPU | [#195](https://github.com/faker26052005-lgtm/SUT-EShop/issues/195) |

## 3. Nội dung nộp

| Thành phần | File / thư mục |
| :-- | :-- |
| Báo cáo chính (MD + PDF) | `Main-report.md`, `Main-report.pdf` |
| Ba plan test | `plans/23120056_Load_20261122.jmx`, `23120056_Stress_20261122.jmx`, `23120056_Spike_20261122.jmx`  |
| Dữ liệu | `data/users.csv`, `products.csv`, `coupons.csv` |
| Log thô và báo cáo HTML | `results/*.jtl`, `results/*_report/` (Load, Stress, Spike) |
| Giám sát tài nguyên, phần cứng | `evidence/` (ảnh chụp công cụ cùng Task Manager, DxDiag), `results/endurance_resources.csv` |
| Task 2 | `docs/task2_ai_review.md`, `docs/ai_analysis_output.md`, `docs/ai_followup_output.md`, `docs/ai_analysis_prompt.md` |
| Task 3 | `docs/task3_continuous_performance_testing.md`, `docs/flowchart_continuous_perf.mmd`, `.png` |
| Agent Skill | `skill/jmeter-perf-workflow/`, `skill/jmeter-perf-workflow.zip` |
| AI Audit Report, AI Critique (MD + PDF) | `AI_Audit_Report.md/.pdf`, `AI_critique.md/.pdf` |
| Bug report | `bugs/*.md` |
| Git commit log | `git_commit_log.txt` |
| Script hỗ trợ | `scripts/` (tóm tắt `.jtl`, giám sát tài nguyên, tái hiện bug) |

## 4. Cách chạy lại

```powershell
# 1. Khởi động lại SUT (reset dữ liệu và khóa tài khoản), seed 100 tài khoản perf001..perf100
# 2. Terminal giám sát tài nguyên
powershell -File scripts\monitor_resources.ps1
# 3. Chạy một kịch bản (ví dụ Load)
$env:HEAP="-Xms1g -Xmx4g"
jmeter -n -t plans\23120056_Load_20261122.jmx -l results\load.jtl -e -o results\load_report -Jthreads=100 -Jrampup=<s> -Jduration=330
# 4. Tóm tắt .jtl
python skill\jmeter-perf-workflow\scripts\analyze_jtl.py results\load.jtl --bucket 10 --out-prefix results\load
```