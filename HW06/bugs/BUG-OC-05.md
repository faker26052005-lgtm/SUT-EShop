# BUG-OC-05

**Tiêu đề Issue:** `[FR-12] User thường gọi PUT /api/admin/orders/:id/status nhận 400 thay vì 401/403`

| Trường | Giá trị |
| :--- | :--- |
| Bug ID | BUG-OC-05 |
| Mức độ | Medium |
| Feature | API 2 – PUT /api/orders/:id/cancel (FR-10 – Huỷ đơn hàng) |
| Yêu cầu SRS bị vi phạm | FR-12, SEC-03: chức năng admin phải từ chối user thường (401 hoặc 403) trước khi xử lý nghiệp vụ; API Spec 4.6 |
| Môi trường | Windows, Postman Agent và Newman (collection `HW06_API2_run_all.postman_collection.json`), Backend localhost:3000 (khởi động lại server trước khi chạy), mọi request có header `X-Student-Id: 23120056` |
| Nền tảng | Postman Agent, Newman |
| Test liên quan | TC-OC-213 (`HW06_API2_run_all.postman_collection.json`) |
| GitHub Issue | https://github.com/faker26052005-lgtm/SUT-EShop/issues/218 |
| Trạng thái | Open |

## Các bước tái hiện
1. `POST http://localhost:3000/api/register` body `{"name":"User A","email":"usera@eshop.test","password":"Password123!"}`, rồi `POST /api/login` cùng email/mật khẩu để lấy `token` của user A.
2. `POST /api/cart` bằng token user A, body `{"id":1,"name":"iPhone 15 Pro Max","price":30000000,"quantity":1}`; sau đó `POST /api/checkout`, body `{"total_amount":30000000,"shipping_address":"123 Test"}`. Ghi lại `orderId`.
3. Đăng nhập admin (`admin@eshop.com` / `Admin123!`), `PUT /api/admin/orders/{orderId}/status` body `{"status":"confirmed"}` rồi `{"status":"shipping"}`.
4. Bằng token user A (không phải admin) gửi `PUT /api/admin/orders/{orderId}/status` body `{"status":"canceled"}`, header `Content-Type: application/json`.
5. `GET /api/orders/{orderId}` bằng token user A.

## Kết quả thực tế
Bước 4 trả 400; đơn vẫn `shipping`.

## Kết quả mong đợi (theo SRS)
Bước 4 trả 401 hoặc 403; đơn không đổi.

## Nguyên nhân nghi ngờ
Nghi ngờ kiểm tra hợp lệ của trạng thái chạy trước kiểm tra quyền, hoặc không có kiểm tra quyền. Cần thử thêm: bằng token user A gửi `{"status":"confirmed"}` lên đơn pending (chuyển trạng thái hợp lệ). Nếu nhận 200 thì thiếu phân quyền và lỗi nâng lên High.

## Bằng chứng
Cần chụp (đặt trong `bugs/screenshots/`):
- `BUG-OC-05-user-admin-api-400.png`: request bằng token user thường và response 400.
- `BUG-OC-05-probe.png`: kết quả thử chuyển trạng thái hợp lệ bằng token user thường.
