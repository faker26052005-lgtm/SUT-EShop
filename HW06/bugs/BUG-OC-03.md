# BUG-OC-03

**Tiêu đề Issue:** `[SEC] Token của user đã bị xoá vẫn huỷ được đơn hàng`

| Trường | Giá trị |
| :--- | :--- |
| Bug ID | BUG-OC-03 |
| Mức độ | High |
| Feature | API 2 – PUT /api/orders/:id/cancel (FR-10 – Huỷ đơn hàng) |
| Yêu cầu SRS bị vi phạm | Kiểm soát truy cập và xác thực JWT: [TỰ ĐIỀN số điều khoản SRS]; tài khoản đã bị xoá không được thực hiện nghiệp vụ |
| Môi trường | Windows, Postman Agent và Newman (collection `HW06_API2_run_all.postman_collection.json`), Backend localhost:3000 (khởi động lại server trước khi chạy), mọi request có header `X-Student-Id: 23120056` |
| Nền tảng | Postman Agent, Newman |
| Test liên quan | TC-OC-208 (`HW06_API2_run_all.postman_collection.json`) |
| GitHub Issue | https://github.com/faker26052005-lgtm/SUT-EShop/issues/227 |
| Trạng thái | Open |

## Các bước tái hiện
1. Đăng ký user phụ `POST /api/register` body `{"name":"Del User","email":"del@eshop.test","password":"Password123!"}`, đăng nhập `POST /api/login` và lưu `token`.
2. Bằng token đó `POST /api/cart` (body `{"id":1,"name":"iPhone 15 Pro Max","price":30000000,"quantity":1}`) và `POST /api/checkout` (body `{"total_amount":30000000,"shipping_address":"123 Test"}`). Ghi lại `orderId`.
3. Đăng nhập admin (`admin@eshop.com` / `Admin123!`) và `DELETE /api/admin/users/{id user phụ}` (id lấy từ phản hồi đăng ký).
4. Dùng token cũ của user phụ gửi `PUT /api/orders/{orderId}/cancel`.
5. `GET /api/admin/orders` bằng token admin để xem trạng thái đơn.

## Kết quả thực tế
Bước 4 trả 200; bước 5 cho thấy đơn có `status: canceled`.

## Kết quả mong đợi (theo SRS)
Bước 4 trả 401 hoặc 403; đơn giữ nguyên `pending`.

## Nguyên nhân nghi ngờ
JWT ký bằng khoá cố định, không có claim `exp` (theo báo cáo T06), và server không kiểm tra user trong token còn tồn tại trong CSDL.

## Bằng chứng
Cần chụp (đặt trong `bugs/screenshots/`):
- `BUG-OC-03-deleted-token-200.png`: response 200 khi dùng token của user đã xoá.
- `BUG-OC-03-admin-orders.png`: đơn trong GET /api/admin/orders có status canceled.
