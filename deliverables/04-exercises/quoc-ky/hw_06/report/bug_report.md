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

---

## API 2: `POST /api/apply-coupon` (`FR-09`, `SEC-02`, `SEC-05`)

### [BUG-COUPON-001] Sai công thức tính giảm giá loại `percent` (`discount_amount` âm và `final_amount` tăng gấp 10 lần)
- **API / FR / SEC:** `POST /api/apply-coupon` / `FR-09`
- **Test case liên quan:** `COUPON-FUNC-001`, `COUPON-FUNC-007`, `COUPON-FUNC-029`, `COUPON-SCHEMA-001` *(AI)*; `COUPON-EXT-002`, `COUPON-EXT-003` *(Manual)*
- **Môi trường:** SUT local (`http://localhost:3000`), Newman run `04/12/2026 21:31`
- **Mức độ:** **Critical**
- **Bước tái hiện:**
  1. Gửi `POST http://localhost:3000/api/apply-coupon` với `Content-Type: application/json`, `Authorization: Bearer {{user_token}}` và body `{"code":"SAVE10","total_amount":500000,"user_id":2}`.
- **Kết quả mong đợi (theo `SRS FR-09`):** Loại `percent` (`SAVE10` 10%): `discount_amount = 500000 * 10 / 100 = 50000` và `final_amount = 500000 - 50000 = 450000`.
- **Kết quả thực tế:** Trả về `"discount_amount": -4500000` và `"final_amount": 5000000` (tính sai khiến tiền giảm âm và tổng tiền sau giảm tăng gấp 10 lần; lặp lại tương tự với `300001` và `300000.5`).
- **Request / Response:**
  ```http
  POST /api/apply-coupon HTTP/1.1
  Content-Type: application/json
  Authorization: Bearer <user_token>
  {"code":"SAVE10","total_amount":500000,"user_id":2}
  ```
  ```json
  {
    "success": true,
    "coupon_id": 1,
    "discount_amount": -4500000,
    "final_amount": 5000000,
    "message": "Áp dụng thành công! Giảm 10%"
  }
  ```
