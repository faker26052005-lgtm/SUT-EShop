# BUG-OC-02

**Tiêu đề Issue:** `[FR-10] User tự huỷ được đơn hàng đang ở trạng thái shipping`

| Trường | Giá trị |
| :--- | :--- |
| Bug ID | BUG-OC-02 |
| Mức độ | High |
| Feature | API 2 – PUT /api/orders/:id/cancel (FR-10 – Huỷ đơn hàng) |
| Yêu cầu SRS bị vi phạm | FR-10: user không được huỷ đơn khi đang giao (shipping); trùng lỗi B21 trong báo cáo T06 |
| Môi trường | Windows, Postman Agent và Newman (collection `HW06_API2_run_all.postman_collection.json`), Backend localhost:3000 (khởi động lại server trước khi chạy), mọi request có header `X-Student-Id: 23120056` |
| Nền tảng | Postman Agent, Newman |
| Test liên quan | TC-OC-005, TC-OC-303 (`HW06_API2_run_all.postman_collection.json`) |
| GitHub Issue | https://github.com/faker26052005-lgtm/SUT-EShop/issues/217 |
| Trạng thái | Open |

## Các bước tái hiện
1. `POST http://localhost:3000/api/register` body `{"name":"User A","email":"usera@eshop.test","password":"Password123!"}`, rồi `POST /api/login` cùng email/mật khẩu để lấy `token` của user A.
2. `POST /api/cart` bằng token user A, body `{"id":1,"name":"iPhone 15 Pro Max","price":30000000,"quantity":1}`; sau đó `POST /api/checkout`, body `{"total_amount":30000000,"shipping_address":"123 Test"}`. Ghi lại `orderId`.
3. `POST /api/login` bằng `admin@eshop.com` / `Admin123!`, rồi `PUT /api/admin/orders/{orderId}/status` body `{"status":"confirmed"}`, sau đó body `{"status":"shipping"}`.
4. Bằng token user A gửi `PUT /api/orders/{orderId}/cancel`.
5. `GET /api/orders/{orderId}` bằng token user A.

## Kết quả thực tế
Bước 4 trả 200; bước 5 cho thấy trạng thái đơn là `canceled`.

## Kết quả mong đợi (theo SRS)
Bước 4 trả 400 hoặc 403 kèm thông báo lỗi; đơn giữ nguyên trạng thái `shipping`.

## Nguyên nhân nghi ngờ
Hàm huỷ đơn có vẻ chỉ chặn khi đơn đã delivered hoặc canceled (TC-OC-007 và TC-OC-009 đạt), không chặn shipping. Chưa đọc mã nguồn để xác nhận.

## Bằng chứng
Cần chụp (đặt trong `bugs/screenshots/`):
- `BUG-OC-02-cancel-shipping-200.png`: response 200 khi user huỷ đơn shipping.
- `BUG-OC-02-order-canceled.png`: GET đơn sau đó cho `status: canceled`.
