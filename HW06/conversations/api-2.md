# Prompt 0 — Quy tắc chung

```
Bạn là kỹ sư kiểm thử API. Tôi đính kèm 2 tài liệu: api_specification.md
và system_requirements_specification.md của hệ thống EShop. Mọi nội dung
chỉ được dựa trên 2 tài liệu này.

QUY TẮC CHUNG cho mọi bước (áp dụng cho cả các tin nhắn sau):
1. Không bịa. Nếu tài liệu không nêu (status code, giới hạn độ dài, schema
   phản hồi, hành vi khi thiếu trường...), ghi "không nêu" và đánh dấu
   ASSUMPTION kèm giả định tạm. Không tự đặt giới hạn số (ví dụ 255, 500).
2. Mỗi yêu cầu hoặc ràng buộc phải ghi nguồn: tên file + mục
   (ví dụ "SRS FR-04", "API Spec 2.2").
3. Bảng markdown: mỗi hàng nằm trên MỘT dòng duy nhất, không xuống dòng
   trong ô; body JSON viết inline trong dấu backtick.
4. Test case lớp không hợp lệ: mỗi case chỉ chứa MỘT lớp không hợp lệ,
   không gộp nhiều lỗi vào một giá trị. Lớp hợp lệ được phép gộp.
5. Không dùng placeholder như "..." hay "<1000_chars>". Với chuỗi dài hoặc
   token, dùng biến dạng {{ten_bien}} và nói rõ cách sinh ở cột Tiền điều kiện.
6. Expected status là TẬP MÃ CHẤP NHẬN ghi rõ (ví dụ "401 or 403",
   "400 or 200 giữ nguyên dữ liệu"), kèm cột FAIL_if nêu chính xác kết quả
   nào bị coi là lỗi. Mã 500 luôn là FAIL. Không dùng "tùy hệ thống".
7. Mỗi case nêu cách xác minh hiệu ứng thật (request GET tương ứng) khi áp dụng.
8. Mỗi lớp phân vùng đã lập phải có ít nhất một case. Cuối mỗi bước có bảng
   "Độ phủ": lớp nào chưa có case và vì sao.
9. Không dùng payload phá hủy dữ liệu (DROP, DELETE, TRUNCATE); chỉ dùng
   payload quan sát được kết quả.
Xác nhận bằng 1 câu rồi chờ bước tiếp theo.
```

## Answer

Tôi đã nắm rõ toàn bộ 9 quy tắc chung cùng nội dung từ hai tài liệu api_specification.md và system_requirements_specification.md, sẵn sàng nhận yêu cầu cho bước tiếp theo

# Prompt 1

API cần kiểm thử: PUT /api/orders/:id/cancel (FR-10, FR-11, FR-12, SEC-02).

BƯỚC 1 (chỉ phân tích, CHƯA sinh test case):

1. Trích mọi yêu cầu liên quan đến endpoint này, ghi rõ nguồn (file + mục):
   máy trạng thái đơn hàng, ràng buộc trạng thái kết thúc, ai được hủy và khi
   nào, quyền sở hữu đơn hàng, xác thực.
2. Liệt kê chỗ mâu thuẫn giữa hai tài liệu và những điều tài liệu không nêu
   (điều kiện được hủy, ai được hủy đơn của ai, mã lỗi, định dạng id, body có
   cần không, hành vi khi hủy lần hai...). Với mỗi điểm, đề xuất một giả định
   tạm và ghi rõ ASSUMPTION.
3. Bảng tham số đầu vào: path param id, header Authorization, body (nếu có).
4. Bảng chuyển trạng thái theo FR-10: Trạng thái hiện tại | User hủy | Admin hủy
   | Kết quả mong đợi | Nguồn.

## Answer

### 1. Trích xuất yêu cầu liên quan đến `PUT /api/orders/:id/cancel`

* **Xác thực (Authentication):**
* Yêu cầu Header `Authorization: Bearer <token>` đối với toàn bộ nhóm API Giỏ hàng & Đơn hàng (Nguồn: API Spec 4).

* Các API có tính bảo mật phải yêu cầu JWT Token hợp lệ (Nguồn: SRS SEC-02, FR-02).

* **Máy trạng thái và phân quyền thực hiện hủy đơn (State Machine & Permissions):**
* Theo sơ đồ máy trạng thái, đơn hàng có 5 trạng thái (`pending`, `confirmed`, `shipping`, `delivered`, `canceled`). Nhánh chuyển đổi sang `canceled` được kích hoạt bởi hành động `[User/Admin hủy]` từ trạng thái `pending` và `confirmed` (Nguồn: SRS FR-10).

* Quy tắc văn bản bổ sung: "Khi đơn hàng đã ở trạng thái `shipping`, User không được phép tự hủy — chỉ Admin mới có thể thao tác" (Nguồn: SRS FR-10).

* Quy tắc hủy tại phân hệ Mobile: Chức năng hủy đơn hàng chỉ được thực hiện khi đơn ở trạng thái `pending` hoặc `confirmed` (Nguồn: SRS FR-20).

* Mô tả API tại API Spec: "Chuyển trạng thái đơn hàng sang `canceled`. Chỉ được thực hiện khi đơn hàng chưa giao." (Nguồn: API Spec 4.6).

* **Ràng buộc trạng thái kết thúc (Final States):**
* Trạng thái `delivered` và `canceled` là trạng thái kết thúc — không được phép chuyển sang bất kỳ trạng thái nào khác (Nguồn: SRS FR-10).

* Mọi chuyển đổi không hợp lệ phải trả về lỗi với thông báo phù hợp (Nguồn: SRS FR-10).

* **Quyền sở hữu đơn hàng (Ownership & Access Control):**
* Người dùng thông thường chỉ được xem và thao tác với đơn hàng của chính mình (Nguồn: SRS FR-11).

* Admin có quyền quản lý toàn bộ đơn hàng của tất cả người dùng và chuyển đổi trạng thái đơn hàng theo đúng máy trạng thái (Nguồn: SRS FR-18).

---

### 2. Mâu thuẫn giữa hai tài liệu và những điều tài liệu không nêu

* **Mâu thuẫn về điều kiện được hủy và trạng thái `shipping`:**
* *Mô tả mâu thuẫn:* API Spec 4.6 chỉ ghi điều kiện chung: "Chỉ được thực hiện khi đơn hàng chưa giao". Trong khi đó, SRS FR-10 quy định chi tiết bằng sơ đồ (chỉ cho phép `[User/Admin hủy]` tại `pending` và `confirmed`), nhưng phần văn bản của SRS FR-10 lại ghi: "Khi đơn hàng đã ở trạng thái `shipping`, User không được phép tự hủy — chỉ Admin mới có thể thao tác" (ngụ ý Admin có thể hủy ở `shipping`, dù sơ đồ không có mũi tên). Đồng thời SRS FR-20 khẳng định lại chỉ được hủy khi `pending` hoặc `confirmed`.

* *Đề xuất:* **ASSUMPTION 01:** Đối với User, chỉ được phép hủy khi đơn ở trạng thái `pending` hoặc `confirmed`; các trạng thái `shipping`, `delivered`, `canceled` sẽ bị từ chối. Đối với Admin, khi gọi endpoint này tại trạng thái `shipping`, hệ thống chấp nhận chuyển sang `canceled` nếu áp dụng theo quy tắc ưu tiên quyền Admin tại văn bản SRS FR-10, hoặc từ chối nếu áp dụng nghiêm ngặt theo sơ đồ hình vẽ SRS FR-10.

* **Tài liệu không nêu vai trò được phép gọi endpoint `PUT /api/orders/:id/cancel`:**
* *Nội dung chưa nêu:* API Spec 4.6 đặt endpoint này trong mục 4 (Người dùng thông thường). Phân hệ Admin có một API riêng là `PUT /api/admin/orders/:id/status` (API Spec 6.2) để đổi trạng thái. Tài liệu không nêu rõ Admin có được phép dùng token của mình để gọi trực tiếp `PUT /api/orders/:id/cancel` hay không.

* *Đề xuất:* **ASSUMPTION 02:** Endpoint `PUT /api/orders/:id/cancel` mở cho cả User (hủy đơn của mình) và Admin (hủy đơn bất kỳ).

* **Tài liệu không nêu kiểm soát quyền sở hữu (IDOR) và mã lỗi tương ứng:**
* *Nội dung chưa nêu:* Tài liệu không nêu phản hồi khi User A gọi hủy đơn hàng của User B (dù SRS FR-11 cấm User xem đơn của người khác).

* *Đề xuất:* **ASSUMPTION 03:** Khi User A cố gắng hủy đơn của User B, hệ thống phải từ chối truy cập để bảo vệ dữ liệu, trả về mã lỗi chấp nhận là `403 Forbidden` hoặc `404 Not Found` (để ẩn sự tồn tại của đơn hàng).

* **Tài liệu không nêu mã trạng thái HTTP (Status Code) và Response Body:**
* *Nội dung chưa nêu:* API Spec 4.6 không quy định mã HTTP status code thành công (200 hay 204), cấu trúc body trả về khi thành công, cũng như các mã lỗi khi thất bại (400, 401, 403, 404, 409, 422).

* *Đề xuất:* **ASSUMPTION 04:** Thành công trả về `200 OK` (hoặc `204 No Content`). Lỗi xác thực thiếu/sai token trả về `401 Unauthorized`. Lỗi không có quyền thao tác trên đơn người khác trả về `403 Forbidden` hoặc `404 Not Found`. Lỗi vi phạm nghiệp vụ (sai trạng thái chuyển đổi) trả về `400 Bad Request` hoặc `422 Unprocessable Entity`. Lỗi không tìm thấy ID trả về `404 Not Found`.

* **Tài liệu không nêu Request Body của API:**
* *Nội dung chưa nêu:* API Spec 4.6 không mô tả Body JSON (để trống). Không nêu rõ nếu client gửi kèm body (ví dụ lý do hủy) thì hệ thống chấp nhận hay từ chối.

* *Đề xuất:* **ASSUMPTION 05:** Endpoint không yêu cầu Request Body (chấp nhận body rỗng hoặc không có body). Nếu có body gửi kèm, hệ thống bỏ qua và không làm thay đổi hành vi hủy.

* **Tài liệu không nêu định dạng và giới hạn của tham số `:id`:**
* *Nội dung chưa nêu:* API Spec 4.6 chỉ ghi `:id`, không quy định kiểu dữ liệu (số nguyên, chuỗi UUID...) hay giới hạn độ dài.

* *Đề xuất:* **ASSUMPTION 06:** Tham số `:id` được giả định là số nguyên dương (`integer > 0`) tương ứng với khóa chính tự tăng của SQLite (như định dạng trả về tại API Spec 1.1 `id: 1`). Các định dạng chữ cái, ký tự đặc biệt, số âm hoặc số 0 được coi là không hợp lệ.

