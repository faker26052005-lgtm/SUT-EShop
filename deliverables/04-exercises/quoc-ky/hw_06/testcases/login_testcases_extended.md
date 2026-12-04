Tôi đề xuất **9 test case Manual**, thay vì chỉ 5. Chúng bao phủ các nhóm góc khuất khác nhau, tránh tạo nhiều ca chỉ thay đổi payload nhưng cùng kiểm tra một hành vi.

### **A. JWT Claims & Algorithm — SEC**

**LOGIN-EXT-001 — Kiểm tra claim&#x20;**`exp`**&#x20;trong JWT được phát hành**

- **Group / Technique / sec_id:** `SEC / Security / SEC-02`
- **Precondition:** Tài khoản `test@eshop.com` đang ở trạng thái Normal; đăng nhập thành công.
- **Method / Path:** `POST /api/login`
- **Headers:** `Content-Type: application/json`, `X-Student-Id: {{student_id}}`
- **Body:**

```
{
  "email": "test@eshop.com",
  "password": "Test1234!"
}
```

- **Expected Status:** `200`
- **Expected Body:** Có `token`; giải mã payload JWT và ghi nhận các claim `id`, `role`, `iat`, `exp`. Nếu hợp đồng xác thực quy định token có thời hạn, `exp` phải tồn tại, là số Unix timestamp và lớn hơn thời điểm phát hành.
- **Spec status:** `SPEC-UNCLEAR` đối với yêu cầu bắt buộc có `exp` và thời hạn token. Không kết luận thiếu `exp` là vi phạm nếu chưa có quy định TTL.
- **Lý do AI/Skill bỏ sót:** Bộ test tập trung vào việc token được phát hành và chữ ký hợp lệ, chưa phân tích sâu cấu trúc claims và chính sách vòng đời token.

**LOGIN-EXT-002 — Từ chối JWT sử dụng thuật toán&#x20;**`alg: none`

- **Group / Technique / sec_id:** `SEC / JWT Algorithm Manipulation / SEC-02`
- **Precondition:** Đăng nhập thành công để lấy JWT hợp lệ; có endpoint được bảo vệ bằng JWT, ví dụ `GET /api/users/me`.
- **Method / Path:** Bước 1 `POST /api/login`; bước 2 `GET /api/users/me`.
- **Headers:** Bước 1 dùng `Content-Type: application/json`; bước 2 dùng `Authorization: Bearer <tampered_token>`.
- **Body:** Bước 1:

```
{
  "email": "test@eshop.com",
  "password": "Test1234!"
}
```

Bước 2: Không có body. Thay JWT header thành `{"alg":"none","typ":"JWT"}`, tạo token giả mạo tương ứng với chữ ký rỗng.

- **Expected Status:** Bước 1 `200`; bước 2 `401` hoặc `403`.
- **Expected Body:** Bước 2 bị từ chối xác thực, không trả dữ liệu user được bảo vệ.
- **Spec status:** `SEC-02` — yêu cầu xác minh JWT. Mã `401` hay `403` cụ thể cần đối chiếu contract của endpoint được bảo vệ.
- **Lý do AI/Skill bỏ sót:** Bộ test hiện có kiểm tra sửa chữ ký JWT, nhưng chưa tách riêng trường hợp thay đổi thuật toán ký thành `none`.

**LOGIN-EXT-003 — Từ chối JWT có chữ ký rỗng**

- **Group / Technique / sec_id:** `SEC / JWT Signature Tampering / SEC-02`
- **Precondition:** Đăng nhập thành công để lấy JWT hợp lệ; endpoint `GET /api/users/me` hoạt động với token hợp lệ.
- **Method / Path:** Bước 1 `POST /api/login`; bước 2 `GET /api/users/me`.
- **Headers:** Bước 1 `Content-Type: application/json`; bước 2 `Authorization: Bearer <tampered_token>`.
- **Body:** Bước 1:

```
{
  "email": "test@eshop.com",
  "password": "Test1234!"
}
```

Sau khi lấy token, giữ nguyên header và payload, thay signature bằng chuỗi rỗng hoặc một signature không hợp lệ.

