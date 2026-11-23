# Kế hoạch Thực hiện Chi tiết: HW05 – Performance Testing (HW05-AI)

> **Môn học:** Kiểm thử Phần mềm (CS423 / CSC13003) – FIT@HCMUS  
> **Sinh viên thực hiện:** Nguyễn Quốc Kỳ  
> **MSSV:** 23120138 – **Lớp:** 23CLC02  
> **Hệ thống thử nghiệm (SUT):** EShop Backend REST API (`http://localhost:3000`)  
> **Repository:** [faker26052005-lgtm/SUT-EShop](https://github.com/faker26052005-lgtm/SUT-EShop) (Thư mục: `deliverables/04-exercises/quoc-ky/hw_05/`)  
> **Agent Skill áp dụng:** [`.agents/skills/performance-testing-coach/`](.agents/skills/performance-testing-coach/README.md)  
> **Cẩm nang chỉ đạo:** [`GEMINI.md`](GEMINI.md)  

---

## I. Khung Nguyên tắc & Cơ chế Kiểm soát Con người (Human Review Framework)

Căn cứ theo mục 2, mục 6 và mục 11 của đề bài [`materials/hw05.md`](materials/hw05.md), bài tập HW05 áp dụng chiến lược **AI-First có sự kiểm soát và chịu trách nhiệm 100% của sinh viên (Human Review)**. Mọi kết quả đo lường, kịch bản kiểm thử và phân tích số liệu không được coi là hoàn tất nếu thiếu các bước thẩm định, phản biện và xác thực trực tiếp từ sinh viên.

### 1. Nguyên tắc Reviewer Gatekeeper Protocol (5 Quy Tắc Vi Mô)
1. **Kiểm soát từng Phase độc lập (Phase-by-Phase Gate):** Tiến trình thực hiện bắt buộc chia thành 10 Phase tuần tự. AI tuyệt đối không tự ý gộp nhiều Phase. Kết thúc mỗi Phase, AI phải dừng lại để sinh viên nghiệm thu mới được chuyển bước.
2. **Duyệt Đề cương trước khi Tạo Tạo tác (Pre-Artifact Outline Approval):** Trước khi tạo mới hoặc sửa đổi bất kỳ file nào (tài liệu `.md`, kịch bản `.jmx`, script `.py`, dữ liệu `.csv`), AI **bắt buộc phải trình bày Dàn ý (Outline) hoặc nội dung dự kiến** cho Reviewer duyệt. Chỉ tạo file sau khi Reviewer đồng ý.
3. **Kiểm duyệt Commit Git trước khi Thực hiện (Pre-Commit Review Protocol):**
   - **Tuyệt đối cấm commit trước rồi mới thông báo.**
   - Trước mỗi commit, AI phải:
     a) Liệt kê danh sách các file dự kiến stage (`git status`).
     b) Đề xuất commit message chuẩn Conventional Commits (tiếng Anh, câu mệnh lệnh, $\le 72$ ký tự).
     c) Chờ Reviewer duyệt và chỉ chạy lệnh `git commit` sau khi nhận được sự đồng ý.
4. **Phê duyệt Lệnh Thực thi Hệ thống (Pre-Execution Approval):** Trước khi chạy lệnh shell làm thay đổi trạng thái (chạy JMeter CLI, reset DB, mở khóa tài khoản, chạy script phân tích), AI phải trình bày câu lệnh CLI chính xác và giải thích mục đích để Reviewer phê duyệt.
5. **Chống bịa đặt số liệu (Zero Hallucination with Ground Truth):**
   - Toàn bộ số liệu báo cáo bắt buộc phải trích xuất từ file log `.jtl` thật (qua `scripts/jtl_stats.py`) và tài nguyên phần cứng đo đạc thực tế (qua `scripts/monitor_resources.py` và `htop`).
   - Sinh viên trực tiếp phản biện các ngộ nhận và ảo giác của AI thông qua công cụ đối chất `scripts/jtl_compare.py`.

### 2. Các Ràng buộc Chống Gian lận Bắt buộc (Anti-Cheat Constraints)
* **Quy ước tên file kịch bản:** Bắt buộc tuân thủ `<MSSV>_{ScenarioType}_{YYYYMMDD}.jmx` (Ví dụ: `23120138_Load_20261113.jmx`).
* **Log `.jtl` thô nguyên vẹn:** Nộp đầy đủ file log raw, không cắt xén, không chỉ nộp bảng tóm tắt.
* **Đồng bộ Hostname phần cứng:** Hostname trong ảnh chụp `evidence/hardware-spec.png` phải trùng khớp tuyệt đối với bài nộp HW02 và HW04.
* **Video thuyết minh chính chủ:** Độ dài $\ge 6$ phút, quay đồng thời công cụ kiểm thử và trình giám sát `htop` trong cùng một khung hình, thuyết minh bằng giọng nói tiếng Việt của sinh viên Nguyễn Quốc Kỳ (không dùng AI lồng tiếng).

---

## II. Ma trận 10 Phase Thực hiện & Các Điểm Kiểm soát Bắt buộc

