# Task 2 — AI Log Analysis & Misinterpretation Hunt

## 1. Bối cảnh & Dữ liệu đầu vào
Phân tích dựa trên 4 bộ raw `.jtl` thực nghiệm của luồng **Admin E2E (`01 Login → 02 GET Orders → 03 GET Users → 04 POST Category → 05 POST Product → 06 DELETE Product → 07 DELETE Category`)**:

| Kịch bản | File `.jtl` | HTTP Samples | Thời lượng | RPS | Avg (ms) | p95 (ms) | p99 (ms) | Max (ms) | Error % |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Load** (`20` users) | `23120183_Load_20261121_201721.jtl` | `1,941` | `120s` | `15.9` | `120.0` | `~455` *(theo bước)* | `~4,333` *(Cat)* | `5,041` | `1.96%` (`38`) |
| **Stress** (`25→50→100→150`) | `23120183_Stress_20261121_202106.jtl` | `15,816` | `121s` | `131.0` | `238.4` | `1,206.0` | `2,212.0` | `3,781` | `1.30%` (`206`) |
| **Spike** (`10→150→10`) | `23120183_Spike_20261121_202415.jtl` | `11,997` | `120s` | `100.0` | `163.0` | `~266` | `~305` | `379` | `0.00%` (`0`) |
| **Endurance** (`80` users) | `23120183_Endurance_20261121_205359.jtl` | `86,009` | `599.3s` | `143.51` | `43.6` | `286.0` | `541.0` | `2,005` | `0.00%` (`1`) |

---

## 2. Phân tích từ AI & Ngưỡng hiệu năng đề xuất (AI Output)

Khi đưa dữ liệu tóm tắt từ các file `.jtl` cho AI phân tích, AI đưa ra các nhận định và ngưỡng đề xuất sau:
1. **Nhận định của AI về lỗi**: AI cho rằng `Error % = 1.96%` ở Load Test và `1.30%` ở Stress Test (đặc biệt `15.33%` lỗi ở `POST /api/login` trong Stress Test) là do server bị **crash/quá tải trả về HTTP 500/503** hoặc **kích hoạt khóa tài khoản HTTP 403**.
2. **Nhận định của AI về Load Test**: AI nhìn `Avg = 120 ms` và kết luận Load Test *"hoàn toàn ổn định, không có nút cổ chai"*.
3. **Cách AI tính tổng lưu lượng Stress Test**: AI cộng tổng số dòng trong `.jtl` (`15,816 + 2,560 = 18,376` requests).
4. **Ngưỡng đề xuất từ AI**:
   * **Single API `p95`**: `<= 500 ms` (Warning), `<= 2,000 ms` (Critical SLA).
   * **E2E Workflow `p95`**: `<= 2,500 ms` (Target), `<= 5,000 ms` (Critical SLA).
   * **Error Rate**: `< 1%` ở tải bình thường, `< 5%` ở ngưỡng đỉnh.
   * **Max Stable Concurrency / RPS**: `80` concurrent users / `~143 req/s`.

---

## 3. Human Review — Bắt lỗi AI hiểu sai & Trích xuất giá trị chuẩn từ raw `.jtl`