- **Expected Status:** Bước 1 `200`; bước 2 `401` hoặc `403`.
- **Expected Body:** Request bước 2 bị từ chối; không trả dữ liệu người dùng.
- **Spec status:** `SEC-02`.
- **Lý do AI/Skill bỏ sót:** Test chữ ký hiện tại mới đề cập sửa một ký tự signature, chưa kiểm tra trường hợp signature bị loại bỏ hoàn toàn.

### **B. Request Body Robustness — FUNC / SCHEMA**

**LOGIN-EXT-004 — Root JSON body là Array thay vì Object**

- **Group / Technique / sec_id:** `FUNC / Robustness / —`
- **Precondition:** Không cần tài khoản tồn tại; server đang hoạt động.
- **Method / Path:** `POST /api/login`
- **Headers:** `Content-Type: application/json`, `X-Student-Id: {{student_id}}`
- **Body (raw JSON):**

```
[]
```

- **Expected Status:** `SPEC-UNCLEAR`; không chốt `400` nếu API contract chưa quy định status cho root body sai kiểu.
- **Expected Body:** Không được làm tiến trình server crash; không trả stack trace hoặc thông tin nội bộ. Nếu server từ chối request, response phải có định dạng lỗi có thể xử lý được.
- **Spec status:** `Robustness / SPEC-UNCLEAR`.
- **Lý do AI/Skill bỏ sót:** Phân vùng tham số thường tập trung vào các field `email` và `password` trong JSON object hợp lệ, bỏ qua kiểu dữ liệu của chính root request body. Đây cũng là trường hợp có liên quan đến lỗi destructuring `req.body` đã quan sát.

**LOGIN-EXT-005 — Root JSON body là&#x20;**`null`

- **Group / Technique / sec_id:** `FUNC / Robustness / —`
- **Precondition:** Server đang hoạt động.
- **Method / Path:** `POST /api/login`
- **Headers:** `Content-Type: application/json`, `X-Student-Id: {{student_id}}`
- **Body (raw JSON):**

```
null
```

- **Expected Status:** `SPEC-UNCLEAR`.
- **Expected Body:** Request bị từ chối an toàn; không phát sinh lỗi `500 TypeError`, không lộ stack trace và không làm server ngừng phục vụ request tiếp theo.
- **Spec status:** `Robustness / SPEC-UNCLEAR`.
- **Lý do AI/Skill bỏ sót:** Chưa kiểm tra trường hợp parser nhận JSON hợp lệ về cú pháp nhưng giá trị root là `null`; khác với malformed JSON ở `LOGIN-FUNC-023`.

**LOGIN-EXT-006 —&#x20;**`email`**&#x20;và&#x20;**`password`**&#x20;là Object lồng nhau**

- **Group / Technique / sec_id:** `SEC / Input Type & NoSQL-style Injection Probe / SEC-05`
- **Precondition:** Server đang hoạt động.
- **Method / Path:** `POST /api/login`
- **Headers:** `Content-Type: application/json`, `X-Student-Id: {{student_id}}`
- **Body:**

```
{
  "email": {
    "$gt": ""
  },
  "password": {
    "$gt": ""
  }
}
```

- **Expected Status:** `SPEC-UNCLEAR`.
- **Expected Body:** Không được đăng nhập thành công, không trả token, không phát sinh `500` do xử lý sai kiểu dữ liệu và không trả lỗi nội bộ.
- **Spec status:** `API contract` yêu cầu `email` và `password` là string; `SEC-05` là căn cứ kiểm tra chống injection. Tuy nhiên payload này là probe kiểu object/operator, không tự chứng minh một lỗi SQL/NoSQL injection.
- **Lý do AI/Skill bỏ sót:** Bộ test có kiểm tra `null` và sai kiểu ở từng field nhưng chưa kiểm tra object/operator lồng nhau có thể làm thay đổi logic truy vấn hoặc gây lỗi ở tầng xử lý.

### **C. Sensitive Data Exposure — SEC**

**LOGIN-EXT-007 — Không trả về các trường quản trị nội bộ trong&#x20;**`user`

- **Group / Technique / sec_id:** `SEC / Sensitive Data Exposure / SEC-01`
- **Precondition:** Tài khoản `test@eshop.com` ở trạng thái Normal; đăng nhập thành công.
- **Method / Path:** `POST /api/login`
- **Headers:** `Content-Type: application/json`, `X-Student-Id: {{student_id}}`
- **Body:**