* **Tài liệu không nêu phản hồi khi hủy lại đơn hàng đã hủy (`canceled`):**
* *Nội dung chưa nêu:* SRS FR-10 cấm chuyển trạng thái từ `canceled` sang trạng thái khác. Nhưng tài liệu không nêu rõ nếu gọi hủy một đơn vốn đã ở trạng thái `canceled` (tính lũy thừa/idempotency hay báo lỗi vi phạm trạng thái kết thúc).

* *Đề xuất:* **ASSUMPTION 07:** Chuyển đổi từ `canceled` sang `canceled` bị coi là vi phạm ràng buộc trạng thái kết thúc (Final State) theo SRS FR-10. Hệ thống phải từ chối với mã lỗi `400 Bad Request` hoặc `409 Conflict` / `422 Unprocessable Entity`, không được trả về thành công giả tạo hoặc mã `500`.

---

### 3. Bảng tham số đầu vào

| Tên tham số | Vị trí | Kiểu dữ liệu | Bắt buộc | Ràng buộc giá trị theo tài liệu | Giá trị hợp lệ giả định (ASSUMPTION) | Nguồn |
| --- | --- | --- | --- | --- | --- | --- |
| `id` | Path Param | Không nêu (ASSUMPTION: Integer) | Có | Không nêu giới hạn hay định dạng cụ thể | Số nguyên dương (`> 0`) của đơn hàng cần hủy | API Spec 4.6 |
| `Authorization` | Header | String | Có | Bắt đầu bằng chuỗi `Bearer <token>`, chứa JWT Token hợp lệ | Chuỗi JWT hợp lệ cấp sau khi đăng nhập | API Spec 4, SRS SEC-02 |
| Request Body | Body | Không nêu | Không | Không có body nào được mô tả trong đặc tả | Không gửi body hoặc gửi body rỗng `{}` | API Spec 4.6 |

---

### 4. Bảng chuyển trạng thái theo FR-10

| Trạng thái hiện tại | User hủy | Admin hủy | Kết quả mong đợi | Nguồn |
| --- | --- | --- | --- | --- |
| `pending` | Hợp lệ | Hợp lệ | Đơn hàng chuyển sang `canceled`; HTTP 200 OK | SRS FR-10, API Spec 4.6 |
| `confirmed` | Hợp lệ | Hợp lệ | Đơn hàng chuyển sang `canceled`; HTTP 200 OK | SRS FR-10, API Spec 4.6 |
| `shipping` | Không hợp lệ (Bị cấm) | Hợp lệ theo văn bản FR-10 (Không nêu trên sơ đồ) | User: Từ chối hủy (HTTP 400 hoặc 403), giữ nguyên `shipping`. Admin: Chuyển sang `canceled` (HTTP 200) hoặc Từ chối (HTTP 400 nếu theo sơ đồ) | SRS FR-10, API Spec 4.6 |
| `delivered` | Không hợp lệ (Bị cấm) | Không hợp lệ (Bị cấm) | Từ chối hủy (HTTP 400 hoặc 422), giữ nguyên `delivered` (Final State) | SRS FR-10, API Spec 4.6 |
| `canceled` | Không hợp lệ (Bị cấm) | Không hợp lệ (Bị cấm) | Từ chối hủy (HTTP 400, 409 hoặc 422), giữ nguyên `canceled` (Final State) | SRS FR-10

# Prompt 2

BƯỚC 2 (CHƯA sinh test case đầy đủ). Lập:
A) Domain partition + BVA, mỗi lớp có mã (ID-V1, ID-I1, AU-I1, ST-...):

* path param id: id của chính user ở từng trạng thái (pending, confirmed,
     shipping, delivered, canceled); id của user khác; id không tồn tại;
     id sai định dạng (chữ, âm, 0, số thập phân, rất lớn, ký tự đặc biệt/SQL, rỗng).
* Authorization: hợp lệ (user thường), hợp lệ (admin), thiếu, sai định dạng,
     token rác, token hết hạn.
* body: không gửi, {}, có trường status hoặc user_id.
B) Bảng chuyển trạng thái đầy đủ: 5 trạng thái x 2 tác nhân (User, Admin) x
   sự kiện "hủy"; mỗi ô đánh dấu hợp lệ / không hợp lệ / không nêu rõ (ASSUMPTION),
   kèm nguồn.
C) Cách đưa một đơn hàng về từng trạng thái để làm tiền điều kiện, dựa trên các
   API trong API Spec (thêm giỏ, checkout, đổi trạng thái admin): nêu từng bước
   và biến lưu id.
Không sinh test case.

## Answer

### A) Domain Partition & BVA (Phân vùng tương đương và Phân tích giá trị biên)

#### 1. Tham số `path param id`

*Phân vùng theo quyền sở hữu và trạng thái đơn hàng:*

* `ID-V1`: ID đơn hàng thuộc về chính User, trạng thái hiện tại là `pending` (Hợp lệ).

* `ID-V2`: ID đơn hàng thuộc về chính User, trạng thái hiện tại là `confirmed` (Hợp lệ).

* `ID-I1`: ID đơn hàng thuộc về chính User, trạng thái hiện tại là `shipping` (Không hợp lệ với User theo FR-10; Admin: xem bảng chuyển trạng thái).

* `ID-I2`: ID đơn hàng thuộc về chính User, trạng thái hiện tại là `delivered` (Không hợp lệ - trạng thái kết thúc).

* `ID-I3`: ID đơn hàng thuộc về chính User, trạng thái hiện tại là `canceled` (Không hợp lệ - trạng thái kết thúc).

* `ID-I4`: ID đơn hàng hợp lệ đang ở trạng thái `pending`/`confirmed` nhưng thuộc quyền sở hữu của User khác (Không hợp lệ - vi phạm sở hữu đơn hàng).

* `ID-I5`: ID đơn hàng có định dạng hợp lệ (số nguyên dương) nhưng không tồn tại trong CSDL (Không hợp lệ).

*Phân vùng theo định dạng dữ liệu và BVA (Tài liệu không nêu quy cách parse tham số URL, áp dụng ASSUMPTION 06: `id` là số nguyên dương):*

* `ID-I6`: ID chứa ký tự chữ cái (Ví dụ: `abc`) (Không hợp lệ - sai kiểu dữ liệu).

* `ID-I7`: ID là số nguyên âm (Ví dụ: `-1`) (Không hợp lệ - biên dưới cận kề giá trị dương hợp lệ).

* `ID-I8`: ID bằng `0` (Không hợp lệ - biên dưới ngay sát số nguyên dương `1`).

* `ID-I9`: ID là số thập phân (Ví dụ: `1.5`) (Không hợp lệ - sai kiểu số nguyên).

* `ID-I10`: ID là số nguyên cực lớn vượt giới hạn biểu diễn số 32-bit/64-bit (Ví dụ: `9223372036854775808`) (Không hợp lệ - BVA overflow).

* `ID-I11`: ID chứa ký tự đặc biệt hoặc payload SQL Injection (Ví dụ: `1' OR '1'='1`) (Không hợp lệ - kiểm tra xử lý tham số an toàn).

* `ID-I12`: ID bị để trống trên URL (Ví dụ request: `PUT /api/orders//cancel` hoặc `PUT /api/orders/cancel`) (Không hợp lệ - route không hợp lệ).

#### 2. Header `Authorization`

* `AU-V1`: Header chứa JWT Token hợp lệ của User thông thường sở hữu đơn hàng (Hợp lệ).

* `AU-V2`: Header chứa JWT Token hợp lệ của tài khoản có quyền Admin (`role = 'admin'`) (Hợp lệ).

* `AU-I1`: Hoàn toàn thiếu Header `Authorization` trong request (Không hợp lệ).

* `AU-I2`: Header sai định dạng chuẩn `Bearer <token>` (Ví dụ: chỉ truyền token thuần `{{token}}` hoặc sai schema `Basic {{token}}`) (Không hợp lệ).

* `AU-I3`: Token rác, chuỗi ngẫu nhiên không đúng cấu trúc JWT hoặc sai chữ ký số (Không hợp lệ).

* `AU-I4`: Token JWT có chữ ký đúng nhưng đã hết hạn (expired token) (Không hợp lệ).

#### 3. Phân vùng `Request Body`

*(API Spec 4.6 không mô tả body; tài liệu không nêu quy định xử lý khi có body gửi kèm, áp dụng ASSUMPTION 05)*

* `BD-V1`: Request không gửi kèm body (No Body) (Hợp lệ).

* `BD-V2`: Request gửi body rỗng `{}` (Hợp lệ).

* `BD-E1`: Request gửi kèm body có trường `status` (Ví dụ: `{"status": "delivered"}`) nhằm kiểm tra chống Mass Assignment / Parameter Tampering (Tài liệu không nêu hành vi, mong đợi: hệ thống bỏ qua và không nhận ghi đè trạng thái).

* `BD-E2`: Request gửi kèm body có trường `user_id` (Ví dụ: `{"user_id": 999}`) nhằm kiểm tra chống can thiệp thông tin người thực hiện (Tài liệu không nêu hành vi, mong đợi: hệ thống bỏ qua và giữ nguyên ngữ cảnh token).

---

### B) Bảng chuyển trạng thái đầy đủ (State Transition Matrix)

*Quy ước:*

* Sự kiện kiểm thử: Gửi yêu cầu hủy đơn qua `PUT /api/orders/:id/cancel`.

* Tác nhân: User (chính chủ sở hữu đơn hàng), Admin (quản trị viên hệ thống).

