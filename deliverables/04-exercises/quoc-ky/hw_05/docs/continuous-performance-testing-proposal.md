# Đề xuất Chuyên khảo: Mô hình Continuous Performance Testing (Task 3 – G9.6 Disrupt)

- **Môn học:** Kiểm thử Phần mềm (CS423 / CSC13003) – FIT@HCMUS
- **Sinh viên thực hiện:** Nguyễn Quốc Kỳ
- **MSSV:** `23120138` – **Lớp:** `23CLC02`
- **Hệ thống thử nghiệm (SUT):** EShop Backend REST API (`http://localhost:3000`)
- **Tài liệu liên quan:** [Báo cáo Kỹ thuật Chính (main-report.md)](main-report.md), [Báo cáo Kiểm toán AI (ai-audit-report.md)](ai-audit-report.md)

---

## 1. Bối cảnh Kỹ thuật SUT EShop & Triết lý "Shift-Left Performance Testing"

### 1.1. Rủi ro Hiệu năng Đặc thù của Kiến trúc Express + SQLite + In-Memory State
Hệ thống **SUT EShop** sở hữu các đặc tính kiến trúc nội tại làm cho việc kiểm thử hiệu năng liên tục (Continuous Performance Testing) trong quy trình CI/CD trở nên cấp thiết:
1. **Kiến trúc Single-threaded Event Loop của Node.js:** Mọi tác vụ tính toán đồng bộ (Synchronous JSON serialization/parsing, JWT verification) đều chiếm dụng luồng chính của JavaScript. Nếu một Pull Request (PR) vô tình đưa vào một đoạn mã duyệt mảng lặp $O(N^2)$ hoặc biểu thức Regex thảm họa (*ReDoS*), toàn bộ Event Loop sẽ bị đóng băng (*starvation*), kéo tụt thông lượng của tất cả các endpoints khác.
2. **Nút thắt Khóa Đơn luồng Ghi của SQLite (`Single-Writer Limitation`):** CSDL `database.sqlite` cục bộ vận hành ở chế độ Rollback Journal (`journal_mode: delete`). Bất kỳ thay đổi nào làm tăng tần suất ghi vào bảng `users` (`POST /api/login`) hoặc bảng `orders` (`POST /api/checkout`) đều gia tăng thời gian chiếm dụng khóa ghi độc quyền, dễ kích hoạt ngoại lệ `SQLITE_BUSY: database is locked` nếu tranh chấp khóa vượt quá `busy_timeout`.
3. **Trạng thái Giỏ hàng Tạm thời trong RAM (`userCarts`):** Trạng thái giỏ hàng được duy trì trực tiếp trên biến bộ nhớ toàn cục `userCarts` của tiến trình Node.js thay vì CSDL hay Redis. Nếu PR mới bổ sung logic giỏ hàng mà không giải phóng dữ liệu sau khi hoàn tất đơn hàng, nguy cơ giữ lại bộ nhớ (*In-Memory Retention*) sẽ làm phình to RSS theo thời gian.

Chi phí khắc phục các lỗi suy thoái hiệu năng và nghẽn tài nguyên ở giai đoạn Production cao gấp **10 đến 100 lần** so với việc phát hiện sớm ngay từ cấp độ Pull Request. Do đó, việc áp dụng triết lý **Shift-Left Performance Testing** – đưa kiểm thử hiệu năng vào quy trình CI/CD tự động – là giải pháp tối ưu nhằm ngăn chặn mã nguồn kém chất lượng trước khi được tích hợp vào nhánh chính.

### 1.2. Kim tự tháp Phân tầng Kiểm thử (Tiered Testing Pyramid)
Để giải quyết bài toán mâu thuẫn giữa **Thời gian Phản hồi CI** và **Độ Sâu Kiểm thử**, mô hình phân tầng kiểm thử được thiết lập:
- **Tầng 1: Pull Request Level (Fast Gating Smoke Performance Test):** Kích hoạt trên mỗi PR chạm vào mã nguồn backend. Chạy kịch bản E2E workflow rút gọn với tải nhỏ ($10\text{ VUs}$, thời lượng $2\text{ phút}$) nhằm phát hiện sớm các suy thoái độ trễ đột biến (P95 spike) hoặc lỗi HTTP 5xx. Thời gian chạy khống chế trong khoảng $2.5 - 5.0\text{ phút}$ để bảo toàn chu kỳ phản hồi nhanh (Fast Feedback Loop) cho lập trình viên.
- **Tầng 2: Nightly / Staging Scheduled Pipeline (Full Performance Suite):** Kích hoạt định kỳ hàng ngày (01:00 AM) trên nhánh `main` bằng máy trạm Dedicated Runner độc lập. Thực thi toàn bộ bộ kịch bản kiểm thử tải nặng: Load Test danh định ($30\text{ VUs}$ trong $4.17\text{ phút}$), Stress Test bậc thang ($20 \rightarrow 200\text{ VUs}$ trong $5.83\text{ phút}$) để dò tìm Breaking Point, và Endurance Test ngâm tải ($15\text{ phút}$) để đo lường tốc độ trôi dạt bộ nhớ (Memory Drift Rate).

---