```
{
  "email": "test@eshop.com",
  "password": "Test1234!"
}
```

- **Expected Status:** `200`
- **Expected Body:** Response có `token` và `user`; object `user` không chứa các trường nội bộ nhạy cảm như:
  - `login_attempts`
  - `locked_until`
  - `reset_token`
  - `password`
  - `password_hash`
  - `salt`
- **Spec status:** `SEC-01` hỗ trợ mục tiêu không rò rỉ thông tin xác thực; việc cấm cụ thể `login_attempts`, `locked_until`, `reset_token` là mở rộng theo nguyên tắc giảm thiểu dữ liệu trả về, cần ghi rõ là security expectation nếu API spec chưa liệt kê.
- **Lý do AI/Skill bỏ sót:** Test hiện có chỉ kiểm tra `password`, `password_hash`, `salt`; chưa kiểm tra các trường trạng thái đăng nhập và token phục hồi mật khẩu được trả kèm trong `user`.

### **D. Time-based & Concurrency — STATE**

**LOGIN-EXT-008 — Phân biệt Fixed Lockout Window và Sliding Lockout Window**

- **Group / Technique / sec_id:** `STATE / Time-based State Transition / —`
- **Precondition:** Reset `test@eshop.com` về trạng thái Normal; bảo đảm không có lockout từ lần chạy trước.
- **Method / Path:** `POST /api/login`
- **Headers:** `Content-Type: application/json`, `X-Student-Id: {{student_id}}`
- **Body:** Thực hiện tuần tự:

```
{
  "email": "test@eshop.com",
  "password": "WrongPassword!"
}
```

1. Gửi đủ 3 lần đăng nhập sai để kích hoạt khóa 30 giây.
2. Khoảng giây thứ 25, gửi thêm một lần sai.
3. Khoảng giây thứ 32 tính từ lần sai thứ ba ban đầu, thử đăng nhập bằng mật khẩu đúng:

```
{
  "email": "test@eshop.com",
  "password": "Test1234!"
}
```

- **Expected Status:** Request sai trong thời gian khóa phải bị từ chối; request đúng ở giây 32:
  - Nếu lockout là **fixed window**: kỳ vọng đăng nhập thành công sau khi hết 30 giây tính từ thời điểm khóa ban đầu.
  - Nếu lockout là **sliding window**: thời điểm hết khóa có thể bị đẩy lùi bởi request sai ở giây 25.
- **Expected Body:** Ghi nhận trạng thái khóa và thời điểm mở khóa thực tế; không cấp token khi tài khoản còn bị khóa.
- **Spec status:** `FR-02` quy định khóa 30 giây nhưng chưa xác định request sai trong lúc khóa có gia hạn timer hay không. Vì vậy đây là probe phân biệt chính sách, chưa thể kết luận fixed/sliding chỉ từ FR-02.
- **Lý do AI/Skill bỏ sót:** Các test lockout hiện có kiểm tra trạng thái trước/trong/sau thời hạn, nhưng chưa kiểm tra tác động của request sai phát sinh khi tài khoản đang bị khóa lên mốc hết hạn.

**LOGIN-EXT-009 — Race Condition khi nhiều request sai đồng thời chạm ngưỡng khóa**

- **Group / Technique / sec_id:** `STATE / Concurrency & Race Condition / —`
- **Precondition:** Reset tài khoản `test@eshop.com` về Normal với `login_attempts = 0`; xác nhận không có lockout đang hoạt động.
- **Method / Path:** `POST /api/login`
- **Headers:** `Content-Type: application/json`, `X-Student-Id: {{student_id}}`
- **Body:** Gửi đồng thời 3 request có cùng payload:

```
{
  "email": "test@eshop.com",
  "password": "WrongPassword!"
}
```

- **Expected Status:** `SPEC-UNCLEAR` cho status từng request vì contract chưa quy định; tất cả request phải bị từ chối đăng nhập.
- **Expected Body / Side-effect:**
  - Không request nào được trả token.
  - Trạng thái cuối cùng của tài khoản phải là Locked nếu FR-02 yêu cầu khóa sau 3 lần sai.
  - Bộ đếm không được bị ghi đè hoặc mất cập nhật khiến tài khoản vẫn Normal sau khi cả 3 request sai đã được xử lý.
  - Không phát sinh lỗi server hoặc dữ liệu trạng thái không nhất quán.
