# BUG-PC-02

**Tiêu đề Issue:** `[FR-12] Lưu sản phẩm với price = null làm sập toàn bộ server (Crash) khi gọi GET /api/products/:id có ID chẵn`

| Trường | Giá trị |
| :--- | :--- |
| Bug ID | BUG-PC-02 |
| Mức độ | Critical |
| Feature | API 3 – POST /api/products & GET /api/products/:id (FR-12 – Quản lý sản phẩm) |
| Yêu cầu SRS bị vi phạm | FR-12: Trường `price` là bắt buộc và phải là số hợp lệ; hệ thống không được phép lưu bản ghi thiếu `price` và tuyệt đối không được crash tiến trình backend khi truy xuất dữ liệu. |
| Môi trường | Windows, Postman Agent và Newman (collection `HW06_API3_run_all.postman_collection.json`), Backend localhost:3000 (Node.js v24.14.0, SQLite), mọi request có header `X-Student-Id: 23120056` |
| Nền tảng | Postman Agent, Newman |
| Test liên quan | TC-PC-007, TC-PC-009 (`HW06_API3_run_all.postman_collection.json`) |
| GitHub Issue | https://github.com/faker26052005-lgtm/SUT-EShop/issues/221 |
| Trạng thái | Open |

## Các bước tái hiện
1. Đăng nhập tài khoản admin (`admin@eshop.com` / `Admin123!`) để lấy `token`.
2. Gửi `POST http://localhost:3000/api/products` (kèm `Authorization: Bearer {token}` và `X-Student-Id: 23120056`) với body thiếu trường `price` hoặc `"price": null` (ví dụ: `{"name":"SP Null Price","price":null,"category_id":1}`).
3. Ghi nhận `id` sản phẩm vừa được tạo (trường hợp `id` là số chẵn, ví dụ `id = 14`).
4. Gửi `GET http://localhost:3000/api/products/14`.

## Kết quả thực tế
- Ở bước 2: API không từ chối mà trả về `200 OK` và lưu bản ghi vào SQLite với `price = null`.
- Ở bước 4: Tiến trình Node.js bị sập ngay lập tức (`read ECONNRESET`, các request sau đó gặp `connect ECONNREFUSED 127.0.0.1:3000`) với log lỗi trên console server:
  `TypeError: Cannot read properties of null (reading 'toString') at Statement.<anonymous> (backend/server.js:168:49)`.

## Kết quả mong đợi (theo SRS)
API `POST /api/products` phải từ chối request thiếu `price` hoặc `price = null` với mã `400 Bad Request` (hoặc `422`), không tạo bản ghi lỗi trong database và server vẫn hoạt động bình thường khi gọi `GET /api/products/:id`.

## Nguyên nhân nghi ngờ
1. `POST /api/products` thiếu validation kiểm tra `price` bắt buộc, cho phép chèn `null` vào cột `price`.
2. Tại `backend/server.js` dòng 168 trong handler `GET /api/products/:id`, server cố tình ép kiểu `if (row.id % 2 === 0) row.price = row.price.toString();` nhưng không kiểm tra `row.price != null` và không bọc `try/catch`, dẫn đến crash toàn bộ server.

## Bằng chứng
Cần chụp (đặt trong `bugs/screenshots/`):
- `BUG-PC-02-server-crash-log.png`: màn hình terminal backend hiển thị lỗi `TypeError: Cannot read properties of null (reading 'toString') at server.js:168:49`.
- `BUG-PC-02-newman-failed.png`: báo cáo Newman ghi nhận `TC-PC-007` (`expected [ 400, 422 ] to include 200`) và `TC-PC-009` (`read ECONNRESET` / `ECONNREFUSED`).