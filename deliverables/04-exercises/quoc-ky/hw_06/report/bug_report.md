# HW06 – Bug Report (`23120138` – Nguyễn Quốc Kỳ)

> Tài liệu ghi nhận các lỗi thật (Spec vs Actual SUT) phát hiện trong quá trình thực thi kiểm thử API trên SUT EShop (`http://localhost:3000`).  
> Repository GitHub Issues: `https://github.com/faker26052005-lgtm/SUT-EShop/issues`

---

## API 1: `POST /api/login` (`FR-02`, `SEC-01`, `SEC-02`, `SEC-05`)

### [BUG-LOGIN-001] Response `200 OK` rò rỉ `user.password` plaintext và các trường quản trị nội bộ
- **API / FR / SEC:** `POST /api/login` / `FR-02`, `SEC-01`
- **Test case liên quan:** `LOGIN-FUNC-001`, `LOGIN-FUNC-002`, `LOGIN-SEC-004`, `LOGIN-SCHEMA-001` *(AI)*; `LOGIN-EXT-007` *(Manual)*
- **Môi trường:** SUT local (`http://localhost:3000`), Newman run `04/12/2026 09:26:50`
- **Mức độ:** **Critical**
- **Bước tái hiện:**
  1. Gửi `POST http://localhost:3000/api/login` với `Content-Type: application/json` và body `{"email":"test@eshop.com","password":"Test1234!"}`.
  2. Quan sát object `user` trong JSON response `200 OK`.
- **Kết quả mong đợi (theo `SRS SEC-01` & `api_specification.md §1.2`):** Không bao giờ trả về `password`, `password_hash`, `salt` hay các trường quản trị nội bộ (`login_attempts`, `locked_until`, `reset_token`) trong response.
- **Kết quả thực tế:** Trả về `200 OK` kèm `"password": "Test1234!"` (plaintext), `"login_attempts"`, `"locked_until"`, `"reset_token"` trong object `user`.
- **Request / Response:**
  ```http
  POST /api/login HTTP/1.1
  Content-Type: application/json
  {"email":"test@eshop.com","password":"Test1234!"}
  ```
  ```json
  {
    "message": "Login successful",
    "token": "eyJhbGciOiJIUzI1NiIs...",
    "user": {
      "id": 2,
      "name": "Test User",
      "email": "test@eshop.com",
      "password": "<REDACTED_PLAINTEXT_PASSWORD>",
      "role": "user",
      "login_attempts": 6,
      "locked_until": "2026-12-04T02:25:50.365Z",
      "reset_token": null
    }
  }
  ```
