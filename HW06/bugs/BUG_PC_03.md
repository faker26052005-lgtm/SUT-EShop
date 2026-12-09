# BUG-PC-03

**Tiêu đề Issue:** `[FR-12] Thiếu kiểm tra ràng buộc và kiểu dữ liệu đầu vào trên POST /api/products (Chấp nhận giá âm, chuỗi rỗng, category_id không tồn tại và tự ép kiểu)`

| Trường | Giá trị |
| :--- | :--- |
| Bug ID | BUG-PC-03 |
| Mức độ | Medium |
| Feature | API 3 – POST /api/products (FR-12 – Quản lý sản phẩm: Thêm sản phẩm) |
| Yêu cầu SRS bị vi phạm | FR-12: Dữ liệu đầu vào phải được kiểm tra hợp lệ (tên sản phẩm không rỗng, giá phải là số hợp lệ không âm, `category_id` phải tồn tại và đúng kiểu số nguyên, các trường chuỗi không nhận object/mảng/số sai kiểu). |
| Môi trường | Windows, Postman Agent và Newman (collection `HW06_API3_run_all.postman_collection.json`), Backend localhost:3000 (khởi động lại server trước khi chạy), mọi request có header `X-Student-Id: 23120056` |
| Nền tảng | Postman Agent, Newman |
| Test liên quan | TC-PC-017, TC-PC-018, TC-PC-019, TC-PC-020, TC-PC-021, TC-PC-022, TC-PC-022b, TC-PC-022c, TC-PC-022d, TC-PC-026, TC-PC-027, TC-PC-028, TC-PC-029, TC-PC-030, TC-PC-031, TC-PC-032, TC-PC-032b, TC-PC-032c, TC-PC-038, TC-PC-038b, TC-PC-038c, TC-PC-038d, TC-PC-045, TC-PC-045b, TC-PC-045c, TC-PC-045d, TC-PC-046, TC-PC-047, TC-PC-048, TC-PC-049, TC-PC-050, TC-PC-051, TC-PC-052, TC-PC-053, TC-PC-054, TC-PC-054b, TC-PC-054c, TC-PC-209, TC-PC-217, TC-PC-305, TC-PC-307 |
| GitHub Issue | https://github.com/faker26052005-lgtm/SUT-EShop/issues/222 |
| Trạng thái | Open |

## Các bước tái hiện
1. Đăng nhập tài khoản admin (`admin@eshop.com` / `Admin123!`) để lấy `token`.
2. Gửi `POST http://localhost:3000/api/products` (kèm `Authorization: Bearer {token}` và `X-Student-Id: 23120056`) lần lượt với các payload không hợp lệ:
   - **Tên sản phẩm (`name`) sai:** chuỗi rỗng `""`, toàn dấu cách `"   "`, `null`, kiểu số `12345`, boolean `true`, object `{}` hoặc mảng `[]` (`TC-PC-017`..`022d`, `TC-PC-305`).
   - **Giá (`price`) sai:** số âm `-50000`, chuỗi chữ `"abc"`, object/mảng, hoặc biên không hợp lệ (`TC-PC-026`..`032c`, `TC-PC-307`).
   - **Mô tả (`description`) & ảnh (`imageUrl`) sai kiểu:** truyền kiểu số (`123456`, `9999`), boolean, object hoặc mảng (`TC-PC-038`..`038d`, `TC-PC-045`..`045d`, `TC-PC-209`).
   - **Danh mục (`category_id`) sai:** ID không tồn tại (`99999`), số âm, `0`, kiểu chuỗi `"1"`, `null`, object/mảng (`TC-PC-046`..`054c`, `TC-PC-217`).
3. Gọi `GET /api/products/:id` để kiểm tra dữ liệu đã lưu.

## Kết quả thực tế
Tất cả 41 test case trên đều trả về `200 OK` và tạo bản ghi mới trong database (`expected [ 400, 422 ] to include 200`). Ngoài ra, các giá trị sai kiểu bị server tự động ép kiểu ngầm (ví dụ: `name: 12345` lưu thành `"12345"`, `description: 123456` lưu thành `"123456"`, `imageUrl: 9999` lưu thành `"9999"`, `category_id: "1"` lưu thành `1`).

## Kết quả mong đợi (theo SRS)
API phải kiểm tra chặt chẽ kiểu dữ liệu và ràng buộc nghiệp vụ trước khi lưu, từ chối các payload không hợp lệ với mã `400 Bad Request` (hoặc `422`) kèm thông báo lỗi rõ ràng, không tạo bản ghi rác trong database.

## Nguyên nhân nghi ngờ
Handler `POST /api/products` không sử dụng thư viện/hàm validate schema đầu vào, chỉ kiểm tra sơ sài hoặc truyền thẳng các trường vào câu lệnh `INSERT` của SQLite (khiến SQLite tự động ép kiểu dữ liệu theo affinity của cột).

## Bằng chứng
Cần chụp (đặt trong `bugs/screenshots/`):
- `BUG-PC-03-invalid-payload-200.png`: request `POST /api/products` gửi `price` âm hoặc `category_id` không tồn tại nhưng nhận `200 OK`.
- `BUG-PC-03-newman-failed.png`: báo cáo Newman danh sách các case validation `TC-PC-017..054c`, `209`, `217`, `305`, `307` fail.