# Task 2 — AI Log Analysis & Misinterpretation Hunt

## 1. Bối cảnh & Dữ liệu đầu vào
Phân tích dựa trên 4 bộ raw `.jtl` thực nghiệm mới nhất (`2026-11-23`) của luồng **Admin E2E (`01 Login → 02 GET Orders → 03 GET Users → 04 POST Category → 05 POST Product → 06 DELETE Product → 07 DELETE Category`)**:

| Kịch bản | File `.jtl` | HTTP Samples | Thời lượng | RPS | Avg (ms) | p95 (ms) | p99 (ms) | Max (ms) | Error % (SLA) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Load** (`80` users) | `23120183_Load_20261123_210137.jtl` | `8,682` | `119.2s` | `72.84` | `11.1` | `25.0` | `48.0` | `742` | `0.00%` (`0`) |
| **Stress** (`100→600`) | `23120183_Stress_20261123_210613.jtl` | `44,774` | `121.2s` | `369.29` | `501.0` | `1,567.0` | `1,826.0` | `2,544` | `0.27%` (`120`) |
| **Spike** (`40+560=600`) | `23120183_Spike_20261123_211135.jtl` | `18,304` | `119.1s` | `153.73` | `789.8` | `1,464.0` | `1,736.0` | `1,875` | `0.00%` (`0`) |
| **Endurance** (`320` users, 10m) | `23120183_Endurance_20261123_211710.jtl` | `215,554` | `599.6s` | `359.51` | `368.1` | `1,016.0` | `3,092.0` | `6,090` | `2.87%` (`6,184`) |

---

## 2. Phân tích từ AI & Ngưỡng hiệu năng đề xuất (AI Output)

Khi đưa dữ liệu tóm tắt từ các file `.jtl` cho AI phân tích, AI đưa ra các nhận định và ngưỡng đề xuất sau:
1. **Nhận định của AI về lỗi**: AI cho rằng `120` lỗi ở Stress Test (`0.27%`) và `6,184` lỗi ở Endurance Test (`2.87%`) là do server bị **crash/quá tải trả về HTTP 500/503** hoặc **lỗi khóa tài khoản HTTP 403**.
2. **Nhận định của AI về Endurance Test (`320` users)**: AI nhìn thấy `Avg = 368.1 ms` và `p95 = 1,016.0 ms` (vẫn dưới `2,000 ms`) nên kết luận Endurance Test *"ổn định hoàn toàn dưới ngưỡng SLA ở mức 320 users"*.
3. **Cách AI tính tổng lưu lượng Stress Test**: AI cộng tổng số dòng trong `.jtl` (`44,774 + 7,113 = 51,887` requests) để tính RPS.
4. **Nhận định của AI về Spike Test vs Stress Test**: AI thấy `Avg` của Spike (`789.8 ms`) cao hơn Stress (`501.0 ms`) nên kết luận *"Spike Test gây nghẽn nặng hơn Stress Test"*.
5. **Ngưỡng đề xuất từ AI**:
   * **Single API `p95`**: `<= 500 ms` (Warning), `<= 2,000 ms` (Critical SLA).
   * **E2E Workflow `p95`**: `<= 2,500 ms` (Target), `<= 5,000 ms` (Critical SLA).
   * **Max Stable Concurrency / RPS**: `80–160` concurrent users (`~73–200 req/s` với `0%` vi phạm SLA); ngưỡng tối đa 10 phút là `320` users (`359.51 req/s`, `2.87%` vượt SLA `2s`).

---

## 3. Human Review — Bắt lỗi AI hiểu sai & Trích xuất giá trị chuẩn từ raw `.jtl`