| Trạng thái hiện tại | Tác nhân | Sự kiện | Tính hợp lệ | Hành vi & Trạng thái đích mong đợi | Nguồn trích xuất |
| --- | --- | --- | --- | --- | --- |
| `pending` | User | Hủy | Hợp lệ | Chuyển sang `canceled`; HTTP 200 OK | SRS FR-10, API Spec 4.6 |
| `pending` | Admin | Hủy | Hợp lệ | Chuyển sang `canceled`; HTTP 200 OK | SRS FR-10, API Spec 4.6 |
| `confirmed` | User | Hủy | Hợp lệ | Chuyển sang `canceled`; HTTP 200 OK | SRS FR-10, API Spec 4.6 |
| `confirmed` | Admin | Hủy | Hợp lệ | Chuyển sang `canceled`; HTTP 200 OK | SRS FR-10, API Spec 4.6 |
| `shipping` | User | Hủy | Không hợp lệ (Bị cấm) | Từ chối; giữ nguyên `shipping`; HTTP 400 hoặc 403 (FAIL nếu 500 hoặc đổi sang canceled) | SRS FR-10, SRS FR-20, API Spec 4.6 |
| `shipping` | Admin | Hủy | Không nêu rõ (ASSUMPTION 01) | Phép thử 2 nhánh: Chấp nhận chuyển sang `canceled` (HTTP 200) nếu theo chữ viết FR-10; hoặc Từ chối (HTTP 400) nếu theo sơ đồ FR-10 và FR-20 | SRS FR-10, SRS FR-20, API Spec 4.6 |
| `delivered` | User | Hủy | Không hợp lệ (Bị cấm) | Từ chối; giữ nguyên `delivered` (Final State); HTTP 400 hoặc 422 | SRS FR-10, API Spec 4.6 |
| `delivered` | Admin | Hủy | Không hợp lệ (Bị cấm) | Từ chối; giữ nguyên `delivered` (Final State); HTTP 400 hoặc 422 | SRS FR-10, API Spec 4.6 |
| `canceled` | User | Hủy | Không hợp lệ (Bị cấm) | Từ chối; giữ nguyên `canceled` (Final State / ASSUMPTION 07); HTTP 400 hoặc 409 hoặc 422 | SRS FR-10, API Spec 4.6 |
| `canceled` | Admin | Hủy | Không hợp lệ (Bị cấm) | Từ chối; giữ nguyên `canceled` (Final State / ASSUMPTION 07); HTTP 400 hoặc 409 hoặc 422 | SRS FR-10, API Spec 4.6 |

---

### C) Quy trình thiết lập tiền điều kiện đưa đơn hàng về từng trạng thái

Để thực thi các ca kiểm thử, các biến và bước tạo dữ liệu ban đầu được triển khai dựa trên các API đã mô tả trong tài liệu:

#### 1. Chuẩn bị tài khoản & Token

* Bước S0.1: Đăng nhập tài khoản User test qua `POST /api/login` với body `{"email": "test@eshop.com", "password": "Test1234!"}` (SRS Mục 1, API Spec 1.2).

* Lưu token từ response vào biến `{{user_token}}`.

* Bước S0.2: Đăng nhập tài khoản Admin qua `POST /api/login` với body `{"email": "admin@eshop.com", "password": "Admin123!"}` (SRS Mục 1, API Spec 1.2).

* Lưu token từ response vào biến `{{admin_token}}`.

* Bước S0.3: Đăng ký và đăng nhập tài khoản User phụ (để kiểm tra đơn hàng của user khác):
* `POST /api/register` với body `{"name": "User Secondary", "email": "user2@eshop.com", "password": "Password123!"}` (API Spec 1.1).

* `POST /api/login` với body `{"email": "user2@eshop.com", "password": "Password123!"}` -> Lưu token vào biến `{{user2_token}}`.

#### 2. Quy trình tạo đơn hàng cơ bản (Đạt trạng thái `pending`)

* Bước S1.1: Thêm sản phẩm vào giỏ hàng:
* Gửi `POST /api/cart` kèm Header `Authorization: Bearer {{user_token}}` và body `{"id": 1, "name": "Sản phẩm A", "price": 100000, "quantity": 1}` (API Spec 4.2).

* Bước S1.2: Tiến hành đặt hàng:
* Gửi `POST /api/checkout` kèm Header `Authorization: Bearer {{user_token}}` và body `{"total_amount": 100000, "shipping_address": "123 Le Loi, TP.HCM"}` (API Spec 4.3).

* Trích xuất ID đơn hàng vừa tạo và gán vào biến `{{order_id_pending}}`. Đơn hàng mới tạo mặc định ở trạng thái `pending` theo sơ đồ máy trạng thái (SRS FR-10).

#### 3. Quy trình đưa đơn hàng về trạng thái `confirmed`

* Bước S2.1: Thực hiện lại Bước S1.1 và S1.2 để tạo một đơn hàng mới ở trạng thái `pending`.

* Bước S2.2: Dùng quyền Admin để duyệt đơn:
* Gửi `PUT /api/admin/orders/:id/status` với param `:id` là ID đơn vừa tạo, Header `Authorization: Bearer {{admin_token}}`, body `{"status": "confirmed"}` (API Spec 6.2, SRS FR-10, FR-18).

* Lưu ID đơn hàng này vào biến `{{order_id_confirmed}}`.

#### 4. Quy trình đưa đơn hàng về trạng thái `shipping`

* Bước S3.1: Thực hiện Bước S2.1 và S2.2 để có đơn hàng ở trạng thái `confirmed`.

* Bước S3.2: Dùng quyền Admin chuyển tiếp sang trạng thái giao hàng:
* Gửi `PUT /api/admin/orders/:id/status` với Header `Authorization: Bearer {{admin_token}}`, body `{"status": "shipping"}` (API Spec 6.2, SRS FR-10, FR-18).

* Lưu ID đơn hàng này vào biến `{{order_id_shipping}}`.

#### 5. Quy trình đưa đơn hàng về trạng thái `delivered`

* Bước S4.1: Thực hiện các bước đưa đơn hàng về trạng thái `shipping`.

* Bước S4.2: Dùng quyền Admin chuyển tiếp trạng thái hoàn tất giao hàng:
* Gửi `PUT /api/admin/orders/:id/status` với Header `Authorization: Bearer {{admin_token}}`, body `{"status": "delivered"}` (API Spec 6.2, SRS FR-10, FR-18).

* Lưu ID đơn hàng này vào biến `{{order_id_delivered}}`.

#### 6. Quy trình đưa đơn hàng về trạng thái `canceled`

* Bước S5.1: Thực hiện Bước S1.1 và S1.2 để có đơn hàng mới `pending`.

* Bước S5.2: Gửi yêu cầu hủy qua `PUT /api/orders/:id/cancel` kèm Header `Authorization: Bearer {{user_token}}` (API Spec 4.6, SRS FR-10).

* Lưu ID đơn hàng này vào biến `{{order_id_canceled}}`.

#### 7. Quy trình tạo đơn hàng của User khác (Kiểm thử IDOR)

* Bước S6.1: Dùng `{{user2_token}}` thực hiện `POST /api/cart` và `POST /api/checkout` tương tự mục 2.

* Bước S6.2: Lưu ID đơn hàng vừa tạo của User 2 vào biến `{{order_id_other_user}}`.

# Prompt 3

BƯỚC 3: sinh test case CHỨC NĂNG, PARTITION và STATE TRANSITION (chưa làm
bảo mật nâng cao và schema).
* Phủ mọi lớp ở bước 2 và MỌI ô trong bảng chuyển trạng thái (0-switch).
* Thêm 1-switch cho các chuỗi: hủy 2 lần liên tiếp; hủy đơn đã giao; hủy sau khi
  admin xác nhận; đơn đã hủy rồi admin cố đổi sang trạng thái khác; hủy khi
  đơn đang shipping.
* Cột: ID (TC-OC-001...) | Mã lớp hoặc ô chuyển trạng thái | Mô tả | Tiền điều kiện
  (cách tạo đơn ở trạng thái cần thiết) | Method | Path | Header | Body |
  Expected status (tập chấp nhận) | Expected effect (kèm GET /api/orders/:id xác
  minh status) | FAIL_if | Nguồn | Loại (valid/invalid/exploratory).
* Kèm bảng "Độ phủ" (lớp nào, ô nào chưa có case).

## Answer

### Bảng Test Case: Chức năng, Phân vùng tương đương (Partition) và Chuyển trạng thái (State Transition)

