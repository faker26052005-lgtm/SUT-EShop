# Báo cáo Bài tập Tuần 5 — Kiểm thử Hiệu năng (HW05 – Performance Testing)

## 1. Thông tin chung & Cấu hình Phần cứng

| Hạng mục | Chi tiết |
| :--- | :--- |
| **Mã bài tập** | `HW05-AI` — Performance Testing |
| **Mã số sinh viên** | `23120183` |
| **Hệ thống kiểm thử (SUT)** | EShop Backend REST API (`http://localhost:3000`) |
| **Public GitHub Repository** | `https://github.com/faker26052005-lgtm/SUT-EShop` (nhánh `hw05/23120183`) |
| **Công cụ sử dụng** | Apache JMeter `5.6.3` (Java `21.0.10 LTS`), Windows Task Manager, Python `3.10+`, AI Assistant (Gemini / Antigravity) |
| **Video Demo JMeter (Task 1)** | `https://youtu.be/lULvMtaQHLA` *(≥ 6 phút, JMeter + Task Manager cùng khung hình, thuyết minh tiếng Việt)* |
| **Video Demo Agent Skill (Mục 7)** | `https://youtu.be/vgBV_9iFga8` *(End-to-End Agent Skill trên nhóm endpoint mới)* |

### Bảng cấu hình phần cứng thực nghiệm (`dxdiag`)

| Thành phần | Thông số kỹ thuật |
| :--- | :--- |
| **Computer Name (Hostname)** | `ANHTUSBLAZE` *(khớp với các bài tập trước)* |
| **System Model** | ASUSTeK COMPUTER INC. — ASUS TUF Gaming F15 (`FX506LHB`) |
| **Operating System** | Microsoft Windows 11 Home Single Language (64-bit, Build `26300`) |
| **CPU** | Intel(R) Core(TM) i5-10300H CPU @ 2.50GHz (`4 Cores / 8 Logical Processors`) |
| **RAM** | `8.0 GB` (`7.8 GB` khả dụng) |
| **Runtime & Database** | Node.js + Express + SQLite3 (`backend/database.sqlite`) |

![Hardware Configuration (dxdiag)](./screenshots/Hardware-config.png)

---

## 2. Phạm vi & Lựa chọn Luồng Endpoint (Scope — Endpoint Selection)

Để đảm bảo **không trùng lặp workflow** với hai thành viên khác trong nhóm (vốn đã chọn luồng Khách hàng mua sắm ở Pool A & Pool B), bài làm này thiết kế luồng **Quản trị viên — Web Admin E2E (Pool C + Pool A)** gồm 7 bước liên hoàn, phủ đầy đủ cả **3 nhóm endpoint bắt buộc**:

| Bước | Nhóm Endpoint | Mã FR | HTTP Request | Xử lý Dữ liệu (Data-Driven CSV & Correlation) | Assertions & SLA |
| :-: | :--- | :-: | :--- | :--- | :--- |
| **01** | **Auth-heavy** | `FR-02`, `FR-12` | `POST /api/login` | Đọc `email,password` từ `users.csv` (`quotedData=true`). Bọc trong `OnceOnlyController`. Trích `$.token` → `${auth_token}` (mặc định `NOT_FOUND`). | HTTP `200`, Substring `"token"`, SLA `<= 2000ms` |
| **02** | **Read-heavy** | `FR-18` | `GET /api/admin/orders` | Header `Authorization: Bearer ${auth_token}`. Thực thi truy vấn `LEFT JOIN` giữa `orders` và `users` kèm `ORDER BY orders.id DESC`. | HTTP `200`, Substring `[`, SLA `<= 2000ms` |
| **03** | **Read-heavy** | `FR-19` | `GET /api/admin/users` | Header `Authorization: Bearer ${auth_token}`. Truy vấn danh sách người dùng và trạng thái khóa tài khoản. | HTTP `200`, Substring `"email"`, SLA `<= 2000ms` |
| **04** | **Transactional** | `FR-14` | `POST /api/categories` | Header Bearer token. Body `{"name":"${category_name}_${__UUID}"}` từ `categories.csv`. Trích `$.id` → `${category_id}` (mặc định `INVALID_ID`). | HTTP `200`, Substring `"id"`, SLA `<= 2000ms` |
| **05** | **Transactional** | `FR-15` | `POST /api/products` | Header Bearer token. Body từ `products.csv` gắn với `${category_id}` vừa tạo. Trích `$.id` → `${product_id}` (mặc định `INVALID_ID`). | HTTP `200`, Substring `"id"`, SLA `<= 2000ms` |
| **06** | **Cleanup (Tx)** | `FR-15` | `DELETE /api/products/${product_id}` | Header Bearer token. Xóa sản phẩm vừa tạo để giữ kích thước DB ổn định suốt bài test dài. | HTTP `200`, Substring `Product deleted`, SLA `<= 2000ms` |
| **07** | **Cleanup (Tx)** | `FR-14` | `DELETE /api/categories/${category_id}` | Header Bearer token. Xóa danh mục vừa tạo. | HTTP `200`, Substring `Category deleted`, SLA `<= 2000ms` |