- **Spec status:** `FR-02` về ngưỡng 3 lần sai và khóa 30 giây; concurrency atomicity là yêu cầu kiểm tra robustness bổ sung.
- **Lý do AI/Skill bỏ sót:** Test case tuần tự không bộc lộ lỗi lost update khi nhiều request cùng đọc và ghi `login_attempts` gần như đồng thời.

## **2. Tổng hợp phạm vi Extend**

| ID              | Hướng kiểm thử               | Group | Trọng tâm                    |
| --------------- | ---------------------------- | ----- | ---------------------------- |
| `LOGIN-EXT-001` | JWT `exp`                    | SEC   | Claim và thời hạn token      |
| `LOGIN-EXT-002` | JWT `alg: none`              | SEC   | Algorithm confusion          |
| `LOGIN-EXT-003` | JWT chữ ký rỗng              | SEC   | Signature validation         |
| `LOGIN-EXT-004` | Root body `[]`               | FUNC  | Kiểu dữ liệu root            |
| `LOGIN-EXT-005` | Root body `null`             | FUNC  | Null root handling           |
| `LOGIN-EXT-006` | Nested object/operator       | SEC   | Input type / injection probe |
| `LOGIN-EXT-007` | Internal fields trong `user` | SEC   | Sensitive data exposure      |
| `LOGIN-EXT-008` | Lockout timer extension      | STATE | Fixed vs sliding window      |
| `LOGIN-EXT-009` | Concurrent failed login      | STATE | Race condition               |



9 Manual test cases

&#x20;Bộ test sau khi extend sẽ có **52 test cases**: 43 AI + 9 Manual.



## **3. Các hướng chưa đưa vào bộ 9 ca**

Tôi chưa đưa hai hướng dưới đây vào danh sách chính:

- **Sai HTTP Method (**`GET`**&#x20;/&#x20;**`PUT /api/login`**):** Có thể bổ sung, nhưng đây là kiểm tra routing chung. Nó không có giá trị bảo mật hoặc nghiệp vụ cao bằng 9 ca trên. Nếu đưa vào, nên kiểm tra riêng `404/405`, `Content-Type` và response format; không mặc định server bắt buộc trả `405`.
- **Register → Login:** Chưa đưa vào vì cần xác nhận contract, payload và điều kiện tạo tài khoản của `POST /api/register`. Nếu chưa có các thông tin này, test sẽ phụ thuộc một endpoint chưa được xác minh và có nguy cơ tạo ra expected result suy diễn.

## **4. Những điểm cần lưu ý khi chuyển vào&#x20;**`testcases.json`

1. Với `LOGIN-EXT-001`, không đánh dấu thiếu `exp` là lỗi chắc chắn cho đến khi xác nhận JWT TTL trong contract hoặc yêu cầu bảo mật.
2. Với `LOGIN-EXT-002` và `003`, phải thực hiện request thứ hai tới endpoint được bảo vệ. Không thể kết luận token giả mạo bị từ chối chỉ bằng response của `POST /api/login`.
3. Với `LOGIN-EXT-004` đến `006`, cần gửi **raw body** đúng kiểu JSON được mô tả; không để Postman tự chuyển đổi thành object.
4. Với `LOGIN-EXT-008`, cần ghi lại timestamp của từng request. Nếu chỉ ghi “đợi 25 giây” và “đợi 32 giây” mà không xác định mốc bắt đầu, kết quả rất dễ bị diễn giải sai.
5. Với `LOGIN-EXT-009`, cần gửi request thực sự đồng thời, không phải gửi tuần tự ba request. Nên kiểm tra cả response và trạng thái cuối trong DB nếu có quyền truy cập.

**Phạm vi hoàn thành hiện tại:** danh sách 9 test case Manual đã được thiết kế ở mức có thể chuyển vào `testcases.json`. Tôi chưa sửa file JSON, `main_report.md` hoặc tạo commit vì chưa có nội dung các file đó và file `blind-spots.md` trong nguồn hiện truy cập được.