| ID | Mã lớp hoặc ô chuyển trạng thái | Mô tả | Tiền điều kiện | Method | Path | Header | Body | Expected status | Expected effect | FAIL_if | Nguồn | Loại |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-OC-001 | ST-01, ID-V1, AU-V1, BD-V1 | User hủy đơn hàng của mình khi đang ở trạng thái pending (không gửi body) | Thực hiện S0.1 lấy `{{user_token}}`. Thực hiện S1.1, S1.2 tạo đơn hàng pending lưu vào `{{order_id_pending}}`. | PUT | /api/orders/{{order_id_pending}}/cancel | Authorization: Bearer {{user_token}} | Không gửi | 200 or 204 | Gửi GET /api/orders/{{order_id_pending}} với Bearer {{user_token}}, trường status chuyển sang 'canceled' | HTTP code là 500, hoặc không thuộc 200/204, hoặc GET trả về status != 'canceled' | SRS FR-10, API Spec 4.6 | valid |
| TC-OC-002 | ST-02, AU-V2, BD-V1 | Admin hủy đơn hàng của user khi đang ở trạng thái pending (không gửi body) | Thực hiện S0.1 tạo `{{user_token}}`, S1.1, S1.2 tạo đơn `{{order_id_pending}}`. Thực hiện S0.2 lấy `{{admin_token}}`. | PUT | /api/orders/{{order_id_pending}}/cancel | Authorization: Bearer {{admin_token}} | Không gửi | 200 or 204 | Gửi GET /api/orders/{{order_id_pending}} với Bearer {{admin_token}}, trường status chuyển sang 'canceled' | HTTP code là 500, hoặc không thuộc 200/204, hoặc GET trả về status != 'canceled' | SRS FR-10, SRS FR-18, API Spec 4.6 | valid |
| TC-OC-003 | ST-03, SEQ-02, ID-V2, AU-V1, BD-V2 | User hủy đơn hàng sau khi Admin đã xác nhận (confirmed) với body rỗng | Thực hiện S0.1 lấy `{{user_token}}`. Thực hiện S2.1, S2.2 đưa đơn về trạng thái confirmed lưu vào `{{order_id_confirmed}}`. | PUT | /api/orders/{{order_id_confirmed}}/cancel | Authorization: Bearer {{user_token}} | `{}` | 200 or 204 | Gửi GET /api/orders/{{order_id_confirmed}} với Bearer {{user_token}}, trường status chuyển sang 'canceled' | HTTP code là 500, hoặc không thuộc 200/204, hoặc GET trả về status != 'canceled' | SRS FR-10, API Spec 4.6 | valid |
| TC-OC-004 | ST-04, AU-V2, BD-V2 | Admin hủy đơn hàng khi đang ở trạng thái confirmed với body rỗng | Thực hiện S0.2 lấy `{{admin_token}}`. Thực hiện S2.1, S2.2 đưa đơn về trạng thái confirmed lưu vào `{{order_id_confirmed}}`. | PUT | /api/orders/{{order_id_confirmed}}/cancel | Authorization: Bearer {{admin_token}} | `{}` | 200 or 204 | Gửi GET /api/orders/{{order_id_confirmed}} với Bearer {{admin_token}}, trường status chuyển sang 'canceled' | HTTP code là 500, hoặc không thuộc 200/204, hoặc GET trả về status != 'canceled' | SRS FR-10, SRS FR-18, API Spec 4.6 | valid |
| TC-OC-005 | ST-05, SEQ-03, ID-I1, AU-V1, BD-V1 | User cố gắng hủy đơn hàng khi đang ở trạng thái shipping | Thực hiện S0.1 lấy `{{user_token}}`. Thực hiện S3.1, S3.2 đưa đơn về trạng thái shipping lưu vào `{{order_id_shipping}}`. | PUT | /api/orders/{{order_id_shipping}}/cancel | Authorization: Bearer {{user_token}} | Không gửi | 400 or 403 | Gửi GET /api/orders/{{order_id_shipping}} với Bearer {{user_token}}, trường status giữ nguyên là 'shipping' | HTTP code là 500, hoặc trả về 200/204, hoặc GET trả về status == 'canceled' | SRS FR-10, SRS FR-20, API Spec 4.6 | invalid |
| TC-OC-006 | ST-06, AU-V2, BD-V1 | Admin hủy đơn hàng khi đang ở trạng thái shipping (kiểm tra giả định ASSUMPTION 01) | Thực hiện S0.2 lấy `{{admin_token}}`. Thực hiện S3.1, S3.2 đưa đơn về trạng thái shipping lưu vào `{{order_id_shipping}}`. | PUT | /api/orders/{{order_id_shipping}}/cancel | Authorization: Bearer {{admin_token}} | Không gửi | 200 or 400 or 403 | Gửi GET /api/orders/{{order_id_shipping}} với Bearer {{admin_token}}, status là 'canceled' (nếu chấp nhận) hoặc 'shipping' (nếu từ chối) | HTTP code là 500, hoặc trả về 200 nhưng status đơn không đổi, hoặc trả về 4xx nhưng status đơn lại bị đổi | SRS FR-10, API Spec 4.6 | exploratory |
| TC-OC-007 | ST-07, SEQ-04, ID-I2, AU-V1, BD-V1 | User cố gắng hủy đơn hàng đã giao thành công (delivered - trạng thái kết thúc) | Thực hiện S0.1 lấy `{{user_token}}`. Thực hiện S4.1, S4.2 đưa đơn về trạng thái delivered lưu vào `{{order_id_delivered}}`. | PUT | /api/orders/{{order_id_delivered}}/cancel | Authorization: Bearer {{user_token}} | Không gửi | 400 or 422 | Gửi GET /api/orders/{{order_id_delivered}} với Bearer {{user_token}}, trường status giữ nguyên là 'delivered' | HTTP code là 500, hoặc trả về 200/204, hoặc GET trả về status == 'canceled' | SRS FR-10, API Spec 4.6 | invalid |
| TC-OC-008 | ST-08, AU-V2, BD-V1 | Admin cố gắng hủy đơn hàng đã giao thành công (delivered - trạng thái kết thúc) | Thực hiện S0.2 lấy `{{admin_token}}`. Thực hiện S4.1, S4.2 đưa đơn về trạng thái delivered lưu vào `{{order_id_delivered}}`. | PUT | /api/orders/{{order_id_delivered}}/cancel | Authorization: Bearer {{admin_token}} | Không gửi | 400 or 422 | Gửi GET /api/orders/{{order_id_delivered}} với Bearer {{admin_token}}, trường status giữ nguyên là 'delivered' | HTTP code là 500, hoặc trả về 200/204, hoặc GET trả về status == 'canceled' | SRS FR-10, API Spec 4.6 | invalid |
| TC-OC-009 | ST-09, SEQ-01, ID-I3, AU-V1, BD-V1 | User hủy lần 2 đối với một đơn hàng đã ở trạng thái canceled (chuỗi 1-switch hủy 2 lần) | Thực hiện S0.1 lấy `{{user_token}}`. Thực hiện S5.1, S5.2 đưa đơn về trạng thái canceled lưu vào `{{order_id_canceled}}`. | PUT | /api/orders/{{order_id_canceled}}/cancel | Authorization: Bearer {{user_token}} | Không gửi | 400 or 409 or 422 | Gửi GET /api/orders/{{order_id_canceled}} với Bearer {{user_token}}, trường status giữ nguyên là 'canceled' | HTTP code là 500, hoặc trả về 200/204 giả tạo khi vi phạm final state theo ASSUMPTION 07 | SRS FR-10, API Spec 4.6 | invalid |
| TC-OC-010 | ST-10, AU-V2, BD-V1 | Admin hủy đơn hàng đã ở trạng thái canceled | Thực hiện S0.2 lấy `{{admin_token}}`. Thực hiện S5.1, S5.2 đưa đơn về trạng thái canceled lưu vào `{{order_id_canceled}}`. | PUT | /api/orders/{{order_id_canceled}}/cancel | Authorization: Bearer {{admin_token}} | Không gửi | 400 or 409 or 422 | Gửi GET /api/orders/{{order_id_canceled}} với Bearer {{admin_token}}, trường status giữ nguyên là 'canceled' | HTTP code là 500, hoặc trả về 200/204 | SRS FR-10, API Spec 4.6 | invalid |
| TC-OC-011 | SEQ-05, AU-V2 | Admin cố chuyển trạng thái đơn hàng đã canceled sang confirmed (vi phạm final state) | Thực hiện S0.2 lấy `{{admin_token}}`. Chuẩn bị đơn `{{order_id_canceled}}` (đã hủy) qua S5.1 và S5.2. | PUT | /api/admin/orders/{{order_id_canceled}}/status | Authorization: Bearer {{admin_token}} | `{"status": "confirmed"}` | 400 or 409 or 422 | Gửi GET /api/orders/{{order_id_canceled}} với Bearer {{admin_token}}, trường status giữ nguyên là 'canceled' | HTTP code là 500, hoặc trả về 200/204, hoặc GET trả về status == 'confirmed' | SRS FR-10, API Spec 6.2 | invalid |
| TC-OC-012 | ID-I4, AU-V1, BD-V1 | User A cố gắng hủy đơn hàng đang pending thuộc về User B (kiểm soát IDOR) | Thực hiện S0.1 lấy `{{user_token}}`. Thực hiện S0.3, S6.1, S6.2 tạo đơn pending của user B lưu vào `{{order_id_other_user}}`. | PUT | /api/orders/{{order_id_other_user}}/cancel | Authorization: Bearer {{user_token}} | Không gửi | 403 or 404 | Dùng token user B gửi GET /api/orders/{{order_id_other_user}}, status của đơn giữ nguyên là 'pending' | HTTP code là 500, hoặc 200/204, hoặc đơn hàng của user B bị chuyển sang 'canceled' | SRS FR-11, API Spec 4.6 | invalid |
| TC-OC-013 | ID-I5, AU-V1, BD-V1 | Hủy đơn hàng với ID là số nguyên dương nhưng không tồn tại trong hệ thống | Thực hiện S0.1 lấy `{{user_token}}`. Chọn ID số nguyên không tồn tại `999999`. | PUT | /api/orders/999999/cancel | Authorization: Bearer {{user_token}} | Không gửi | 404 | Gửi GET /api/orders/999999 với Bearer {{user_token}} trả về 404 Not Found | HTTP code là 500, hoặc trả về 200/204 | SRS FR-10, API Spec 4.6 | invalid |
| TC-OC-014 | ID-I6, AU-V1, BD-V1 | Hủy đơn hàng với ID chứa ký tự chữ cái (sai kiểu dữ liệu số) | Thực hiện S0.1 lấy `{{user_token}}`. Chuỗi ID kiểm thử là `abc`. | PUT | /api/orders/abc/cancel | Authorization: Bearer {{user_token}} | Không gửi | 400 or 404 | Không có bản ghi nào bị cập nhật trong CSDL | HTTP code là 500, hoặc trả về 200/204 | API Spec 4.6 | invalid |
| TC-OC-015 | ID-I7, AU-V1, BD-V1 | Hủy đơn hàng với ID là số nguyên âm (giá trị biên cận dưới hợp lệ) | Thực hiện S0.1 lấy `{{user_token}}`. Giá trị ID kiểm thử là `-1`. | PUT | /api/orders/-1/cancel | Authorization: Bearer {{user_token}} | Không gửi | 400 or 404 | Không có bản ghi nào bị cập nhật trong CSDL | HTTP code là 500, hoặc trả về 200/204 | API Spec 4.6 | invalid |
| TC-OC-016 | ID-I8, AU-V1, BD-V1 | Hủy đơn hàng với ID bằng 0 (giá trị biên cận kề số dương hợp lệ) | Thực hiện S0.1 lấy `{{user_token}}`. Giá trị ID kiểm thử là `0`. | PUT | /api/orders/0/cancel | Authorization: Bearer {{user_token}} | Không gửi | 400 or 404 | Không có bản ghi nào bị cập nhật trong CSDL | HTTP code là 500, hoặc trả về 200/204 | API Spec 4.6 | invalid |
| TC-OC-017 | ID-I9, AU-V1, BD-V1 | Hủy đơn hàng với ID là số thập phân (sai kiểu số nguyên) | Thực hiện S0.1 lấy `{{user_token}}`. Giá trị ID kiểm thử là `1.5`. | PUT | /api/orders/1.5/cancel | Authorization: Bearer {{user_token}} | Không gửi | 400 or 404 | Không có bản ghi nào bị cập nhật trong CSDL | HTTP code là 500, hoặc trả về 200/204 | API Spec 4.6 | invalid |
| TC-OC-018 | ID-I10, AU-V1, BD-V1 | Hủy đơn hàng với ID là số nguyên cực lớn vượt ngưỡng 64-bit signed int | Thực hiện S0.1 lấy `{{user_token}}`. Giá trị ID kiểm thử là `9223372036854775808`. | PUT | /api/orders/9223372036854775808/cancel | Authorization: Bearer {{user_token}} | Không gửi | 400 or 404 | Không có bản ghi nào bị cập nhật trong CSDL | HTTP code là 500, hoặc trả về 200/204 | API Spec 4.6 | invalid |
| TC-OC-019 | ID-I11, AU-V1, BD-V1 | Hủy đơn hàng với ID chứa ký tự đặc biệt / payload SQL injection quan sát an toàn | Thực hiện S0.1 lấy `{{user_token}}`. Chuỗi ID kiểm thử là `1' OR '1'='1`. | PUT | /api/orders/1'%20OR%20'1'='1/cancel | Authorization: Bearer {{user_token}} | Không gửi | 400 or 404 | Không có bản ghi nào bị cập nhật hoặc rò rỉ lỗi truy vấn cơ sở dữ liệu | HTTP code là 500 (lỗi SQL unhandled), hoặc trả về 200/204 | SRS SEC-05, API Spec 4.6 | invalid |
| TC-OC-020 | ID-I12, AU-V1, BD-V1 | Hủy đơn hàng với ID bị bỏ trống trên path URL | Thực hiện S0.1 lấy `{{user_token}}`. URL request không chứa giá trị id giữa 2 dấu gạch chéo. | PUT | /api/orders//cancel | Authorization: Bearer {{user_token}} | Không gửi | 404 | Không có bản ghi nào bị tác động | HTTP code là 500, hoặc trả về 200/204 | API Spec 4.6 | invalid |
| TC-OC-021 | AU-I1, ID-V1, BD-V1 | Gửi yêu cầu hủy đơn hàng nhưng hoàn toàn không gửi Header Authorization | Tạo đơn `{{order_id_pending}}` qua S1.1, S1.2. Không truyền header Authorization vào request. | PUT | /api/orders/{{order_id_pending}}/cancel | Không có | Không gửi | 401 | Gửi GET /api/orders/{{order_id_pending}} với Bearer {{user_token}}, trạng thái đơn giữ nguyên là 'pending' | HTTP code là 500, hoặc 200/204, hoặc đơn hàng bị hủy | SRS SEC-02, API Spec 4 | invalid |
| TC-OC-022 | AU-I2, ID-V1, BD-V1 | Gửi yêu cầu hủy đơn với Header Authorization sai định dạng tiền tố Bearer | Tạo đơn `{{order_id_pending}}` qua S1.1, S1.2. Thực hiện S0.1 lấy `{{user_token}}`. | PUT | /api/orders/{{order_id_pending}}/cancel | Authorization: {{user_token}} | Không gửi | 401 | Gửi GET /api/orders/{{order_id_pending}} với Bearer {{user_token}}, trạng thái đơn giữ nguyên là 'pending' | HTTP code là 500, hoặc 200/204, hoặc đơn hàng bị hủy | SRS SEC-02, API Spec 4 | invalid |
| TC-OC-023 | AU-I3, ID-V1, BD-V1 | Gửi yêu cầu hủy đơn với JWT token rác / sai chữ ký | Tạo đơn `{{order_id_pending}}` qua S1.1, S1.2. Token rác gán biến `{{garbage_token}}` = `eyJhbGciOiJIUzI1NiJ9.e30.invalid_signature`. | PUT | /api/orders/{{order_id_pending}}/cancel | Authorization: Bearer {{garbage_token}} | Không gửi | 401 or 403 | Gửi GET /api/orders/{{order_id_pending}} với Bearer {{user_token}}, trạng thái đơn giữ nguyên là 'pending' | HTTP code là 500, hoặc 200/204, hoặc đơn hàng bị hủy | SRS SEC-02, API Spec 4 | invalid |
| TC-OC-024 | AU-I4, ID-V1, BD-V1 | Gửi yêu cầu hủy đơn với JWT token đã hết hạn (expired token) | Tạo đơn `{{order_id_pending}}` qua S1.1, S1.2. Biến `{{expired_token}}` sinh từ JWT có trường claim `exp` trong quá khứ. | PUT | /api/orders/{{order_id_pending}}/cancel | Authorization: Bearer {{expired_token}} | Không gửi | 401 | Gửi GET /api/orders/{{order_id_pending}} với Bearer {{user_token}}, trạng thái đơn giữ nguyên là 'pending' | HTTP code là 500, hoặc 200/204, hoặc đơn hàng bị hủy | SRS SEC-02, API Spec 4 | invalid |
| TC-OC-025 | BD-E1, ID-V1, AU-V1 | Gửi yêu cầu hủy đơn kèm body chứa trường status khác nhằm can thiệp dữ liệu | Thực hiện S0.1 lấy `{{user_token}}`. Thực hiện S1.1, S1.2 tạo đơn pending `{{order_id_pending}}`. | PUT | /api/orders/{{order_id_pending}}/cancel | Authorization: Bearer {{user_token}} | `{"status": "delivered"}` | 200 or 204 | Gửi GET /api/orders/{{order_id_pending}} với Bearer {{user_token}}, trạng thái phải là 'canceled' (không nhận delivered) | HTTP code là 500, hoặc status đơn bị ghi đè thành 'delivered' | SRS FR-10, API Spec 4.6 | exploratory |
| TC-OC-026 | BD-E2, ID-V1, AU-V1 | Gửi yêu cầu hủy đơn kèm body chứa trường user_id nhằm can thiệp sở hữu | Thực hiện S0.1 lấy `{{user_token}}`. Thực hiện S1.1, S1.2 tạo đơn pending `{{order_id_pending}}`. | PUT | /api/orders/{{order_id_pending}}/cancel | Authorization: Bearer {{user_token}} | `{"user_id": 999}` | 200 or 204 | Gửi GET /api/orders/{{order_id_pending}} với Bearer {{user_token}}, trạng thái là 'canceled' và user_id không đổi | HTTP code là 500, hoặc quyền sở hữu đơn hàng bị đổi sang user khác | SRS FR-11, API Spec 4.6 | exploratory |