## 2. Git Path Filtering & Ma trận Phân loại Phạm vi Kích hoạt Pipeline

### 2.1. Cấu trúc Cây Thư mục Thực tế của Repository SUT-EShop
Đối chiếu trực tiếp từ thư mục gốc của repository nhóm (`/home/quocky05/academy/software-testing/seminar/SUT-EShop`):
- `backend/`: Chứa mã nguồn máy chủ REST API (`server.js`), cấu hình CSDL SQLite (`database.js`), tệp nhị phân (`database.sqlite`), và tệp phụ thuộc (`package.json`, `package-lock.json`).
- `frontend-web/`, `frontend-admin/`, `frontend-mobile/`: Chứa mã nguồn giao diện người dùng (Vite/React/Vue/Flutter).
- `deliverables/04-exercises/quoc-ky/hw_05/`: Chứa tài nguyên kiểm thử hiệu năng của bài tập HW05:
  - `test-plans/`: Các kịch bản JMeter XML (`.jmx`).
  - `data/`: Dữ liệu kiểm thử hướng dữ liệu (`users.csv`, `products.csv`, `checkout.csv`).
  - `.agents/skills/performance-testing-coach/scripts/`: Bộ script kiểm thử, phân tích log và quản trị CSDL (`manage_sut_db.py`, `jtl_stats.py`, `validate_jmx.py`, `jtl_compare.py`).
- `docs/`, `evidence/`, `materials/`: Chứa tài liệu báo cáo, ảnh minh chứng phần cứng và đề bài.
- `.github/workflows/`: Hiện **chưa tồn tại** trên repository (được định vị là *Target Location* cho cấu hình pipeline đề xuất).

### 2.2. Ma trận Ánh xạ Đường dẫn (Paths) và Hành vi Kích hoạt CI

| Nhóm Đường dẫn Thực tế từ Root Repo | Thành phần Hệ thống Tương ứng | Tác động Tiềm tàng tới Backend Perf | Hành vi Pipeline Đề xuất |
| :--- | :--- | :---: | :--- |
| `backend/server.js`, `backend/database.js` | Core Logic, Route handlers, SQLite Queries, Lockout rules | **RẤT CAO (CRITICAL)** | **Kích hoạt Bắt buộc** Smoke Perf Test (Blocking Gate). |
| `backend/package.json`, `backend/package-lock.json` | Dependencies (`express`, `sqlite3`, `jsonwebtoken`) | **CAO (HIGH)** | **Kích hoạt Bắt buộc** Smoke Perf Test (Nâng cấp thư viện có thể ảnh hưởng I/O libuv). |
| `backend/database.sqlite` *(nếu commit)* | Tệp nhị phân CSDL SQLite mẫu | **TRUNG BÌNH (MEDIUM)** | Chạy kiểm tra tính toàn vẹn schema, kích hoạt Smoke Test. |
| `deliverables/.../hw_05/test-plans/*.jmx` | Kịch bản kiểm thử JMeter | **TRUNG BÌNH (MEDIUM)** | Chạy Linter `validate_jmx.py` và chạy thử 1 VU khói chức năng xác thực cú pháp. |
| `deliverables/.../scripts/*.py` | Bộ công cụ harness (`manage_sut_db.py`, `jtl_stats.py`) | **TRUNG BÌNH (MEDIUM)** | Chạy Unit Test harness; kích hoạt Smoke Test kiểm tra độ lệch đo lường. |
| `frontend-web/**`, `frontend-admin/**`, `frontend-mobile/**` | Mã nguồn giao diện Web/Mobile (Vite/React/Vue/Flutter) | **KHÔNG CÓ (NONE)** *(với REST API)* | **BỎ QUA Perf Test Backend**; chỉ kích hoạt UI tests nếu có (Tiết kiệm runner). |
| `docs/**`, `evidence/**`, `materials/**`, `*.md` | Tài liệu, ảnh chụp màn hình, báo cáo | **KHÔNG CÓ (NONE)** | **BỎ QUA HOÀN TOÀN**; ghi nhận Green Check tức thì trong vòng 5 giây. |
| `.github/workflows/**` *(Chưa có trên repo thực tế)* | Cấu hình pipeline CI/CD | **CẦN KIỂM CHỨNG** | Khi tạo mới, bắt buộc chạy kiểm thử cú pháp workflow (`actionlint`). |

---

## 3. Sơ đồ Luồng Tích hợp CI/CD Pipeline Hoàn chỉnh (Mermaid Flowchart)

Sơ đồ thể hiện chu trình phân tầng độc lập giữa **PR Gating Pipeline**, **Post-Merge Baseline Management**, và **Nightly Scheduled Benchmark**:

```mermaid
flowchart TD
    %% 1. TRIGGER & FILTERING
    subgraph S1["1. KÍCH HOẠT & LỌC ĐƯỜNG DẪN (GIT PATH FILTERING)"]
        A["Developer tạo Pull Request / Push Commit vào nhánh PR"] --> B{"Kiểm tra Git Diff Paths<br/>(backend/, package.json, test-plans/)?"}
        B -- "Chỉ đổi frontend-*, docs/, *.md, evidence/" --> B_Skip["Bỏ qua Perf Test<br/>Ghi nhận Green Check cho PR"]
        B -- "Chạm vào backend/ hoặc test harness" --> B_Run["Kích hoạt Performance CI Pipeline"]
    end

    %% 2. RUNNER SETUP & VERIFICATION
    subgraph S2["2. THIẾT LẬP RUNNER & KIỂM TRA MÔI TRƯỜNG"]
        B_Run --> C_Env["Khởi tạo Ephemeral Docker Container<br/>(JMeter 5.6.3 + OpenJDK 17 + Node.js)"]
        C_Env --> C_Lint["Chạy Linter: python validate_jmx.py"]
        C_Lint --> C_LintCheck{"Cú pháp JMX Hợp lệ?"}
        C_LintCheck -- "FAIL" --> Err_Harness["HARNESS DEFECT:<br/>Lỗi cấu hình kịch bản test<br/>Dừng pipeline & báo lỗi cú pháp"]
        C_LintCheck -- "PASS" --> C_Seed["Reset CSDL & Cấp phát tài khoản<br/>(manage_sut_db.py seed & unlock)"]
        C_Seed --> C_StartNode["Khởi động SUT Backend (node server.js :3000)"]
        C_StartNode --> C_Liveness{"Liveness Check:<br/>nc -z localhost 3000?"}
        C_Liveness -- "FAIL" --> Err_Infra["INFRASTRUCTURE ERROR:<br/>Port không lắng nghe / Crash<br/>Báo lỗi CI Runner (Không tính bug Perf)"]
        C_Liveness -- "PASS" --> C_Readiness{"Readiness Probe (Giới hạn):<br/>GET /api/products HTTP 200?"}
        C_Readiness -- "FAIL" --> Err_Infra
        C_Readiness -- "PASS" --> C_Warmup["Thực thi 20 Iterations Warm-up<br/>Khởi động TurboFan JIT Compiler"]
    end

    %% 3. EXECUTION & RETRY ENGINE
    subgraph S3["3. THỰC THI KIỂM THỬ KHÓI & ĐỘNG CƠ RETRY (FSM)"]
        C_Warmup --> D_Run1["Chạy LẦN 1 (Initial Run - 10 VUs, 2m)"]
        D_Run1 --> D_CheckInfra1{"Có Lỗi Hạ tầng / Rớt Mạng / Crash?"}
        D_CheckInfra1 -- "Có" --> Err_Infra
        D_CheckInfra1 -- "Không" --> D_Eval1{"Vi phạm Tiêu chuẩn Kép (Dual-Gating)?<br/>(ΔP95 > 15% VÀ Δabs > 20ms) HOẶC P95 > 500ms<br/>HOẶC Error Rate > 0.5% HOẶC HTTP 5xx > 0"}
        
        D_Eval1 -- "KHÔNG VI PHẠM (PASS)" --> Gate_Pass["SHORT-CIRCUIT PASS:<br/>Ghi nhận Green Check ngay Lần 1 (~2.5m)"]
        
        D_Eval1 -- "VI PHẠM (FAIL 1)" --> D_Retry1["Reset DB Lockout & Chạy LẦN 2 (Retry 1)"]
        D_Retry1 --> D_CheckInfra2{"Lỗi Hạ tầng?"}
        D_CheckInfra2 -- "Có" --> Err_Infra
        D_CheckInfra2 -- "Không" --> D_Eval2{"Lần 2 Vi phạm Tiêu chuẩn Kép?"}
        
        D_Eval2 -- "VI PHẠM (FAIL 2)" --> Gate_Fail["SHORT-CIRCUIT FAIL (2/3 Fails):<br/>Xác nhận Hồi quy thật sự<br/>Block merge PR & Comment chi tiết diff (~5.0m)"]
        
        D_Eval2 -- "ĐẠT (PASS 1)" --> D_Retry2["Chạy LẦN 3 (Tie-breaker)"]
        D_Retry2 --> D_CheckInfra3{"Lỗi Hạ tầng?"}
        D_CheckInfra3 -- "Có" --> Err_Infra
        D_CheckInfra3 -- "Không" --> D_Eval3{"Lần 3 Vi phạm Tiêu chuẩn Kép?"}
        
        D_Eval3 -- "VI PHẠM" --> Gate_Fail
        D_Eval3 -- "ĐẠT" --> Gate_Pass_Warn["MAJORITY PASS (2 Pass - 1 Fail):<br/>Green Check kèm Warning Cảnh báo Flake (~7.5m)"]
    end

    %% 4. BASELINE MANAGEMENT
    subgraph S4["4. QUẢN TRỊ BASELINE ĐỘC LẬP (POST-MERGE ONLY)"]
        Gate_Pass -.-> MergeEvent["PR được Duyệt & Merge vào nhánh main"]
        Gate_Pass_Warn -.-> MergeEvent
        MergeEvent --> Main_Run["Chạy Kiểm thử Xác thực trên main"]
        Main_Run --> Main_Check{"Hiệu năng Hợp lệ?"}
        Main_Check -- "Hợp lệ" --> Update_Roll["Cập nhật Rolling Baseline (K=10)"]
        Main_Check -- "Bất thường" --> Alert_Drift["Giữ nguyên Baseline cũ & Báo động"]
        Update_Roll --> Check_Drift{"Rolling dạt > 25% so với Reference Baseline?"}
        Check_Drift -- "CÓ" --> Alert_Drift_Audit["CẢNH BÁO BASELINE DRIFT:<br/>Hệ thống bị suy thoái tích lũy<br/>Yêu cầu Audit kiến trúc trước khi cập nhật Ref"]
        Check_Drift -- "KHÔNG" --> End_Success["Hoàn tất chu trình"]
    end

    %% 5. NIGHTLY BENCHMARK
    subgraph S5["5. NIGHTLY SCHEDULED PIPELINE (ĐỘC LẬP)"]
        CronTrigger["Trigger Cron 01:00 AM hàng ngày trên main"] --> NightlyRunner["Dedicated Runner thực thi Full Test Suite (30 phút):<br/>Load Test + Stress Test + 15m Soak Test"]
        NightlyRunner --> GenRef["Đánh giá & Đề xuất Cập nhật Reference Baseline mới"]
    end
```

