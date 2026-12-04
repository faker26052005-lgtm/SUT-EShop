# Bước 0 – Intake: `POST /api/login` (Pool A)

- **API ID:** `login`
- **Endpoint:** `POST /api/login`
- **FR / SEC:** `FR-02`, `SEC-01`, `SEC-02`, `SEC-05`
- **Base URL:** `http://localhost:3000`
- **Student ID:** `23120138`
- **Trạng thái:** Đã duyệt Bước 0

## 1. Tài khoản Seed Thực Tế (`SRS §1`, L21–24)
- **Admin:** `admin@eshop.com` / `Admin123!`
- **User test:** `test@eshop.com` / `Test1234!`
- *Lưu ý:* `test@domain.com` / `Password123!` trong `specs/api_specification.md` §1.2 chỉ là **dữ liệu minh họa** cấu trúc payload, không phải tài khoản seed thực tế.

## 2. API Contract Summary

| Hạng mục | Chi tiết | Phân loại & Nguồn (`spec_ref`) |
| :--- | :--- | :--- |
| **Method & Path** | `POST /api/login` | API Contract — `api_specification.md` §1.2 (L24) |
| **Authentication** | Không yêu cầu JWT Token đầu vào (public login endpoint) | API Contract — `api_specification.md` §1.2 |
| **Authorization** | Mọi tài khoản đã đăng ký hợp lệ (`user`, `admin`) đều có quyền gọi | API Contract — `api_specification.md` §1.2, `SRS §1` |
| **Header 1 (Contract)** | `Content-Type: application/json` | API Contract — `api_specification.md` §1.2 (L25) |
| **Header 2 (Test Harness)** | `X-Student-Id: {{student_id}}` (`23120138`) — tiêm ở Collection Pre-request Script | **Test Harness HW06** — `GEMINI.md` §5 |
| **Body (JSON)** | `email` (`string`, bắt buộc), `password` (`string`, bắt buộc) | API Contract — `api_specification.md` §1.2 (L25–30), `SRS FR-02` (L40, L44) |
| **Response thành công** | `200 OK` — Trả về chuỗi JWT `token` và thông tin `user` *(schema chi tiết $\to$ `SPEC-UNCLEAR`)* | API Contract — `api_specification.md` §1.2 (L32), `SRS FR-02` (L43) |
| **Lỗi & Lockout** | Sai mật khẩu tăng bộ đếm **+1 đơn vị**; sai **≥ 3 lần liên tiếp** tạm khóa **30 giây**, trả lỗi phù hợp không lộ nguyên nhân | API Contract — `SRS FR-02` (L41–42) |

## 3. Phạm vi Xác minh Bảo mật (Security Verification Scope)
- **Password không xuất hiện trong response (`SEC-01`):** API black-box testing.
- **Password được hash khi lưu (`SEC-01`):** Database inspection / Code review.
- **Parameterized Query chống SQLi (`SEC-05`):** Code review kết hợp SQL Injection testing.
- **JWT hợp lệ & sử dụng được (`FR-02`, `SEC-02`):** API black-box testing (dùng token gọi endpoint cần auth).
- **Error response không lộ thông tin nhạy cảm (`FR-02`):** API black-box testing (đối chiếu message, không lộ stack trace/SQL error).

## 4. Danh sách `SPEC-UNCLEAR` (Cần kiểm chứng ở các bước sau)
### A. Input Validation
1. Email có phân biệt chữ hoa/thường và tự trim khoảng trắng đầu/cuối không.
2. `password` có giữ nguyên hay tự trim khoảng trắng đầu/cuối.
3. Hành vi và mã HTTP khi thiếu field, `null`, `""`, hoặc sai kiểu dữ liệu.
4. Phản hồi và mã HTTP khi gửi JSON malformed hoặc sai `Content-Type`.

### B. Lockout Mechanism
5. Phạm vi bộ đếm: theo `account`, `IP`, hay `session`.
6. Có reset counter về `0` khi đăng nhập thành công trước ngưỡng khóa (lần 1–2) không.
7. Cơ chế tự mở khóa và reset counter sau 30 giây.
8. Hành vi khi gửi **đúng** `password` trong thời gian đang bị khóa 30 giây.
9. Bộ đếm có tiếp tục tăng hoặc gia hạn 30 giây nếu nhận request trong lúc đang khóa không.

### C. Success Response & Error Codes
10. Tên trường chính xác chứa JWT (`token` hay tên khác).
11. Schema chi tiết của object `user`.
12. Có trả về trường nhạy cảm (`password`, `password_hash`, `salt`) không.
13. Cấu trúc `role` và JWT claims (`id`, `email`, `role`, `iat`, `exp`...).
14. Mã HTTP status cụ thể cho từng nhánh lỗi (`400`/`401`/`403`/`422`/`423`/`429`).
