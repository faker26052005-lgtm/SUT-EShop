# BUG-UM-06

**Tiêu đề Issue:** `[API] PUT /api/users/me với Content-Type text/plain trả 500`

| Trường | Giá trị |
| :--- | :--- |
| Bug ID | BUG-UM-06 |
| Mức độ | Medium |
| Feature | API 1 – PUT /api/users/me (FR-04 – Hồ sơ cá nhân) |
| Yêu cầu SRS bị vi phạm | RFC 9110 §15.5.16 (415 Unsupported Media Type); lỗi đầu vào phải trả 4xx, không được 500 |
| Môi trường | Windows, Postman Agent và Newman (collection `HW06_API1_run_all.postman_collection.json`), Backend localhost:3000 (khởi động lại server trước khi chạy), mọi request có header `X-Student-Id: 23120056` |
| Nền tảng | Postman Agent, Newman |
| Test liên quan | TC-UM-036 (case Extend tự viết, Gemini bỏ sót) |
| GitHub Issue | https://github.com/faker26052005-lgtm/SUT-EShop/issues/214 |
| Trạng thái | Open |

## Các bước tái hiện
1. `POST http://localhost:3000/api/register` body `{"name":"Probe A","email":"probe@eshop.test","password":"Password123!"}`, rồi `POST /api/login` cùng email/mật khẩu để lấy `token`.
2. `PUT /api/users/me` kèm `Authorization: Bearer {token}`, `Content-Type: application/json`, body `{"name":"Base Name","phone":"0911111111","shipping_address":"Base Address 1"}` để có hồ sơ nền.
3. Gửi `PUT /api/users/me` kèm `Authorization: Bearer {token}`, `Content-Type: text/plain`, body `{"name":"New Name"}`.
4. `GET /api/users/me` kiểm tra hồ sơ.

## Kết quả thực tế
Bước 3 trả 500; hồ sơ không đổi.

## Kết quả mong đợi (theo SRS)
400 hoặc 415.

## Nguyên nhân nghi ngờ
Nghi ngờ khi Content-Type không phải JSON thì body không được parse và mã đọc thuộc tính của `req.body` gây lỗi chưa được bắt. JSON sai cú pháp (TC-UM-027) thì trả 400 đúng.

## Bằng chứng
Cần chụp (đặt trong `bugs/screenshots/`):
- `BUG-UM-06-text-plain-500.png`: request text/plain và response 500.
