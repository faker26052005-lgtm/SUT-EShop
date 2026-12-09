# BUG-UM-01

**Tiêu đề Issue:** `[FR-04] PUT /api/users/me không kiểm tra số điện thoại, mọi giá trị sai đều trả 200`

| Trường | Giá trị |
| :--- | :--- |
| Bug ID | BUG-UM-01 |
| Mức độ | High |
| Feature | API 1 – PUT /api/users/me (FR-04 – Hồ sơ cá nhân) |
| Yêu cầu SRS bị vi phạm | FR-04: số điện thoại bắt đầu bằng 0 và có 10–11 chữ số; giá trị khác phải bị từ chối (400); trùng B30 trong báo cáo T06 |
| Môi trường | Windows, Postman Agent và Newman (collection `HW06_API1_run_all.postman_collection.json`), Backend localhost:3000 (khởi động lại server trước khi chạy), mọi request có header `X-Student-Id: 23120056` |
| Nền tảng | Postman Agent, Newman |
| Test liên quan | TC-UM-007, 008, 009, 010, 011a, 011b, 015a, 015b, 015c, 015d, 041, 042, 213, 305 |
| GitHub Issue | https://github.com/faker26052005-lgtm/SUT-EShop/issues/210 |
| Trạng thái | Open |

## Các bước tái hiện
1. `POST http://localhost:3000/api/register` body `{"name":"Probe A","email":"probe@eshop.test","password":"Password123!"}`, rồi `POST /api/login` cùng email/mật khẩu để lấy `token`.
2. `PUT /api/users/me` kèm `Authorization: Bearer {token}`, `Content-Type: application/json`, body `{"name":"Base Name","phone":"0911111111","shipping_address":"Base Address 1"}` để có hồ sơ nền.
3. Lần lượt gửi `PUT /api/users/me` với body: `{"phone":"091234567"}` (9 số), `{"phone":"091234567890"}` (12 số), `{"phone":"1912345678"}` (không bắt đầu 0), `{"phone":"+84912345678"}`, `{"phone":"0912345abc"}`, `{"phone":"091-234-5678"}`, `{"phone":912345678}`, `{"phone":true}`, `{"phone":["0912345678"]}`, `{"phone":{"a":"0912345678"}}`, `{"phone":"０９１２３４５６７８"}`, `{"phone":"0912345678' OR 1=1--"}`, `{"phone":"123"}`.
4. Gửi `{"name":"Ten Hop Le Atomic","phone":"abc"}` rồi `GET /api/users/me`.

## Kết quả thực tế
Cả 14 trường hợp trả 200 thay vì 400 và giá trị sai được lưu nguyên (ví dụ GET trả phone "091234567", "+84912345678", "0912345abc", "091-234-5678", "1", "[object Object]", "０９１２３４５６７８", "123", "0912345678' OR 1=1--"). Ở TC-UM-041, name hợp lệ cùng phone "abc" vẫn được lưu (name đổi thành "Ten Hop Le Atomic"), vi phạm tính nguyên tử.

## Kết quả mong đợi (theo SRS)
400 và hồ sơ không đổi cho mọi giá trị phone không hợp lệ (sai độ dài, không bắt đầu 0, có chữ cái/ký tự đặc biệt, sai kiểu dữ liệu, chữ số full-width).

## Nguyên nhân nghi ngờ
Nghi ngờ API không có bước kiểm tra phone (cùng nguyên nhân B30: phone "9999" được chấp nhận). Chưa đọc mã nguồn để xác nhận. Payload SQL trong phone chỉ được lưu như chuỗi (không thấy lỗi SQL).

## Bằng chứng
Cần chụp (đặt trong `bugs/screenshots/`):
- `BUG-UM-01-phone-9digits-200.png`: request phone 9 số và response 200.
- `BUG-UM-01-newman-failed.png`: báo cáo Newman các case TC-UM-007 đến 015d fail (`expected [ 400 ] to include 200`).
