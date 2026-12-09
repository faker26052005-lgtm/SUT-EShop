# BUG-UM-08

**Tiêu đề Issue:** `[SEC] GET /api/users/me trả trường password và login_attempts`

| Trường | Giá trị |
| :--- | :--- |
| Bug ID | BUG-UM-08 |
| Mức độ | High |
| Feature | GET /api/users/me (phát hiện khi test API 1 – PUT /api/users/me) |
| Yêu cầu SRS bị vi phạm | SEC: không trả dữ liệu nhạy cảm (password, password_hash, reset_token, salt, login_attempts, locked_until); trùng B2 trong báo cáo T06 |
| Môi trường | Windows, Postman Agent và Newman (collection `HW06_API1_run_all.postman_collection.json`), Backend localhost:3000 (khởi động lại server trước khi chạy), mọi request có header `X-Student-Id: 23120056` |
| Nền tảng | Postman Agent, Newman |
| Test liên quan | TC-UM-304a, 304b |
| GitHub Issue | https://github.com/faker26052005-lgtm/SUT-EShop/issues/215 |
| Trạng thái | Open |

## Các bước tái hiện
1. `POST http://localhost:3000/api/register` body `{"name":"Probe A","email":"probe@eshop.test","password":"Password123!"}`, rồi `POST /api/login` cùng email/mật khẩu để lấy `token`.
2. `PUT /api/users/me` kèm `Authorization: Bearer {token}`, `Content-Type: application/json`, body `{"name":"Base Name","phone":"0911111111","shipping_address":"Base Address 1"}` để có hồ sơ nền.
3. `GET /api/users/me` kèm `Authorization: Bearer {token}` và xem toàn bộ body.

## Kết quả thực tế
Body có trường `password` và `login_attempts`. (Response của PUT /api/users/me không chứa trường nhạy cảm, TC-UM-302 đạt.)

## Kết quả mong đợi (theo SRS)
Body không có password, password_hash, reset_token, resetToken, salt, login_attempts, locked_until.

## Nguyên nhân nghi ngờ
Nghi ngờ API trả nguyên hàng của bảng users. Lỗi thuộc GET /api/users/me, ghi nhận khi dùng GET làm bước xác nhận cho API 1.

## Bằng chứng
Cần chụp (đặt trong `bugs/screenshots/`):
- `BUG-UM-08-get-me-password.png`: response GET /api/users/me chứa trường password.
