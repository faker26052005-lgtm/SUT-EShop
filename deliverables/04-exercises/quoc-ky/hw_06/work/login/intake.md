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

## 4. Danh sách `SPEC-UNCLEAR` (Đã kiểm chứng trên SUT ở Bước 3.2)
### A. Input Validation (Đã chốt qua SUT probe `http://localhost:3000/api/login`)
1. **Email case-sensitivity & trim:** `TEST@ESHOP.COM` và `" test@eshop.com "` đều trả `401` `{"error":"Invalid email or password"}` $\to$ SUT phân biệt hoa/thường và **không tự trim** email.
2. **`password` trim:** `" Test1234! "` trả `401` $\to$ SUT **không tự trim** password (và tính là 1 lần sai).
3. **Thiếu field / `null` / `""` / sai kiểu dữ liệu:** Đều trả `401` `{"error":"Invalid email or password"}` (`Content-Type: application/json`).
4. **JSON malformed & sai `Content-Type`:**
   - Malformed JSON: SUT trả `400` nhưng `Content-Type: text/html` kèm stack trace `SyntaxError` (**nghi vấn Bug**).
   - `Content-Type: text/plain`: SUT trả `500` (`text/html`) kèm `TypeError: Cannot destructure property 'email' of 'req.body'` (**nghi vấn Bug**).

### B. Lockout Mechanism
5. **Phạm vi bộ đếm:** Khóa theo **account** (`test@eshop.com` bị khóa `403` trong khi `admin@eshop.com` vẫn đăng nhập `200 OK`).
6. **Reset counter trước ngưỡng & sau 30s:** Cần xác minh thêm trong chuỗi Newman execution (sau khi đợi hết cửa sổ 30s).
7. **Gửi đúng password khi đang khóa:** Trả `403` `{"error":"Tài khoản đã bị khóa. Vui lòng thử lại sau."}` (vẫn bị từ chối).

### C. Success Response & Error Codes
8. **Tên trường JWT & cấu trúc `user`:** Response `200` gồm `message`, `token`, `user` (`id`, `name`, `email`, `password` [**nghi vấn Bug SEC-01 lộ plaintext**], `role`, `login_attempts`, `locked_until`, `reset_token`, `shipping_address`, `phone`).
9. **JWT claims & integrity:** Payload có `id`, `role`, `iat`; sửa signature rồi gọi `GET /api/users/me` trả `403` `{"error":"Forbidden"}`.
10. **Mã HTTP lỗi:** `401` cho sai thông tin/validation, `403` cho tài khoản bị khóa (`Tài khoản đã bị khóa. Vui lòng thử lại sau.`).
