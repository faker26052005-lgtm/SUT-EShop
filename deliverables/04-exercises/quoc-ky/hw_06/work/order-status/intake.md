# Bước 0 – Intake: `PUT /api/admin/orders/:id/status`

- **API ID:** `order-status` (Pool C)
- **Prefix ID:** `ORDER`
- **Method & Path:** `PUT /api/admin/orders/:id/status`
- **Student ID:** `23120138`
- **Base URL:** `http://localhost:3000`
- **FR & SEC liên quan:** `FR-18`, `FR-10`, `FR-12`, `SEC-02`, `SEC-03` *(kèm `SEC-05` cho tham số đầu vào)*
- **Test Basis:** `specs/api_specification.md` §6 (L171–173), §6.2 (L179–182); `specs/system_requirements_specification.md` (`FR-10` L141–162, `FR-12` L174–180, `FR-18` L218–222, `SEC-02` L279, `SEC-03` L280, `SEC-05` L282)

---

## 1. API Contract Summary (Theo đặc tả SUT)

### 1.1 Thông tin chung
| Hạng mục | Chi tiết | Nguồn Spec |
| :--- | :--- | :--- |
| **Method & Path** | `PUT /api/admin/orders/:id/status` | `api_specification.md` §6.2 (L181) |
| **Base URL** | `http://localhost:3000` | `api_specification.md` (L5), `SRS` §1 (L16) |
| **Authentication** | Bắt buộc: `Authorization: Bearer <token>` (JWT Token hợp lệ) | `api_specification.md` §6 (L173), `SRS` FR-12 (L178), SEC-02 (L279) |
| **Authorization (Role)** | Tài khoản phải có `role = 'admin'` trong Token (Admin mặc định: `admin@eshop.com` / `Admin123!`) | `api_specification.md` §6 (L173), `SRS` §1 (L23), FR-12 (L176–179), SEC-03 (L280) |

### 1.2 Tham số thuộc API Contract
| Tham số | Vị trí | Kiểu | Ràng buộc | Bắt buộc | Nguồn Spec |
| :--- | :--- | :--- | :--- | :---: | :--- |
| `Authorization` | Header | String | `Bearer <token>` (JWT hợp lệ, `role = 'admin'`) | Có | `api_specification.md` §6 (L173), `SRS` FR-12 |
| `id` | Path (`:id`) | `SPEC-UNCLEAR` | Mã định danh đơn hàng cần cập nhật | Có | `api_specification.md` §6.2 (L181) |
| `status` | Body (JSON) | String | Thuộc tập enum: `pending`, `confirmed`, `shipping`, `delivered`, `canceled` | Có | `api_specification.md` §6.2 (L182) |

### 1.3 Execution Requirement (Ngoài API Contract của SUT)
| Yêu cầu | Cấu hình | Nguồn quy định |
| :--- | :--- | :--- |
| **Header định danh sinh viên** | `X-Student-Id: {{student_id}}` (giá trị `23120138`) tiêm qua Collection Pre-request Script của Postman/Newman | `GEMINI.md` §1, §5; `SKILL.md` §0 (mục 7) |
| **Môi trường chạy** | Local SUT (`http://localhost:3000`), Newman + `newman-reporter-htmlextra` | `GEMINI.md` §1, §5 |

---

## 2. Phân biệt Validation: Status Enum vs. State Transition

| Lớp kiểm tra | Mục tiêu kiểm tra | Trường hợp hợp lệ | Trường hợp không hợp lệ (cần tách biệt) |
| :--- | :--- | :--- | :--- |
| **1. Status Enum Validation** | Giá trị `status` gửi lên có nằm trong tập trạng thái hợp lệ của hệ thống hay không (`api_specification.md` §6.2 L182) | Một trong 5 giá trị: `pending`, `confirmed`, `shipping`, `delivered`, `canceled` | Giá trị ngoài enum (ví dụ `"completed"`, `"unknown"`), chuỗi rỗng `""`, sai kiểu dữ liệu (`123`, `null`, `true`, `{}`), thiếu trường `status` |
| **2. State Transition Validation** | Cặp `(current_status → target_status)` có được phép chuyển đổi theo State Machine hay không (`SRS` FR-10 L143–162) | Theo sơ đồ FR-10:<br>- `pending` → `confirmed`<br>- `pending` → `canceled`<br>- `confirmed` → `shipping`<br>- `confirmed` → `canceled`<br>- `shipping` → `delivered` | `status` **thuộc enum hợp lệ** nhưng vi phạm State Machine:<br>- Nhảy bước (`pending` → `shipping`, `pending` → `delivered`)<br>- Ngược chiều (`confirmed` → `pending`, `shipping` → `confirmed`)<br>- Từ trạng thái kết thúc (`delivered` → bất kỳ; `canceled` → bất kỳ)<br>- *(Ambiguity cần xác minh riêng)*: `shipping` → `canceled` |