| # | Điểm AI hiểu sai / đọc nhầm | Giá trị thực tế trích từ raw `.jtl` | Giải thích nguyên nhân sai |
| :-: | :--- | :--- | :--- |
| **1** | AI kết luận `38` lỗi (Load) và `206` lỗi (Stress) là lỗi **HTTP 500/503 server crash**. | `responseCode = 200` cho **100%** các mẫu lỗi. `failureMessage` ghi: `"The operation lasted too long: It took 3,050 milliseconds, but should not have lasted longer than 2,000 milliseconds."` | AI thấy `success = false` liền suy đoán là lỗi server 5xx mà không kiểm tra cột `responseCode` và `failureMessage` (đây là lỗi **vi phạm SLA `DurationAssertion`**). |
| **2** | AI dựa vào `Avg = 120 ms` để kết luận Load Test *"không có nút cổ chai"*. | Tại Load Test: `04 - POST /api/categories` có `p50 = 19.0 ms` nhưng **`p99 = 4,333.3 ms`** (`Max = 4,917 ms`); `E2E Admin Workflow` có **`p95 = 4,175.6 ms`**, `Err = 12.10%` (`38/314`). | AI bị **ảo giác trung bình cộng (Average Trap)**: phần lớn request chạy rất nhanh kéo `Avg` xuống thấp, che lấp *tail latency* do tranh chấp khóa ghi SQLite. |
| **3** | AI cộng `E2E Admin Workflow` (`2,560`) vào tổng HTTP requests thành `18,376`. | Trong `23120183_Stress_20261121_202106.jtl`, tổng HTTP request thực tế là **`15,816`** (`131.0 req/s`); `2,560` là dòng tổng hợp của `TransactionController` (`parent=false`). | AI không phân biệt được Sampler HTTP thật với dòng tổng hợp của `TransactionController` trong `.jtl`, dẫn đến tính sai tổng RPS (~15% sai số). |
| **4** | AI cho rằng `23/150` (`15.33%`) lỗi của `01 - POST /api/login` ở Stress Test là do **Account Lockout (`HTTP 403`)**. | Tất cả `150` lượt `01 - POST /api/login` đều trả về **`HTTP 200`** (`0` mã `403`). `23` lượt fail đều do vượt `2,000 ms` SLA (`p95 = 3,335.1 ms`, `Max = 3,771 ms`). | AI chỉ biết SUT có tính năng lockout từ mô tả bài tập nên tự suy diễn mà không đối chiếu `responseCode` trong `.jtl`. |

---

## 4. Đánh giá các đề xuất tối ưu của AI (`Feasible` vs `Hallucinated`)

| Đề xuất tối ưu từ AI | Phân loại | Lý giải dựa trên kiến trúc thực tế của `eshop-sut` (`server.js` & `database.js`) |
| :--- | :---: | :--- |
| **1. Bật SQLite WAL mode (`PRAGMA journal_mode = WAL;`)** | **Feasible** | `database.js` đang dùng chế độ journal mặc định (`DELETE`), khiến thao tác ghi (`POST /api/categories`, `POST /api/products`, `DELETE`) khóa đọc/ghi gây tăng vọt `p99` (`4.3s`). WAL cho phép đọc và ghi đồng thời, giải quyết đúng nút cổ chai. |
| **2. Thêm Index cho `orders(user_id)` và `users(email)`** | **Feasible** | `GET /api/admin/orders` chạy `LEFT JOIN users ON orders.user_id = users.id` và `POST /api/login` lọc `WHERE email = ?`, nhưng `database.js` hiện **chưa tạo index** nào ngoài `PRIMARY KEY`. Tác động vừa phải khi DB nhỏ, nhưng rất cần khi dữ liệu lớn. |
| **3. Tạo Database Connection Pool (`sqlite3` pool / `pg-pool`)** | **Hallucinated** | `eshop-sut` dùng **SQLite file-based** (`sqlite3` singleton trong `database.js`). SQLite khóa ghi ở mức file hệ điều hành (tối đa 1 writer tại 1 thời điểm). Dùng nhiều connection song song không tăng thông lượng ghi mà còn dễ gây lỗi `SQLITE_BUSY`. |
| **4. Giảm cost factor của `bcrypt` ở `/api/login`** | **Hallucinated** | Kiểm tra `server.js` dòng 52: hệ thống so sánh mật khẩu **plaintext trực tiếp (`user.password === password`)**, **không sử dụng `bcrypt`**. Độ trễ `login` ở 150 users đến từ Event Loop + câu lệnh `UPDATE users SET login_attempts = 0` ghi vào SQLite. |
| **5. Bật `compression()` / Thêm Redis Cache cho `GET /api/admin/users`** | **Feasible (Low ROI)** | Khả thi về kỹ thuật nhưng **không đúng trọng tâm**: HTML Report Stress Test cho thấy băng thông `Received` chỉ đạt **`43.80 KB/s`** (mạng hoàn toàn rảnh). Việc dựng thêm Redis cho ứng dụng SQLite đơn nhân là dư thừa (*over-engineering*). |
