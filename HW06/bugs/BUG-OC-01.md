# BUG-OC-01

**Tiêu đề Issue:** `[FR-10] Admin huỷ đơn của user qua PUT /api/orders/:id/cancel nhận 404 dù đơn tồn tại`

| Trường | Giá trị |
| :--- | :--- |
| Bug ID | BUG-OC-01 |
| Mức độ | Medium |
| Feature | API 2 – PUT /api/orders/:id/cancel (FR-10 – Huỷ đơn hàng) |
| Yêu cầu SRS bị vi phạm | FR-10: admin được huỷ đơn (SRS có chỗ mơ hồ về việc admin huỷ qua endpoint này); 404 cho tài nguyên tồn tại sai ngữ nghĩa theo RFC 9110 §15.5.5 |
| Môi trường | Windows, Postman Agent và Newman (collection `HW06_API2_run_all.postman_collection.json`), Backend localhost:3000 (khởi động lại server trước khi chạy), mọi request có header `X-Student-Id: 23120056` |
| Nền tảng | Postman Agent, Newman |
| Test liên quan | TC-OC-002, TC-OC-004, TC-OC-006, TC-OC-008, TC-OC-010 (`HW06_API2_run_all.postman_collection.json`) |
| GitHub Issue | https://github.com/faker26052005-lgtm/SUT-EShop/issues/216 |
| Trạng thái | Open |

## Các bước tái hiện
1. `POST http://localhost:3000/api/register` body `{"name":"User A","email":"usera@eshop.test","password":"Password123!"}`, rồi `POST /api/login` cùng email/mật khẩu để lấy `token` của user A.
2. `POST /api/cart` bằng token user A, body `{"id":1,"name":"iPhone 15 Pro Max","price":30000000,"quantity":1}`; sau đó `POST /api/checkout`, body `{"total_amount":30000000,"shipping_address":"123 Test"}`. Ghi lại `orderId`.
3. `POST /api/login` bằng `admin@eshop.com` / `Admin123!` để lấy token admin.
4. Gửi `PUT /api/orders/{orderId}/cancel` kèm `Authorization: Bearer {token admin}`.
5. Lặp lại bước 1 đến 4 khi đơn ở trạng thái confirmed, shipping, delivered, canceled (dùng `PUT /api/admin/orders/{id}/status` để đưa đơn về trạng thái cần thử).
6. `GET /api/orders/{orderId}` bằng token user A để kiểm tra trạng thái đơn.

## Kết quả thực tế
Cả 5 trạng thái đều trả 404, trạng thái đơn không đổi. Thông báo 404 khiến người dùng tưởng đơn không tồn tại.

## Kết quả mong đợi (theo SRS)
Đơn pending/confirmed: 200 hoặc 204 và đơn thành canceled. Đơn delivered/canceled: bị từ chối đúng nghĩa (400, 403, 409 hoặc 422), không phải 404.

## Nguyên nhân nghi ngờ
Nghi ngờ truy vấn đơn hàng lọc theo `user_id` của token mà không xét role admin (chưa đọc mã nguồn để xác nhận). Lưu ý: TC-OC-008 và TC-OC-010 thực chất đơn không bị đổi nên kết quả từ chối đúng, nhưng mã 404 nằm ngoài tập chấp nhận đã đặt trước khi chạy nên vẫn ghi FAIL cùng nguyên nhân gốc.

## Bằng chứng
Cần chụp (đặt trong `bugs/screenshots/`):
- `BUG-OC-01-admin-cancel-404.png`: request admin PUT cancel và response 404 trên đơn pending.
- `BUG-OC-01-newman-failed.png`: báo cáo Newman các case TC-OC-002/004/006/008/010 fail (`expected [ 200, 204 ] to include 404`).
