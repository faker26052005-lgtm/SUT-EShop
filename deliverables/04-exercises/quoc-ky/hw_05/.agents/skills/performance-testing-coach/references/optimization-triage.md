# Hướng dẫn Thẩm định Đề xuất Tối ưu Hiệu năng (Optimization Triage Guide)

Tài liệu này cung cấp ma trận đánh giá và cơ sở kỹ thuật đối chiếu với mã nguồn thực tế của hệ thống SUT EShop, giúp sinh viên thẩm định và phân loại các đề xuất tối ưu hóa do AI đưa ra trong **Task 2 (Phase 7)** thành **Khả thi (Feasible)** hoặc **Ảo giác / Bất khả thi (Hallucinated)**.

---

## 1. Ma trận Tiêu chuẩn Phân loại Đề xuất Tối ưu

| Tiêu chí thẩm định | Phân loại | Hành động & Yêu cầu Bằng chứng |
| :--- | :---: | :--- |
| Đề xuất khớp 100% với công nghệ SUT đang dùng + nhắm trúng nút thắt đo được trong log + có thể can thiệp sửa trực tiếp mã nguồn hoặc cấu hình. | **Feasible (Khả thi)** | Trích dẫn file/dòng code của SUT, nêu rõ cơ chế cải thiện và cách đo lường lại. |
| Đề xuất gợi ý công nghệ mà SUT hoàn toàn không sử dụng (Redis, Postgres pool, ORM Prisma...) hoặc nhắm vào nút thắt không hề tồn tại trong dữ liệu kiểm thử. | **Hallucinated (Ảo giác / Không khả thi)** | Chỉ ra công nghệ thực tế SUT đang dùng (ví dụ: SQLite thay vì Postgres) và giải thích tại sao đề xuất này là bịa đặt/không áp dụng được. |

---

## 2. Bảng Tra cứu Đối chiếu Nhanh cho SUT EShop

Dựa trên mã nguồn thực tế tại `backend/server.js` và `backend/database.js`:

| STT | Đề xuất Điển hình của AI | Phân loại | Bằng chứng Mã nguồn SUT & Lý giải Kỹ thuật |
| :---: | :--- | :---: | :--- |
| **1** | **Bật chế độ SQLite WAL Mode (`PRAGMA journal_mode = WAL;`)** | **FEASIBLE** | *Bằng chứng:* `backend/database.js` khởi tạo SQLite mặc định không cấu hình WAL, dùng Rollback Journal. Khi nhiều luồng cùng gọi `/api/login` (chạy `UPDATE`) hoặc `/api/checkout` (chạy `INSERT`), SQLite khóa toàn bộ file DB gây lỗi `SQLITE_BUSY`. Bật WAL cho phép đọc đồng thời trong khi đang ghi. |
| **2** | **Tạo Index cho cột `users(email)` và `orders(user_id)`** | **FEASIBLE** | *Bằng chứng:* `backend/database.js` (dòng 50–61 và 74–81) tạo bảng `users` và `orders` không hề có `INDEX` hay ràng buộc `UNIQUE` trên cột `email`. Mỗi lần đăng nhập, server phải quét toàn bảng (`Full Table Scan`). Thêm `CREATE INDEX idx_users_email ON users(email);` sẽ giảm thời gian truy vấn O(N) xuống O(log N). |
| **3** | **Loại bỏ lệnh ghi DB dư thừa khi đăng nhập đúng** | **FEASIBLE** | *Bằng chứng:* `backend/server.js` (dòng 47–50) luôn thực thi `UPDATE users SET login_attempts = 0...` ngay cả khi `login_attempts` đã là 0. Với 1000 lượt login thành công, server thực hiện 1000 thao tác ghi đè vào DB vô nghĩa. Chỉ cần sửa: `if (user.login_attempts > 0) db.run(...)`. |
| **4** | **Giải phóng giỏ hàng khỏi RAM sau khi Checkout** | **FEASIBLE** | *Bằng chứng:* `backend/server.js` (dòng 291–309) lưu giỏ hàng trong biến RAM toàn cục `const userCarts = {};`. Khi gọi `POST /api/checkout`, server ghi vào DB nhưng **không hề xóa giỏ** (`delete userCarts[userId]`), khiến bộ nhớ RAM Node.js phình to liên tục theo thời gian (Memory Leak trong Endurance test). |
| **5** | **Tăng kích thước Connection Pool của Prisma / TypeORM** | **HALLUCINATED** | *Lý giải:* SUT EShop sử dụng thư viện `sqlite3` thuần túy, kết nối trực tiếp đến 1 file `database.sqlite` cục bộ; hệ thống hoàn toàn **không sử dụng ORM** (Prisma hay TypeORM) và SQLite cũng không hỗ trợ Client-Server Connection Pooling. |
| **6** | **Tối ưu TTL Cache trên Redis Session Store** | **HALLUCINATED** | *Lý giải:* SUT EShop **hoàn toàn không cài đặt hoặc sử dụng Redis**. Hệ thống xác thực qua Stateless JSON Web Token (JWT) được ký trực tiếp bằng `jsonwebtoken`, không lưu session vào bất kỳ kho đệm ngoài nào. |
| **7** | **Tối ưu câu lệnh JOIN phức tạp trong API Checkout** | **HALLUCINATED** | *Lý giải:* API `POST /api/checkout` trong `server.js` (dòng 297–309) chỉ thực thi đúng một câu lệnh đơn giản `INSERT INTO orders (user_id, total_amount, status, shipping_address)...`, **hoàn toàn không có câu lệnh SQL JOIN nào**. |
| **8** | **Cấu hình CDN và HTTP/2 Push cho tài nguyên tĩnh** | **HALLUCINATED / KHÔNG LIÊN QUAN** | *Lý giải:* Phạm vi kiểm thử HW05 chỉ tập trung vào **Backend REST API JSON** (`:3000`), không kiểm thử việc phục vụ file ảnh tĩnh hay giao diện HTML/CSS frontend. |

---

## 3. Khung Báo cáo Thẩm định trong Bài viết (docs/main-report.md)

Sinh viên lập bảng báo cáo Task 2 theo mẫu chuẩn sau:

```markdown
| STT | Đề xuất Tối ưu của AI | Nhãn Phân loại | Bằng chứng Đối chiếu (File / Code / Log) | Lý giải Kỹ thuật & Quyết định |
| :---: | :--- | :---: | :--- | :--- |
| 1 | Bật SQLite WAL Mode | Feasible | `backend/database.js:5-11` | Cần thiết để giải quyết lỗi SQLITE_BUSY khi chạy Stress Test. |
| 2 | Tăng Prisma Connection Pool | Hallucinated | `backend/package.json` | Không dùng Prisma ORM, SUT dùng sqlite3 thuần. |
| 3 | Thêm Index cho users(email) | Feasible | `backend/database.js:50-61` | Bảng users thiếu index email, gây Full Scan khi login. |
| 4 | Cấu hình Redis Cache | Hallucinated | `backend/server.js:9,51` | SUT dùng stateless JWT, không có Redis infrastructure. |
```
