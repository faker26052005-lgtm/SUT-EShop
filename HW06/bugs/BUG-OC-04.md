# BUG-OC-04

**Tiêu đề Issue:** `[SEC] Server chấp nhận header Authorization dùng scheme Token thay cho Bearer`

| Trường | Giá trị |
| :--- | :--- |
| Bug ID | BUG-OC-04 |
| Mức độ | Low |
| Feature | API 2 – PUT /api/orders/:id/cancel (FR-10 – Huỷ đơn hàng) |
| Yêu cầu SRS bị vi phạm | RFC 9110 §11.1 (scheme xác thực); quy ước `Authorization: Bearer <token>` trong API Spec [TỰ ĐIỀN số mục] |
| Môi trường | Windows, Postman Agent và Newman (collection `HW06_API2_run_all.postman_collection.json`), Backend localhost:3000 (khởi động lại server trước khi chạy), mọi request có header `X-Student-Id: 23120056` |
| Nền tảng | Postman Agent, Newman |
| Test liên quan | TC-OC-210 (`HW06_API2_run_all.postman_collection.json`) |
| GitHub Issue | https://github.com/faker26052005-lgtm/SUT-EShop/issues/228 |
| Trạng thái | Open |

## Các bước tái hiện
1. `POST http://localhost:3000/api/register` body `{"name":"User A","email":"usera@eshop.test","password":"Password123!"}`, rồi `POST /api/login` cùng email/mật khẩu để lấy `token` của user A.
2. `POST /api/cart` bằng token user A, body `{"id":1,"name":"iPhone 15 Pro Max","price":30000000,"quantity":1}`; sau đó `POST /api/checkout`, body `{"total_amount":30000000,"shipping_address":"123 Test"}`. Ghi lại `orderId`.
3. Gửi `PUT /api/orders/{orderId}/cancel` với header `Authorization: Token {token user A}` (đúng chữ `Token`, không dùng `Bearer`).
4. `GET /api/orders/{orderId}` bằng `Authorization: Bearer {token}` để kiểm tra trạng thái.

## Kết quả thực tế
Bước 3 trả 200 và đơn thành `canceled`. Khi bỏ hẳn tiền tố (TC-OC-022) thì bị từ chối đúng.

## Kết quả mong đợi (theo SRS)
401 hoặc 403 vì scheme không phải Bearer; đơn giữ nguyên `pending`.

## Nguyên nhân nghi ngờ
Server có vẻ chỉ tách chuỗi theo dấu cách và lấy phần sau mà không kiểm tra phần scheme.

## Bằng chứng
Cần chụp (đặt trong `bugs/screenshots/`):
- `BUG-OC-04-token-scheme-200.png`: request dùng `Authorization: Token ...` và response 200.