```mermaid
flowchart TD
    P0["Phase 0: Khởi tạo, Dữ liệu CSV & Môi trường"] --> P1["Phase 1: Thiết kế Kịch bản với AI"]
    P1 --> P2["Phase 2: Sinh Kịch bản JMeter JMX (AI Draft)"]
    P2 --> P3["Phase 3: Human Review & Sửa JMX (Smoke 1 VU)"]
    P3 --> P4["Phase 4: Chạy Test Load/Stress/Spike & Monitor htop"]
    P4 --> P5["Phase 5: Kiểm thử Ngâm Endurance & Ngưỡng bền"]
    P5 --> P6["Phase 6: Phân tích AI & Săn lỗi hiểu sai (Hunt)"]
    P6 --> P7["Phase 7: Thẩm định Tối ưu & Báo Bug SUT"]
    P7 --> P8["Phase 8: Đề xuất Continuous Performance Testing"]
    P8 --> P9["Phase 9: Video Demo, Đóng gói Zip & Nộp bài"]
```

### 📊 Bảng Theo Dõi Tiến Độ & Chốt Cổng Nghiệm Thu (Phase Progress & Gate Sign-off Board)

| Phase | Nội dung công việc chính | Trạng thái | Cổng nghiệm thu (Gate) | Commit Hash / Minh chứng |
| :---: | :--- | :---: | :---: | :--- |
| **0** | Khởi tạo cấu trúc, dữ liệu CSV (200 users), seed DB, ảnh phần cứng | `COMPLETED` ✅ | Reviewer đã duyệt nghiệm thu | `1ac9a80`, `af0ad33`, `a3824dc`, `8b0da73` |
| **1** | Thiết kế thông số tải (Little's Law), SLA, 3 Listeners độc lập | `COMPLETED` ✅ | Reviewer đã duyệt nghiệm thu | `c3d0029` (Gate 1 Passed) |
| **2** | Sinh bản thảo kịch bản JMeter `.jmx` (AI Draft) | `COMPLETED` ✅ | Reviewer đã duyệt nghiệm thu | `c0ddb48` (Gate 2 Passed) |
| **3** | Human Review, sửa lỗi AI, chạy Smoke test 1 VU xác thực luồng | `COMPLETED` ✅ | Reviewer đã duyệt nghiệm thu | `9b62d56` (Gate 3 Passed) |
| **4** | Thực thi Load / Stress / Spike Tests (Task 1) & chụp ảnh `htop` | `COMPLETED` ✅ | Reviewer đã duyệt nghiệm thu toàn bộ 3 kịch bản | `logs/*{Load,Stress,Spike}*.jtl`, `evidence/*-run-monitor.png` |
| **5** | Kiểm thử Ngâm Endurance Test (10–15p) đo ngưỡng bền & rò rỉ RAM | `COMPLETED` ✅ | Chốt ngưỡng bền | Log Endurance (14k samples), CSV tài nguyên (Drift 0.284MB/min) |
| **6** | Phân tích AI & Săn lỗi hiểu sai (Misinterpretation Hunt - Task 2) | `COMPLETED` ✅ | Bắt trọn 4/4 lỗi AI bằng `jtl_compare.py` | Bảng đối chất Section 4, `claims.json`, Audit Log #34 |
| **7** | Thẩm định tối ưu (Feasible vs Hallucinated) & Báo bug SUT (Task 2) | `COMPLETED` ✅ | Reviewer đã duyệt nghiệm thu | `63d73ee`, `7a3d33e`, `docs/bug-report.md`, GitHub Issues #189, #190 |
| **8** | Đề xuất Continuous Performance Testing & Trade-offs (Task 3 - G9.6)| `COMPLETED` ✅ | Reviewer đã duyệt nghiệm thu Revision 3 | Sơ đồ Mermaid FSM, Dual-Baseline, 8 trục Trade-offs (Mục 7) |
| **9** | Video Demo chính chủ, Skill Demo, xuất PDF, đóng gói nộp bài | `COMPLETED` ✅ | Reviewer đã duyệt nghiệm thu toàn bài | `23120138_HW05_AI_Performance_100.zip` (Gate 9 Passed) |

---

## III. Chi tiết Kế hoạch Hành động Từng Phase (Chi tiết Trách nhiệm Sinh viên)

### 📌 Phase 0: Khởi tạo Cấu trúc, Chuẩn bị Dữ liệu CSV & Kiểm tra Môi trường
* **Mục đích:** Khởi tạo cây thư mục chuẩn, kiểm tra dịch vụ SUT EShop, nạp 200 user kiểm thử vào SQLite để chống lỗi khóa tài khoản giả tạo, xuất các file CSV và ghi nhận minh chứng phần cứng.
* **Agent sẽ làm gì:**
  1. Tạo toàn bộ cây thư mục chuẩn: `data/`, `test-plans/`, `logs/`, `reports/`, `evidence/bugs/`, `docs/`.
  2. Chạy script `python .agents/skills/performance-testing-coach/scripts/manage_sut_db.py seed --users 200` để nạp 200 user vào SQLite và xuất `data/users.csv`, `data/products.csv`, `data/checkout.csv`.
  3. Khởi tạo file `README.md` chứa khung Bảng Tự Đánh Giá (Self-Assessment Table) và Báo cáo tóm tắt.
  4. Khởi tạo dữ liệu kiểm toán AI bằng `python scripts/audit_log.py init`.
* **Sinh viên (Tôi) cần làm gì (Review & Verification):**
  1. **Kiểm tra luồng E2E không trùng lặp:** Rà soát lại với các thành viên trong nhóm seminar để đảm bảo kịch bản E2E (Login $\rightarrow$ Browse/Search $\rightarrow$ View Detail $\rightarrow$ Add Cart $\rightarrow$ Checkout) không bị trùng luồng.
  2. **Kiểm tra môi trường SUT:** Khởi động backend Node.js (`backend/server.js`), kiểm tra cổng `:3000` đang lắng nghe và kết nối được SQLite `backend/database.sqlite`.
  3. **Kiểm tra tính hợp lệ của dữ liệu CSV:** Mở kiểm tra các file `data/users.csv` (201 dòng, mật khẩu `Test1234!`), `data/products.csv` (danh sách ID sản phẩm có thật), `data/checkout.csv`.
  4. **Thu thập minh chứng phần cứng (Bắt buộc):** Mở terminal gõ lệnh `fastfetch` (hoặc `screenfetch`), kiểm tra xem hostname có khớp với HW02/HW04 không; chụp ảnh toàn màn hình lưu vào `evidence/hardware-spec.png`.
* **Kết quả đầu ra (Deliverables):**
  * Thư mục `data/` có 3 file CSV hợp lệ.
  * Ảnh chụp phần cứng `evidence/hardware-spec.png`.
  * Khung file `README.md` và `docs/ai-audit-report.md`.
  * **Git Commit 1:** `chore(hw05): initialize directory structure and data-driven CSV datasets`.
* **Cổng nghiệm thu (Gate 0):** Dữ liệu CSV sẵn sàng, SUT backend hoạt động bình thường, ảnh phần cứng hợp lệ khớp hostname.

---

### 📌 Phase 1: Thiết kế Kịch bản & Tính toán Tham số Tải với AI
* **Mục đích:** Xác định SLA/Success Criteria, thiết kế luồng E2E workflow bao phủ 3 nhóm endpoint và tính toán tham số tải (Little's Law) cho Load, Stress, Spike.
* **Agent sẽ làm gì:**
  1. Nhận chuỗi Prompt P1, P2, P3 từ `templates/prompts.md`.
  2. Áp dụng Công thức Little: $N = RPS \times (T_{resp} + T_{think})$ với think-time thực tế 1.5s–2.5s để tính toán số Virtual Users (Threads) cho Load, Stress, Spike.
  3. Phân bổ **3 loại Listener báo cáo độc lập**:
     * Load Test: *Summary Report*.
     * Stress Test: *Aggregate Report*.
     * Spike Test: *View Results in Table* (hoặc *Response Time Graph*).
  4. Đề xuất bảng Success Criteria cụ thể (P95 < 2000ms, Error < 1%).
* **Sinh viên (Tôi) cần làm gì (Review & Verification):**
  1. **Rà soát & Phản biện Công thức Little:** Trực tiếp kiểm tra lại phép tính của AI. Đảm bảo AI không tính nhầm (ví dụ: không đề xuất 500 threads cho 25 RPS với think-time 2s; số thread hợp lý phải là $\approx 50$ threads).
  2. **Thẩm định tính thực tế của Think-time và Ramp-up:** Kiểm tra xem think-time 1.5s–2.5s có phản ánh đúng hành vi người dùng duyệt sản phẩm thương mại điện tử không; thời gian ramp-up cho Load Test phải đủ dài (60s) để tránh sốc server ảo.
  3. **Kiểm tra quy định 3 Listener khác nhau:** Đảm bảo 3 kịch bản sử dụng 3 loại Listener hoàn toàn khác nhau, không bị lặp lại.
  4. **Ghi nhật ký AI Audit:** Lưu lại prompt P1–P3 và đánh giá phản biện vào `scripts/audit_log.py`.
* **Kết quả đầu ra (Deliverables):**
  * Bảng tham số tải chính thức và logic tính toán bằng văn bản để đưa vào Báo cáo chính.
* **Cổng nghiệm thu (Gate 1):** Sinh viên phê duyệt bảng tham số; không có tham số phi thực tế hoặc tính toán sai lệch.

---

### 📌 Phase 2: Sinh Bản Nháp Kịch bản Kiểm thử JMeter JMX (AI Draft)
* **Mục đích:** Sử dụng AI sinh 3 file XML kịch bản Apache JMeter (`.jmx`) tuân thủ đúng quy ước đặt tên và cấu trúc E2E.
* **Agent sẽ làm gì:**
  1. Sử dụng Prompt P4 sinh mã XML hoàn chỉnh cho 3 file:
     * `test-plans/23120138_Load_20261113.jmx`
     * `test-plans/23120138_Stress_20261113.jmx`
     * `test-plans/23120138_Spike_20261113.jmx`
  2. Đưa vào kịch bản các thành phần cấu hình: CSV Data Set Config, HTTP Header Manager, JSONPostProcessor (`$.token`), Gaussian Random Timer, Response Assertions, và Listener tương ứng cho từng file.
  3. Lưu bản sinh gốc (AI Draft) vào `test-plans/` để phục vụ đối chiếu và kiểm toán AI.
* **Sinh viên (Tôi) cần làm gì (Review & Verification):**
  1. **Kiểm tra quy ước đặt tên file:** Kiểm tra định dạng tên file bắt buộc `<MSSV>_{ScenarioType}_{YYYYMMDD}.jmx` (`23120138_Load_20261113.jmx`...).
  2. **Xác nhận lưu vết bản nháp:** Giữ nguyên bản sinh đầu tiên của AI để làm bằng chứng kiểm toán (chứng minh sự can thiệp và sửa đổi của sinh viên ở Phase 3).
* **Kết quả đầu ra (Deliverables):**
  * 3 file `.jmx` (phiên bản nháp của AI) trong thư mục `test-plans/`.
  * **Git Commit 2:** `test(plan): generate AI drafts for Load, Stress and Spike JMX plans`.
* **Cổng nghiệm thu (Gate 2):** 3 file kịch bản xuất hiện trong `test-plans/` với đúng quy ước tên.

---

### 📌 Phase 3: Human Review, Bắt Lỗi AI & Hiệu chỉnh Kịch bản JMX
* **Mục đích:** Thể hiện vai trò kiểm soát của con người theo yêu cầu đề bài: dùng công cụ tự động quét lỗi, phát hiện các điểm AI làm sai/thiếu, sửa lại và trực tiếp chạy thử khói (Smoke Test 1 VU).
* **Agent sẽ làm gì:**
  1. Chạy công cụ kiểm tra tự động: `python .agents/skills/performance-testing-coach/scripts/validate_jmx.py test-plans/*.jmx`.
  2. Chỉ ra các lỗi mà kịch bản đang mắc phải đối chiếu với `references/ai-common-mistakes.md`.
  3. Hỗ trợ sinh viên chỉnh sửa XML của các file `.jmx`: sửa endpoint thành `/api/checkout`, chuẩn hóa ramp-up, hoàn thiện Assertion.
  4. Ghi nhận nhật ký kiểm toán vào `docs/ai-audit-report.md` thông qua `scripts/audit_log.py`.
* **Sinh viên (Tôi) cần làm gì (Review & Verification Bắt Buộc):**
  1. **Phát hiện và phân tích lỗi AI (Human Review Report):**
     * Tìm ít nhất 3–4 điểm AI làm sai hoặc thiếu (ví dụ: ramp-up quá ngắn, thiếu think-time, assertion hời hợt chỉ kiểm tra HTTP 200, hardcode Bearer token, nhầm endpoint `/api/orders` thay vì `/api/checkout`, quên cấu hình recycle CSV).
     * Giải thích nguyên nhân vì sao AI bỏ sót (do prompt thiếu ngữ cảnh SUT, do giới hạn model LLM suy diễn từ pattern phổ biến, do đặc thù endpoint).
  2. **Trực tiếp sửa đổi kịch bản JMX:** Thay thế các endpoint sai, cấu hình đúng regex/JSON extractor, tinh chỉnh timer và assertion cho từng HTTP sampler.
  3. **Chạy thử khói 1 VU (Smoke Test Verification):**
     * Mở JMeter, chạy thử kịch bản với cấu hình `1 thread, 1 loop`.
     * Bật *View Results Tree* để soi từng request: Kiểm tra request `POST /api/login` trả về token gì, token đó có được tự động điền vào Header `Authorization: Bearer ...` của `POST /api/cart` và `POST /api/checkout` không, đơn hàng có tạo thành công (`orderId`) trong database không.
* **Kết quả đầu ra (Deliverables):**
  * 3 file `.jmx` hoàn thiện đạt chuẩn `PASS 100%` khi quét qua `validate_jmx.py`.
  * Bảng phân tích lỗi AI (nguyên liệu cho Báo cáo chính và AI Critique).
  * **Git Commit 3:** `fix(test-plan): refine ramp-up, add token extractors and assertions after review`.
* **Cổng nghiệm thu (Gate 3):** `validate_jmx.py` báo kết quả `PASS 100%`, chạy thử 1 VU thành công không có lỗi 401/403/500.

---

### 📌 Phase 4: Thực thi Kiểm thử Tải & Thu thập Minh chứng (Task 1)
* **Mục đích:** Chạy thật 3 kịch bản Load, Stress, Spike bằng JMeter CLI non-GUI, ghi log `.jtl` thô, sinh HTML report, chụp ảnh kép với `htop` và thực hiện quy trình reset lockout.
* **Agent sẽ làm gì:**
  1. Cung cấp lệnh CLI chuẩn xác cho từng bài chạy.
  2. Hỗ trợ chạy nền script giám sát tài nguyên `scripts/monitor_resources.py` ghi CPU/RAM ra file CSV.
  3. Chạy lệnh mở khóa tài khoản `python scripts/manage_sut_db.py unlock` sau bài test Stress và Spike, in log thời gian thực thi.
  4. Chạy `scripts/jtl_stats.py` trích xuất bảng số liệu tổng kết định lượng cho từng scenario.
* **Sinh viên (Tôi) cần làm gì (Review & Live Execution Bắt Buộc):**
  1. **Trực tiếp chạy kiểm thử trên máy cá nhân:** Gõ lệnh chạy JMeter CLI non-GUI (tuyệt đối không chạy test tải nặng trên giao diện GUI để tránh sai lệch số liệu):
     ```bash
     jmeter -n -t test-plans/23120138_<Type>_<Date>.jmx \
            -l logs/23120138_<Type>_<Date>.jtl \
            -e -o reports/<type>-html/
     ```
  2. **Giám sát tài nguyên trực tiếp trên `htop`:** Mở terminal song song chạy `htop`, lọc tiến trình `node server.js` để quan sát mức tải CPU % và dung lượng RAM thực tế trong suốt quá trình chạy.
  3. **Chụp ảnh minh chứng kép (Màn hình đồng thời):**
     * Chụp ảnh màn hình hiển thị cả cửa sổ JMeter/terminal đang chạy và cửa sổ `htop` trong cùng một khung hình.
     * Lưu ảnh vào: `evidence/load-run-monitor.png`, `evidence/stress-run-monitor.png`, `evidence/spike-run-monitor.png`.
  4. **Quan sát & Xác định Điểm Gãy (Breaking Point - Stress Test):**
     * Trong lúc Stress Test chạy tăng bậc thang, trực tiếp quan sát terminal để nhận diện thời điểm hệ thống bắt đầu nghẽn: CPU tăng vọt, xuất hiện lỗi `SQLITE_BUSY: database is locked` hoặc mã lỗi HTTP 500/timeout. Ghi lại con số RPS/Threads tại thời điểm này.
  5. **Thực thi Quy trình Mở khóa Tài khoản (Account Lockout Reset):**
     * Giữa các lần chạy (sau Stress và Spike), chạy lệnh `python scripts/manage_sut_db.py unlock` và `python scripts/manage_sut_db.py status`. Ghi lại nhật ký thời điểm và số tài khoản được mở khóa.
  6. **Chụp ảnh 3 Listener Views:** Mở JMeter GUI, nạp file `.jtl` vào từng Listener view tương ứng (*Summary Report* cho Load, *Aggregate Report* cho Stress, *View Results in Table* cho Spike) để chụp ảnh minh chứng giao diện báo cáo.
* **Kết quả đầu ra (Deliverables):**
  * 3 file log `.jtl` thô trong `logs/`: `23120138_Load_*.jtl`, `*_Stress_*.jtl`, `*_Spike_*.jtl`.
  * 3 thư mục HTML report hoàn chỉnh trong `reports/`: `load-html/`, `stress-html/`, `spike-html/`.
  * 3 ảnh chụp màn hình kép trong `evidence/`.
  * Nhật ký mở khóa tài khoản sau Stress/Spike.
  * **Git Commit 4:** `test(results): execute Load, Stress and Spike tests with raw logs and HTML reports`.
* **Cổng nghiệm thu (Gate 4):** 3 file `.jtl` thô không rỗng, 3 HTML report mở được trên trình duyệt, ảnh minh chứng `htop` rõ nét hiển thị đúng hostname.

---

### 📌 Phase 5: Kiểm thử Ngâm (Endurance/Soak) & Xác định Ngưỡng Bền
* **Mục đích:** Thực thi bài test ngâm ổn định trong 10–15 phút dưới mức điểm gãy để tìm ra các con số định lượng phần cứng: Max Stable RPS, Memory ceiling và phát hiện Memory Leak.
* **Agent sẽ làm gì:**
  1. Tạo kịch bản ngâm `test-plans/23120138_Endurance_20261113.jmx` (tải ổn định 30–40 threads trong 12–15 phút).
  2. Chạy `python scripts/jtl_stats.py logs/*Endurance*.jtl --window 60` để phân tích số liệu theo từng cửa sổ trượt 60 giây.
  3. Phân tích file CSV tài nguyên `monitor_resources.py` để tìm đỉnh RAM (`rss_mb`), chỉ ra hiện tượng rò rỉ bộ nhớ do biến `userCarts` trong `server.js` không được xóa sau checkout.
* **Sinh viên (Tôi) cần làm gì (Review & Verification):**
  1. **Thực thi bài test ngâm 10–15 phút:** Trực tiếp chạy kịch bản Endurance và giám sát máy tính.
  2. **Chụp ảnh minh chứng ngâm tải:** Chụp ảnh kép JMeter + `htop` lưu vào `evidence/endurance-run-monitor.png`.
  3. **Kiểm tra hiện tượng suy thoái & rò rỉ bộ nhớ (Human Analysis):**
     * Xem bảng phân tích cửa sổ 60s: Kiểm tra xem P95 có tăng dần qua các phút không.
     * Đối chiếu biểu đồ RAM: Kiểm tra xem RAM của Node.js có tăng liên tục không hạ không (xác nhận lỗi rò rỉ bộ nhớ do biến `userCarts` lưu trong RAM không được giải phóng sau khi checkout thành công).
  4. **Chốt con số định lượng Ngưỡng bền:** Ghi nhận con số chính xác về Max Stable RPS, Memory Ceiling (MB) để đưa vào README và Báo cáo chính.
* **Kết quả đầu ra (Deliverables):**
  * `logs/23120138_Endurance_20261113.jtl` và `reports/endurance-html/`.
  * `logs/endurance-resources.csv` ghi nhận CPU/RAM theo thời gian.
  * Bảng số liệu định lượng: Max Stable RPS, Memory Ceiling (MB), P95 ổn định.
  * **Git Commit 5:** `test(endurance): run 15-min soak test and determine hardware performance thresholds`.
* **Cổng nghiệm thu (Gate 5):** Có đầy đủ log endurance, bảng số liệu cửa sổ trượt 60s và con số ngưỡng bền định lượng.

---

### 📌 Phase 6: Phân tích Kết quả bằng AI & Săn Lỗi Hiểu Sai (Task 2: Misinterpretation Hunt)
* **Mục đích:** Cung cấp kết quả log cho AI phân tích, sau đó sinh viên săn và phản biện ít nhất 2–3 lỗi hiểu sai số liệu của AI (Misinterpretation Hunt) có trích dẫn số liệu từ log `.jtl` thô.
* **Agent sẽ làm gì:**
  1. Xuất số liệu Ground Truth từ `.jtl` bằng lệnh: `python scripts/jtl_stats.py <file.jtl> --json ground_truth.json`.
  2. Đóng vai AI đưa ra nhận định phân tích ban đầu (sử dụng Prompt P6) – bộc lộ các ngộ nhận phổ biến của AI (nhầm Average với P95, nhầm Latency với Response time, kết luận sai mã lỗi 403).
  3. Trích xuất các phát biểu có số của AI vào `claims.json`.
  4. Thực thi script `python scripts/jtl_compare.py <file.jtl> claims.json` để tự động đối chất và in ra bảng markdown so sánh.
* **Sinh viên (Tôi) cần làm gì (Phản Biện & Săn Lỗi Bắt Buộc):**
  1. **Đọc kỹ nhận định của AI:** Soát từng câu chữ trong phân tích của AI để tìm ra điểm bất hợp lý.
  2. **Truy tìm ít nhất 2–3 lỗi hiểu sai cụ thể của AI:**
     * *Lỗi 1 (Nhầm Average với P95):* AI khen ngợi phản hồi nhanh 180ms nhưng thực tế P95 lên tới 2400ms (đuôi trễ nghiêm trọng).
     * *Lỗi 2 (Nhầm Latency với Elapsed Time):* AI đọc cột TTFB (Latency) thay vì tổng thời gian phản hồi (Elapsed).
     * *Lỗi 3 (Hiểu sai nguyên nhân mã lỗi):* AI quy kết lỗi 403 là do server quá tải/sập CPU, trong khi thực tế là do cơ chế lockout tài khoản.
  3. **Trích dẫn số liệu chính xác từ file `.jtl` thô:** Mở file log thô để lấy chính xác giá trị Ground Truth (mili-giây, phần trăm) đối chất với AI.
  4. **Duyệt bảng đối chất Task 2:** Xác nhận nội dung bảng đưa vào `docs/main-report.md`.
* **Kết quả đầu ra (Deliverables):**
  * Bảng đối chất tối thiểu 2–3 lỗi hiểu sai định lượng của AI có trích dẫn số liệu thô từ `.jtl`.
  * **Git Commit 6:** `docs(task2): document AI log analysis and misinterpretation hunt with raw jtl data`.
* **Cổng nghiệm thu (Gate 6):** Bắt được ít nhất 2–3 lỗi hiểu sai có số liệu đối chứng chính xác từ file `.jtl`.

---

### 📌 Phase 7: Thẩm định Đề xuất Tối ưu & Báo Cáo Lỗi SUT (Task 2: Triage & Bug Report)
* **Mục đích:** Yêu cầu AI đề xuất tối ưu và thẩm định phân loại Feasible vs Hallucinated dựa trên mã nguồn EShop; ghi nhận lỗi SUT lên GitHub Issues.
* **Agent sẽ làm gì:**
  1. Đưa ra các khuyến nghị tối ưu hệ thống (sử dụng Prompt P7).
  2. Cùng sinh viên đối chiếu mã nguồn `backend/server.js` và `backend/database.js` dựa trên cẩm nang `references/optimization-triage.md`.
  3. Lập bảng phân loại đề xuất: SQLite WAL mode (Feasible), Index `users(email)` (Feasible), Prisma Connection Pool (Hallucinated), Redis Cache (Hallucinated).
  4. Hỗ trợ soạn thảo báo cáo lỗi SUT vào `docs/bug-report.md`.
* **Sinh viên (Tôi) cần làm gì (Thẩm Định Mã Nguồn & Báo Lỗi Bắt Buộc):**
  1. **Mở mã nguồn SUT kiểm chứng trực tiếp:**
     * Mở `backend/database.js`: Kiểm tra xem có PRAGMA WAL chưa, bảng `users` có index cột `email` không.
     * Mở `backend/package.json`: Kiểm tra xem có Prisma, TypeORM hay Redis không (chứng minh AI bị ảo giác khi đề xuất connection pool hay redis).
     * Mở `backend/server.js`: Kiểm tra logic cộng 2 ở bộ đếm lockout (`newAttempts = user.login_attempts + 2`) và biến `userCarts` không được dọn sau checkout.
  2. **Quyết định phân loại Feasible / Hallucinated:** Tự tay duyệt từng đề xuất kèm dẫn chứng dòng code và lý do kỹ thuật.
  3. **Tạo GitHub Issues báo lỗi SUT:**
     * Đăng nhập GitHub, vào repo nhóm, tạo Issue mô tả lỗi (kèm các bước tái hiện, expected, actual và severity).
     * Chụp ảnh màn hình Issue lưu vào `evidence/bugs/`.
* **Kết quả đầu ra (Deliverables):**
  * Bảng thẩm định tối ưu trong `docs/main-report.md`.
  * File `docs/bug-report.md` kèm ảnh chứng minh GitHub Issues trong `evidence/bugs/`.
  * **Git Commit 7:** `docs(triage): assess AI optimization proposals and log SUT defect reports`.
* **Cổng nghiệm thu (Gate 7):** Bảng thẩm định tối ưu có dẫn chứng code SUT thật, các Issue GitHub được ghi nhận đầy đủ.

---

### 📌 Phase 8: Xây dựng Đề xuất Continuous Performance Testing (Task 3: G9.6 Disrupt)
* **Mục đích:** Thiết kế mô hình kiểm thử hiệu năng tự động trong CI/CD pipeline đạt mức Bloom-AI G9.6 (Disrupt), có sơ đồ Mermaid và phân tích đánh đổi đa chiều.
* **Agent sẽ làm gì:**
  1. Hỗ trợ sinh viên dựng sơ đồ luồng Mermaid chi tiết dựa trên `templates/ci-proposal.md`:
     * Commit/PR $\rightarrow$ Git Path Filtering (chỉ kích hoạt khi chạm `backend/`, DB) $\rightarrow$ Smoke Perf Test (10 VUs, 2 phút) $\rightarrow$ Kiểm tra P95 Regression $\rightarrow$ Alert/Block PR.
  2. Soạn thảo bảng phân tích đánh đổi đa chiều (Trade-offs): Chi phí hạ tầng CI Runner, thời gian chạy pipeline, nguy cơ báo động giả (False Alarms) và cơ chế khắc phục (Rolling Baseline, Retry N=2).
* **Sinh viên (Tôi) cần làm gì (Review & Đóng Góp Chuyên Môn):**
  1. **Review tính khả thi của Pipeline:** Kiểm tra xem sơ đồ luồng có hợp lý không, các điều kiện trigger perf test có bị nghẽn không.
  2. **Đánh giá Trade-offs từ góc nhìn kỹ sư phần mềm:** Bổ sung các góc nhìn cá nhân về việc cân bằng giữa tốc độ release tính năng và chất lượng kiểm thử hiệu năng.
  3. **Đưa toàn bộ nội dung Task 3 vào Mục 7 của Báo cáo chính.**
* **Kết quả đầu ra (Deliverables):**
  * Toàn bộ nội dung Task 3 hoàn chỉnh với sơ đồ Mermaid và bảng Trade-offs.
  * **Git Commit 8:** `docs(task3): propose continuous performance testing pipeline with flowchart and trade-offs`.
* **Cổng nghiệm thu (Gate 8):** Sơ đồ Mermaid hiển thị chuẩn, phân tích đa chiều sâu sắc về trade-offs.

---

### 📌 Phase 9: Quay Video Demo, Đóng Gói Hồ Sơ & Kiểm Tra Trước Khi Nộp
* **Mục đích:** Hoàn thiện báo cáo, tự viết AI Critique 200–300 từ, quay video demo chính chủ, xuất nhật ký Git, kiểm tra tổng thể và nén file zip nộp bài.
* **Agent sẽ làm gì:**
  1. Hỗ trợ tổng hợp Báo cáo chính `docs/main-report.md`.
  2. Chạy `python scripts/audit_log.py render` xuất bản cuối `docs/ai-audit-report.md`.
  3. Hỗ trợ lệnh xuất file Markdown sang PDF (`main-report.pdf`, `ai-audit-report.pdf`).
  4. Hướng dẫn lệnh xuất Git log:
     ```bash
     git log --author="Nguyen Quoc Ky" --pretty=format:"%h | %an | %ad | %s" --date=iso -- . > docs/git-commit-log.txt
     ```
  5. Cập nhật bảng tự chấm điểm (100 điểm) và bảng Test Summary Report vào file `README.md`.
  6. Thực thi script `python scripts/package_check.py . 100` để quét kiểm tra toàn diện.
* **Sinh viên (Tôi) cần làm gì (Các Hành Động Trọng Yếu Bắt Buộc):**
  1. **Tự viết đoạn văn AI Critique (200–300 từ):**
     * Đặt tại `docs/ai-critique.md` (và nhúng vào Báo cáo chính).
     * Bắt buộc tự viết bằng lời của mình, trả lời 3 câu hỏi: AI làm sai/thiếu gì? Vì sao AI thất bại? Bài học cốt lõi khi cộng tác cùng AI là gì?
  2. **Quay Video Demo Kiểm Thử Hiệu Năng ($\ge 6$ phút - Bắt Buộc):**
     * Mở phần mềm quay màn hình (OBS / SimpleScreenRecorder / Kazam).
     * Khung hình hiển thị đồng thời: Nửa bên trái là công cụ kiểm thử JMeter (CLI hoặc kết quả), nửa bên phải là terminal chạy `htop`.
     * **Tự thuyết minh bằng giọng tiếng Việt của sinh viên Nguyễn Quốc Kỳ** (không dùng AI lồng tiếng).
     * Đi qua đủ các phần: Chứng minh danh tính (`whoami`, `hostname`), giải thích kịch bản Load, Stress (chỉ ra Breaking Point và cách mở khóa lockout), Spike (đo độ hồi phục), Endurance (số liệu ngưỡng bền).
     * Upload lên YouTube ở chế độ **Không công khai (Unlisted)**.
  3. **Quay Video Demo Agent Skill (4–6 phút):**
     * Quay quy trình sử dụng skill `performance-testing-coach` trên nhóm Read-heavy (từ chuẩn bị CSV, sinh JMX, validate đến phân tích log và đối chất claims).
     * Upload lên YouTube ở chế độ **Unlisted**.
  4. **Ký số & Điền liên kết:**
     * Dán 2 đường link YouTube vào file `README.md`.
     * Điền thông tin chữ ký vào cuối báo cáo `docs/ai-audit-report.md`.
  5. **Kiểm tra và Nén gói nộp:**
     * Chạy script `python scripts/package_check.py . 100` đảm bảo không còn mục nào bị thiếu (`PASS 100%`).
     * Tiến hành nén gói zip theo đúng cú pháp: `23120138_HW05_AI_Performance_100.zip`.
* **Kết quả đầu ra (Deliverables):**
  * File zip duy nhất nộp Moodle: **`23120138_HW05_AI_Performance_100.zip`**.
  * Báo cáo PDF đầy đủ chữ ký số.
  * 2 Link Video YouTube Unlisted hoạt động tốt:
    - Video Demo Kiểm thử: [https://www.youtube.com/watch?v=GQcR1Jhtmk4](https://www.youtube.com/watch?v=GQcR1Jhtmk4)
    - Video Demo Agent Skill: [https://www.youtube.com/watch?v=V3zvWtElmCA](https://www.youtube.com/watch?v=V3zvWtElmCA)
  * **Git Commit 9:** `docs(report): finalize main report, AI audit appendix, AI critique and submission package`.
* **Cổng nghiệm thu (Gate 9):** `package_check.py` báo PASS, gói zip đầy đủ 13 hạng mục sản phẩm quy định.

---

## IV. Bảng Danh Mục Kiểm Tra Gói Nộp Bài (Submission Checklist)

Gói file zip duy nhất nộp bài: **`23120138_HW05_AI_Performance_100.zip`**

- [x] `README.md` (Chứa Bảng Tự Đánh Giá 100đ, Báo cáo tóm tắt, số liệu ngưỡng bền, link GitHub, link 2 video YouTube)
- [ ] `docs/main-report.md` và `docs/main-report.pdf`
- [ ] `docs/ai-audit-report.md` và `docs/ai-audit-report.pdf` (Mẫu chuẩn 5 phần FIT@HCMUS)
- [x] `docs/ai-critique.md` (Đoạn văn 200–300 từ)
- [x] `docs/git-commit-log.txt` (Trích xuất từ git log tác giả `Nguyen Quoc Ky`)
- [x] `docs/bug-report.md` kèm ảnh chứng minh trong `evidence/bugs/`
- [x] 3 file kịch bản JMX chính + 1 kịch bản Endurance trong `test-plans/`
- [x] File dữ liệu kiểm thử trong `data/*.csv` (`users.csv`, `products.csv`, `checkout.csv`)
- [x] 4 file log `.jtl` thô nguyên vẹn trong `logs/`
- [x] 4 thư mục HTML report hoàn chỉnh trong `reports/` (`load-html/`, `stress-html/`, `spike-html/`, `endurance-html/`)
- [x] Ảnh minh chứng phần cứng: `evidence/hardware-spec.png` (hostname khớp HW02/HW04)
- [x] 4 ảnh chụp màn hình kép tool + `htop`: `evidence/{load,stress,spike,endurance}-run-monitor.png`
- [x] Thư mục Agent Skill: `.agents/skills/performance-testing-coach/` đầy đủ
- [x] Link YouTube Video Demo kiểm thử: [https://www.youtube.com/watch?v=GQcR1Jhtmk4](https://www.youtube.com/watch?v=GQcR1Jhtmk4)
- [x] Link YouTube Video Demo Agent Skill: [https://www.youtube.com/watch?v=V3zvWtElmCA](https://www.youtube.com/watch?v=V3zvWtElmCA)
