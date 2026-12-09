# BUG-UM-02

**Tiêu đề Issue:** `[FR-04] Chuỗi rỗng, khoảng trắng và null ghi đè name, phone, shipping_address; phone không được trim`

| Trường | Giá trị |
| :--- | :--- |
| Bug ID | BUG-UM-02 |
| Mức độ | Medium |
| Feature | API 1 – PUT /api/users/me (FR-04 – Hồ sơ cá nhân) |
| Yêu cầu SRS bị vi phạm | FR-04: hồ sơ phải giữ dữ liệu hợp lệ; giá trị rỗng/khoảng trắng không được ghi đè (từ chối 400 hoặc giữ nguyên); phone phải được trim/chuẩn hoá |
| Môi trường | Windows, Postman Agent và Newman (collection `HW06_API1_run_all.postman_collection.json`), Backend localhost:3000 (khởi động lại server trước khi chạy), mọi request có header `X-Student-Id: 23120056` |
| Nền tảng | Postman Agent, Newman |
| Test liên quan | TC-UM-012a, 012b, 013a, 013b, 014, 019a, 019b, 019c, 023a, 023b, 023c |
| GitHub Issue | https://github.com/faker26052005-lgtm/SUT-EShop/issues/211 |
| Trạng thái | Open |

## Các bước tái hiện
1. `POST http://localhost:3000/api/register` body `{"name":"Probe A","email":"probe@eshop.test","password":"Password123!"}`, rồi `POST /api/login` cùng email/mật khẩu để lấy `token`.
2. `PUT /api/users/me` kèm `Authorization: Bearer {token}`, `Content-Type: application/json`, body `{"name":"Base Name","phone":"0911111111","shipping_address":"Base Address 1"}` để có hồ sơ nền.
3. Lần lượt gửi `PUT /api/users/me` với: `{"phone":""}`, `{"phone":"   "}`, `{"phone":null}`, `{"name":""}`, `{"name":"   "}`, `{"name":null}`, `{"shipping_address":""}`, `{"shipping_address":"   "}`, `{"shipping_address":null}`, `{"phone":"0912 345 678"}`, `{"phone":" 0912345678 "}`.
4. Sau mỗi lần `GET /api/users/me` và so sánh trường vừa gửi với hồ sơ nền (dựng lại hồ sơ nền bằng PUT ở bước 2 trước mỗi lần).

## Kết quả thực tế
Mọi request trả 200. Trường được gửi bị ghi thành "", "   " hoặc null. Phone "0912 345 678" và " 0912345678 " được lưu nguyên, không chuẩn hoá hay trim.

## Kết quả mong đợi (theo SRS)
Từ chối 400 hoặc giữ nguyên giá trị cũ; phone có khoảng trắng phải được trim/chuẩn hoá thành 0912345678 trước khi lưu.

## Nguyên nhân nghi ngờ
Nghi ngờ API ghi trực tiếp giá trị nhận được vào CSDL, không kiểm tra rỗng/null và không trim. Cùng gốc với BUG-UM-01 (thiếu validation đầu vào).

## Bằng chứng
Cần chụp (đặt trong `bugs/screenshots/`):
- `BUG-UM-02-empty-name-200.png`: request name rỗng và GET trả name rỗng.
- `BUG-UM-02-phone-spaces.png`: GET trả phone còn khoảng trắng.