- **AI có phát hiện không?** **Có** (`COUPON-FUNC-001`, `COUPON-SCHEMA-001`); phần số thập phân `300000.5` và số vượt `Number.MAX_SAFE_INTEGER` do Manual Extend (`COUPON-EXT-003`, `COUPON-EXT-002`) bổ sung.
- **GitHub Issue & Screenshot:** [#201](https://github.com/faker26052005-lgtm/SUT-EShop/issues/201) | [evidence_bug_coupon_001.png](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_06/report/images/evidence_bug_coupon_001.png)

---

### [BUG-COUPON-002] Sai toán tử so sánh biên `min_order_amount` (dùng `>` thay vì `>=`)
- **API / FR / SEC:** `POST /api/apply-coupon` / `FR-09 C3`
- **Test case liên quan:** `COUPON-FUNC-006` (`SAVE10` tại `300,000`), `COUPON-FUNC-009` (`BIGBUY` tại `500,000`) *(AI)*
- **Môi trường:** SUT local (`http://localhost:3000`), Newman run `04/12/2026 21:31`
- **Mức độ:** **High**
- **Bước tái hiện:**
  1. Gửi `POST http://localhost:3000/api/apply-coupon` với `{"code":"SAVE10","total_amount":300000,"user_id":2}` (đúng bằng `min_order_amount = 300,000`).
  2. Gửi tương tự với `{"code":"BIGBUY","total_amount":500000,"user_id":2}` (đúng bằng `min_order_amount = 500,000`).
- **Kết quả mong đợi (theo `SRS FR-09 C3`):** Tổng đơn hàng `>= min_order_amount` phải được chấp nhận (`SAVE10`: `discount_amount = 30000`, `final_amount = 270000`; `BIGBUY`: `discount_amount = 50000`, `final_amount = 450000`).
- **Kết quả thực tế:** Cả hai trường hợp ngay tại biên đều bị từ chối với `"Đơn hàng chưa đủ giá trị tối thiểu 300,000 ₫ để áp dụng mã này"` / `"500,000 ₫"`.
- **Request / Response:**
  ```http
  POST /api/apply-coupon HTTP/1.1
  Content-Type: application/json
  {"code":"SAVE10","total_amount":300000,"user_id":2}
  ```
  ```json
  {
    "error": "Đơn hàng chưa đủ giá trị tối thiểu 300,000 ₫ để áp dụng mã này"
  }
  ```
- **AI có phát hiện không?** **Có** (`COUPON-FUNC-006`, `COUPON-FUNC-009` từ phân tích biên BVA).
- **GitHub Issue & Screenshot:** [#202](https://github.com/faker26052005-lgtm/SUT-EShop/issues/202) | [evidence_bug_coupon_002.png](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_06/report/images/evidence_bug_coupon_002.png)

---

### [BUG-COUPON-003] Bỏ qua hoàn toàn xác thực JWT (`FR-09 C4`, `SEC-02`) và cho phép giả mạo `user_id` (BOLA/IDOR)
- **API / FR / SEC:** `POST /api/apply-coupon` / `FR-09 C4`, `SEC-02`
- **Test case liên quan:** `COUPON-SEC-001..006`, `COUPON-SEC-010` *(AI)*; `COUPON-EXT-005`, `COUPON-EXT-006` *(Manual)*
- **Môi trường:** SUT local (`http://localhost:3000`), Newman run `04/12/2026 21:31`
- **Mức độ:** **Critical**
- **Bước tái hiện:**
  1. Gửi `POST http://localhost:3000/api/apply-coupon` với `{"code":"SAVE10","total_amount":500000,"user_id":2}` nhưng **không gửi header `Authorization`** (hoặc gửi `Bearer `, `Basic ...`, `Bearer invalid.jwt.token`, token bị sửa chữ ký, token hết hạn, hoặc gửi `user_id` của user khác).
- **Kết quả mong đợi (theo `SRS FR-09 C4` & `SEC-02`):** Từ chối truy cập (`401`/`403`) khi thiếu/sai JWT và không cho phép dùng `user_id` lệch danh tính token.
- **Kết quả thực tế:** Tất cả các request thiếu/sai/giả mạo token đều trả về `{"success":true,"coupon_id":1,...}` như đã đăng nhập hợp lệ.
- **Request / Response:**
  ```http
  POST /api/apply-coupon HTTP/1.1
  Content-Type: application/json
  (Không có header Authorization)
  {"code":"SAVE10","total_amount":500000,"user_id":2}
  ```
  ```json
  {
    "success": true,
    "coupon_id": 1,
    "discount_amount": -4500000,
    "final_amount": 5000000,
    "message": "Áp dụng thành công! Giảm 10%"
  }
  ```
- **AI có phát hiện không?** **Một phần** — AI phát hiện thiếu/sai/hết hạn JWT (`COUPON-SEC-001..006`), nhưng **bỏ sót** JWT `alg: none` (`COUPON-EXT-005`) và claim `nbf` tương lai (`COUPON-EXT-006`) do Manual Extend bổ sung.
- **GitHub Issue & Screenshot:** [#203](https://github.com/faker26052005-lgtm/SUT-EShop/issues/203) | [evidence_bug_coupon_003.png](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_06/report/images/evidence_bug_coupon_003.png)

---

### [BUG-COUPON-004] Gửi `Content-Type: text/plain` hoặc Malformed JSON gây lỗi HTML và rò rỉ Stack Trace
- **API / FR / SEC:** `POST /api/apply-coupon` / `FR-09`
- **Test case liên quan:** `COUPON-FUNC-027`, `COUPON-FUNC-028`, `COUPON-SCHEMA-003` *(AI)*
- **Môi trường:** SUT local (`http://localhost:3000`), Newman run `04/12/2026 21:31`
- **Mức độ:** **Major**
- **Bước tái hiện:**
  1. Gửi `POST http://localhost:3000/api/apply-coupon` với `Content-Type: text/plain` và raw body JSON.
  2. Hoặc gửi `Content-Type: application/json` với JSON lỗi cú pháp `{"code":"SAVE10","total_amount":500000,`.
- **Kết quả mong đợi (theo `api_specification.md §5.1` & chuẩn HTTP):** Trả về JSON (`400`/`415`), `Content-Type: application/json`, không trả HTML và không lộ stack trace nội bộ.
- **Kết quả thực tế:** Trả về trang HTML (`<!DOCTYPE html>...`) kèm stack trace lộ đường dẫn server `TypeError: Cannot destructure property 'code' of 'req.body' as it is undefined. at .../backend/server.js:364:11`.
- **AI có phát hiện không?** **Có** (`COUPON-FUNC-027`, `COUPON-FUNC-028`).
- **GitHub Issue & Screenshot:** [#204](https://github.com/faker26052005-lgtm/SUT-EShop/issues/204) | [evidence_bug_coupon_004.png](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_06/report/images/evidence_bug_coupon_004.png)

---

### [BUG-COUPON-005] Không kiểm tra `user_id` tồn tại và ép kiểu ngầm `total_amount` dạng chuỗi
- **API / FR / SEC:** `POST /api/apply-coupon` / `FR-09`
- **Test case liên quan:** `COUPON-FUNC-023`, `COUPON-FUNC-025`, `COUPON-FUNC-026` *(AI)*
- **Môi trường:** SUT local (`http://localhost:3000`), Newman run `04/12/2026 21:31`
- **Mức độ:** **Medium**
- **Bước tái hiện:**
  1. Gửi `POST http://localhost:3000/api/apply-coupon` với `user_id: 0` hoặc `user_id: 999999` (không tồn tại trong CSDL).
  2. Hoặc gửi `total_amount: "500000"` (kiểu chuỗi).
- **Kết quả mong đợi:** Từ chối `user_id` không tồn tại và kiểm tra chặt kiểu dữ liệu `total_amount`.
- **Kết quả thực tế:** Cả 3 trường hợp đều được chấp nhận và trả về `{"success":true,"coupon_id":1,...}`.
- **AI có phát hiện không?** **Có** (`COUPON-FUNC-023`, `COUPON-FUNC-025`, `COUPON-FUNC-026`).
- **GitHub Issue & Screenshot:** [#205](https://github.com/faker26052005-lgtm/SUT-EShop/issues/205) | [evidence_bug_coupon_005.png](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_06/report/images/evidence_bug_coupon_005.png)

---

## API 3: `PUT /api/admin/orders/:id/status` (`FR-18`, `FR-10`, `FR-12`, `SEC-02`, `SEC-03`)

### [BUG-ORDER-001] Broken Function-Level Authorization (`SEC-03`): User thường (`role="user"`) gọi được API Admin để cập nhật trạng thái đơn hàng
- **API / FR / SEC:** `PUT /api/admin/orders/:id/status` / `FR-12`, `FR-18`, `SEC-03`
- **Test case liên quan:** `ORDER-SEC-008`, `ORDER-SEC-010` *(AI)*
- **Môi trường:** SUT local (`http://localhost:3000`), Newman run `04/12/2026 22:47`
- **Mức độ:** **Critical**
- **Bước tái hiện:**
  1. Đăng nhập bằng tài khoản user thường (`test@eshop.com` / `Test1234!`, JWT có `role: "user"`).
  2. Gửi `PUT http://localhost:3000/api/admin/orders/<order_pending_id>/status` với header `Authorization: Bearer <user_token>` và body `{"status":"confirmed"}`.
  3. Ngoài ra, gửi cùng `user_token` tới `:id = 999999` (`ORDER-SEC-010`).
- **Kết quả mong đợi (theo `SRS FR-12`, `SEC-03`, `api_specification.md §6`):** Từ chối truy cập (`403 Forbidden`) vì endpoint thuộc `/api/admin/*` yêu cầu `role = 'admin'`; không được thay đổi trạng thái đơn hàng.
- **Kết quả thực tế:**
  - `ORDER-SEC-008`: Trả về **`200 OK`** (`{"message":"Order status updated"}`) và cập nhật thành công trạng thái đơn hàng trong CSDL.
  - `ORDER-SEC-010` (`:id = 999999`): Trả về **`404 Not Found`** (`{"error":"Order not found"}`) thay vì chặn ở tầng phân quyền `403`, cho phép user thường dò sự tồn tại của ID đơn hàng.
- **AI có phát hiện không?** **Có** (`ORDER-SEC-008`, `ORDER-SEC-010`).
- **GitHub Issue & Screenshot:** [#206](https://github.com/faker26052005-lgtm/SUT-EShop/issues/206) | [evidence_bug_order_001.png](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_06/report/images/evidence_bug_order_001.png)

---

### [BUG-ORDER-002] Terminal State Bypass (`FR-10`): Đơn hàng ở trạng thái kết thúc `canceled` vẫn chuyển được sang `delivered`
- **API / FR / SEC:** `PUT /api/admin/orders/:id/status` / `FR-10`, `FR-18`
- **Test case liên quan:** `ORDER-EXT-005` *(Human Extend — AI bỏ sót)*
- **Môi trường:** SUT local (`http://localhost:3000`), Newman run `04/12/2026 22:47`
- **Mức độ:** **Major**
- **Bước tái hiện:**
  1. Tạo đơn hàng mới và chuyển sang trạng thái `canceled` (`PUT /api/admin/orders/<id>/status` với `{"status":"canceled"}`).
  2. Tiếp tục gửi `PUT http://localhost:3000/api/admin/orders/<id>/status` với token Admin và body `{"status":"delivered"}`.
- **Kết quả mong đợi (theo `SRS FR-10` L160–162):** `canceled` là trạng thái kết thúc, không được phép chuyển sang bất kỳ trạng thái nào khác (phải trả về `400 Bad Request`).
- **Kết quả thực tế:** Trả về **`200 OK`** (`{"message":"Order status updated"}`) và ghi đè trạng thái đơn hàng từ `canceled` sang `delivered` (ảnh hưởng trực tiếp đến thống kê doanh thu `FR-13` chỉ tính đơn `delivered`).
- **AI có phát hiện không?** **Không (AI bỏ sót)** — AI chỉ sinh test kiểm tra `canceled -> pending` (`ORDER-STATE-010`) và `canceled -> confirmed` (`ORDER-STATE-011`), bỏ sót tổ hợp `canceled -> delivered` do **Human Extend (`ORDER-EXT-005`)** bổ sung.
- **GitHub Issue & Screenshot:** [#207](https://github.com/faker26052005-lgtm/SUT-EShop/issues/207) | [evidence_bug_order_002.png](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_06/report/images/evidence_bug_order_002.png)

---

### [BUG-ORDER-003] Gửi `Content-Type: text/plain` hoặc `application/x-www-form-urlencoded` gây crash `500 TypeError` và rò rỉ Stack Trace HTML
- **API / FR / SEC:** `PUT /api/admin/orders/:id/status` / `FR-18`, `SEC-05`
- **Test case liên quan:** `ORDER-FUNC-028` *(AI)*, `ORDER-EXT-010` *(Human Extend)*
- **Môi trường:** SUT local (`http://localhost:3000`), Newman run `04/12/2026 22:47`
- **Mức độ:** **Major**
- **Bước tái hiện:**
  1. Gửi `PUT http://localhost:3000/api/admin/orders/<id>/status` với token Admin, header `Content-Type: text/plain` và raw body `{"status":"confirmed"}`.
  2. Hoặc gửi header `Content-Type: application/x-www-form-urlencoded` và body `status=confirmed`.
- **Kết quả mong đợi:** Trả về JSON error (`400`/`415`, `Content-Type: application/json`), không crash `500` và không rò rỉ stack trace HTML.
- **Kết quả thực tế:** Server trả về **`500 Internal Server Error`** (`Content-Type: text/html; charset=utf-8`) kèm stack trace `TypeError: Cannot destructure property 'status' of 'req.body' as it is undefined`.
- **AI có phát hiện không?** **Một phần** — AI phát hiện nhánh `text/plain` (`ORDER-FUNC-028`), Human Extend bổ sung thêm nhánh `application/x-www-form-urlencoded` (`ORDER-EXT-010`).
- **GitHub Issue & Screenshot:** [#208](https://github.com/faker26052005-lgtm/SUT-EShop/issues/208) | [evidence_bug_order_003.png](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_06/report/images/evidence_bug_order_003.png)

---

### [BUG-ORDER-004] Malformed JSON, Top-level Scalar/Null hoặc sai HTTP Method (`PATCH`) trả về trang HTML thay vì JSON Error
- **API / FR / SEC:** `PUT /api/admin/orders/:id/status` / `FR-18`, `SEC-05`
- **Test case liên quan:** `ORDER-FUNC-030` *(AI)*; `ORDER-EXT-006`, `ORDER-EXT-007`, `ORDER-EXT-008`, `ORDER-EXT-011` *(Human Extend)*
- **Môi trường:** SUT local (`http://localhost:3000`), Newman run `04/12/2026 22:47`
- **Mức độ:** **Minor**
- **Bước tái hiện:**
  1. Gửi `PUT http://localhost:3000/api/admin/orders/<id>/status` với `Content-Type: application/json` và body JSON lỗi cú pháp `{"status": "confirmed"` hoặc top-level scalar/null (`"confirmed"`, `123`, `null`).
  2. Hoặc gửi `PATCH http://localhost:3000/api/admin/orders/<id>/status`.
- **Kết quả mong đợi:** Trả về JSON error chuẩn (`Content-Type: application/json`, không trả HTML stack trace).
- **Kết quả thực tế:** Trả về `400` / `404` với `Content-Type: text/html; charset=utf-8` lộ `SyntaxError` (khi JSON lỗi / scalar / null) hoặc `Cannot PATCH /api/admin/orders/.../status` (khi sai method).
- **AI có phát hiện không?** **Một phần** — AI phát hiện malformed JSON (`ORDER-FUNC-030`), Human Extend bổ sung top-level scalar/null (`ORDER-EXT-006..008`) và method mismatch `PATCH` (`ORDER-EXT-011`).
- **GitHub Issue & Screenshot:** [#209](https://github.com/faker26052005-lgtm/SUT-EShop/issues/209) | [evidence_bug_order_004.png](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_06/report/images/evidence_bug_order_004.png)