---

## 4. Động cơ Đánh giá Hồi quy Hiệu năng (Performance Regression Detection Engine)

### 4.1. Cơ chế Phanh Kép (Dual Gating): Relative Threshold kết hợp Absolute Ceiling
Việc đánh giá hồi quy hiệu năng trên CI không thể chỉ dựa vào một chỉ số phần trăm tương đối duy nhất. Động cơ áp dụng cơ chế **Phanh Kép (Dual Gating)** gồm 3 điều kiện đồng thời:
1. **Độ lệch Tương đối kết hợp Độ lệch Tuyệt đối Tối thiểu ($\Delta P95_{\text{rel}} \land \Delta P95_{\text{abs}}$):**
   $$\text{Violated}_{\text{relative}} \iff \left( \frac{P95_{\text{PR}} - P95_{\text{roll}}}{P95_{\text{roll}}} > 15\% \right) \bigwedge \left( P95_{\text{PR}} - P95_{\text{roll}} > 20\text{ ms} \right)$$
   *Ý nghĩa kỹ thuật:* Đối với các endpoint đọc tĩnh như `GET /api/products` có thời gian đáp ứng cực nhanh ($P95 \approx 3\text{ ms}$), một mức tăng $15\%$ chỉ tương đương $0.45\text{ ms}$ – hoàn toàn nằm trong biên độ nhiễu ngẫu nhiên của CPU context switch. Điều kiện $\Delta P95_{\text{abs}} > 20\text{ ms}$ đóng vai trò là ngưỡng trôi dạt tối thiểu có ý nghĩa kỹ thuật để triệt tiêu báo động giả.
2. **Trần Trễ Tuyệt đối (Absolute P95 Ceiling):**
   $$\text{Violated}_{\text{ceiling}} \iff P95_{\text{PR, E2E}} > 500\text{ ms}$$
   *Ý nghĩa kỹ thuật:* Áp dụng cho chu trình tổng hợp `TX_E2E_Order_Workflow`. Dù tỷ lệ tăng phần trăm so với commit trước có thể nhỏ hơn $15\%$, nếu tổng trễ vượt mốc $500\text{ ms}$ (ngưỡng cảnh báo Warning SLA tại Mục 2.1.1 Báo cáo chính), PR sẽ bị chặn để ngăn chặn suy thoái tiệm tiến.
3. **Tiêu chuẩn Lỗi Nghiêm ngặt:**
   $$\text{Violated}_{\text{error}} \iff \left( Error\ Rate > 0.5\% \right) \bigvee \left( N_{\text{HTTP 5xx}} > 0 \right)$$
   Bất kỳ lỗi máy chủ 5xx nào (như `SQLITE_BUSY`) xuất hiện trong kịch bản người dùng hợp lệ đều kích hoạt vi phạm.

### 4.2. Xử lý Bất định Thống kê & Phân tích Đuôi trễ P95 trên Cỡ mẫu Nhỏ
Xét kịch bản Smoke Performance Test với $10\text{ VUs}$, thời lượng $120\text{ giây}$ ($2\text{ phút}$):
- **Phân biệt rạch ròi 4 cấp độ mẫu:**
  1. *Tổng số chu trình E2E hoàn tất ($N_{\text{iterations}}$):* Nếu giữ nguyên think-time chuẩn $8.0\text{s}$ ($T_{\text{cycle}} \approx 8.15\text{s}$), $10\text{ VUs}$ chỉ tạo ra $\approx 141$ iterations. Nếu rút ngắn think-time Smoke xuống $[0.4\text{s} - 0.6\text{s}]$ ($T_{\text{cycle}} \approx 2.15\text{s}$), số chu trình đạt $\approx 535$ iterations.
  2. *Số mẫu trên từng sampler đơn lẻ ($N_{\text{sampler}}$):* Mỗi chu trình gọi mỗi endpoint đúng 1 lần, do đó $N_{\text{sampler}} = N_{\text{iterations}}$ ($\approx 141$ mẫu ở cấu hình chuẩn; $\approx 535$ mẫu ở cấu hình tối ưu think-time).
  3. *Số mẫu của Transaction Controller ($N_{\text{TX}}$):* Bằng đúng số iterations hoàn chỉnh ($\approx 141$ hoặc $\approx 535$ samples).
  4. *Tổng số HTTP Requests gửi tới SUT ($N_{\text{total\_HTTP}}$):* Bằng $N_{\text{iterations}} \times 5$ ($\approx 705$ requests ở cấu hình chuẩn; $\approx 2,675$ requests ở cấu hình tối ưu).
