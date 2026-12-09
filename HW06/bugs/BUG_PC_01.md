# BUG-PC-01

**Tiêu đề Issue:** `[FR-12] API POST /api/products không kiểm tra xác thực và phân quyền (User thường hoặc không có token vẫn tạo được sản phẩm)`

| Trường | Giá trị |
| :--- | :--- |
| Bug ID | BUG-PC-01 |
| Mức độ | High |
| Feature | API 3 – POST /api/products (FR-12 – Quản lý sản phẩm: Thêm sản phẩm) |
| Yêu cầu SRS bị vi phạm | FR-12: Chỉ tài khoản có quyền `admin` mới được phép thêm sản phẩm mới; các request thiếu token, token sai/hết hạn hoặc role `user` thường phải bị từ chối với mã `401` hoặc `403`. |
| Môi trường | Windows, Postman Agent và Newman (collection `HW06_API3_run_all.postman_collection.json`), Backend localhost:3000 (khởi động lại server trước khi chạy), mọi request có header `X-Student-Id: 23120056` |
| Nền tảng | Postman Agent, Newman |
| Test liên quan | TC-PC-001, TC-PC-002, TC-PC-003, TC-PC-004, TC-PC-005, TC-PC-203, TC-PC-204, TC-PC-205, TC-PC-306 (`HW06_API3_run_all.postman_collection.json`) |
| GitHub Issue | https://github.com/faker26052005-lgtm/SUT-EShop/issues/220 |
| Trạng thái | Open |

## Các bước tái hiện
1. Chuẩn bị payload tạo sản phẩm hợp lệ: `{"name":"Test Unauthorized Product","price":150000,"category_id":1}`.
2. Gửi `POST http://localhost:3000/api/products` kèm header `X-Student-Id: 23120056` và **không gửi** header `Authorization` (`TC-PC-001` / `TC-PC-306`).
3. Lặp lại bước 2 với các trường hợp token không hợp lệ:
   - Token của tài khoản `user` thường (`TC-PC-002`).
   - Header `Authorization` rỗng hoặc sai định dạng (`TC-PC-003`).
   - Token sai chữ ký / bị chỉnh sửa (`TC-PC-004`).
   - Token đã hết hạn (`TC-PC-005`).
   - Token của user đã bị admin xoá (`TC-PC-203`).
   - Token giả mạo với `alg: none` hoặc chữ ký rỗng (`TC-PC-204`, `TC-PC-205`).
4. Gọi `GET http://localhost:3000/api/products` để kiểm tra danh sách sản phẩm.

## Kết quả thực tế
Tất cả 9 trường hợp trên đều trả về mã `200 OK` kèm `id` sản phẩm mới; số lượng sản phẩm trong hệ thống tăng thêm 1 sau mỗi request (`AssertionError: expected [ 401, 403 ] to include 200`).

## Kết quả mong đợi (theo SRS)
Hệ thống phải chặn toàn bộ request không có token hợp lệ hoặc không thuộc quyền `admin`, trả về mã `401 Unauthorized` hoặc `403 Forbidden` (định dạng JSON có `message`/`error`) và không tạo thêm sản phẩm trong cơ sở dữ liệu.

## Nguyên nhân nghi ngờ
Endpoint `POST /api/products` chưa gắn middleware xác thực JWT (`authenticateToken`) và kiểm tra vai trò (`requireAdmin`).

## Bằng chứng
Cần chụp (đặt trong `bugs/screenshots/`):
- `BUG-PC-01-no-token-200.png`: request `POST /api/products` không có header `Authorization` nhưng nhận response `200 OK` kèm sản phẩm mới tạo.
- `BUG-PC-01-newman-failed.png`: báo cáo Newman các case `TC-PC-001..005`, `203..205`, `306` fail (`expected [ 401, 403 ] to include 200`).