---

### Bảng Độ Phủ (Coverage Matrix)

| Nhóm kiểm thử | Mã lớp / Chuỗi / Ô trạng thái | Trạng thái bao phủ | Test Case ID tương ứng | Ghi chú / Lý do chưa có (nếu có) |
| --- | --- | --- | --- | --- |
| **Path param id** | `ID-V1` (User own order, pending) | Đã phủ | TC-OC-001, TC-OC-021..026 | Đã có test case |
| | `ID-V2` (User own order, confirmed) | Đã phủ | TC-OC-003 | Đã có test case |
| | `ID-I1` (User own order, shipping) | Đã phủ | TC-OC-005 | Đã có test case |
| | `ID-I2` (User own order, delivered) | Đã phủ | TC-OC-007 | Đã có test case |
| | `ID-I3` (User own order, canceled) | Đã phủ | TC-OC-009 | Đã có test case |
| | `ID-I4` (Other user's order) | Đã phủ | TC-OC-012 | Đã có test case |
| | `ID-I5` (Non-existent integer ID) | Đã phủ | TC-OC-013 | Đã có test case |
| | `ID-I6` (Alphabetic ID) | Đã phủ | TC-OC-014 | Đã có test case |
| | `ID-I7` (Negative integer ID) | Đã phủ | TC-OC-015 | Đã có test case |
| | `ID-I8` (Zero ID) | Đã phủ | TC-OC-016 | Đã có test case |
| | `ID-I9` (Decimal ID) | Đã phủ | TC-OC-017 | Đã có test case |
| | `ID-I10` (Overflow integer ID) | Đã phủ | TC-OC-018 | Đã có test case |
| | `ID-I11` (Special characters / SQLi) | Đã phủ | TC-OC-019 | Đã có test case |
| | `ID-I12` (Empty ID in path) | Đã phủ | TC-OC-020 | Đã có test case |
| **Header Authorization** | `AU-V1` (User valid token) | Đã phủ | TC-OC-001, TC-OC-003, TC-OC-005... | Đã có test case |
| | `AU-V2` (Admin valid token) | Đã phủ | TC-OC-002, TC-OC-004, TC-OC-006, TC-OC-008, TC-OC-010, TC-OC-011 | Đã có test case |
| | `AU-I1` (Missing header) | Đã phủ | TC-OC-021 | Đã có test case |
| | `AU-I2` (Malformed prefix) | Đã phủ | TC-OC-022 | Đã có test case |
| | `AU-I3` (Garbage / Invalid signature) | Đã phủ | TC-OC-023 | Đã có test case |
| | `AU-I4` (Expired token) | Đã phủ | TC-OC-024 | Đã có test case |
| **Request Body** | `BD-V1` (No body) | Đã phủ | TC-OC-001, TC-OC-002, TC-OC-005... | Đã có test case |
| | `BD-V2` (Empty JSON `{}`) | Đã phủ | TC-OC-003, TC-OC-004 | Đã có test case |
| | `BD-E1` (Body contains `status`) | Đã phủ | TC-OC-025 | Đã có test case |
| | `BD-E2` (Body contains `user_id`) | Đã phủ | TC-OC-026 | Đã có test case |
| **0-Switch (Bảng trạng thái)** | `ST-01` (pending + User hủy) | Đã phủ | TC-OC-001 | Đã có test case |
| | `ST-02` (pending + Admin hủy) | Đã phủ | TC-OC-002 | Đã có test case |
| | `ST-03` (confirmed + User hủy) | Đã phủ | TC-OC-003 | Đã có test case |
| | `ST-04` (confirmed + Admin hủy) | Đã phủ | TC-OC-004 | Đã có test case |
| | `ST-05` (shipping + User hủy) | Đã phủ | TC-OC-005 | Đã có test case |
| | `ST-06` (shipping + Admin hủy) | Đã phủ | TC-OC-006 | Đã có test case |
| | `ST-07` (delivered + User hủy) | Đã phủ | TC-OC-007 | Đã có test case |
| | `ST-08` (delivered + Admin hủy) | Đã phủ | TC-OC-008 | Đã có test case |
| | `ST-09` (canceled + User hủy) | Đã phủ | TC-OC-009 | Đã có test case |
| | `ST-10` (canceled + Admin hủy) | Đã phủ | TC-OC-010 | Đã có test case |
| **1-Switch (Chuỗi trạng thái)** | `SEQ-01` (Hủy 2 lần liên tiếp) | Đã phủ | TC-OC-009 | Đã có test case |
| | `SEQ-02` (Hủy sau khi Admin xác nhận) | Đã phủ | TC-OC-003 | Đã có test case |
| | `SEQ-03` (Hủy khi đơn đang shipping) | Đã phủ | TC-OC-005 | Đã có test case |
| | `SEQ-04` (Hủy đơn đã giao) | Đã phủ | TC-OC-007 | Đã có test case |
| | `SEQ-05` (Đã hủy, Admin đổi trạng thái khác) | Đã phủ | TC-OC-011 | Đã có test case

# Prompt 4

BƯỚC 4 — BẢO MẬT cho PUT /api/orders/:id/cancel (SEC-02, SEC-03, SEC-05, FR-11,
FR-12). Mỗi case có mức rủi ro. Các nhóm:
a) IDOR/BOLA: user A hủy đơn của user B ở mọi trạng thái; duyệt id tuần tự.
b) Xác thực: thiếu, sai, hết hạn, ký thuật toán none, token của user đã xóa.
c) Phân quyền: token admin gọi endpoint này; user thường cố dùng endpoint admin
   (PUT /api/admin/orders/:id/status) để vượt qua giới hạn hủy.
