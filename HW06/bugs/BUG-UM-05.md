# BUG-UM-05

**Tiêu đề Issue:** `[FR-04] name và shipping_address sai kiểu dữ liệu (số, boolean, mảng, object) bị ép kiểu và lưu thành chuỗi`

| Trường | Giá trị |
| :--- | :--- |
| Bug ID | BUG-UM-05 |
| Mức độ | Medium |
| Feature | API 1 – PUT /api/users/me (FR-04 – Hồ sơ cá nhân) |
| Yêu cầu SRS bị vi phạm | Kiểm tra kiểu dữ liệu đầu vào; name và shipping_address phải là chuỗi |
| Môi trường | Windows, Postman Agent và Newman (collection `HW06_API1_run_all.postman_collection.json`), Backend localhost:3000 (khởi động lại server trước khi chạy), mọi request có header `X-Student-Id: 23120056` |
| Nền tảng | Postman Agent, Newman |
| Test liên quan | TC-UM-102, 103, 104, 105 (name), TC-UM-106, 107, 108, 109 (shipping_address) |
| GitHub Issue | https://github.com/faker26052005-lgtm/SUT-EShop/issues/225 |
| Trạng thái | Open |

## Các bước tái hiện
1. `POST http://localhost:3000/api/register` body `{"name":"Probe A","email":"probe@eshop.test","password":"Password123!"}`, rồi `POST /api/login` cùng email/mật khẩu để lấy `token`.
2. `PUT /api/users/me` kèm `Authorization: Bearer {token}`, `Content-Type: application/json`, body `{"name":"Base Name","phone":"0911111111","shipping_address":"Base Address 1"}` để có hồ sơ nền.
3. Gửi `PUT /api/users/me` lần lượt với `{"name":123456}`, `{"name":true}`, `{"name":["Nguyen","Van","A"]}`, `{"name":{"first":"Van","last":"Nguyen"}}`, `{"shipping_address":99999}`, `{"shipping_address":false}`, `{"shipping_address":["123 Le Loi","Quan 1"]}`, `{"shipping_address":{"street":"Le Loi","city":"HCM"}}`.
4. Sau mỗi lần `GET /api/users/me` xem `name` và `shipping_address`.

## Kết quả thực tế
Trả 200. name được lưu thành "123456", "1", "[object Object]", "[object Object]". shipping_address được lưu thành "99999", "0" (từ `false`), "[object Object]", "[object Object]".

## Kết quả mong đợi (theo SRS)
400 hoặc giữ nguyên name cũ.

## Nguyên nhân nghi ngờ
Nghi ngờ giá trị được truyền thẳng xuống CSDL, driver tự ép kiểu. Cả name và shipping_address đều bị ép kiểu. Trong các case này name và phone còn bị ghi null do BUG-UM-03.

## Bằng chứng
Cần chụp (đặt trong `bugs/screenshots/`):
- `BUG-UM-05-name-number.png`: request name số và GET trả "123456".
- `BUG-UM-05-address-number.png`: request shipping_address số 99999 và GET trả "99999".