- **Phân tích Rủi ro Thống kê:**
  - Tuyệt đối không lấy con số tổng $\approx 705$ requests để ngụy biện rằng P95 của từng API đã đủ độ tin cậy. Phân vị P95 của endpoint `POST /api/checkout` chỉ được tính toán trên tập mẫu riêng của nó ($N \approx 141$).
  - Với $N \approx 141$, vị trí phân vị 95th rơi vào mẫu thứ $k = \lceil 141 \times 0.95 \rceil = 134$. Nghĩa là P95 bị chi phối hoàn toàn bởi **8 mẫu chậm nhất** trong bài test. Một đợt dừng Garbage Collection ngẫu nhiên của V8 kéo dài $30\text{ ms}$ có thể làm lệch vị trí P95.
  - Do dự án SUT EShop chưa có điều kiện thực hiện kiểm định công suất thống kê (Statistical Power Analysis), ngưỡng $N_{\text{min}} \ge 500\text{ samples/endpoint}$ được định danh chuẩn xác là **Proposed Configuration / Engineering Heuristic**. Khuyến nghị cấu hình Smoke Test rút ngắn think-time để đạt $\approx 535$ mẫu/endpoint nhằm giảm phương sai ước lượng.

### 4.3. Phân định Rạch ròi giữa Lỗi Hạ tầng (Infra Flake) và Lỗi Hiệu năng (Regression)
Để bảo đảm tính công bằng cho developer và uy tín của pipeline:
1. **Lỗi Hạ tầng & Test Harness (`INFRASTRUCTURE_FAILURE`):**
   - *Dấu hiệu:* Tiến trình Node.js crash do cạn RAM máy trạm (`SIGKILL`), lỗi kết nối `ECONNREFUSED` trên cổng 3000 ngay từ đầu, runner bị tràn đĩa (`ENOSPC`), tệp JMX sai cú pháp XML khiến JMeter không thể khởi động.
   - *Hành vi xử lý:* Đánh dấu trạng thái **`CI_INFRA_ERROR`**. Gửi thông báo đến kênh DevOps. **KHÔNG TÍNH LÀ PHIẾU FAIL HIỆU NĂNG** trong thuật toán Majority Voting. PR không bị gán nhãn có bug hiệu năng.
2. **Lỗi Hồi quy Hiệu năng (`PERFORMANCE_REGRESSION`):**
   - *Dấu hiệu:* Hệ thống runner chạy trọn vẹn, toàn bộ dữ liệu mẫu được thu thập đầy đủ ($N \ge N_{\text{min}}$), nhưng các chỉ số $P95$, Error Rate vi phạm tiêu chuẩn Dual-Gating.
   - *Hành vi xử lý:* Kích hoạt cơ chế phán quyết đa số và quy trình chặn phát hành.

### 4.4. Quy trình Tự động Xác thực lại (Auto-Retry) & Thuật toán Majority Voting (2/3)
Để giảm thiểu xác suất báo động giả do biến động tài nguyên ảo hóa mà không làm kéo dài thời gian vô ích, quy trình FSM được thiết lập:
- **Lần 1 (Initial Run):**
  - Nếu kết quả PASS $\implies$ **Short-circuit Pass** ngay lập tức. Tổng thời gian chạy chỉ $\approx 2.5\text{ phút}$. Không chạy các lần sau.
  - Nếu kết quả FAIL $\implies$ Ghi nhận Phiếu 1 = FAIL. Tiến hành reset trạng thái CSDL (`manage_sut_db.py unlock`) và kích hoạt Lần 2.
- **Lần 2 (Retry 1):**
  - Nếu kết quả FAIL $\implies$ Đã có 2 phiếu FAIL trên tổng số tối đa 3 lần chạy $\implies$ **Short-circuit Fail** (Đạt đa số 2/3). Chặn merge PR ngay lập tức tại mốc $\approx 5.0\text{ phút}$. Không cần chạy Lần 3.
  - Nếu kết quả PASS $\implies$ Tỷ số hiện tại là 1 PASS - 1 FAIL. Bắt buộc kích hoạt Lần 3 làm hiệp phụ (Tie-breaker).
- **Lần 3 (Retry 2 - Tie-breaker):**
  - Nếu PASS $\implies$ Tổng kết 2 PASS - 1 FAIL $\implies$ **Majority Pass**. Ghi nhận Green Check cho PR kèm cảnh báo về độ chập chờn (Flakiness Warning) ở Lần 1. Tổng thời gian $\approx 7.5\text{ phút}$.
  - Nếu FAIL $\implies$ Tổng kết 1 PASS - 2 FAIL $\implies$ **Majority Fail**. Xác nhận hồi quy thật sự và chặn PR.

