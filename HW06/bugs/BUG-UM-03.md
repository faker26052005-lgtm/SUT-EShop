# BUG-UM-03

**Tiêu đề Issue:** `[FR-04] Cập nhật một phần ghi null vào các trường không gửi; body {} xoá hồ sơ`

| Trường | Giá trị |
| :--- | :--- |
| Bug ID | BUG-UM-03 |
| Mức độ | High |
| Feature | API 1 – PUT /api/users/me (FR-04 – Hồ sơ cá nhân) |
| Yêu cầu SRS bị vi phạm | FR-04: cập nhật hồ sơ không được làm mất các trường không gửi; trùng B16 trong báo cáo T06 |
| Môi trường | Windows, Postman Agent và Newman (collection `HW06_API1_run_all.postman_collection.json`), Backend localhost:3000 (khởi động lại server trước khi chạy), mọi request có header `X-Student-Id: 23120056` |
| Nền tảng | Postman Agent, Newman |
| Test liên quan | TC-UM-025, 026, 039 (và mọi case gửi thiếu trường: name/phone/shipping_address bị ghi null) |
| GitHub Issue | https://github.com/faker26052005-lgtm/SUT-EShop/issues/212 |
| Trạng thái | Open |

## Các bước tái hiện
1. `POST http://localhost:3000/api/register` body `{"name":"Probe A","email":"probe@eshop.test","password":"Password123!"}`, rồi `POST /api/login` cùng email/mật khẩu để lấy `token`.
2. `PUT /api/users/me` kèm `Authorization: Bearer {token}`, `Content-Type: application/json`, body `{"name":"Base Name","phone":"0911111111","shipping_address":"Base Address 1"}` để có hồ sơ nền.
3. `PUT /api/users/me` body `{"name":"Nguyen Van B"}` (chỉ name).
4. `GET /api/users/me` và xem `phone`, `shipping_address`.
5. Dựng lại hồ sơ nền như bước 2, rồi `PUT /api/users/me` body `{}`; `GET /api/users/me`.

## Kết quả thực tế
Bước 4: phone và shipping_address thành null. Bước 5: PUT {} trả 200 và name thành null. Gửi lại cùng request hai lần cho kết quả giống nhau (TC-UM-039 idempotent), nhưng shipping_address vẫn bị ghi null.

## Kết quả mong đợi (theo SRS)
Chỉ trường được gửi thay đổi, trường không gửi giữ nguyên. Body {} không đổi gì (hoặc 400).

## Nguyên nhân nghi ngờ
Nghi ngờ câu UPDATE ghi đủ ba cột và gán null cho trường không có trong body. Hệ quả: mọi case có body thiếu trường đều làm hồ sơ bị ghi null, nên nhiều assert 'hồ sơ không đổi' fail vì lỗi này chứ không phải lỗi của trường đang test (collection v2 đã tách assert theo từng trường để phân biệt).

## Bằng chứng
Cần chụp (đặt trong `bugs/screenshots/`):
- `BUG-UM-03-partial-null.png`: GET sau khi chỉ gửi name, phone và shipping_address là null.
- `BUG-UM-03-empty-body.png`: PUT {} trả 200 và name là null.
