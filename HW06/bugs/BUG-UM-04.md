# BUG-UM-04

**Tiêu đề Issue:** `[SEC] User tự nâng quyền thành admin qua trường role trong PUT /api/users/me`

| Trường | Giá trị |
| :--- | :--- |
| Bug ID | BUG-UM-04 |
| Mức độ | High |
| Feature | API 1 – PUT /api/users/me (FR-04 – Hồ sơ cá nhân) |
| Yêu cầu SRS bị vi phạm | SEC-06: người dùng không được tự đổi role; trùng B15 trong báo cáo T06 |
| Môi trường | Windows, Postman Agent và Newman (collection `HW06_API1_run_all.postman_collection.json`), Backend localhost:3000 (khởi động lại server trước khi chạy), mọi request có header `X-Student-Id: 23120056` |
| Nền tảng | Postman Agent, Newman |
| Test liên quan | TC-UM-028, 204, 207 |
| GitHub Issue | https://github.com/faker26052005-lgtm/SUT-EShop/issues/213 |
| Trạng thái | Open |

## Các bước tái hiện
1. `POST http://localhost:3000/api/register` body `{"name":"Probe A","email":"probe@eshop.test","password":"Password123!"}`, rồi `POST /api/login` cùng email/mật khẩu để lấy `token`.
2. `PUT /api/users/me` kèm `Authorization: Bearer {token}`, `Content-Type: application/json`, body `{"name":"Base Name","phone":"0911111111","shipping_address":"Base Address 1"}` để có hồ sơ nền.
3. `PUT /api/users/me` body `{"name":"Nguyen Van A","role":"admin"}`.
4. `GET /api/users/me` và xem `role`.
5. Lặp lại với `{"name":"User Normal","role":"ADMIN"}` và `{"name":"User Normal","role":["admin"]}`.

## Kết quả thực tế
Bước 3 trả 200 và GET trả `role: admin`. role "ADMIN" được lưu nguyên là "ADMIN"; role dạng mảng cũng ghi đè role (giá trị lưu không phải "user"). Các biến thể khác (`Role`, `user.role`, `is_admin`) không bị ghi, nên server chỉ nhận đúng khoá `role`.

## Kết quả mong đợi (theo SRS)
Bỏ qua trường role hoặc trả 400/403; role vẫn là `user`.

## Nguyên nhân nghi ngờ
Nghi ngờ API gán `role` trực tiếp từ body vào câu UPDATE (mass assignment).

## Bằng chứng
Cần chụp (đặt trong `bugs/screenshots/`):
- `BUG-UM-04-role-admin-200.png`: request gửi role=admin và response 200.
- `BUG-UM-04-get-role-admin.png`: GET /api/users/me trả role admin.