| # | Điểm AI hiểu sai / đọc nhầm | Giá trị thực tế trích từ raw `.jtl` | Giải thích nguyên nhân sai |
| :-: | :--- | :--- | :--- |
| **1** | AI kết luận `120` lỗi (Stress) và `6,184` lỗi (Endurance) là **HTTP 500/503 hoặc 403 lockout**. | `responseCode = 200` cho **100%** các mẫu (`44,774/44,774` ở Stress và `215,554/215,554` ở Endurance). Toàn bộ lỗi đều có `failureMessage` là vượt ngưỡng `DurationAssertion` (`> 2,000 ms` hoặc `> 5,000 ms`). | AI thấy `success = false` liền suy đoán là lỗi server 5xx/403 mà không kiểm tra cột `responseCode` và `failureMessage` trong `.jtl`. |
| **2** | AI nhìn `Avg = 368.1 ms` và `p95 = 1,016.0 ms` để kết luận Endurance `320` users *"ổn định hoàn toàn dưới ngưỡng SLA"*. | Trong `23120183_Endurance_20261123_211710.jtl`: `p99` nhảy lên **`3,092.0 ms`** (`Max = 6,090 ms`); riêng `E2E Admin Workflow` có **`p95 = 6,542.0 ms`** (vượt SLA `5,000 ms`), `p99 = 16,808.5 ms` (`5.59%` lỗi E2E). | AI bỏ qua **đuôi phân phối (`p99`)** và **chỉ số `E2E Admin Workflow`** — ở 320 users liên tục 10 phút, gần `6%` luồng nghiệp vụ đã bị chậm quá 5 giây. |
| **3** | AI cộng `E2E Admin Workflow` (`7,113`) vào tổng HTTP requests thành `51,887` ở Stress Test. | Tổng HTTP request thực tế trong `23120183_Stress_20261123_210613.jtl` là **`44,774`** (`369.29 req/s`); `7,113` là dòng tổng hợp của `TransactionController` (`parent=false`). | AI không phân biệt Sampler HTTP thật với dòng tổng hợp của `TransactionController`, làm sai lệch tổng RPS (~15.9%). |
| **4** | AI kết luận *"Spike Test (`Avg = 789.8 ms`) gây nghẽn nặng hơn Stress Test (`Avg = 501.0 ms`)"*. | Ở Stress Test, `p95 = 1,567.0 ms`, `Max = 2,544 ms`, `E2E p95 = 8,572.4 ms`, có `120` lỗi SLA; còn Spike Test có `p95 = 1,464.0 ms`, `Max = 1,875 ms`, **`0` lỗi (`0.00%`)**. | `Avg` của Stress bị kéo thấp bởi 60 giây đầu chạy ở mức nhẹ `100–200` users, trong khi Spike dồn `560` users ngay ở giây 30. Dựa vào `Max`, `p95` và `Error %` mới thấy Stress nặng hơn. |

---

## 4. Đánh giá các đề xuất tối ưu của AI (`Feasible` vs `Hallucinated`)

| Đề xuất tối ưu từ AI | Phân loại | Lý giải dựa trên kiến trúc thực tế của `eshop-sut` (`server.js` & `database.js`) |
| :--- | :---: | :--- |
| **1. Bật SQLite WAL mode (`PRAGMA journal_mode = WAL;`)** | **Feasible** | `database.js` đang dùng chế độ journal mặc định, khiến các thao tác ghi (`POST /api/categories`, `POST /api/products`, `DELETE`) khóa đọc/ghi gây tăng vọt `p99` (`3,092 ms` ở Endurance). WAL cho phép đọc và ghi đồng thời, giải quyết đúng nút cổ chai. |
| **2. Thêm Index cho `orders(user_id)` và `users(email)`** | **Feasible** | `GET /api/admin/orders` chạy `LEFT JOIN users ON orders.user_id = users.id` và `POST /api/login` lọc `WHERE email = ?`, nhưng `database.js` hiện **chưa tạo index** nào ngoài `PRIMARY KEY`. Rất cần khi bảng lớn. |
| **3. Tạo Database Connection Pool (`sqlite3` pool / `pg-pool`)** | **Hallucinated** | `eshop-sut` dùng **SQLite file-based** (`sqlite3` singleton trong `database.js`). SQLite khóa ghi ở mức file hệ điều hành (tối đa 1 writer tại 1 thời điểm). Dùng nhiều connection song song không tăng thông lượng ghi mà còn dễ gây lỗi `SQLITE_BUSY`. |
| **4. Giảm cost factor của `bcrypt` ở `/api/login`** | **Hallucinated** | Kiểm tra `server.js` dòng 52: hệ thống so sánh mật khẩu **plaintext trực tiếp (`user.password === password`)**, **không sử dụng `bcrypt`**. Độ trễ `login` ở `600` users (`p95 = 957–1,579 ms`) đến từ Event Loop + câu lệnh `UPDATE users SET login_attempts = 0`. |
| **5. Thêm Redis Cache cho `GET /api/admin/users`** | **Feasible (Low ROI)** | Khả thi về kỹ thuật nhưng **không đúng trọng tâm**: băng thông mạng ở tải 320–600 users rất nhỏ và `GET` chỉ chậm do chờ SQLite lock khi có `POST/DELETE` chạy song song. Dựng Redis cho ứng dụng SQLite đơn nhân là *over-engineering*. |