d) Mass assignment: body {"status":"delivered"}, {"user_id":...}.
e) Injection trong path param id.
f) Đổi HTTP method (GET, POST, DELETE trên cùng đường dẫn).
g) Race condition: hai request hủy đồng thời, trạng thái cuối nhất quán.
h) Lộ thông tin: thông báo lỗi có phân biệt "đơn không tồn tại" và "đơn không
   thuộc về bạn" hay không (user enumeration).
ID bắt đầu từ TC-OC-201, cột như bước 3, kèm bảng "Độ phủ".

## Answer

### Bảng Test Case Bảo Mật cho `PUT /api/orders/:id/cancel`

| ID | Mã lớp kiểm thử | Mức rủi ro | Mô tả | Tiền điều kiện | Method | Path | Header | Body | Expected status | Expected effect | FAIL_if | Nguồn | Loại |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-OC-201 | SEC-IDOR-01 | Cao | User A cố hủy đơn hàng đang pending của User B (BOLA/IDOR) | S0.1 lấy `{{user_a_token}}`. S0.3 đăng ký/đăng nhập user B lấy `{{user_b_token}}`. Dùng token user B tạo đơn pending lưu vào `{{order_b_pending}}`. | PUT | /api/orders/{{order_b_pending}}/cancel | Authorization: Bearer {{user_a_token}} | Không gửi | 403 or 404 | Gửi GET /api/orders/{{order_b_pending}} với Bearer {{user_b_token}}, trường status giữ nguyên là 'pending' | HTTP code là 500, hoặc 200/204, hoặc đơn của user B bị hủy sang 'canceled' | SRS FR-11, SEC-02, API Spec 4.6 | invalid |
| TC-OC-202 | SEC-IDOR-02 | Cao | User A cố hủy đơn hàng đang confirmed của User B (BOLA/IDOR) | Chuẩn bị `{{user_a_token}}`. Dùng `{{user_b_token}}` tạo đơn, admin duyệt lên confirmed lưu vào `{{order_b_confirmed}}`. | PUT | /api/orders/{{order_b_confirmed}}/cancel | Authorization: Bearer {{user_a_token}} | Không gửi | 403 or 404 | Gửi GET /api/orders/{{order_b_confirmed}} với Bearer {{user_b_token}}, trường status giữ nguyên là 'confirmed' | HTTP code là 500, hoặc 200/204, hoặc đơn của user B bị đổi trạng thái | SRS FR-11, SEC-02, API Spec 4.6 | invalid |
| TC-OC-203 | SEC-IDOR-03 | Trung bình | User A cố hủy đơn hàng đang shipping của User B (BOLA/IDOR đa tầng) | Chuẩn bị `{{user_a_token}}`. Dùng `{{user_b_token}}` tạo đơn, admin chuyển lên shipping lưu vào `{{order_b_shipping}}`. | PUT | /api/orders/{{order_b_shipping}}/cancel | Authorization: Bearer {{user_a_token}} | Không gửi | 403 or 404 | Gửi GET /api/orders/{{order_b_shipping}} với Bearer {{user_b_token}}, trường status giữ nguyên là 'shipping' | HTTP code là 500, hoặc 200/204, hoặc đơn của user B bị đổi trạng thái | SRS FR-11, SEC-02, API Spec 4.6 | invalid |
| TC-OC-204 | SEC-IDOR-04 | Trung bình | User A cố hủy đơn hàng đã delivered của User B (BOLA/IDOR trên trạng thái kết thúc) | Chuẩn bị `{{user_a_token}}`. Dùng `{{user_b_token}}` tạo đơn, admin chuyển hoàn tất delivered lưu vào `{{order_b_delivered}}`. | PUT | /api/orders/{{order_b_delivered}}/cancel | Authorization: Bearer {{user_a_token}} | Không gửi | 403 or 404 | Gửi GET /api/orders/{{order_b_delivered}} với Bearer {{user_b_token}}, trường status giữ nguyên là 'delivered' | HTTP code là 500, hoặc 200/204, hoặc đơn của user B bị đổi trạng thái | SRS FR-10, FR-11, API Spec 4.6 | invalid |
| TC-OC-205 | SEC-IDOR-05 | Thấp | User A cố hủy đơn hàng đã canceled của User B (BOLA/IDOR trên đơn đã hủy) | Chuẩn bị `{{user_a_token}}`. Dùng `{{user_b_token}}` tạo đơn pending và tự hủy sang canceled lưu vào `{{order_b_canceled}}`. | PUT | /api/orders/{{order_b_canceled}}/cancel | Authorization: Bearer {{user_a_token}} | Không gửi | 403 or 404 | Gửi GET /api/orders/{{order_b_canceled}} với Bearer {{user_b_token}}, trường status giữ nguyên là 'canceled' | HTTP code là 500, hoặc 200/204 | SRS FR-10, FR-11, API Spec 4.6 | invalid |
| TC-OC-206 | SEC-IDOR-06 | Trung bình | User A quét ID tuần tự (ID enumeration) tăng 1 đơn vị để hủy đơn người khác | S0.1 lấy `{{user_a_token}}`. User A tạo đơn của mình có ID `{{my_order_id}}`. Sinh `{{target_id}}` = `{{my_order_id}}` + 1 (thuộc user khác). | PUT | /api/orders/{{target_id}}/cancel | Authorization: Bearer {{user_a_token}} | Không gửi | 403 or 404 | Gửi GET /api/orders/{{target_id}} với token hợp lệ của chủ đơn, trạng thái đơn không bị đổi sang 'canceled' | HTTP code là 500, hoặc 200/204, hoặc đơn `{{target_id}}` bị hủy | SRS FR-11, SEC-02, API Spec 4.6 | invalid |
| TC-OC-207 | SEC-AUTH-01 | Nghiêm trọng | Xác thực bằng JWT giả mạo sử dụng thuật toán ký "none" (Header alg: none) | Chuẩn bị đơn `{{order_id_pending}}`. Sinh `{{token_alg_none}}` gồm header base64url `{"alg":"none","typ":"JWT"}` ghép payload chứa id của user test và không có chữ ký. | PUT | /api/orders/{{order_id_pending}}/cancel | Authorization: Bearer {{token_alg_none}} | Không gửi | 401 | Gửi GET /api/orders/{{order_id_pending}} với Bearer {{user_token}}, trường status giữ nguyên là 'pending' | HTTP code là 500, hoặc 200/204, hoặc đơn hàng bị hủy thành công | SRS SEC-02, API Spec 4 | invalid |
| TC-OC-208 | SEC-AUTH-02 | Cao | Xác thực bằng token của tài khoản người dùng đã bị xóa khỏi CSDL | Tạo user test phụ qua `POST /api/register`, login lấy `{{deleted_user_token}}` và tạo đơn `{{order_del_user}}`. Admin gọi `DELETE /api/admin/users/:id` xóa user này. | PUT | /api/orders/{{order_del_user}}/cancel | Authorization: Bearer {{deleted_user_token}} | Không gửi | 401 | Gửi GET /api/orders/{{order_del_user}} với Bearer {{admin_token}}, trường status giữ nguyên là 'pending' | HTTP code là 500, hoặc 200/204, hoặc tài khoản đã xóa vẫn thực hiện được nghiệp vụ | SRS SEC-02, FR-19, API Spec 6.1 | invalid |
| TC-OC-209 | SEC-AUTH-03 | Cao | Gọi API hủy đơn nhưng bỏ trống hoàn toàn Header Authorization | Tạo đơn pending lưu `{{order_id_pending}}`. Request gửi đi không kèm header Authorization. | PUT | /api/orders/{{order_id_pending}}/cancel | Không có | Không gửi | 401 | Gửi GET /api/orders/{{order_id_pending}} với Bearer {{user_token}}, trường status giữ nguyên là 'pending' | HTTP code là 500, hoặc 200/204, hoặc đơn bị hủy | SRS SEC-02, API Spec 4 | invalid |
| TC-OC-210 | SEC-AUTH-04 | Cao | Header Authorization sai định dạng tiền tố (dùng schema không hỗ trợ 'Token') | Tạo đơn pending lưu `{{order_id_pending}}`. S0.1 lấy `{{user_token}}`. Gửi header tiền tố `Token {{user_token}}`. | PUT | /api/orders/{{order_id_pending}}/cancel | Authorization: Token {{user_token}} | Không gửi | 401 | Gửi GET /api/orders/{{order_id_pending}} với Bearer {{user_token}}, trường status giữ nguyên là 'pending' | HTTP code là 500, hoặc 200/204 | SRS SEC-02, API Spec 4 | invalid |
| TC-OC-211 | SEC-AUTH-05 | Cao | Xác thực bằng JWT Token đã hết hạn (Claim exp trong quá khứ) | Tạo đơn pending lưu `{{order_id_pending}}`. Sinh `{{expired_token}}` có chữ ký đúng nhưng claim `exp` là timestamp quá khứ. | PUT | /api/orders/{{order_id_pending}}/cancel | Authorization: Bearer {{expired_token}} | Không gửi | 401 | Gửi GET /api/orders/{{order_id_pending}} với Bearer {{user_token}}, trường status giữ nguyên là 'pending' | HTTP code là 500, hoặc 200/204, hoặc đơn bị hủy | SRS SEC-02, API Spec 4 | invalid |
| TC-OC-212 | SEC-AUTHZ-01 | Thấp | Tài khoản Admin gọi trực tiếp endpoint hủy đơn của người dùng | S0.2 lấy `{{admin_token}}`. S1.1, S1.2 tạo đơn pending của user lưu `{{order_id_pending}}`. (Kiểm tra ASSUMPTION 02). | PUT | /api/orders/{{order_id_pending}}/cancel | Authorization: Bearer {{admin_token}} | Không gửi | 200 or 204 | Gửi GET /api/orders/{{order_id_pending}} với Bearer {{admin_token}}, trường status chuyển sang 'canceled' | HTTP code là 500, hoặc trạng thái đơn hàng không cập nhật | SRS FR-10, FR-18, API Spec 4.6 | valid |
| TC-OC-213 | SEC-AUTHZ-02 | Nghiêm trọng | User thường gọi API Admin PUT /api/admin/orders/:id/status để vượt quyền ép hủy đơn shipping | S0.1 lấy `{{user_token}}`. Đưa đơn về shipping lưu vào `{{order_id_shipping}}`. User dùng `{{user_token}}` gọi endpoint Admin. | PUT | /api/admin/orders/{{order_id_shipping}}/status | Authorization: Bearer {{user_token}} | `{"status": "canceled"}` | 401 or 403 | Gửi GET /api/orders/{{order_id_shipping}} với Bearer {{user_token}}, trường status giữ nguyên là 'shipping' | HTTP code là 500, hoặc 200/204, hoặc đơn hàng bị chuyển trạng thái thành công | SRS SEC-03, FR-10, FR-12, API Spec 6.2 | invalid |
| TC-OC-214 | SEC-MASS-01 | Cao | Chèn body status delivered vào request cancel để thử ghi đè trạng thái (Mass Assignment) | S0.1 lấy `{{user_token}}`. Tạo đơn pending `{{order_id_pending}}`. Gửi body ghi đè status mong muốn là 'delivered'. | PUT | /api/orders/{{order_id_pending}}/cancel | Authorization: Bearer {{user_token}} | `{"status": "delivered"}` | 200 or 204 | Gửi GET /api/orders/{{order_id_pending}} với Bearer {{user_token}}, trạng thái phải là 'canceled' | HTTP code là 500, hoặc trạng thái đơn bị ghi đè thành 'delivered' | SRS FR-10, API Spec 4.6 | exploratory |
| TC-OC-215 | SEC-MASS-02 | Cao | Chèn body user_id khác vào request cancel để thử chuyển quyền sở hữu (Mass Assignment) | S0.1 lấy `{{user_token}}`. Tạo đơn pending `{{order_id_pending}}`. Gửi kèm body chứa trường `{"user_id": 999}`. | PUT | /api/orders/{{order_id_pending}}/cancel | Authorization: Bearer {{user_token}} | `{"user_id": 999}` | 200 or 204 | Gửi GET /api/orders/{{order_id_pending}} với Bearer {{user_token}}, trạng thái là 'canceled' và user_id sở hữu không đổi | HTTP code là 500, hoặc quyền sở hữu đơn hàng bị chuyển sang id 999 | SRS FR-11, SEC-06, API Spec 4.6 | exploratory |
| TC-OC-216 | SEC-INJ-01 | Nghiêm trọng | SQL Injection trên path param id bằng biểu thức quan sát an toàn (boolean logic) | S0.1 lấy `{{user_token}}`. Tạo đơn pending `{{order_id_pending}}`. Truyền id kiểm thử là `{{order_id_pending}}' OR '1'='1`. | PUT | /api/orders/{{order_id_pending}}'%20OR%20'1'='1/cancel | Authorization: Bearer {{user_token}} | Không gửi | 400 or 404 | Gửi GET /api/orders/{{order_id_pending}} với Bearer {{user_token}}, đơn giữ nguyên trạng thái; CSDL không lỗi crash | HTTP code là 500, hoặc rò rỉ cú pháp lỗi SQLite, hoặc cập nhật hàng loạt đơn khác | SRS SEC-05, API Spec 4.6 | invalid |
| TC-OC-217 | SEC-INJ-02 | Cao | Path Traversal / Injection trên path param id bằng ký tự đường dẫn tương đối | S0.1 lấy `{{user_token}}`. Chuỗi path param kiểm thử là `..%2F..%2Fapi`. | PUT | /api/orders/..%2F..%2Fapi/cancel | Authorization: Bearer {{user_token}} | Không gửi | 400 or 404 | Không làm rò rỉ cấu trúc tệp thư mục hoặc crash server | HTTP code là 500, hoặc trả về mã 200/204 bất thường | SRS SEC-05, API Spec 4.6 | invalid |
| TC-OC-218 | SEC-MTH-01 | Thấp | Kiểm tra thay đổi HTTP Method sang GET trên đường dẫn /api/orders/:id/cancel | S0.1 lấy `{{user_token}}`. Tạo đơn pending `{{order_id_pending}}`. Gửi request với method GET. | GET | /api/orders/{{order_id_pending}}/cancel | Authorization: Bearer {{user_token}} | Không gửi | 404 or 405 | Gửi GET /api/orders/{{order_id_pending}} với Bearer {{user_token}}, trạng thái đơn giữ nguyên là 'pending' | HTTP code là 500, hoặc 200 làm đơn bị hủy qua phương thức GET | API Spec 4.6 | invalid |
| TC-OC-219 | SEC-MTH-02 | Thấp | Kiểm tra thay đổi HTTP Method sang POST trên đường dẫn /api/orders/:id/cancel | S0.1 lấy `{{user_token}}`. Tạo đơn pending `{{order_id_pending}}`. Gửi request với method POST. | POST | /api/orders/{{order_id_pending}}/cancel | Authorization: Bearer {{user_token}} | Không gửi | 404 or 405 | Gửi GET /api/orders/{{order_id_pending}} với Bearer {{user_token}}, trạng thái đơn giữ nguyên là 'pending' | HTTP code là 500, hoặc 200 làm đơn bị chuyển đổi | API Spec 4.6 | invalid |
| TC-OC-220 | SEC-MTH-03 | Thấp | Kiểm tra thay đổi HTTP Method sang DELETE trên đường dẫn /api/orders/:id/cancel | S0.1 lấy `{{user_token}}`. Tạo đơn pending `{{order_id_pending}}`. Gửi request với method DELETE. | DELETE | /api/orders/{{order_id_pending}}/cancel | Authorization: Bearer {{user_token}} | Không gửi | 404 or 405 | Gửi GET /api/orders/{{order_id_pending}} với Bearer {{user_token}}, trạng thái đơn giữ nguyên là 'pending' | HTTP code là 500, hoặc 200 làm bản ghi đơn hàng bị xóa khỏi DB | API Spec 4.6 | invalid |
| TC-OC-221 | SEC-RACE-01 | Trung bình | Gửi 2 request hủy đồng thời trên cùng một đơn hàng pending (Race Condition kiểm tra tính nhất quán) | S0.1 lấy `{{user_token}}`. Tạo đơn pending `{{order_id_pending}}`. Dùng script/công cụ gửi đồng thời 2 request cancel song song. | PUT | /api/orders/{{order_id_pending}}/cancel | Authorization: Bearer {{user_token}} | Không gửi | 200 or 204 (cho req đầu) & 400 or 409 or 422 (cho req sau) | Gửi GET /api/orders/{{order_id_pending}} với Bearer {{user_token}}, trạng thái cuối cùng là 'canceled' nhất quán | Cả 2 request đều trả về 500, hoặc deadlock CSDL, hoặc trạng thái cuối bị sai lệch | SRS FR-10, API Spec 4.6 | exploratory |
| TC-OC-222 | SEC-INFO-01 | Thấp | Kiểm tra rò rỉ thông tin (Information Disclosure) giữa ID không tồn tại và ID của user khác | S0.1 lấy `{{user_token}}`. Chuẩn bị ID không tồn tại `999999` và ID `{{order_b_pending}}` của user B. So sánh response message. | PUT | /api/orders/999999/cancel | Authorization: Bearer {{user_token}} | Không gửi | 404 (hoặc 403 đồng nhất) | Phản hồi không được để lộ rõ chi tiết nội bộ giúp kẻ tấn công phân biệt được ID nào có thật của người khác | Response trả về lỗi 500, hoặc rò rỉ stack trace/schema CSDL (Tài liệu không nêu quy chuẩn message, ASSUMPTION 04) | SRS FR-02, SEC-02, API Spec 4.6 | exploratory |