### 4.5. Chiến lược Quản trị Baseline Kép (Dual-Baseline Architecture) & Chống Baseline Drift
Nhằm hóa giải hiện tượng suy thoái tiệm tiến ("ếch luộc trong nồi nước sôi"):
1. **Reference Baseline ($B_{\text{ref}}$) - Mốc Chuẩn Bất Biến:** Được thiết lập từ bản phát hành ổn định hoặc kết quả bài Benchmark hàng tuần trên Dedicated Runner. Mốc này **hoàn toàn đóng băng**, không tự động cập nhật sau mỗi commit.
2. **Rolling Baseline ($B_{\text{roll}}$) - Mốc Chuẩn Động Ngắn Hạn:** Được tính bằng trung bình trượt $P95$ của $K=10$ commit gần nhất **đã merge thành công vào nhánh `main`**.
3. **Cơ chế Cảnh báo Trôi dạt (Baseline Drift Detection):**
   - Mỗi commit trên nhánh chính sau khi cập nhật $B_{\text{roll}}$ sẽ được so sánh với $B_{\text{ref}}$:
     $$\Delta_{\text{drift}} = \frac{B_{\text{roll}} - B_{\text{ref}}}{B_{\text{ref}}} \times 100\%$$
   - Nếu $\Delta_{\text{drift}} > 25\%$, hệ thống kích hoạt cảnh báo **Baseline Drift Alert**: Tạm dừng việc trượt baseline, yêu cầu đội ngũ kỹ thuật rà soát kiến trúc để tối ưu hóa trước khi nâng mốc $B_{\text{ref}}$ mới.

---

## 5. Ma trận Phân tích Đánh đổi Đa chiều (Multidimensional Trade-offs - 8 Trục Kỹ thuật)

Dưới đây là ma trận phân tích chuyên sâu 8 bài toán đánh đổi kỹ thuật, loại bỏ hoàn toàn các phát biểu tuyệt đối mang tính ngụy biện:

| Trục Đánh đổi Kỹ thuật | Các Phương án Xem xét | Ưu điểm (Pros) | Nhược điểm & Rủi ro (Cons) | Tác động tới Velocity & Confidence | Giải pháp Cân bằng Đề xuất cho SUT EShop |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Hạ tầng Runner (Cost vs Flakiness)** | Dedicated Bare-metal Runner vs Shared Cloud Runner (GitHub-hosted). | Dedicated giảm thiểu đáng kể hiện tượng *Noisy Neighbor*; Shared tiết kiệm chi phí, không tốn công quản trị phần cứng. | Dedicated phát sinh chi phí duy trì server nhàn rỗi; Shared có biến động CPU làm lệch số liệu trễ P95. | **Shared:** Có thể làm giảm Release Confidence nếu báo động giả.<br>**Dedicated:** Chi phí tài nguyên cao. | **Kiến trúc Hybrid Runner:** Dùng Ephemeral GitHub Runner cho Smoke Test nhanh trên PR; chỉ dùng Dedicated Runner cho Nightly Full Test. |
| **2. Thời gian Pipeline (Build Latency vs Depth)** | Full Load Test (15–30 phút) vs Fast Smoke Perf Test (2–3 phút). | Full Test phát hiện được cả điểm gãy và rò rỉ RAM; Smoke Test cung cấp phản hồi nhanh cho lập trình viên. | Full Test kéo dài thời gian chờ đợi, làm chậm tiến độ release; Smoke Test bỏ sót lỗi tích tụ tài nguyên dài hạn. | **Full:** Giảm sút Developer Velocity.<br>**Smoke:** Cung cấp chu kỳ phản hồi nhanh (Fast Feedback Loop). | **Phân tầng Kiểm thử (Tiered Testing):** PR-level chỉ chạy Smoke Test $2 - 3$ phút; dời toàn bộ Load/Stress/Endurance vào lịch Nightly. |
| **3. Độ tin cậy Thống kê vs Độ trễ Phản hồi (Statistical Confidence vs Latency)** | Chạy test dài ($> 10$ phút, nhiều mẫu) vs Chạy test ngắn ($2$ phút, mẫu hạn chế). | Test dài cho cỡ mẫu lớn ($N > 2000$), P95 hội tụ chính xác; Test ngắn tiết kiệm tài nguyên và phản hồi nhanh. | Test dài gây tắc nghẽn hàng đợi CI khi có nhiều PR dồn ứ; Test ngắn làm tăng độ bất định thống kê của phân vị đuôi P95. | **Đánh đổi trực diện:** Độ tin cậy thống kê tỷ lệ nghịch với tốc độ phản hồi của CI. | **Cân bằng Workload:** Rút ngắn think-time trong Smoke Test xuống $[0.4\text{s} - 0.6\text{s}]$ để tối đa hóa số lượng samples ($N > 500$) trong 2 phút. |
| **4. Độ nhạy Động cơ (Sensitivity vs False Alarms)** | Ngưỡng quá nhạy ($\Delta P95 > 5\%$) vs Ngưỡng nới lỏng ($\Delta P95 > 30\%$). | Ngưỡng nhạy bắt được các suy thoái vi mô; Ngưỡng nới lỏng loại trừ phần lớn báo động giả. | Ngưỡng nhạy gây **Alert Fatigue** (developer ngó lơ cảnh báo); Ngưỡng nới lỏng làm lọt lưới hiện tượng suy thoái tiệm tiến. | **False Alarm cao:** Developer mất niềm tin vào CI, tìm cách bypass.<br>**Bỏ lọt lỗi:** Hiệu năng suy thoái dần trên production. | **Cơ chế Phanh Kép (Dual Gating):** Bắt buộc thỏa mãn cả $\Delta P95 > 15\%$ VÀ mức trôi tuyệt đối $> 20\text{ ms}$, kết hợp trần cứng $500\text{ ms}$. |
| **5. Phạm vi Kích hoạt (Path Filtering Scope)** | Kích hoạt trên mọi Commit vs Lọc theo Git Diff đường dẫn. | Kích hoạt mọi lúc giúp tăng tối đa độ bao phủ; Lọc đường dẫn tiết kiệm tối đa phút runner CI. | Kích hoạt mọi lúc gây lãng phí tài nguyên cho các commit chỉ sửa tài liệu Markdown hay UI frontend. | **Lọc đường dẫn:** Tăng tốc độ release cho các PR thuần UI/Docs mà không làm giảm độ an toàn của Backend. | **Git Path Filtering Chuẩn:** Chỉ kích hoạt khi chạm `backend/**`, dependencies và test harness như đã phân tích tại Bảng mục 2.2. |
| **6. Bao phủ Kịch bản (Coverage vs Cost)** | Full E2E Workflow (5 endpoints) vs Isolated Single Endpoint Test. | Full E2E kiểm tra được tính tương tác hệ thống và khóa CSDL SQLite liên hoàn; Isolated test chạy cực nhanh, cô lập lỗi tốt. | Full E2E tốn nhiều tài nguyên CSDL và phức tạp trong khâu seed dữ liệu; Isolated test có thể bỏ sót lỗi nghẽn Event Loop chéo. | **Full E2E:** Tăng tối đa Release Confidence vì mô phỏng đúng hành trình người dùng thực tế. | **Áp dụng E2E Workflow Rút gọn:** Giữ nguyên 5 endpoints (Login $\rightarrow$ Browse $\rightarrow$ Detail $\rightarrow$ Cart $\rightarrow$ Checkout) nhưng rút ngắn think-time. |
| **7. Cơ chế Khóa Pipeline (Blocking vs Advisory)** | Strict Blocking (chặn merge khi fail) vs Advisory Mode (chỉ bot comment cảnh báo). | Strict Blocking tăng cường đáng kể khả năng ngăn chặn code lỗi lọt vào production; Advisory Mode giảm thiểu rủi ro cản trở release. | Strict Blocking có thể gây tắc nghẽn nếu gặp false positive; Advisory Mode dễ bị developer ngó lơ nếu thiếu văn hóa tự giác. | **Strict:** Bảo vệ tối đa chất lượng phần mềm.<br>**Advisory:** Tối đa hóa tốc độ phát triển tính năng mới. | **Lộ trình 2 Giai đoạn:** Áp dụng Advisory Mode trong 2 tuần đầu để tích lũy dữ liệu baseline và đo tỷ lệ nhiễu; sau đó mới kích hoạt Strict Blocking. |
| **8. Phán quyết Chạy lại (Single Run vs Majority Voting)** | Đánh giá dựa trên 1 lần chạy duy nhất vs Tối đa 2 lần Retry kết hợp Đa số (2/3). | 1 lần chạy tiết kiệm tối đa thời gian CI; Chạy lại giúp giảm thiểu xác suất đánh trượt oan do các đợt gai tải tạm thời của host. | 1 lần chạy rất dễ báo động giả; Chạy lại làm tăng thời gian pipeline từ $2.5\text{m}$ lên $5.0\text{m} - 7.5\text{m}$ khi có nghi ngờ. | **Tác động Velocity:** Kéo dài hàng đợi CI trong trường hợp phát hiện lỗi, đòi hỏi runner có khả năng scale. | **Quy tắc Short-circuit:** Nếu Lần 1 Pass thì kết thúc ngay ($2.5\text{m}$); nếu Lần 1 & 2 đều Fail thì chặn ngay ($5.0\text{m}$); chỉ chạy Lần 3 khi có tỷ số hòa 1-1. |

---

## 6. Bản thảo Minh họa Cấu hình Pipeline (`.github/workflows/performance-ci.yml` Skeleton)

Dưới đây là bản thảo minh họa cấu hình GitHub Actions workflow chuẩn hóa cho SUT EShop, tích hợp đầy đủ các chốt chặn kỹ thuật:

```yaml
name: Continuous Performance Regression Testing

on:
  pull_request:
    paths:
      - 'backend/**'
      - 'deliverables/04-exercises/quoc-ky/hw_05/test-plans/**'
      - 'deliverables/04-exercises/quoc-ky/hw_05/.agents/skills/performance-testing-coach/scripts/**'

jobs:
  smoke-perf-gate:
    name: Smoke Performance Gate (10 VUs, 2m)
    runs-on: ubuntu-latest
    timeout-minutes: 15

    steps:
      - name: 1. Checkout Repository Code
        uses: actions/checkout@v4
        with:
          fetch-depth: 10

      - name: 2. Setup Node.js Runtime for SUT
        uses: actions/setup-node@v4
        with:
          node-version: '20'
          cache: 'npm'
          cache-dependency-path: 'backend/package-lock.json'

      - name: 3. Setup Java OpenJDK 17 for JMeter
        uses: actions/setup-java@v4
        with:
          distribution: 'temurin'
          java-version: '17'

      - name: 4. Install Apache JMeter 5.6.3
        run: |
          wget -q https://archive.apache.org/dist/jmeter/binaries/apache-jmeter-5.6.3.tgz
          tar -xzf apache-jmeter-5.6.3.tgz -C /opt/
          echo "/opt/apache-jmeter-5.6.3/bin" >> $GITHUB_PATH

      - name: 5. Pre-execution Linting Gate
        run: |
          python3 deliverables/04-exercises/quoc-ky/hw_05/.agents/skills/performance-testing-coach/scripts/validate_jmx.py \
            deliverables/04-exercises/quoc-ky/hw_05/test-plans/23120138_Load_20261114.jmx

      - name: 6. Seed SQLite Database & Clean State
        run: |
          cd backend && npm ci
          python3 ../deliverables/04-exercises/quoc-ky/hw_05/.agents/skills/performance-testing-coach/scripts/manage_sut_db.py seed --users 200
          python3 ../deliverables/04-exercises/quoc-ky/hw_05/.agents/skills/performance-testing-coach/scripts/manage_sut_db.py unlock

      - name: 7. Start SUT Backend Service
        run: |
          node backend/server.js > backend.log 2>&1 &
          sleep 2

      - name: 8. Liveness & Readiness Probes
        run: |
          nc -z localhost 3000 || (echo "Liveness FAIL: Port 3000 closed" && exit 1)
          STATUS=$(curl -s -o /dev/null -w "%{http_code}" http://localhost:3000/api/products)
          if [ "$STATUS" != "200" ]; then
            echo "Readiness FAIL: HTTP $STATUS"
            cat backend.log
            exit 1
          fi

      - name: 9. Execute Smoke Performance Test & Evaluate FSM Retry
        id: perf_run
        run: |
          python3 deliverables/04-exercises/quoc-ky/hw_05/.agents/skills/performance-testing-coach/scripts/ci_perf_runner.py \
            --plan deliverables/04-exercises/quoc-ky/hw_05/test-plans/23120138_Load_20261114.jmx \
            --baseline deliverables/04-exercises/quoc-ky/hw_05/data/rolling_baseline.json \
            --retries 2 \
            --out results.json

      - name: 10. Post PR Breakdown Comment
        if: always()
        uses: actions/github-script@v7
        with:
          script: |
            const fs = require('fs');
            if (fs.existsSync('results.json')) {
              const res = JSON.parse(fs.readFileSync('results.json', 'utf8'));
              github.rest.issues.createComment({
                issue_number: context.issue.number,
                owner: context.repo.owner,
                repo: context.repo.repo,
                body: res.markdown_report
              });
            }
```

---

## 7. Danh mục Vấn đề Còn Thiếu Dữ liệu hoặc Chưa thể Xác minh (Data Gaps & Limitations)

1. **Chưa có Dữ liệu Đo lường Phương sai trên Runner Ảo hóa (Baseline Variance Gap):** Toàn bộ dữ liệu đo lường ở Phase 0–5 được thực thi trên máy cá nhân (`quocky-linux`). Dự án chưa từng chạy test trên runner đám mây (GitHub-hosted VM). Do đó, mức độ trôi dạt do *Noisy Neighbor* và hiện tượng CPU Steal Time trên runner ảo hóa chưa có số liệu thực nghiệm để hiệu chỉnh ngưỡng tối ưu.
2. **Chưa có Kiểm định Công suất Thống kê cho Cỡ mẫu (Statistical Power Gap):** Khuyến nghị $N_{\text{min}} \ge 500\text{ samples/endpoint}$ là một Heuristic kỹ thuật dựa trên bản chất phân phối lệch phải. Dự án chưa có điều kiện thực hiện phân tích *Bootstrap Confidence Intervals* để chứng minh độ hẹp của khoảng tin cậy quanh phân vị thứ 95 của từng endpoint.
3. **Giới hạn của Readiness Probe bằng Endpoint Nghiệp vụ:** Việc dùng `GET /api/products` làm readiness probe không kiểm tra được khóa ghi SQLite và cơ chế JWT. Nếu CSDL bị lỗi cấu trúc nhưng máy chủ vẫn sống, probe có thể trả về lỗi sai lệch bản chất.
4. **Trạng thái Thư mục `.github/workflows/`:** Thư mục `.github/` hiện **chưa tồn tại** trên repository nhóm `SUT-EShop`. Toàn bộ thiết kế workflow đóng vai trò là **Target Architecture Proposal (Kiến trúc Đề xuất Mục tiêu)** cho bài tập HW05 Task 3, không phải là một pipeline đang vận hành sẵn có trong repository.