- **AI có phát hiện không?** **Một phần** — AI phát hiện rò rỉ `password` (`LOGIN-SEC-004`, `LOGIN-SCHEMA-001`), nhưng **bỏ sót** rò rỉ các trường trạng thái nội bộ (`login_attempts`, `locked_until`, `reset_token`) — phần này do `LOGIN-EXT-007` (Manual) phát hiện.
- **GitHub Issue & Screenshot:** [#196](https://github.com/faker26052005-lgtm/SUT-EShop/issues/196) | [evidence_bug_login_001.png](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_06/report/images/evidence_bug_login_001.png)

---

### [BUG-LOGIN-002] Gửi `Content-Type: text/plain` gây `500 Internal Server Error` và lộ stack trace Express
- **API / FR / SEC:** `POST /api/login` / `FR-02`
- **Test case liên quan:** `LOGIN-FUNC-022` *(AI)*
- **Môi trường:** SUT local (`http://localhost:3000`), Newman run `04/12/2026 09:26:50`
- **Mức độ:** **Major**
- **Bước tái hiện:**
  1. Gửi `POST http://localhost:3000/api/login` với header `Content-Type: text/plain` và raw body `{"email":"test@eshop.com","password":"Test1234!"}`.
- **Kết quả mong đợi (theo `api_specification.md §1.2` & chuẩn HTTP):** Từ chối với `400` / `415` (`Content-Type: application/json`), không trả `500` và không lộ stack trace.
- **Kết quả thực tế:** Trả về `500 Internal Server Error` (`Content-Type: text/html; charset=utf-8`) kèm stack trace `TypeError: Cannot destructure property 'email' of 'req.body' as it is undefined.`.
- **Request / Response:**
  ```http
  POST /api/login HTTP/1.1
  Content-Type: text/plain
  {"email":"test@eshop.com","password":"Test1234!"}
  ```
  ```html
  HTTP/1.1 500 Internal Server Error
  Content-Type: text/html; charset=utf-8
  <pre>TypeError: Cannot destructure property &#39;email&#39; of &#39;req.body&#39; as it is undefined.<br> ...
  ```
- **AI có phát hiện không?** **Có** (`LOGIN-FUNC-022`).
- **GitHub Issue & Screenshot:** [#197](https://github.com/faker26052005-lgtm/SUT-EShop/issues/197) | [evidence_bug_login_002.png](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_06/report/images/evidence_bug_login_002.png)

---

### [BUG-LOGIN-003] Malformed JSON và root JSON `null` trả `400 text/html` kèm stack trace `SyntaxError`
- **API / FR / SEC:** `POST /api/login` / `FR-02`
- **Test case liên quan:** `LOGIN-FUNC-023` *(AI)*, `LOGIN-EXT-005` *(Manual)*
- **Môi trường:** SUT local (`http://localhost:3000`), Newman run `04/12/2026 09:26:50`
- **Mức độ:** **Major**
- **Bước tái hiện:**
  1. Gửi `POST http://localhost:3000/api/login` với `Content-Type: application/json` và raw body `{"email":"test@eshop.com","password":` hoặc `null`.
- **Kết quả mong đợi (theo `api_specification.md §1.2`):** Trả về `400 Bad Request` dạng `Content-Type: application/json`, không trả HTML và không lộ stack trace nội bộ.
- **Kết quả thực tế:** Trả về `400 Bad Request` nhưng `Content-Type: text/html; charset=utf-8` kèm `SyntaxError` stack trace của Express body-parser.
- **Request / Response:**
  ```http
  POST /api/login HTTP/1.1
  Content-Type: application/json
  null
  ```
  ```html
  HTTP/1.1 400 Bad Request
  Content-Type: text/html; charset=utf-8
  <pre>SyntaxError: ...
  ```
- **AI có phát hiện không?** **Có** với malformed JSON (`LOGIN-FUNC-023`); **Không** với root JSON hợp lệ `null` (`LOGIN-EXT-005` Manual phát hiện).
- **GitHub Issue & Screenshot:** [#198](https://github.com/faker26052005-lgtm/SUT-EShop/issues/198) | [evidence_bug_login_003.png](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_06/report/images/evidence_bug_login_003.png)

---

### [BUG-LOGIN-004] Không reset `login_attempts` sau khi đăng nhập thành công hoặc hết thời gian khóa 30s
- **API / FR / SEC:** `POST /api/login` / `FR-02`
- **Test case liên quan:** `LOGIN-STATE-001`, `LOGIN-STATE-006`, `LOGIN-STATE-007`, `LOGIN-SEC-005` *(AI)*
- **Môi trường:** SUT local (`http://localhost:3000`), xác minh thực tế lúc `09:26:00 04/12/2026`
- **Mức độ:** **Major**
- **Bước tái hiện:**
  1. Làm `test@eshop.com` bị khóa tạm 30 giây (sau 3 lần sai).
  2. Chờ hết 30 giây, đăng nhập lại bằng mật khẩu đúng (`Test1234!`).
  3. Kiểm tra `user.login_attempts` trong response `200 OK`, sau đó gửi 1 lần sai mật khẩu.
- **Kết quả mong đợi (theo `SRS FR-02`):** Sau khi hết khóa 30s hoặc đăng nhập thành công, bộ đếm `login_attempts` phải reset về `0`; lần sai tiếp theo chỉ tăng lên `1` (`401`) chứ không khóa ngay (`403`).
- **Kết quả thực tế:** Response `200 OK` vẫn ghi `"login_attempts": 6` (không reset); chỉ cần 1 lần sai kế tiếp là bị khóa ngay `403`, đồng thời làm `LOGIN-SEC-005` nhận `403` vs `401` (gián tiếp lộ trạng thái tài khoản tồn tại).
- **AI có phát hiện không?** **Có** (qua bộ `STATE` và `LOGIN-SEC-005`).
- **GitHub Issue & Screenshot:** [#199](https://github.com/faker26052005-lgtm/SUT-EShop/issues/199) | [evidence_bug_login_004a.png](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_06/report/images/evidence_bug_login_004a.png), [evidence_bug_login_004b.png](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_06/report/images/evidence_bug_login_004b.png)

---

### [BUG-LOGIN-005] JWT token phát hành thiếu claim thời hạn (`exp`)
- **API / FR / SEC:** `POST /api/login` / `FR-02`, `SEC-02`
- **Test case liên quan:** `LOGIN-EXT-001` *(Manual)*
- **Môi trường:** SUT local (`http://localhost:3000`), Newman run `04/12/2026 09:26:50`
- **Mức độ:** **Minor** *(hoặc Medium về bảo mật phiên)*
- **Bước tái hiện:**
  1. Gọi `POST /api/login` thành công lấy `token`.
  2. Giải mã Base64 phần payload của JWT.
- **Kết quả mong đợi (Best practice `SEC-02`):** JWT payload nên có claim `exp` (expiration time) để giới hạn thời gian sống của token.
- **Kết quả thực tế:** Payload JWT chỉ chứa `{"id": 2, "role": "user", "iat": ...}`, không có claim `exp`.
- **AI có phát hiện không?** **Không** — AI chỉ kiểm tra sự tồn tại và chữ ký token, bỏ qua kiểm tra claim `exp`/vòng đời token (`LOGIN-EXT-001` Manual phát hiện).
- **GitHub Issue & Screenshot:** [#200](https://github.com/faker26052005-lgtm/SUT-EShop/issues/200) | [evidence_bug_login_005.png](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_06/report/images/evidence_bug_login_005.png)
