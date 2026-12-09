# BUG-PC-04

**Tiêu đề Issue:** `[FR-12] Kiểu dữ liệu trường price trả về không nhất quán (trả về string thay vì number khi ID sản phẩm là số chẵn)`

| Trường | Giá trị |
| :--- | :--- |
| Bug ID | BUG-PC-04 |
| Mức độ | Low |
| Feature | API 3 – POST /api/products & GET /api/products/:id (FR-12 – Quản lý sản phẩm) |
| Yêu cầu SRS bị vi phạm | FR-12 & Quy ước Schema JSON: Trường `price` của sản phẩm phải nhất quán là kiểu số (`number`) ở mọi phản hồi API. |
| Môi trường | Windows, Postman Agent và Newman (collection `HW06_API3_run_all.postman_collection.json`), Backend localhost:3000 (khởi động lại server trước khi chạy), mọi request có header `X-Student-Id: 23120056` |
| Nền tảng | Postman Agent, Newman |
| Test liên quan | TC-PC-303 (`HW06_API3_run_all.postman_collection.json`) |
| GitHub Issue | https://github.com/faker26052005-lgtm/SUT-EShop/issues/223 |
| Trạng thái | Open |

## Các bước tái hiện
1. Đăng nhập tài khoản admin (`admin@eshop.com` / `Admin123!`) để lấy `token`.
2. Gửi `POST http://localhost:3000/api/products` (kèm `Authorization: Bearer {token}` và `X-Student-Id: 23120056`) với body hợp lệ: `{"name":"Schema Price Test","price":150000,"category_id":1}` sao cho sản phẩm mới sinh ra có `id` là số chẵn.
3. Gửi `GET http://localhost:3000/api/products/{id}` với `id` vừa nhận được.
4. Kiểm tra kiểu dữ liệu của trường `price` trong JSON response.

## Kết quả thực tế
Response trả về `"price": "150000"` ở dạng chuỗi (`string`) thay vì số `150000` (`AssertionError: price thực tế: "150000" (string): expected '150000' to be a number`).

## Kết quả mong đợi (theo SRS)
Trường `price` trong phản hồi JSON luôn phải là kiểu `number` (`150000`), bất kể `id` của sản phẩm là số chẵn hay số lẻ.

## Nguyên nhân nghi ngờ
Trong mã nguồn backend (`server.js:168`), có logic xử lý `if (row.id % 2 === 0) row.price = row.price.toString();` làm biến đổi kiểu dữ liệu của `price` từ `number` sang `string` đối với các bản ghi có ID chẵn.

## Bằng chứng
Cần chụp (đặt trong `bugs/screenshots/`):
- `BUG-PC-04-price-string-response.png`: response JSON của `GET /api/products/:id` hiển thị `"price": "150000"` có dấu ngoặc kép.
- `BUG-PC-04-newman-failed.png`: báo cáo Newman case `TC-PC-303` fail (`expected '150000' to be a number`).