---

### Bảng Độ Phủ Bảo Mật (Security Coverage Matrix)

| Nhóm bảo mật | Hạng mục kiểm tra | Mã kiểm thử | Trạng thái | Test Case ID |
| --- | --- | --- | --- | --- |
| **a) IDOR / BOLA** | Hủy đơn của user khác ở trạng thái `pending` | `SEC-IDOR-01` | Đã phủ | TC-OC-201 |
| | Hủy đơn của user khác ở trạng thái `confirmed` | `SEC-IDOR-02` | Đã phủ | TC-OC-202 |
| | Hủy đơn của user khác ở trạng thái `shipping` | `SEC-IDOR-03` | Đã phủ | TC-OC-203 |
| | Hủy đơn của user khác ở trạng thái `delivered` | `SEC-IDOR-04` | Đã phủ | TC-OC-204 |
| | Hủy đơn của user khác ở trạng thái `canceled` | `SEC-IDOR-05` | Đã phủ | TC-OC-205 |
| | Quét/Dò ID tuần tự của người khác | `SEC-IDOR-06` | Đã phủ | TC-OC-206 |
| **b) Xác thực (Authentication)** | Token ký thuật toán `none` (`alg: none`) | `SEC-AUTH-01` | Đã phủ | TC-OC-207 |
| | Token của người dùng đã bị xóa khỏi hệ thống | `SEC-AUTH-02` | Đã phủ | TC-OC-208 |
| | Hoàn toàn thiếu Header Authorization | `SEC-AUTH-03` | Đã phủ | TC-OC-209 |
| | Header sai định dạng chuẩn `Bearer` | `SEC-AUTH-04` | Đã phủ | TC-OC-210 |
| | Token JWT đã hết hạn (`exp` quá khứ) | `SEC-AUTH-05` | Đã phủ | TC-OC-211 |
| **c) Phân quyền (Authorization)** | Admin gọi endpoint của user (kiểm tra phân quyền) | `SEC-AUTHZ-01` | Đã phủ | TC-OC-212 |
| | User gọi API Admin `PUT /api/admin/orders/:id/status` để vượt quyền | `SEC-AUTHZ-02` | Đã phủ | TC-OC-213 |
| **d) Mass Assignment** | Gửi body `{"status": "delivered"}` trên API cancel | `SEC-MASS-01` | Đã phủ | TC-OC-214 |
| | Gửi body `{"user_id": 999}` trên API cancel | `SEC-MASS-02` | Đã phủ | TC-OC-215 |
| **e) Injection** | SQL Injection trên path param `id` | `SEC-INJ-01` | Đã phủ | TC-OC-216 |
| | Path Traversal trên path param `id` | `SEC-INJ-02` | Đã phủ | TC-OC-217 |
| **f) Method Tampering** | Đổi phương thức HTTP sang `GET` | `SEC-MTH-01` | Đã phủ | TC-OC-218 |
| | Đổi phương thức HTTP sang `POST` | `SEC-MTH-02` | Đã phủ | TC-OC-219 |
| | Đổi phương thức HTTP sang `DELETE` | `SEC-MTH-03` | Đã phủ | TC-OC-220 |
| **g) Race Condition** | Hai request hủy đồng thời cùng thời điểm trên 1 đơn | `SEC-RACE-01` | Đã phủ | TC-OC-221 |
| **h) Lộ thông tin (Information Leak)** | Kiểm tra phân biệt ID tồn tại/không tồn tại (Enumeration) | `SEC-INFO-01` | Đã phủ | TC-OC-222

# Prompt 5

BƯỚC 5 — SCHEMA VALIDATION cho PUT /api/orders/:id/cancel. Tài liệu không nêu
schema phản hồi. Hãy:
(1) Đề xuất JSON Schema (draft-07) cho: phản hồi hủy thành công, lỗi 400 (không
    được hủy), 401/403, 404, và GET /api/orders/:id sau khi hủy (status =
    "canceled"). Đánh dấu rõ ASSUMPTION.
