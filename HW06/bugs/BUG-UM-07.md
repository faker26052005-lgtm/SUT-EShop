# BUG-UM-07

**Tiêu đề Issue:** `[SEC] Token của user đã bị xoá vẫn được chấp nhận, PUT /api/users/me trả 200`

| Trường | Giá trị |
| :--- | :--- |
| Bug ID | BUG-UM-07 |
| Mức độ | Medium |
| Feature | API 1 – PUT /api/users/me (FR-04 – Hồ sơ cá nhân) |
| Yêu cầu SRS bị vi phạm | Xác thực: [TỰ ĐIỀN số điều khoản SRS]; tài khoản đã xoá không được thực hiện nghiệp vụ. Cùng nguyên nhân BUG-OC-03 (API 2) |
| Môi trường | Windows, Postman Agent và Newman (collection `HW06_API1_run_all.postman_collection.json`), Backend localhost:3000 (khởi động lại server trước khi chạy), mọi request có header `X-Student-Id: 23120056` |
| Nền tảng | Postman Agent, Newman |
| Test liên quan | TC-UM-203 |
| GitHub Issue | https://github.com/faker26052005-lgtm/SUT-EShop/issues/226 |
| Trạng thái | Open |

## Các bước tái hiện
1. Tạo user phụ: `POST /api/register` body `{"name":"Probe B","email":"probeb@eshop.test","password":"Password123!"}` rồi `POST /api/login` lấy `token`.
2. Đăng nhập admin (`admin@eshop.com` / `Admin123!`) và `DELETE /api/admin/users/{id user phụ}`.
3. Dùng token cũ gửi `PUT /api/users/me` body `{"name":"Ghost User Update"}`.
4. `GET /api/admin/users` bằng token admin và tìm user phụ.

## Kết quả thực tế
Bước 3 trả 200 (báo cập nhật thành công). Bước 4: user không được tạo lại và không có bản ghi nào mang tên "Ghost User Update".

## Kết quả mong đợi (theo SRS)
401 hoặc 403 vì tài khoản đã bị xoá.

## Nguyên nhân nghi ngờ
JWT không có hạn và server không kiểm tra user trong token còn tồn tại. Ở API 1 hậu quả nhẹ hơn BUG-OC-03 (không thay đổi dữ liệu) nhưng phản hồi 200 là sai.

## Bằng chứng
Cần chụp (đặt trong `bugs/screenshots/`):
- `BUG-UM-07-deleted-token-200.png`: response 200 khi dùng token của user đã xoá.