### Ghi chú tách bạch Quyền thao tác Admin vs. State Machine (`shipping` → `canceled`)
- **Quyền thao tác (`SRS` FR-10 L161):** *"Khi đơn hàng đã ở trạng thái `shipping`, User không được phép tự hủy — chỉ Admin mới có thể thao tác."* Chỉ xác nhận User bị chặn và Admin có quyền thao tác trên đơn đang `shipping`.
- **Chuyển đổi trên sơ đồ State Machine (`SRS` FR-10 L145–156):** Sơ đồ chỉ vẽ mũi tên `shipping` → `delivered` `[Admin hoàn tất]`, không có mũi tên `shipping` → `canceled`.
- **Kết luận:** Giữ nguyên `SPEC-UNCLEAR` cho cặp `shipping` → `canceled` bởi Admin; không tự suy diễn.

---

## 3. Request Metadata cần xác minh
1. `Content-Type` header (`application/json`, thiếu header, hoặc sai loại như `text/plain`).
2. Body rỗng (không gửi body hoặc `{}`).
3. JSON malformed (cú pháp JSON lỗi).
4. Body `null` hoặc không phải JSON object (mảng `[]`, chuỗi, số).
5. Thiếu trường `status` trong JSON object.

---

## 4. Danh sách `SPEC-UNCLEAR`
1. **HTTP Status Code & Response Schema thành công:** Đặc tả không ghi rõ mã HTTP trả về và cấu trúc JSON body khi cập nhật thành công.
2. **HTTP Status Code & Response Schema lỗi:** Đặc tả chỉ ghi *"trả về lỗi với thông báo phù hợp"* (`SRS` FR-10 L162), không quy định mã HTTP và cấu trúc JSON cho từng loại lỗi.
3. **Thứ tự kiểm tra Authentication, Authorization và Resource Existence:** Khi một request vi phạm đồng thời nhiều tầng, đặc tả không quy định tầng nào được ưu tiên kiểm tra và trả lỗi trước.
4. **Tính toàn vẹn dữ liệu khi request cập nhật thất bại:** Đặc tả không nêu rõ cam kết giữ nguyên trạng thái đơn hàng trong CSDL và không phát sinh side-effect khi validation/transition thất bại.
5. **Ambiguity `shipping` → `canceled`:** Không rõ Admin có được phép chuyển từ `shipping` sang `canceled` hay chỉ được chuyển `shipping` → `delivered`.
6. **Kiểu & ràng buộc của tham số `:id`:** Không nêu rõ kiểu dữ liệu hợp lệ, độ dài tối đa, và cách xử lý khi `:id` sai cú pháp (âm, `0`, chữ cái, ký tự đặc biệt).
7. **Cập nhật cùng trạng thái (Idempotency):** Không nêu rõ kết quả khi gửi `status` trùng với trạng thái hiện tại của đơn hàng.
8. **Chuẩn hóa chuỗi `status`:** Không nêu rõ có phân biệt chữ hoa/thường hay tự động cắt khoảng trắng đầu/cuối hay không.
9. **Xử lý Request Metadata:** Không nêu rõ phản hồi khi thiếu/sai `Content-Type`, body rỗng, JSON malformed, body `null`/không phải object, hoặc có trường thừa.

---

## 5. Phân loại thông tin tại Intake

| Phân loại | Nội dung |
| :--- | :--- |
| **Đã xác nhận (Confirmed from Spec)** | - Method & Path: `PUT /api/admin/orders/:id/status`<br>- Yêu cầu JWT hợp lệ (`Authorization: Bearer <token>`) và `role = 'admin'` (`FR-12`, `SEC-02`, `SEC-03`)<br>- Body mẫu chứa trường `status` (`api_specification.md` §6.2)<br>- 5 giá trị trạng thái: `pending`, `confirmed`, `shipping`, `delivered`, `canceled`<br>- Các chuyển đổi hợp lệ trên sơ đồ `FR-10`: `pending→confirmed`, `pending→canceled`, `confirmed→shipping`, `confirmed→canceled`, `shipping→delivered`<br>- `delivered` và `canceled` là trạng thái kết thúc<br>- User không được tự hủy đơn khi đang `shipping`<br>- Header `X-Student-Id: {{student_id}}` bắt buộc cho cấu hình thực thi (`GEMINI.md`) |
| **Suy ra / Giả định kiểm thử cần xác minh (Inferred)** | - `:id` nhiều khả năng là khóa chính số nguyên dương (tham chiếu tương tự các endpoint khác dùng SQLite autoincrement id trong `api_specification.md`) — *chỉ dùng làm giả định thiết kế test, không khẳng định là quy định của spec*<br>- Tài khoản admin mặc định `admin@eshop.com` / `Admin123!` và user `test@eshop.com` / `Test1234!` dùng để lấy JWT token khi kiểm thử (`SRS` §1) |
| **Chưa xác định (Unknown / `SPEC-UNCLEAR`)** | Toàn bộ 9 mục tại phần **Danh sách `SPEC-UNCLEAR`** ở mục 4. |