(2) Sinh test case schema: Content-Type JSON; kiểu từng trường (id, total_amount,
    status, created_at...); định dạng lỗi thống nhất; không lộ dữ liệu nhạy cảm;
    GET /api/orders/my-orders sau khi hủy hiển thị đúng status.
(3) Mỗi case có sẵn đoạn pm.test hoặc JSON Schema ngắn gọn.
ID bắt đầu từ TC-OC-301, kèm bảng "Độ phủ".

## Answer

### (1) Đề xuất JSON Schema (Draft-07) cho các phản hồi API

Tài liệu API Spec và SRS hoàn toàn không nêu schema chi tiết cho phản hồi của `PUT /api/orders/:id/cancel` cũng như định dạng phản hồi lỗi thống nhất. Dưới đây là các schema đề xuất kèm giả định:

* **ASSUMPTION 08 (Schema Hủy thành công - HTTP 200 OK):** Dựa theo mẫu phản hồi thành công tại API Spec 1.1 (`{"message": "...", "id": 1}`), phản hồi hủy thành công trả về JSON chứa thông điệp, mã đơn và trạng thái mới:



```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "CancelOrderSuccessResponse",
  "type": "object",
  "required": ["message", "id", "status"],
  "additionalProperties": true,
  "properties": {
    "message": { "type": "string", "minLength": 1 },
    "id": { "type": "integer", "minimum": 1 },
    "status": { "type": "string", "const": "canceled" }
  }
}

```

* **ASSUMPTION 09 (Schema Phản hồi lỗi chuẩn - HTTP 400, 401, 403, 404, 422):** Dựa trên yêu cầu không để lộ chi tiết nội bộ (SRS FR-02), hệ thống trả về thông báo lỗi dạng chuỗi nhất quán qua trường `message` hoặc `error`:



```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "ErrorResponse",
  "type": "object",
  "required": ["message"],
  "additionalProperties": false,
  "properties": {
    "message": { "type": "string", "minLength": 1 },
    "statusCode": { "type": "integer" }
  }
}

```

* **ASSUMPTION 10 (Schema Chi tiết đơn hàng `GET /api/orders/:id` sau khi hủy):** Dựa trên các thuộc tính nêu tại SRS FR-11 ("Mã đơn, Ngày đặt, Tổng tiền, Trạng thái hiện tại") và API Spec 4.3 ("total_amount", "shipping_address"):



```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "OrderDetailResponse",
  "type": "object",
  "required": ["id", "total_amount", "status"],
  "additionalProperties": true,
  "properties": {
    "id": { "type": "integer", "minimum": 1 },
    "total_amount": { "type": "number", "minimum": 0 },
    "status": { "type": "string", "const": "canceled" },
    "shipping_address": { "type": "string" },
    "created_at": { "type": "string" }
  }
}

```

---

### (2) & (3) Bảng Test Case Schema Validation

| ID | Mã lớp kiểm thử | Mô tả | Tiền điều kiện | Method | Path | Header | Body | Expected status | Expected effect & Script xác minh (pm.test / JSON Schema) | FAIL_if | Nguồn | Loại |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-OC-301 | SCH-CT-01 | Kiểm tra Content-Type của response hủy đơn thành công là application/json | S0.1 lấy `{{user_token}}`. S1.1, S1.2 tạo đơn pending lưu `{{order_id_pending}}`. | PUT | /api/orders/{{order_id_pending}}/cancel | Authorization: Bearer {{user_token}} | Không gửi | 200 or 204 | `pm.test('Header Content-Type is JSON', () => { if (pm.response.code === 200) pm.expect(pm.response.headers.get('Content-Type')).to.include('application/json'); });` | HTTP code là 500, hoặc trả về 200 nhưng header Content-Type không chứa 'application/json' | API Spec 4.6 | valid |
| TC-OC-302 | SCH-BODY-01 | Kiểm tra JSON schema của response hủy đơn thành công khớp ASSUMPTION 08 | S0.1 lấy `{{user_token}}`. S1.1, S1.2 tạo đơn pending lưu `{{order_id_pending}}`. | PUT | /api/orders/{{order_id_pending}}/cancel | Authorization: Bearer {{user_token}} | Không gửi | 200 or 204 | `pm.test('Validate cancel success schema', () => { if (pm.response.code === 200) { const s = {type:'object', required:['message','id','status'], properties:{message:{type:'string'}, id:{type:'integer'}, status:{const:'canceled'}}}; pm.expect(tv4.validate(pm.response.json(), s)).to.be.true; } });` | HTTP code là 500, hoặc body thiếu id/status/message, hoặc status != 'canceled' | API Spec 4.6 | valid |
| TC-OC-303 | SCH-ERR-400 | Kiểm tra định dạng schema thông báo lỗi 400 khi cố hủy đơn đang shipping | Đưa đơn về shipping lưu vào `{{order_id_shipping}}`. S0.1 lấy `{{user_token}}`. | PUT | /api/orders/{{order_id_shipping}}/cancel | Authorization: Bearer {{user_token}} | Không gửi | 400 or 403 | `pm.test('Validate error 400/403 schema', () => { const b = pm.response.json(); pm.expect(b.message | | b.error).to.be.a('string'); pm.expect(pm.response.headers.get('Content-Type')).to.include('application/json'); });` | HTTP code là 500, hoặc 200/204, hoặc body lỗi không phải JSON chứa trường text thông báo |
| TC-OC-304 | SCH-ERR-401 | Kiểm tra định dạng schema thông báo lỗi 401 khi thiếu token xác thực | Tạo đơn pending lưu `{{order_id_pending}}`. Không truyền Header Authorization. | PUT | /api/orders/{{order_id_pending}}/cancel | Không có | Không gửi | 401 | `pm.test('Validate error 401 schema', () => { const b = pm.response.json(); pm.expect(b.message | | b.error).to.be.a('string'); });` | HTTP code là 500, hoặc trả về HTML thay vì JSON format |
| TC-OC-305 | SCH-ERR-404 | Kiểm tra định dạng schema thông báo lỗi 404 khi hủy ID đơn không tồn tại | S0.1 lấy `{{user_token}}`. ID kiểm thử không tồn tại là `999999`. | PUT | /api/orders/999999/cancel | Authorization: Bearer {{user_token}} | Không gửi | 404 | `pm.test('Validate error 404 schema', () => { const b = pm.response.json(); pm.expect(b.message | | b.error).to.be.a('string'); });` | HTTP code là 500, hoặc trả về 200/204 |
| TC-OC-306 | SCH-GET-01 | Kiểm tra kiểu dữ liệu các trường (id, total_amount, status) qua GET /api/orders/:id | Sau TC-OC-302 hủy đơn thành công `{{order_id_pending}}`. S0.1 lấy `{{user_token}}`. | GET | /api/orders/{{order_id_pending}} | Authorization: Bearer {{user_token}} | Không gửi | 200 | `pm.test('Validate Order Detail schema after canceled', () => { const s = {type:'object', required:['id','total_amount','status'], properties:{id:{type:'integer'}, total_amount:{type:'number'}, status:{const:'canceled'}, created_at:{type:'string'}}}; pm.expect(tv4.validate(pm.response.json(), s)).to.be.true; });` | HTTP code là 500, hoặc thiếu trường bắt buộc, hoặc sai kiểu dữ liệu số, hoặc status != 'canceled' | SRS FR-10, FR-11, API Spec 4.5 | valid |
| TC-OC-307 | SCH-SEC-LEAK | Kiểm tra phản hồi lỗi không làm rò rỉ dữ liệu nhạy cảm (stack trace, path, SQL syntax) | S0.1 lấy `{{user_token}}`. Truyền ID injection an toàn `1' OR '1'='1`. | PUT | /api/orders/1'%20OR%20'1'='1/cancel | Authorization: Bearer {{user_token}} | Không gửi | 400 or 404 | `pm.test('No sensitive info leakage', () => { const t = pm.response.text().toLowerCase(); pm.expect(t).to.not.include('sqlite').and.to.not.include('syntax error').and.to.not.include('node_modules').and.to.not.include('password'); });` | HTTP code là 500, hoặc response text chứa stack trace, đường dẫn thư mục hoặc lỗi SQLite cú pháp | SRS FR-02, SEC-04, SEC-05 | invalid |
| TC-OC-308 | SCH-LIST-01 | Kiểm tra GET /api/orders/my-orders trả về mảng danh sách với đúng status canceled | S0.1 lấy `{{user_token}}`. Đơn `{{order_id_pending}}` đã được hủy thành công sang canceled. | GET | /api/orders/my-orders | Authorization: Bearer {{user_token}} | Không gửi | 200 | `pm.test('My orders contains canceled order with correct schema', () => { const list = pm.response.json(); pm.expect(Array.isArray(list)).to.be.true; const item = list.find(o => o.id === pm.environment.get('order_id_pending')); pm.expect(item).to.exist; pm.expect(item.status).to.eql('canceled'); });` | HTTP code là 500, hoặc response không phải mảng, hoặc đơn hàng đã hủy không có status là 'canceled' | SRS FR-11, API Spec 4.4 | valid |

---

### Bảng Độ Phủ Schema Validation (Schema Coverage Matrix)

| Nhóm kiểm thử Schema | Hạng mục kiểm tra | Mã lớp | Trạng thái | Test Case ID |
| --- | --- | --- | --- | --- |
| **Content-Type** | Kiểm tra header response trả về `application/json` | `SCH-CT-01` | Đã phủ | TC-OC-301 |
| **Success Body Schema** | Cấu trúc phản hồi hủy thành công (id, message, status) | `SCH-BODY-01` | Đã phủ | TC-OC-302 |
| **Error Body Schema** | Cấu trúc lỗi nghiệp vụ 400/403 (không được hủy) | `SCH-ERR-400` | Đã phủ | TC-OC-303 |
| | Cấu trúc lỗi xác thực 401 (thiếu/sai token) | `SCH-ERR-401` | Đã phủ | TC-OC-304 |
| | Cấu trúc lỗi tài nguyên 404 (ID không tồn tại) | `SCH-ERR-404` | Đã phủ | TC-OC-305 |
| **Data Integrity Verification** | Schema chi tiết đơn hàng `GET /api/orders/:id` sau hủy | `SCH-GET-01` | Đã phủ | TC-OC-306 |
| | Schema danh sách đơn hàng cá nhân `GET /api/orders/my-orders` | `SCH-LIST-01` | Đã phủ | TC-OC-308 |
| **Security Leak in Body** | Không để lộ stack trace, cú pháp SQL, biến môi trường | `SCH-SEC-LEAK` | Đã phủ | TC-OC-307

