# BUG-OC-06

**Tiêu đề Issue:** `[FR-10] Đơn đã huỷ vẫn bị admin chuyển sang shipping (huỷ và chuyển shipping cùng trả 200)`

| Trường | Giá trị |
| :--- | :--- |
| Bug ID | BUG-OC-06 |
| Mức độ | High |
| Feature | API 2 – PUT /api/orders/:id/cancel (FR-10 – Huỷ đơn hàng) |
| Yêu cầu SRS bị vi phạm | FR-10: canceled là trạng thái kết thúc, không chuyển tiếp; liên quan lỗi B22 trong báo cáo T06 |
| Môi trường | Windows, Postman Agent và Newman (collection `HW06_API2_run_all.postman_collection.json`), Backend localhost:3000 (khởi động lại server trước khi chạy), mọi request có header `X-Student-Id: 23120056` |
| Nền tảng | Postman Agent, Newman |
| Test liên quan | TC-OC-036 (case Extend tự viết; `HW06_API2_run_all.postman_collection.json`) |
| GitHub Issue | https://github.com/faker26052005-lgtm/SUT-EShop/issues/219 |
| Trạng thái | Open |

## Các bước tái hiện
1. `POST http://localhost:3000/api/register` body `{"name":"User A","email":"usera@eshop.test","password":"Password123!"}`, rồi `POST /api/login` cùng email/mật khẩu để lấy `token` của user A.
2. `POST /api/cart` bằng token user A, body `{"id":1,"name":"iPhone 15 Pro Max","price":30000000,"quantity":1}`; sau đó `POST /api/checkout`, body `{"total_amount":30000000,"shipping_address":"123 Test"}`. Ghi lại `orderId`.
3. Đăng nhập admin (`admin@eshop.com` / `Admin123!`) và `PUT /api/admin/orders/{orderId}/status` body `{"status":"confirmed"}`.
4. Gửi gần như đồng thời: (a) bằng token user A `PUT /api/orders/{orderId}/cancel`; (b) bằng token admin `PUT /api/admin/orders/{orderId}/status` body `{"status":"shipping"}`. (Collection thực hiện bằng `pm.sendRequest`, lặp 20 đơn.)
5. `GET /api/orders/{orderId}` bằng token user A.
6. Đối chứng tuần tự trên một đơn confirmed mới: user huỷ (200), rồi sau đó admin `PUT .../status` body `{"status":"shipping"}` trên đơn đã canceled; ghi lại mã trả về.

## Kết quả thực tế
Ở 16/20 lượt cả hai request cùng trả 200. 15 lượt trạng thái cuối là `shipping` (đơn đã huỷ vẫn được chuyển shipping), 1 lượt trạng thái cuối là `canceled` (shipping rồi huỷ, liên quan BUG-OC-02).

## Kết quả mong đợi (theo SRS)
Chỉ một request thành công, request kia bị 400/403/409/422; trạng thái cuối khớp request thắng. Đơn đã canceled không thể chuyển sang shipping.

## Nguyên nhân nghi ngờ
Nghi ngờ quy tắc chuyển trạng thái của API admin cho phép canceled sang shipping, nên đây có thể không phải race thật. Bước 6 sẽ xác nhận: nếu admin nhận 200 trên đơn đã canceled thì đây là lỗi quy tắc chuyển trạng thái (cùng họ B22); nếu nhận 400 thì mới là race condition.

## Bằng chứng
Cần chụp (đặt trong `bugs/screenshots/`):
- `BUG-OC-06-race-newman.png`: kết quả TC-OC-036 trên Newman với danh sách vi phạm.
- `BUG-OC-06-sequential-probe.png`: kết quả bước 6 (đối chứng tuần tự).