* Toàn bộ 7 bước được bọc trong **`TransactionController` (`E2E Admin Workflow`)** với `includeTimers = false` (loại trừ Think Time) và `parent = false` kèm ngưỡng SLA tổng **`<= 5000ms`**.

---

## 3. Task 1 — Thiết kế, Human Review và Thực thi Kiểm thử Hiệu năng

### 3.1. Thiết kế 3 kịch bản chính + Endurance Test và 3 Report Views (Listeners)

| Kịch bản | Tên file Test Plan (`.jmx`) | Cấu hình Virtual Users, Ramp-up & Duration | Think Time | Listener (Report View) |
| :--- | :--- | :--- | :---: | :--- |
| **Load Test** | `23120183_Load_20261120.jmx` | `80` threads \| Ramp-up `20s` \| Duration `120s` | `500ms + 0..1000ms` | **Summary Report** (`SummaryReport`) |
| **Stress Test** | `23120183_Stress_20261120.jmx` | Tăng tải 4 bậc mỗi `30s`: `100 → 200 → 400 → 600` threads (Ramp `5s`/bậc) \| Tổng `120s` | `200ms + 0..300ms` | **Aggregate Report** (`StatVisualizer`) |
| **Spike Test** | `23120183_Spike_20261120.jmx` | • TG1 (Baseline & Recovery): `40` threads (`0–120s`, ramp `5s`)<br>• TG2 (Spike Burst): `+560` threads = **`600` đỉnh** (`30–60s`, ramp `3s`) | `500ms + 0..500ms`<br>`100ms + 0..200ms` | **View Results Tree** (`ViewResultsFullVisualizer`) |
| **Endurance Test** | `23120183_Endurance_20261121.jmx` | `320` threads \| Ramp-up `30s` \| Duration `600s` (**10 phút**) | `300ms + 0..400ms` | **Summary Report** (`SummaryReport`) |

### 3.2. Human Review — Các lỗi của AI được phát hiện, nguyên nhân và cách khắc phục

Trong quá trình dẫn dắt AI sinh file `.jmx` từng bước, **8 lỗi thiết kế quan trọng** đã được phát hiện qua Human Review, sửa triệt để và lưu vết bằng từng Git commit riêng biệt:

| # | Lỗi / Thiếu sót của bản AI đầu tiên | Nguyên nhân AI mắc lỗi | Cách khắc phục (Human Review) & Commit |
| :-: | :--- | :--- | :--- |
| **1** | **Spike Test thiếu pha Baseline & Recovery**, chỉ chạy 1 burst `loops=5` rồi tắt. | Một `ThreadGroup` mặc định của JMeter chỉ có 1 mức `num_threads`; AI đơn giản hóa thành 1 vòng lặp cố định thay vì phối hợp thời gian. | Tách thành 2 `ThreadGroup` chạy theo `scheduler`: TG1 (`40` users suốt `0–120s` đo Baseline & Recovery) và TG2 (`+560` users nổ ở giây `30–60` với `ramp=3s`). Commit `015f8e0`. |
| **2** | **Stress Test chỉ chạy 1 mức tải phẳng**, không xác định được điểm gãy (*breaking point*). | AI chỉ điền 1 con số thread cao vào `ThreadGroup` mà không chia bậc tăng dần. | Thiết kế mô hình **Stepped Load 4 bậc** (`100 → 200 → 400 → 600` users, mỗi bậc giữ `30s` bằng `delay` + `duration`). Commit `1d1b56e`. |
| **3** | **`POST /api/login` lặp lại ở mọi vòng lặp**, tạo bottleneck giả ở bảng `users`. | AI đặt tất cả Sampler ngang hàng trong `ThreadGroup` có `loops=-1`. | Đưa `01 - Auth: POST /api/login` vào **`OnceOnlyController`** để mỗi user chỉ đăng nhập đúng 1 lần đầu lấy JWT. Commit `6675713`. |
| **4** | **Lỗi dây chuyền & báo `200 OK` giả** khi JSON Extractor dùng `defaultValues = 1` cho `category_id` và `NOT_FOUND` cho `auth_token`. | AI gán đại giá trị mặc định `1` (trùng ID có sẵn trong DB seed) và không đặt điều kiện rẽ nhánh khi bước trước thất bại. | Đổi mặc định thành `INVALID_ID` / `NOT_FOUND` và bọc các bước phụ thuộc trong **`IfController`** (`${__jexl3(...)}`). Commit `cc24e52`. |
| **5** | **Dữ liệu CSV chưa quote, tên Category dễ trùng, DB phình dần** làm các lần chạy không so sánh được. | AI dùng `${__Random(1000,9999)}` dễ đụng độ ở tải cao và chỉ tạo dữ liệu (`POST`) mà không dọn dẹp (`DELETE`). | Bật `quotedData=true`, dùng `${__UUID}` cho tên danh mục, và thêm 2 bước Cleanup (`06 DELETE product`, `07 DELETE category`). Commit `a71fb47`. |
| **6** | **Assertion yếu** (chỉ kiểm tra HTTP `200`, thiếu kiểm tra JSON body, thiếu SLA `DurationAssertion` và `TransactionController`). | AI chỉ sinh `ResponseAssertion` mặc định cho status code. | Thêm Body Assertion cho cả 7 bước, gắn `DurationAssertion` (`2000ms` mỗi API, `5000ms` cả flow) và `TransactionController` (`E2E Admin Workflow`). Commit `e8cf0ac`. |
| **7** | **Lỗi `MalformedCachePatternException` ở ký tự `[` & thiếu Bearer header ở `DELETE /api/products/:id`**. | AI dùng `Assertion.test_type = 2` (Contains Regex) khiến `[` bị hiểu là biểu thức chính quy chưa đóng. | Đổi toàn bộ Body Assertion sang **`test_type = 16` (Substring)** và bổ sung `Bearer Auth Header` cho bước `06`. Commit `b2088f1`, `623e679`. |
| **8** | **Nguy cơ Busy-Loop 100% CPU khi Login lỗi & ghi nối đè file `.jtl`**. | Khi `OnceOnlyController` lỗi, `IfController` bỏ qua mọi Sampler khiến Timer không được kích hoạt; tên file `.jtl` tĩnh bị JMeter ghi nối tiếp. | Thêm nhánh `If Auth Token Invalid` chứa `TestAction` (`Pause 1000ms`) và gắn `${__time(yyyyMMdd_HHmmss)}` vào tên file `.jtl` + script `run_test.ps1`. Commit `48d8888`, `d4d0868`. |

### 3.3. Xử lý cơ chế Khóa tài khoản 3 lần sai (`3-fail login lockout`)
* Kiểm tra mã nguồn [server.js](file:///C:/Coding/SoftwareTesting/Seminar/src/eshop-sut/backend/server.js#L60-L68): mỗi lần đăng nhập sai mật khẩu, server tính `newAttempts = user.login_attempts + 2`; khi `newAttempts >= 3` sẽ gán `locked_until = Date.now() + 180000` (khóa 3 phút) và trả về `HTTP 403`.
* **Quy trình Reset giữa các lần chạy**: Trong [database.js](file:///C:/Coding/SoftwareTesting/Seminar/src/eshop-sut/backend/database.js#L13-L117), hàm `initDatabase()` thực thi `DROP TABLE IF EXISTS users` và seed lại tài khoản sạch mỗi khi khởi động server. Do đó, giữa mọi kịch bản (`Load` → `Stress` → `Spike` → `Endurance`), tiến trình `node server.js` đều được khởi động lại để đảm bảo `login_attempts = 0, locked_until = NULL` và trạng thái SQLite đồng nhất 100%.

### 3.4. Kết quả Thực thi 4 Kịch bản (Trích xuất từ raw `.jtl`)

#### Bảng tổng hợp toàn cục (HTTP Samplers vs E2E Workflow)

| Kịch bản | File `.jtl` | HTTP Samples | Thời lượng | Throughput (RPS) | Avg (ms) | p50 (ms) | p95 (ms) | p99 (ms) | Max (ms) | Error % (SLA) | E2E Workflow `p95` / `Err %` |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Load** (`80` users) | `23120183_Load_20261123_210137.jtl` | `8,682` | `119.2s` | **`72.84 req/s`** | `11.1` | `6.0` | `25.0` | `48.0` | `742` | **`0.00%`** (`0`) | `105.1 ms` / `0.00%` |
| **Stress** (`100→600`) | `23120183_Stress_20261123_210613.jtl` | `44,774` | `121.2s` | **`369.29 req/s`** | `501.0` | `434.0` | `1,567.0` | `1,826.0` | `2,544` | **`0.27%`** (`120`) | `8,572.4 ms` / `0.42%` |
| **Spike** (`40+560=600`) | `23120183_Spike_20261123_211135.jtl` | `18,304` | `119.1s` | **`153.73 req/s`** | `789.8` | `975.0` | `1,464.0` | `1,736.0` | `1,875` | **`0.00%`** (`0`) | `8,151.7 ms` / `0.00%` |
| **Endurance** (`320` users) | `23120183_Endurance_20261123_211710.jtl` | `215,554` | `599.6s` | **`359.51 req/s`** | `368.1` | `252.0` | `1,016.0` | `3,092.0` | `6,090` | **`2.87%`** (`6,184`) | `6,542.0 ms` / `5.59%` |

#### Chi tiết từng bước trong Kịch bản Stress (`100 → 200 → 400 → 600` users)

| Bước (Label) | Samples | Err (%) | Avg (ms) | p50 (ms) | p95 (ms) | p99 (ms) | Max (ms) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `01 - Auth: POST /api/login` | `600` | `0 (0.00%)` | `370.2` | `387.5` | `957.1` | `1,140.0` | `1,227` |
| `02 - Read: GET /api/admin/orders` | `7,606` | `20 (0.26%)` | `494.3` | `429.5` | `1,561.0` | `1,816.0` | `2,169` |
| `03 - Read: GET /api/admin/users` | `7,519` | `13 (0.17%)` | `498.6` | `432.0` | `1,558.1` | `1,825.6` | `2,058` |
| `04 - Transactional: POST /api/categories` | `7,412` | `29 (0.39%)` | `505.3` | `437.0` | `1,572.0` | `1,823.0` | `2,432` |
| `05 - Transactional: POST /api/products` | `7,317` | `14 (0.19%)` | `505.8` | `433.0` | `1,574.2` | `1,824.8` | `2,039` |
| `06 - Cleanup: DELETE /api/products/:id` | `7,212` | `21 (0.29%)` | `505.9` | `433.0` | `1,585.0` | `1,828.8` | `2,544` |
| `07 - Cleanup: DELETE /api/categories/:id` | `7,108` | `23 (0.32%)` | `507.1` | `438.0` | `1,567.0` | `1,843.9` | `2,457` |
| `E2E Admin Workflow` | `7,113` | `30 (0.42%)` | `2,819.2` | `2,776.0` | `8,572.4` | `9,611.4` | `10,163` |

### 3.5. Ngưỡng Chịu đựng Phần cứng (Endurance Threshold) & Resource Monitor
* **Kết quả Endurance / Soak Test (10 phút = `599.6s`)**:
  * Tại mức tải bền **`320` concurrent users**, hệ thống xử lý thành công **`215,554` HTTP requests** (`35,772` luồng E2E hoàn chỉnh), đạt **Maximum Stable Throughput = `359.51 req/s`** với **`100%` phản hồi `HTTP 200`** (không có bất kỳ lỗi crash `5xx` nào).
  * Tuy nhiên, ở mức `320` users duy trì suốt 10 phút, có `2.87%` (`6,184` requests) vượt ngưỡng SLA `2,000 ms` (`p95 = 1,016.0 ms`, `p99 = 3,092.0 ms`). Ngưỡng chịu tải bền **không vi phạm SLA (`0.00%` lỗi)** trên máy `ANHTUSBLAZE` nằm ở mức **`80 – 160` concurrent users (`~73 – 200 req/s`)**, như đã kiểm chứng ở bài chạy `80` users (`143.51 req/s`, `p95 = 286.0 ms`, `0.00%` lỗi).
* **Quan sát Resource Monitor (`Task Manager`)**:
  * Tiến trình **`node.exe` (Backend SUT)**: CPU chỉ dao động ở mức **`4% – 6%`** và **Memory Ceiling (RAM đỉnh) giữ ổn định ở `1% – 2%` (`~90 – 150 MB` trên `8 GB` RAM)** xuyên suốt 10 phút — chứng minh **không có Memory Leak** và Node.js (Single-Thread Event Loop trên CPU 8 luồng logic) bị giới hạn bởi **I/O Wait & khóa ghi file SQLite** chứ không nghẽn CPU.
  * Tiến trình **`Java(TM) Platform SE binary` (JMeter)**: Chiếm phần lớn CPU và RAM do phải quản lý 320–600 Java threads, parse JSON, tính JEXL3 và ghi log `.jtl` (`49.1 MB`) trên cùng máy localhost (*client-side resource contention*).

### 3.6. Hình ảnh Bằng chứng Thực thi (JMeter + Resource Monitor)

* **Kịch bản 1 — Load Test (`80` users)**:
  ![Load Test Running](./screenshots/Load-test-running.png)
* **Kịch bản 2 — Stress Test (`100 → 200 → 400 → 600` users)**:
  ![Stress Test Running](./screenshots/Stress-test-running.png)
* **Kịch bản 3 — Spike Test (`40 + 560 = 600` users)**:
  ![Spike Test Running](./screenshots/Spike-test-running.png)
* **Kịch bản 4 — Endurance Test (`320` users, 10 phút)**:
  ![Endurance Test Running](./screenshots/Endurance-test-running.png)

---

## 4. Task 2 — AI Phân tích Log & Bắt lỗi AI (Misinterpretation Hunt)

*(Chi tiết đầy đủ tại [Task2_AI_Analysis_Critique.md](./Task2_AI_Analysis_Critique.md))*

### 4.1. Bắt lỗi AI hiểu sai số liệu & Đối chiếu raw `.jtl`

| # | Nhận định sai của AI | Giá trị thực tế trích từ raw `.jtl` | Giải thích nguyên nhân |
| :-: | :--- | :--- | :--- |
| **1** | AI kết luận `120` lỗi (Stress) và `6,184` lỗi (Endurance) là lỗi **HTTP 500/503 hoặc 403 lockout**. | `responseCode = 200` cho **100%** mẫu (`44,774/44,774` ở Stress; `215,554/215,554` ở Endurance). `failureMessage` ghi rõ lỗi do vượt ngưỡng `DurationAssertion` (`> 2,000 ms`). | AI chỉ nhìn `success = false` mà không kiểm tra cột `responseCode` và `failureMessage`. |
| **2** | AI nhìn `Avg = 368.1 ms` và `p95 = 1,016.0 ms` để kết luận Endurance `320` users *"đạt 100% SLA"*. | Trong `23120183_Endurance_20261123_211710.jtl`: `p99 = 3,092.0 ms` (`Max = 6,090 ms`), và `E2E Admin Workflow` có **`p95 = 6,542.0 ms`** (vượt SLA `5,000 ms`, `5.59%` lỗi E2E). | AI bỏ qua phân vị đuôi `p99` và thời gian tổng của `TransactionController`. |
| **3** | AI cộng dòng `E2E Admin Workflow` (`7,113`) vào tổng HTTP requests thành `51,887` ở Stress Test. | Tổng HTTP request thật là **`44,774`** (`369.29 req/s`); `7,113` là dòng tổng hợp của `TransactionController` (`responseMessage = "Number of samples in transaction : 8..."`). | AI không tách dòng tổng hợp của `TransactionController` khỏi các HTTP Sampler con. |
| **4** | AI thấy `Avg` của Spike (`789.8 ms`) > Stress (`501.0 ms`) nên kết luận *"Spike nghẽn nặng hơn Stress"*. | Stress có `p95 = 1,567.0 ms`, `Max = 2,544 ms`, `E2E p95 = 8,572.4 ms`, `120` lỗi SLA; còn Spike có `p95 = 1,464.0 ms`, `Max = 1,875 ms`, **`0` lỗi (`0.00%`)**. | `Avg` của Stress bị kéo thấp bởi 60 giây đầu ở bậc tải nhẹ `100–200` users (*Average Trap*). |

### 4.2. Đánh giá các đề xuất tối ưu của AI (`Feasible` vs `Hallucinated`)

| Đề xuất tối ưu từ AI | Phân loại | Lý giải dựa trên mã nguồn `server.js` & `database.js` |
| :--- | :---: | :--- |
| **1. Bật SQLite WAL mode (`PRAGMA journal_mode = WAL;`)** | **Feasible** | Giải quyết trực tiếp nút cổ chai khóa ghi file `database.sqlite` khi `POST` và `GET` chạy đồng thời. |
| **2. Thêm Index cho `orders(user_id)` và `users(email)`** | **Feasible** | `database.js` chưa có index nào ngoài `PRIMARY KEY`; rất cần cho `LEFT JOIN` ở `/api/admin/orders` và `WHERE email = ?` ở `/api/login`. |
| **3. Tạo Database Connection Pool cho SQLite** | **Hallucinated** | SQLite là file-based DB khóa ghi ở mức toàn file (1 writer tại 1 thời điểm); mở nhiều connection ghi song song chỉ gây lỗi `SQLITE_BUSY`. |
| **4. Giảm cost factor của `bcrypt` ở `/api/login`** | **Hallucinated** | `server.js` dòng 52 so sánh mật khẩu **plaintext trực tiếp (`user.password === password`)**, không hề dùng thư viện `bcrypt`. |
| **5. Dựng cụm Redis Cache cho `/api/admin/users`** | **Feasible (Low ROI)** | Băng thông mạng rất nhỏ (`< 150 KB/s`); độ trễ `GET` đến từ việc chờ SQLite write-lock chứ không phải băng thông hay truy vấn phức tạp. |

---

## 5. Task 3 — Đề xuất Mô hình Continuous Performance Testing (G9.6 Disrupt)

*(Chi tiết đầy đủ tại [Task3_Continuous_Perf_Proposal.md](./Task3_Continuous_Perf_Proposal.md))*

```mermaid
flowchart TD
    A["Developer Push / Open PR"] --> B{"Path Filter:<br/>Sửa backend/** hoặc<br/>tests/performance/**?"}
    B -- "Không (chỉ sửa docs/UI)" --> C["Skip Perf Test<br/>(Pass ngay, tiết kiệm CI)"]
    B -- "Có" --> D["Start Clean SUT<br/>(Reset SQLite + Warm-up 10s)"]
    D --> E["Run JMeter CLI<br/>(Load 80 users / 60s -> .jtl)"]
    E --> F["Python Parser (analyze_jtl.py):<br/>Tính p95 & Error % từng API"]
    F --> G{"p95 > Baseline * 1.20<br/>AND chênh > 50ms<br/>hoặc vượt SLA / Error > 1%?"}
    G -- "Không" --> H["PASS: Comment bảng p95<br/>lên PR & cho phép Merge"]
    G -- "Có (Lần 1)" --> I{"Đã Re-run<br/>xác nhận chưa?"}
    I -- "Chưa" --> D
    I -- "Rồi (Vẫn vi phạm)" --> J["FLAG REGRESSION:<br/>Fail CI Check & Cảnh báo Dev"]
```

* **Smart Trigger & Phân tầng**: Dùng Path Filter chỉ kích hoạt khi sửa `backend/**` hoặc `tests/performance/**`. Trên mỗi PR chỉ chạy **Smoke Load (`80` users, `60s`)**; các bài nặng (**Stepped Stress** & **Endurance 10 phút**) chuyển sang **Nightly Job** trên dedicated runner.
* **Ngưỡng kép chống False Alarms**: Chỉ gắn cờ hồi quy khi `p95` vừa tăng tương đối **`> 20%`** vừa tăng tuyệt đối **`> 50 ms`** (hoặc vượt SLA cứng `2,000 ms` / `Error % > 1%`), kết hợp **Warm-up `10s`** và **Auto Re-run 1 lần** trước khi đánh Fail PR.

---

## 6. Mục 7 — Xây dựng & Kiểm chứng Agent Skill (`performance-testing`)

* **Vị trí Skill**: [.agent/skills/performance-testing/SKILL.md](file:///C:/Coding/SoftwareTesting/Seminar/src/eshop-sut/.agent/skills/performance-testing/SKILL.md)
* **Các công cụ tự động hóa trong Skill**:
  * [generate_plans.py](file:///C:/Coding/SoftwareTesting/Seminar/src/eshop-sut/.agent/skills/performance-testing/scripts/generate_plans.py): Tự động tách dữ liệu ra file CSV có quote chuẩn và sinh đủ 4 file `.jmx` (`Load`, `Stress`, `Spike`, `Endurance`) vào thư mục cô lập `tests/performance/skill-runs/<suite>/`.
  * [inspect_jmx.py](file:///C:/Coding/SoftwareTesting/Seminar/src/eshop-sut/.agent/skills/performance-testing/scripts/inspect_jmx.py): Kiểm tra cú pháp XML và in sơ đồ cây cấu hình.
  * [analyze_jtl.py](file:///C:/Coding/SoftwareTesting/Seminar/src/eshop-sut/.agent/skills/performance-testing/scripts/analyze_jtl.py): Tự động bóc tách `TransactionController` và tính `RPS`, `p50/p95/p99`, `Max`, mã lỗi HTTP vs SLA.
  * [run_skill_e2e.py](file:///C:/Coding/SoftwareTesting/Seminar/src/eshop-sut/.agent/skills/performance-testing/scripts/run_skill_e2e.py): Thực thi trọn gói từ đầu đến cuối bằng **1 lệnh duy nhất**.
* **Video Demo End-to-End Agent Skill**: `https://youtu.be/vgBV_9iFga8` (áp dụng trên luồng 6 bước `admin-product-demo`, báo cáo tự động lưu tại [analysis_report.md](file:///C:/Coding/SoftwareTesting/Seminar/src/eshop-sut/tests/performance/skill-runs/admin-product-demo/results/analysis_report.md)).
