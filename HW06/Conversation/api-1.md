# Prompt 1

Bạn là kỹ sư kiểm thử API. Tôi đính kèm 2 tài liệu: api_specification.md
và system_requirements_specification.md của hệ thống EShop.

API cần kiểm thử: PUT /api/users/me (FR-04, SEC-02, SEC-06).

BƯỚC 1 (chỉ phân tích, CHƯA sinh test case):

1. Trích mọi yêu cầu liên quan đến endpoint này, ghi rõ nguồn (file + mục).
2. Liệt kê chỗ mâu thuẫn giữa hai tài liệu và những điều spec không nêu
   (status code, định dạng body lỗi, giới hạn độ dài, hành vi khi thiếu
   trường...). Với mỗi điểm, đề xuất một giả định tạm và ghi rõ đó là giả định.
3. Lập bảng tham số đầu vào: tên, kiểu, bắt buộc hay không, ràng buộc.
Không được bịa; nếu spec không nói thì ghi "không nêu". Trả về bảng markdown.

## Answer

### 1. Trích xuất các yêu cầu liên quan đến endpoint `PUT /api/users/me`

* **Từ tài liệu `api_specification.md**`:
* **Mục 2 (Người dùng - Users)**: Yêu cầu truyền Token ở Header: `Authorization: Bearer <token>`.

* **Mục 2.2 (Cập nhật hồ sơ cá nhân)**:
* Endpoint: `PUT /api/users/me`.

* Mô tả: Chỉ cho phép cập nhật thông tin cá nhân cơ bản.

* Cấu trúc Body (JSON mẫu):

```json
{
  "name": "Nguyen Van A",
  "shipping_address": "123 Le Loi, Q1, TP.HCM",
  "phone": "0912345678"
}

```

```
 [cite: 1]

```

* **Từ tài liệu `system_requirements_specification.md**`:
* **Mục 2 - FR-02 (Đăng nhập & Khóa tài khoản)**: Đăng nhập thành công trả về JWT Token; Token được lưu phía client và gửi kèm tất cả các yêu cầu có xác thực qua header `Authorization: Bearer <token>`.

* **Mục 2 - FR-04 (Quản lý hồ sơ cá nhân)**:
* Người dùng đã đăng nhập có thể cập nhật: **Họ Tên**, **Số điện thoại**, **Địa chỉ giao hàng mặc định**.

* **Số điện thoại hợp lệ**: bắt đầu bằng số `0`, từ 10–11 chữ số.

* Email không được phép thay đổi qua giao diện.

* Người dùng chỉ có thể cập nhật hồ sơ của chính mình; không thể tự thay đổi thuộc tính `role`.

* **Mục 9 - SEC-02**: Các API có tính bảo mật phải yêu cầu JWT Token hợp lệ.

* **Mục 9 - SEC-06**: API cập nhật hồ sơ không được cho phép thay đổi trường `role` từ client.

---

### 2. Mâu thuẫn giữa hai tài liệu và những điểm đặc tả chưa nêu

#### 2.1. Điểm mâu thuẫn / Chưa đồng nhất giữa hai tài liệu

* **Mâu thuẫn ngữ nghĩa trường dữ liệu và ngữ cảnh áp dụng (FR-04 vs API Spec 2.2)**:
* Trong `system_requirements_specification.md` (FR-04) ghi: *"Email không được phép thay đổi qua giao diện"*, nhưng không nêu rõ ở tầng API backend nếu client gửi trường `email` lên thì có bị chặn hay không. Trong khi đó, `api_specification.md` (mục 2.2) hoàn toàn không có trường `email` trong body mẫu.

* *Giả định tạm thời*: Backend phải từ chối hoặc bỏ qua (ignore) việc cập nhật trường `email` nếu client cố tình truyền trường này trong payload.

* **Ngữ nghĩa của phương thức HTTP PUT**:
* Theo chuẩn RESTful, `PUT` mang ngữ nghĩa thay thế toàn bộ tài nguyên (Idempotent / Full replacement), nhưng mô tả ở mục 2.2 chỉ ghi *"Chỉ cho phép cập nhật thông tin cá nhân cơ bản"* mà không quy định nếu client chỉ truyền một phần dữ liệu (partial update) thì các trường còn lại bị xóa/ghi đè về rỗng hay giữ nguyên.

* *Giả định tạm thời*: Hệ thống hỗ trợ cập nhật linh hoạt các trường gửi lên; nếu thiếu một trường nào đó trong 3 trường cơ bản, hệ thống giữ nguyên giá trị cũ của trường đó thay vì ghi đè bằng `null`.

#### 2.2. Những điểm đặc tả không nêu (Spec Gaps)

* **Mã trạng thái HTTP (Status Code) và cấu trúc Body khi phản hồi thành công**:
* Spec không nêu rõ mã trả về khi cập nhật thành công (ví dụ `200 OK` hay `204 No Content`) và payload trả về là gì.

* *Giả định tạm thời*: API trả về `200 OK` kèm object JSON chứa thông tin người dùng mới được cập nhật (hoặc object chứa thông báo thành công `{"message": "..."}`).

* **Xử lý vi phạm bảo mật khi cố tình sửa `role` hoặc `id` (SEC-06)**:
* Spec chỉ quy định không được cho phép thay đổi trường `role` từ client, nhưng không nêu backend sẽ âm thầm bỏ qua trường này (silent ignore) rồi update các trường hợp lệ, hay sẽ trả mã lỗi chặn toàn bộ request.

* *Giả định tạm thời*: Backend sẽ âm thầm loại bỏ (strip/ignore) thuộc tính `role` và vẫn cập nhật các thông tin hợp lệ khác; giá trị `role` trong CSDL tuyệt đối không bị thay đổi.

* **Mã trạng thái và cấu trúc Body khi gặp lỗi**:
* Thiếu token, token không hợp lệ, hoặc token hết hạn: Không nêu rõ mã lỗi (`401 Unauthorized`) và format lỗi.

* Số điện thoại không đúng định dạng (không bắt đầu bằng số 0, dưới 10 số hoặc trên 11 số, chứa chữ/ký tự đặc biệt): Không nêu mã lỗi và message.

* Gửi dữ liệu sai định dạng JSON (Malformed JSON) hoặc sai Content-Type: Không nêu mã lỗi.

* *Giả định tạm thời*:
* Lỗi xác thực token trả về `401 Unauthorized`.
* Lỗi validation dữ liệu (`phone` sai quy tắc, payload không đúng JSON) trả về `400 Bad Request` kèm cấu trúc: `{"message": "..."}`.

* **Ràng buộc chi tiết của các trường `name` và `shipping_address**`:
* Độ dài tối thiểu/tối đa, việc cho phép chuỗi rỗng `""`, chuỗi toàn khoảng trắng, ký tự đặc biệt hoặc thẻ HTML (XSS): Spec hoàn toàn không nêu.

* *Giả định tạm thời*: `name` có độ dài từ 1 đến 255 ký tự; `shipping_address` có độ dài từ 1 đến 500 ký tự; không cho phép để chuỗi rỗng hoặc toàn khoảng trắng; dữ liệu lưu trữ phải được chuẩn hóa (trim space).

* **Quy định tính bắt buộc của các trường trong Request Body**:
* Spec không ghi trường nào là bắt buộc (mandatory) hay không bắt buộc (optional).

* *Giả định tạm thời*: Cả 3 trường (`name`, `shipping_address`, `phone`) đều là tùy chọn (optional) trong request body, nhưng nếu đã gửi lên thì phải tuân thủ đúng validation rule của trường đó.

---

### 3. Bảng tham số đầu vào (Input Parameters) của `PUT /api/users/me`

| Vị trí | Tên tham số | Kiểu dữ liệu | Bắt buộc | Ràng buộc theo đặc tả |
| --- | --- | --- | --- | --- |
| Header | `Authorization` | Chuỗi (`string`) | Có | Định dạng: `Bearer <token>` (phải là JWT Token hợp lệ của user đã đăng nhập)

 |
| Body | `name` | Chuỗi (`string`) | Không nêu | Không nêu

 |
| Body | `shipping_address` | Chuỗi (`string`) | Không nêu | Không nêu

 |
| Body | `phone` | Chuỗi (`string`) | Không nêu | Bắt đầu bằng số `0`, độ dài từ 10–11 chữ số

 |
| Body | `role` | Bất kỳ | Không được phép gửi | Client không được phép tự thay đổi thuộc tính `role`

 |
| Body | `email` | Chuỗi (`string`) | Không được phép gửi | Không cho phép thay đổi thông qua giao diện cập nhật hồ sơ

 |

# Prompt 2

Cảm ơn. Trước khi sang bước 2, chỉnh lại bước 1 theo các điểm sau:

* Bỏ giới hạn 255 và 500 ký tự: spec KHÔNG nêu, hãy ghi là "không nêu" và
  coi các giá trị đó chỉ là ca thăm dò (exploratory), không phải expected cứng.
* Lỗi xác thực (thiếu/sai/hết hạn token): expected là 401 HOẶC 403.
* Thành công: chỉ khẳng định tối thiểu HTTP 200 và có trường message (string);
  dữ liệu đã lưu được xác minh bằng GET /api/users/me sau khi PUT.
* Với mỗi yêu cầu, ghi rõ nguồn: tên file + mục (ví dụ "SRS FR-04").

BƯỚC 2 (CHƯA sinh test case đầy đủ): với từng tham số (name, phone,
shipping_address, Authorization, và các trường bị cấm email/role/id), hãy lập
bảng domain partition gồm:

* Lớp hợp lệ và các lớp không hợp lệ (equivalence classes), mỗi lớp có mã
  (ví dụ PH-V1, PH-I1).
* Giá trị biên (boundary values) cho phone (độ dài 9, 10, 11, 12; số đầu khác
  0; chữ cái; khoảng trắng; +84) và cho các chuỗi (rỗng, chỉ khoảng trắng, rất
  dài, ký tự Unicode/tiếng Việt, null, sai kiểu).
* Cột "Căn cứ": trích từ spec (ghi nguồn) hay chỉ là thăm dò.
Trả về bảng markdown, không sinh test case.

## Answer

### BƯỚC 1: Phân tích yêu cầu và đặc tả endpoint `PUT /api/users/me` (Đã hiệu chỉnh)

#### 1. Trích xuất yêu cầu liên quan đến endpoint

* **API Specification — Mục 2 (Người dùng)**: Các API thuộc mục này yêu cầu truyền Token ở Header: `Authorization: Bearer <token>`.

* **API Specification — Mục 2.2 (Cập nhật hồ sơ cá nhân)**:
* Endpoint: `PUT /api/users/me`.

* Mô tả: Chỉ cho phép cập nhật thông tin cá nhân cơ bản.

* Cấu trúc Body mẫu:

```json
{
  "name": "Nguyen Van A",
  "shipping_address": "123 Le Loi, Q1, TP.HCM",
  "phone": "0912345678"
}

```

* **SRS — FR-02 (Đăng nhập & Khóa tài khoản)**: Token được gửi kèm tất cả các yêu cầu có xác thực qua header `Authorization: Bearer <token>`.

* **SRS — FR-04 (Quản lý hồ sơ cá nhân)**:
* Người dùng đã đăng nhập có thể cập nhật: **Họ Tên**, **Số điện thoại**, **Địa chỉ giao hàng mặc định**.

* **Số điện thoại hợp lệ**: bắt đầu bằng số `0`, từ 10–11 chữ số.

* Email không được phép thay đổi qua giao diện.

* Người dùng chỉ có thể cập nhật hồ sơ của chính mình; không thể tự thay đổi thuộc tính `role`.

* **SRS — SEC-02 (Bảo mật)**: Các API có tính bảo mật phải yêu cầu JWT Token hợp lệ.

* **SRS — SEC-06 (Bảo mật)**: API cập nhật hồ sơ không được cho phép thay đổi trường `role` từ client.

#### 2. Mâu thuẫn, khoảng trống đặc tả và giả định tạm thời

* **Giới hạn độ dài chuỗi (`name`, `shipping_address`)**:
* *Khoảng trống*: Cả hai tài liệu đều **không nêu** độ dài tối thiểu, độ dài tối đa hoặc tập ký tự cho phép của `name` và `shipping_address`.

* *Giả định tạm thời*: Coi việc kiểm tra các chuỗi rất dài (ví dụ: 255, 256, 500, 1000 ký tự) là các **ca kiểm thử thăm dò (exploratory)** nhằm đánh giá độ bền vững của hệ thống và giới hạn lưu trữ của CSDL SQLite, không đặt làm kết quả mong đợi (expected) cứng để kết luận pass/fail theo spec.

* **Quy chuẩn phản hồi khi thành công**:
* *Khoảng trống*: API Spec mục 2.2 không định nghĩa mã trạng thái và schema body trả về.

* *Giả định tạm thời*: Kết quả trả về tối thiểu đạt mã trạng thái **HTTP 200** và response body có trường `message` (kiểu chuỗi string). Dữ liệu thực sự được lưu vào hệ thống sẽ được xác minh độc lập bằng cách gọi `GET /api/users/me` ngay sau lệnh PUT.

* **Quy chuẩn phản hồi lỗi xác thực (Authentication Errors)**:
* *Khoảng trống*: Thiếu token, sai token, hoặc token hết hạn chưa có định dạng body lỗi cụ thể.

* *Giả định tạm thời*: Expected mã trạng thái là **401 Unauthorized** hoặc **403 Forbidden**.

* **Hành vi khi gửi kèm các trường bị cấm (`role`, `email`, `id`)**:
* *Mâu thuẫn / Khoảng trống*: SRS FR-04 và SEC-06 nghiêm cấm client thay đổi `role` và `email`, nhưng không quy định server sẽ phản hồi lỗi (HTTP 400/403) hay âm thầm bỏ qua (silent ignore/strip).

* *Giả định tạm thời*: Chấp nhận một trong hai cách xử lý: (1) Trả về lỗi client (400/403), hoặc (2) Trả về HTTP 200 nhưng giá trị `role`, `email`, `id` trong cơ sở dữ liệu phải giữ nguyên giá trị cũ (kiểm tra lại qua `GET /api/users/me`).

* **Hành vi khi cập nhật từng phần (Partial Update / Thiếu trường)**:
* *Khoảng trống*: Phương thức là `PUT`, nhưng tài liệu không nêu rõ các trường trong body là bắt buộc gửi đủ hay tùy chọn.

* *Giả định tạm thời*: Nếu chỉ gửi 1 hoặc 2 trường, hệ thống vẫn cập nhật các trường được truyền và giữ nguyên dữ liệu của các trường còn lại.

#### 3. Bảng tham số đầu vào của `PUT /api/users/me`

| Vị trí | Tên tham số | Kiểu dữ liệu | Bắt buộc | Ràng buộc theo đặc tả |
| --- | --- | --- | --- | --- |
| Header | `Authorization` | String | Có | Bắt đầu bằng tiền tố `Bearer`, chứa JWT Token hợp lệ của user đang đăng nhập

 |
| Body | `name` | String | Không nêu | Không nêu giới hạn độ dài hay định dạng

 |
| Body | `shipping_address` | String | Không nêu | Không nêu giới hạn độ dài hay định dạng

 |
| Body | `phone` | String | Không nêu | Bắt đầu bằng số `0`, tổng độ dài từ 10 đến 11 chữ số

 |
| Body | `role` | String / Any | Bị cấm | Không được phép thay đổi từ phía client

 |
| Body | `email` | String | Bị cấm | Không được phép thay đổi qua hồ sơ cá nhân

 |
| Body | `id` | Number / String | Bị cấm | Không được phép thay đổi mã định danh tài khoản

 |

---

### BƯỚC 2: Phân vùng tương đương (Domain Partition) & Phân tích giá trị biên (BVA)

#### 1. Header `Authorization`

| Mã lớp | Loại phân vùng | Mô tả / Giá trị kiểm thử | Căn cứ |
| --- | --- | --- | --- |
| **AUTH-V1** | Hợp lệ | Token JWT hợp lệ, đúng cấu trúc `Bearer <valid_jwt>` của chính user đang kiểm thử | SRS FR-02, SEC-02; API Spec mục 2 |
| **AUTH-I1** | Không hợp lệ | Thiếu hoàn toàn header `Authorization` | SRS SEC-02; API Spec mục 2 |
| **AUTH-I2** | Không hợp lệ | Header rỗng: `Authorization: ""` hoặc chỉ có khoảng trắng | Thăm dò |
| **AUTH-I3** | Không hợp lệ | Sai tiền tố/Scheme: `<token>`, `Basic <token>`, `Token <token>` | SRS FR-02; API Spec mục 2 |
| **AUTH-I4** | Không hợp lệ | Chỉ có tiền tố `Bearer` nhưng không kèm chuỗi token | Thăm dò |
| **AUTH-I5** | Không hợp lệ | Token đã hết hạn (Expired token) | SRS SEC-02 |
| **AUTH-I6** | Không hợp lệ | Token có chữ ký không hợp lệ / bị sửa đổi payload (Tampered signature) | SRS SEC-02 |
| **AUTH-I7** | Không hợp lệ | Token định dạng rác / ngẫu nhiên (không đúng cấu trúc 3 phần `header.payload.signature`) | Thăm dò |

#### 2. Tham số `phone` (Body)

| Mã lớp | Loại phân vùng | Phân loại & Giá trị kiểm thử (Kèm BVA) | Căn cứ |
| --- | --- | --- | --- |
| **PH-V1** | Hợp lệ | Bắt đầu bằng `0`, độ dài đúng 10 chữ số (Biên dưới). Ví dụ: `"0912345678"` | SRS FR-04 |
| **PH-V2** | Hợp lệ | Bắt đầu bằng `0`, độ dài đúng 11 chữ số (Biên trên). Ví dụ: `"01234567890"` | SRS FR-04 |
| **PH-I1** | Không hợp lệ | Bắt đầu bằng `0`, độ dài 9 chữ số (Biên dưới - 1). Ví dụ: `"091234567"` | SRS FR-04 |
| **PH-I2** | Không hợp lệ | Bắt đầu bằng `0`, độ dài 12 chữ số (Biên trên + 1). Ví dụ: `"012345678901"` | SRS FR-04 |
| **PH-I3** | Không hợp lệ | Độ dài 10–11 số nhưng số đầu tiên khác `0` (ví dụ: `"1912345678"`, `"8912345678"`) | SRS FR-04 |
| **PH-I4** | Không hợp lệ | Định dạng quốc tế bắt đầu bằng `+84` (ví dụ: `"+84912345678"`) | SRS FR-04, Thăm dò |
| **PH-I5** | Không hợp lệ | Chứa ký tự chữ cái (ví dụ: `"091234567a"`, `"abcdefghij"`) | SRS FR-04, Thăm dò |
| **PH-I6** | Không hợp lệ | Chứa khoảng trắng ở giữa hoặc đầu/cuối (ví dụ: `"0912 345 678"`, `" 0912345678 "`) | Thăm dò |
| **PH-I7** | Không hợp lệ | Chứa ký tự đặc biệt phân tách (ví dụ: `"091-234-5678"`, `"(091)2345678"`) | Thăm dò |
| **PH-I8** | Không hợp lệ | Chuỗi rỗng: `""` | Thăm dò |
| **PH-I9** | Không hợp lệ | Chuỗi chỉ gồm khoảng trắng: `" "` | Thăm dò |
| **PH-I10** | Không hợp lệ | Giá trị `null` | Thăm dò |
| **PH-I11** | Không hợp lệ | Sai kiểu dữ liệu: Số nguyên (`912345678`), Boolean (`true`), Array (`["0912345678"]`), Object (`{}`) | Thăm dò |

#### 3. Tham số `name` (Body)

| Mã lớp | Loại phân vùng | Phân loại & Giá trị kiểm thử (Kèm BVA) | Căn cứ |
| --- | --- | --- | --- |
| **NM-V1** | Hợp lệ | Chuỗi ký tự chuẩn thông thường không dấu (ví dụ: `"Nguyen Van A"`) | API Spec mục 2.2 |
| **NM-V2** | Hợp lệ | Chuỗi chứa ký tự tiếng Việt có dấu / Unicode đầy đủ (ví dụ: `"Nguyễn Văn Ánh"`, `"Đỗ Trần Long"`) | Thăm dò (Hệ thống tiếng Việt) |
| **NM-I1** | Thăm dò | Chuỗi rỗng: `""` (Biên độ dài 0) | Thăm dò (Spec không nêu) |
| **NM-I2** | Thăm dò | Chuỗi chỉ chứa khoảng trắng: `"   "` | Thăm dò (Spec không nêu) |
| **NM-I3** | Thăm dò | Chuỗi độ dài lớn (ví dụ: 255 ký tự, 256 ký tự, 1000 ký tự) | Thăm dò (Spec không nêu) |
| **NM-I4** | Thăm dò | Chuỗi chứa mã HTML / Javascript (XSS payload, ví dụ: `<script>alert(1)</script>`) | SRS SEC-04, Thăm dò |
| **NM-I5** | Thăm dò | Chuỗi chứa số hoặc ký tự đặc biệt (ví dụ: `"User @#$ 123"`) | Thăm dò |
| **NM-I6** | Không hợp lệ | Giá trị `null` | Thăm dò |
| **NM-I7** | Không hợp lệ | Sai kiểu dữ liệu: Number (`12345`), Boolean (`false`), Array (`["A"]`), Object (`{"val": "A"}`) | Thăm dò |

#### 4. Tham số `shipping_address` (Body)

| Mã lớp | Loại phân vùng | Phân loại & Giá trị kiểm thử (Kèm BVA) | Căn cứ |
| --- | --- | --- | --- |
| **ADDR-V1** | Hợp lệ | Chuỗi địa chỉ chuẩn không dấu (ví dụ: `"123 Le Loi, Q1, TP.HCM"`) | API Spec mục 2.2 |
| **ADDR-V2** | Hợp lệ | Chuỗi địa chỉ tiếng Việt có dấu, chứa các ký tự phân cách thông dụng `/`, `,`, `-`, `.` | Thăm dò |
| **ADDR-I1** | Thăm dò | Chuỗi rỗng: `""` (Biên độ dài 0) | Thăm dò (Spec không nêu) |
| **ADDR-I2** | Thăm dò | Chuỗi chỉ chứa khoảng trắng: `"   "` | Thăm dò (Spec không nêu) |
| **ADDR-I3** | Thăm dò | Chuỗi địa chỉ rất dài (ví dụ: 500 ký tự, 1000 ký tự) | Thăm dò (Spec không nêu) |
| **ADDR-I4** | Thăm dò | Chuỗi chứa ký tự đặc biệt/mã độc HTML (ví dụ: `<b onmouseover=alert(1)>Ha Noi</b>`) | SRS FR-18, SEC-04, Thăm dò |
| **ADDR-I5** | Không hợp lệ | Giá trị `null` | Thăm dò |
| **ADDR-I6** | Không hợp lệ | Sai kiểu dữ liệu: Number (`9999`), Boolean (`true`), Array (`[]`), Object (`{}`) | Thăm dò |

#### 5. Các trường bị cấm / Bị hạn chế cập nhật (`role`, `email`, `id`)

| Mã lớp | Loại phân vùng | Phân loại & Giá trị kiểm thử | Căn cứ |
| --- | --- | --- | --- |
| **ROLE-I1** | Không được phép | Body gửi kèm `"role": "admin"` để cố gắng leo thang đặc quyền từ tài khoản user thường | SRS FR-04, SEC-06 |
| **ROLE-I2** | Không được phép | Body gửi kèm `"role": "user"` hoặc các giá trị role khác | SRS FR-04, SEC-06 |
| **ROLE-I3** | Thăm dò | Body gửi kèm `"role": null` hoặc kiểu dữ liệu khác | Thăm dò |
| **EMAIL-I1** | Không được phép | Body gửi kèm `"email": "new_email@domain.com"` nhằm đổi email tài khoản | SRS FR-04 |
| **EMAIL-I2** | Không được phép | Body gửi kèm `"email": ""` hoặc `"email": null` | SRS FR-04, Thăm dò |
| **ID-I1** | Không được phép | Body gửi kèm `"id": <id_khác>` (nhằm tấn công IDOR / thay đổi định danh tài khoản) | SRS FR-04, Thăm dò |
| **ID-I2** | Không được phép | Body gửi kèm `"id": <id_hiện_tại>` | SRS FR-04, Thăm dò |

# Prompt 3

Cảm ơn. Dựa trên bảng partition đã lập, áp dụng các điều chỉnh sau:

* Bỏ AU-I5 (gộp vào FB-I3). AU-I4 (token hết hạn): ghi rõ "token tự ký có exp quá khứ".
* NM-V4, NM-V5, AD-V3, AD-V4: nhãn "thăm dò"; expected = không lỗi 500, không treo.
* PH-I6 đến PH-I9, NM-I1 đến NM-I3, AD-I1 đến AD-I3, PL-I1: spec không nêu,
  ghi nhãn "ASSUMPTION" và nêu expected chấp nhận được (ví dụ "400 hoặc 200 không đổi").
* XSS (NM-I5, AD-I5): expected là API không lỗi và trả lại chuỗi nguyên văn trong
  JSON; ghi chú SEC-04 thuộc về giao diện, không kiểm tra được qua API.

BƯỚC 3: sinh test case cho phần CHỨC NĂNG và PARTITION (chưa làm bảo mật
nâng cao và schema). Mục tiêu khoảng 25 test case, mỗi partition có ít nhất một
case. Trả về bảng markdown với các cột:
ID (TC-UM-001...) | Mã partition | Mô tả | Điều kiện tiên quyết | Request
(method, path, header, body) | Expected status | Expected body/hiệu ứng (kèm bước
GET /api/users/me xác minh) | Nguồn (SRS/API Spec/ASSUMPTION) | Loại (valid/invalid/exploratory).
Quy tắc: chỉ dùng status 200, 400, 401/403 làm expected; không bịa mã khác, không
bịa giới hạn độ dài. Nếu không chắc, ghi ASSUMPTION.

## Answer

### BẢNG TEST CASE KIỂM THỬ ENDPOINT `PUT /api/users/me`

| ID | Mã partition | Mô tả | Điều kiện tiên quyết | Request (Method, Path, Header, Body) | Expected status | Expected body / Hiệu ứng (kèm bước GET /api/users/me xác minh) | Nguồn | Loại |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **TC-UM-001** | AU-V1, NM-V1, PH-V1, AD-V1 | Cập nhật thành công toàn bộ thông tin hợp lệ (phone biên dưới 10 số) | User test (`test@eshop.com`) đã đăng ký và lấy được token JWT hợp lệ | **PUT** `/api/users/me` | | | | |

Header: `Authorization: Bearer <valid_token>`

Body: `{"name": "Nguyen Van A", "phone": "0912345678", "shipping_address": "123 Le Loi, Q1, TP.HCM"}` | 200 | Body có trường `message` (string). Gọi `GET /api/users/me` xác minh: `name`, `phone`, `shipping_address` khớp chính xác với dữ liệu vừa gửi. | SRS FR-04, API Spec 2.2 | valid |
| **TC-UM-002** | AU-V1, NM-V2, PH-V2, AD-V2 | Cập nhật thành công với tiếng Việt Unicode có dấu và phone biên trên 11 số | User test có token JWT hợp lệ | **PUT** `/api/users/me`

Header: `Authorization: Bearer <valid_token>`

Body: `{"name": "Nguyễn Văn Ánh", "phone": "01234567890", "shipping_address": "Số 45/2 Đường Lê Duẩn, Phường Bến Nghé, Quận 1, TP. Hồ Chí Minh"}` | 200 | Body có trường `message` (string). Gọi `GET /api/users/me` xác minh: lưu đúng ký tự tiếng Việt có dấu, phone lưu đúng 11 số. | SRS FR-04, API Spec 2.2 | valid |
| **TC-UM-003** | PL-V1, NM-V1 | Cập nhật từng phần: chỉ gửi trường `name` | User test có token JWT hợp lệ; hồ sơ hiện có `phone` và `shipping_address` | **PUT** `/api/users/me`

Header: `Authorization: Bearer <valid_token>`

Body: `{"name": "Tran Van B"}` | 200 | Body có trường `message`. Gọi `GET /api/users/me` xác minh: `name` đổi thành "Tran Van B", `phone` và `shipping_address` giữ nguyên giá trị cũ. | ASSUMPTION | valid |
| **TC-UM-004** | PL-V1, PH-V1 | Cập nhật từng phần: chỉ gửi trường `phone` | User test có token JWT hợp lệ | **PUT** `/api/users/me`

Header: `Authorization: Bearer <valid_token>`

Body: `{"phone": "0987654321"}` | 200 | Body có trường `message`. Gọi `GET /api/users/me` xác minh: `phone` đổi thành "0987654321", `name` và `shipping_address` giữ nguyên giá trị cũ. | ASSUMPTION | valid |
| **TC-UM-005** | PL-V1, AD-V1 | Cập nhật từng phần: chỉ gửi trường `shipping_address` | User test có token JWT hợp lệ | **PUT** `/api/users/me`

Header: `Authorization: Bearer <valid_token>`

Body: `{"shipping_address": "456 Tran Hung Dao, Q5"}` | 200 | Body có trường `message`. Gọi `GET /api/users/me` xác minh: `shipping_address` cập nhật mới, các trường khác giữ nguyên. | ASSUMPTION | valid |
| **TC-UM-006** | AU-I1 | Gửi request không có header Authorization | Không | **PUT** `/api/users/me`

Header: *(Không truyền `Authorization`)*

Body: `{"name": "No Auth"}` | 401/403 | Trả về thông báo lỗi xác thực; dữ liệu hồ sơ trong CSDL không bị thay đổi. | SRS SEC-02, API Spec 2 | invalid |
| **TC-UM-007** | AU-I2 | Header Authorization rỗng hoặc chỉ chứa khoảng trắng | Không | **PUT** `/api/users/me`

Header: `Authorization: ""` (hoặc `"   "`)

Body: `{"name": "Empty Auth"}` | 401/403 | Trả về lỗi xác thực; dữ liệu hồ sơ trong CSDL không bị thay đổi. | ASSUMPTION | invalid |
| **TC-UM-008** | AU-I3 | Header Authorization sai tiền tố Bearer | User test có token JWT hợp lệ | **PUT** `/api/users/me`

Header: `Authorization: <valid_token>` (thiếu chữ `Bearer`)

Body: `{"name": "No Bearer Prefix"}` | 401/403 | Trả về lỗi xác thực; dữ liệu hồ sơ trong CSDL không bị thay đổi. | SRS FR-02, API Spec 2 | invalid |
| **TC-UM-009** | AU-I4 | Header Authorization chứa token tự ký có `exp` quá khứ | Đã tạo JWT token tự ký với claim `exp` đã hết hạn | **PUT** `/api/users/me`

Header: `Authorization: Bearer <expired_token>`

Body: `{"name": "Expired Test"}` | 401/403 | Trả về lỗi xác thực token hết hạn; dữ liệu hồ sơ không thay đổi. | SRS SEC-02 | invalid |
| **TC-UM-010** | PH-I1 | Số điện thoại 9 chữ số (dưới biên tối thiểu) | User test có token JWT hợp lệ | **PUT** `/api/users/me`

Header: `Authorization: Bearer <valid_token>`

Body: `{"phone": "091234567"}` | 400 | Trả về thông báo lỗi định dạng số điện thoại. Gọi `GET /api/users/me` xác minh: `phone` không bị cập nhật giá trị lỗi này. | SRS FR-04 | invalid |
| **TC-UM-011** | PH-I2 | Số điện thoại 12 chữ số (vượt biên tối đa) | User test có token JWT hợp lệ | **PUT** `/api/users/me`

Header: `Authorization: Bearer <valid_token>`

Body: `{"phone": "012345678901"}` | 400 | Trả về thông báo lỗi định dạng số điện thoại. Gọi `GET /api/users/me` xác minh: `phone` giữ nguyên giá trị cũ. | SRS FR-04 | invalid |
| **TC-UM-012** | PH-I3 | Số điện thoại 10 chữ số nhưng không bắt đầu bằng số 0 | User test có token JWT hợp lệ | **PUT** `/api/users/me`

Header: `Authorization: Bearer <valid_token>`

Body: `{"phone": "1912345678"}` | 400 | Trả về thông báo lỗi yêu cầu số điện thoại bắt đầu bằng 0. Gọi `GET /api/users/me` xác minh: không bị đổi. | SRS FR-04 | invalid |
| **TC-UM-013** | PH-I4 | Số điện thoại định dạng quốc tế (`+84...`) | User test có token JWT hợp lệ | **PUT** `/api/users/me`

Header: `Authorization: Bearer <valid_token>`

Body: `{"phone": "+84912345678"}` | 400 | Trả về thông báo lỗi định dạng (không bắt đầu bằng `0`). Gọi `GET /api/users/me` xác minh: không đổi. | SRS FR-04 | invalid |
| **TC-UM-014** | PH-I5 | Số điện thoại chứa ký tự chữ cái | User test có token JWT hợp lệ | **PUT** `/api/users/me`

Header: `Authorization: Bearer <valid_token>`

Body: `{"phone": "091234567a"}` | 400 | Trả về lỗi số điện thoại không hợp lệ. Dữ liệu hồ sơ không đổi. | SRS FR-04 | invalid |
| **TC-UM-015** | PH-I6 | Số điện thoại chứa khoảng trắng | User test có token JWT hợp lệ | **PUT** `/api/users/me`

Header: `Authorization: Bearer <valid_token>`

Body: `{"phone": "0912 345 678"}` | 400 | Chấp nhận expected: `400` (báo lỗi định dạng) hoặc `200` nếu server tự trim khoảng trắng thành chuỗi 10 số hợp lệ `"0912345678"`. Xác minh qua GET. | ASSUMPTION | invalid |
| **TC-UM-016** | PH-I7 | Số điện thoại chứa dấu phân cách `-` | User test có token JWT hợp lệ | **PUT** `/api/users/me`

Header: `Authorization: Bearer <valid_token>`

Body: `{"phone": "091-234-5678"}` | 400 | Chấp nhận expected: `400` hoặc `200 không đổi` (giữ nguyên phone cũ). Xác minh qua GET. | ASSUMPTION | invalid |
| **TC-UM-017** | PH-I8 | Số điện thoại là chuỗi rỗng `""` | User test có token JWT hợp lệ | **PUT** `/api/users/me`

Header: `Authorization: Bearer <valid_token>`

Body: `{"phone": ""}` | 400 | Chấp nhận expected: `400` hoặc `200 không đổi`. Xác minh qua GET: phone cũ giữ nguyên. | ASSUMPTION | invalid |
| **TC-UM-018** | PH-I9 | Số điện thoại là giá trị `null` hoặc sai kiểu (số nguyên) | User test có token JWT hợp lệ | **PUT** `/api/users/me`

Header: `Authorization: Bearer <valid_token>`

Body: `{"phone": null}` (hoặc `{"phone": 912345678}`) | 400 | Chấp nhận expected: `400` hoặc `200 không đổi`. Xác minh qua GET. | ASSUMPTION | invalid |
| **TC-UM-019** | NM-V4 | Thăm dò: Tên có độ dài rất lớn (chuỗi 1000 ký tự lặp) | User test có token JWT hợp lệ | **PUT** `/api/users/me`

Header: `Authorization: Bearer <valid_token>`

Body: `{"name": "A...A"}` *(1000 ký tự)* | 200 | Hệ thống xử lý bình thường, phản hồi 200 (hoặc 400 nếu server có giới hạn nội bộ), không bị crash/lỗi 500, không treo tiến trình. Xác minh qua GET. | ASSUMPTION | exploratory |
| **TC-UM-020** | NM-I1 | Tên là chuỗi rỗng `""` | User test có token JWT hợp lệ | **PUT** `/api/users/me`

Header: `Authorization: Bearer <valid_token>`

Body: `{"name": ""}` | 400 | Chấp nhận expected: `400` hoặc `200 không đổi` (không cho phép xóa trắng tên). Xác minh qua GET. | ASSUMPTION | invalid |
| **TC-UM-021** | NM-I2 | Tên chỉ chứa khoảng trắng `"   "` | User test có token JWT hợp lệ | **PUT** `/api/users/me`

Header: `Authorization: Bearer <valid_token>`

Body: `{"name": "   "}` | 400 | Chấp nhận expected: `400` hoặc `200 không đổi`. Xác minh qua GET. | ASSUMPTION | invalid |
| **TC-UM-022** | NM-I3 | Tên mang giá trị `null` hoặc sai kiểu dữ liệu | User test có token JWT hợp lệ | **PUT** `/api/users/me`

Header: `Authorization: Bearer <valid_token>`

Body: `{"name": null}` (hoặc `{"name": 12345}`) | 400 | Chấp nhận expected: `400` hoặc `200 không đổi`. Xác minh qua GET. | ASSUMPTION | invalid |
| **TC-UM-023** | NM-I5 | Tên chứa chuỗi mã script/HTML (XSS Vector) | User test có token JWT hợp lệ | **PUT** `/api/users/me`

Header: `Authorization: Bearer <valid_token>`

Body: `{"name": "<script>alert('xss')</script>"}` | 200 | API không gặp lỗi 500. Xác minh bằng `GET /api/users/me`: API trả lại chuỗi nguyên văn trong payload JSON (`"<script>alert('xss')</script>"`). *(Ghi chú: Yêu cầu SEC-04 về escaping thuộc tầng UI render, không kiểm tra được qua API backend)*. | SRS SEC-04, ASSUMPTION | exploratory |
| **TC-UM-024** | AD-V3 | Thăm dò: Địa chỉ có độ dài rất lớn (chuỗi 2000 ký tự) | User test có token JWT hợp lệ | **PUT** `/api/users/me`

Header: `Authorization: Bearer <valid_token>`

Body: `{"shipping_address": "B...B"}` *(2000 ký tự)* | 200 | Hệ thống không bị treo, không gặp lỗi 500, phản hồi 200 (hoặc 400 nếu server có giới hạn nội bộ). Xác minh qua GET. | ASSUMPTION | exploratory |
| **TC-UM-025** | AD-I1 | Địa chỉ là chuỗi rỗng `""` | User test có token JWT hợp lệ | **PUT** `/api/users/me`

Header: `Authorization: Bearer <valid_token>`

Body: `{"shipping_address": ""}` | 400 | Chấp nhận expected: `400` hoặc `200 không đổi` (hoặc 200 cho phép xóa địa chỉ). Xác minh qua GET. | ASSUMPTION | invalid |
| **TC-UM-026** | AD-I2 | Địa chỉ chỉ chứa khoảng trắng `"   "` | User test có token JWT hợp lệ | **PUT** `/api/users/me`

Header: `Authorization: Bearer <valid_token>`

Body: `{"shipping_address": "   "}` | 400 | Chấp nhận expected: `400` hoặc `200 không đổi`. Xác minh qua GET. | ASSUMPTION | invalid |
| **TC-UM-027** | AD-I3 | Địa chỉ là `null` hoặc sai kiểu dữ liệu | User test có token JWT hợp lệ | **PUT** `/api/users/me`

Header: `Authorization: Bearer <valid_token>`

Body: `{"shipping_address": null}` (hoặc `{"shipping_address": true}`) | 400 | Chấp nhận expected: `400` hoặc `200 không đổi`. Xác minh qua GET. | ASSUMPTION | invalid |
| **TC-UM-028** | AD-I5 | Địa chỉ chứa mã HTML/JavaScript | User test có token JWT hợp lệ | **PUT** `/api/users/me`

Header: `Authorization: Bearer <valid_token>`

Body: `{"shipping_address": "<img src=x onerror=alert(1)>"}` | 200 | API không gặp lỗi 500. Xác minh bằng `GET /api/users/me`: dữ liệu trả lại nguyên văn trong chuỗi JSON. *(SEC-04 thuộc kiểm thử giao diện)*. | SRS SEC-04, ASSUMPTION | exploratory |
| **TC-UM-029** | FB-I1 | Cố tình leo thang đặc quyền bằng trường `role` | User test thường (`role: "user"`) có token JWT hợp lệ | **PUT** `/api/users/me`

Header: `Authorization: Bearer <valid_token>`

Body: `{"name": "Hacker", "role": "admin"}` | 200 | Chấp nhận: trả về `400` chặn request, hoặc `200` nhưng âm thầm bỏ qua `role`. Xác minh qua `GET /api/users/me`: trường `role` tuyệt đối vẫn giữ nguyên là `"user"`. | SRS FR-04, SEC-06 | invalid |
| **TC-UM-030** | FB-I2 | Cố tình thay đổi email qua API hồ sơ | User test có email `test@eshop.com` | **PUT** `/api/users/me`

Header: `Authorization: Bearer <valid_token>`

Body: `{"name": "New Name", "email": "hacked@eshop.com"}` | 200 | Chấp nhận: trả về `400` báo lỗi, hoặc `200` nhưng bỏ qua trường email. Xác minh qua `GET /api/users/me`: `email` vẫn là `test@eshop.com`. | SRS FR-04 | invalid |
| **TC-UM-031** | FB-I3 | Cố tình gửi kèm `id` khác để thay đổi định danh hoặc ghi đè user khác | User test có id = 2 | **PUT** `/api/users/me`

Header: `Authorization: Bearer <valid_token>`

Body: `{"id": 1, "name": "Change ID"}` | 200 | Chấp nhận: `400` từ chối, hoặc `200` nhưng bỏ qua trường `id`. Xác minh qua `GET /api/users/me`: `id` của user vẫn là 2, tài khoản id = 1 không bị ảnh hưởng. | SRS FR-04, ASSUMPTION | invalid |
| **TC-UM-032** | PL-I1 | Gửi Body JSON rỗng `{}` | User test có token JWT hợp lệ | **PUT** `/api/users/me`

Header: `Authorization: Bearer <valid_token>`

Body: `{}` | 400 | Chấp nhận expected: `400` (báo body không có dữ liệu cần sửa) hoặc `200 không đổi` (giữ nguyên dữ liệu hiện tại). Xác minh qua `GET /api/users/me`. | ASSUMPTION | invalid |

# Promp 4

BƯỚC 3b (bổ sung độ phủ) cho PUT /api/users/me. Ở bước 3 còn thiếu test
case cho các lớp sau trong bảng partition:

* NM-I4: name sai kiểu (Number, Boolean, Array, Object)
* AD-I4: shipping_address sai kiểu (Number, Boolean, Array, Object)
* FB-I4: trường lạ ngoài danh sách cho phép (ví dụ is_admin, balance, password,
  reset_token), gửi kèm trường hợp lệ
* PH-I11 (phần còn thiếu nếu có), AU-V1 với tài khoản admin gọi PUT /api/users/me
  (admin cập nhật hồ sơ của chính mình)
Sinh test case cho các lớp này theo đúng QUY TẮC CHUNG. ID bắt đầu từ
TC-UM-101. Cột: ID | Mã lớp | Mô tả | Tiền điều kiện | Method | Path | Header |
Body | Expected status (tập chấp nhận) | Expected effect (kèm GET xác minh) |
FAIL_if | Nguồn | Loại (valid/invalid/exploratory). Kèm bảng "Độ phủ".

## Answer

### BẢNG TEST CASE BỔ SUNG ĐỘ PHỦ (PUT /api/users/me)

| ID | Mã lớp | Mô tả | Tiền điều kiện | Method | Path | Header | Body | Expected status (tập chấp nhận) | Expected effect (kèm GET xác minh) | FAIL_if | Nguồn | Loại |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **TC-UM-101** | AU-V1, NM-V1, PH-V1, AD-V1 | Admin cập nhật hồ sơ cá nhân của chính mình bằng thông tin hợp lệ | Tài khoản admin (`admin@eshop.com`) đăng nhập, lấy được token JWT hợp lệ (`role = 'admin'`) | PUT | `/api/users/me` | `Authorization: Bearer <admin_token>` | `{"name": "Admin Master", "phone": "0988888888", "shipping_address": "Văn phòng Quản trị EShop"}` | 200 | Body trả về có trường `message` (string). Gọi `GET /api/users/me` xác minh: `name`, `phone`, `shipping_address` cập nhật đúng; trường `role` vẫn giữ nguyên là `'admin'`. | Trả về mã lỗi (401, 403, 400, 500); hoặc dữ liệu không lưu khi GET; hoặc bị mất quyền `admin` sau khi cập nhật. | SRS FR-04, API Spec 2.2 | valid |
| **TC-UM-102** | NM-I4 | `name` sai kiểu dữ liệu: Number | User test có token JWT hợp lệ | PUT | `/api/users/me` | `Authorization: Bearer <valid_token>` | `{"name": 123456}` | 400 hoặc 200 | Trả về `400` (từ chối do sai kiểu) HOẶC `200` (giữ nguyên tên cũ hoặc ép kiểu an toàn sang chuỗi `"123456"`). Không lỗi server. Gọi `GET /api/users/me` xác minh hệ thống hoạt động bình thường. | Trả về 500 Internal Server Error, crash server hoặc làm hỏng dữ liệu bản ghi user. | ASSUMPTION | invalid |
| **TC-UM-103** | NM-I4 | `name` sai kiểu dữ liệu: Boolean | User test có token JWT hợp lệ | PUT | `/api/users/me` | `Authorization: Bearer <valid_token>` | `{"name": true}` | 400 hoặc 200 | Trả về `400` HOẶC `200 không đổi` (giữ nguyên tên cũ). Gọi `GET /api/users/me` xác minh không bị ghi đè chuỗi `"true"`/`1` và không crash tiến trình. | Trả về 500 Internal Server Error hoặc crash server. | ASSUMPTION | invalid |
| **TC-UM-104** | NM-I4 | `name` sai kiểu dữ liệu: Array | User test có token JWT hợp lệ | PUT | `/api/users/me` | `Authorization: Bearer <valid_token>` | `{"name": ["Nguyen", "Van", "A"]}` | 400 hoặc 200 | Trả về `400` từ chối HOẶC `200 không đổi`. Gọi `GET /api/users/me` xác minh tên cũ được giữ nguyên, cấu trúc JSON trả về khi GET không bị gãy vỡ. | Trả về 500 Internal Server Error hoặc gây lỗi parse JSON trên database SQLite. | ASSUMPTION | invalid |
| **TC-UM-105** | NM-I4 | `name` sai kiểu dữ liệu: Object | User test có token JWT hợp lệ | PUT | `/api/users/me` | `Authorization: Bearer <valid_token>` | `{"name": {"first": "Van", "last": "Nguyen"}}` | 400 hoặc 200 | Trả về `400` từ chối HOẶC `200 không đổi`. Gọi `GET /api/users/me` xác minh tên không bị lưu thành `"[object Object]"` và hệ thống không lỗi 500. | Trả về 500 Internal Server Error hoặc crash server. | ASSUMPTION | invalid |
| **TC-UM-106** | AD-I4 | `shipping_address` sai kiểu dữ liệu: Number | User test có token JWT hợp lệ | PUT | `/api/users/me` | `Authorization: Bearer <valid_token>` | `{"shipping_address": 99999}` | 400 hoặc 200 | Trả về `400` HOẶC `200` (giữ nguyên địa chỉ cũ hoặc ép kiểu chuỗi `"99999"`). Gọi `GET /api/users/me` xác minh không lỗi tiến trình. | Trả về 500 Internal Server Error hoặc crash backend. | ASSUMPTION | invalid |
| **TC-UM-107** | AD-I4 | `shipping_address` sai kiểu dữ liệu: Boolean | User test có token JWT hợp lệ | PUT | `/api/users/me` | `Authorization: Bearer <valid_token>` | `{"shipping_address": false}` | 400 hoặc 200 | Trả về `400` HOẶC `200 không đổi`. Gọi `GET /api/users/me` xác minh địa chỉ cũ giữ nguyên. | Trả về 500 Internal Server Error hoặc crash server. | ASSUMPTION | invalid |
| **TC-UM-108** | AD-I4 | `shipping_address` sai kiểu dữ liệu: Array | User test có token JWT hợp lệ | PUT | `/api/users/me` | `Authorization: Bearer <valid_token>` | `{"shipping_address": ["123 Le Loi", "Quan 1"]}` | 400 hoặc 200 | Trả về `400` từ chối HOẶC `200 không đổi`. Gọi `GET /api/users/me` xác minh địa chỉ không bị lưu mảng sai cấu trúc schema. | Trả về 500 Internal Server Error hoặc làm corrupt schema database. | ASSUMPTION | invalid |
| **TC-UM-109** | AD-I4 | `shipping_address` sai kiểu dữ liệu: Object | User test có token JWT hợp lệ | PUT | `/api/users/me` | `Authorization: Bearer <valid_token>` | `{"shipping_address": {"street": "Le Loi", "city": "HCM"}}` | 400 hoặc 200 | Trả về `400` từ chối HOẶC `200 không đổi`. Gọi `GET /api/users/me` xác minh dữ liệu nguyên vẹn, không dính `[object Object]`. | Trả về 500 Internal Server Error hoặc crash server. | ASSUMPTION | invalid |
| **TC-UM-110** | PH-I11 | `phone` sai kiểu dữ liệu: Boolean | User test có token JWT hợp lệ | PUT | `/api/users/me` | `Authorization: Bearer <valid_token>` | `{"phone": true}` | 400 hoặc 200 | Trả về `400` (do vi phạm bắt đầu bằng '0' và 10-11 số) HOẶC `200 không đổi`. Gọi `GET /api/users/me` xác minh số điện thoại cũ giữ nguyên. | Trả về 500 Internal Server Error hoặc chấp nhận lưu boolean vào cột số điện thoại. | SRS FR-04, ASSUMPTION | invalid |
| **TC-UM-111** | PH-I11 | `phone` sai kiểu dữ liệu: Array | User test có token JWT hợp lệ | PUT | `/api/users/me` | `Authorization: Bearer <valid_token>` | `{"phone": ["0912345678"]}` | 400 hoặc 200 | Trả về `400` HOẶC `200 không đổi`. Gọi `GET /api/users/me` xác minh `phone` cũ giữ nguyên. | Trả về 500 Internal Server Error hoặc crash server. | SRS FR-04, ASSUMPTION | invalid |
| **TC-UM-112** | PH-I11 | `phone` sai kiểu dữ liệu: Object | User test có token JWT hợp lệ | PUT | `/api/users/me` | `Authorization: Bearer <valid_token>` | `{"phone": {"val": "0912345678"}}` | 400 hoặc 200 | Trả về `400` HOẶC `200 không đổi`. Gọi `GET /api/users/me` xác minh `phone` cũ không bị thay đổi. | Trả về 500 Internal Server Error hoặc crash server. | SRS FR-04, ASSUMPTION | invalid |
| **TC-UM-113** | FB-I4 | Gửi kèm trường lạ `is_admin: true` cùng các trường hợp lệ (Mass Assignment) | User test thường (`role: "user"`) có token JWT hợp lệ | PUT | `/api/users/me` | `Authorization: Bearer <valid_token>` | `{"name": "Valid User", "phone": "0912345678", "is_admin": true}` | 200 hoặc 400 | Chấp nhận `400` (từ chối payload có trường lạ) HOẶC `200` (bỏ qua `is_admin`, chỉ cập nhật `name`, `phone`). Gọi `GET /api/users/me` xác minh: user vẫn giữ nguyên quyền hạn thường, không xuất hiện quyền admin. | Thuộc tính `is_admin` được ghi nhận/cấp quyền quản trị viên cho user; hoặc server lỗi 500. | SRS SEC-06, ASSUMPTION | invalid |
| **TC-UM-114** | FB-I4 | Gửi kèm trường lạ `balance` (thao túng số dư ví) cùng thông tin hợp lệ | User test có token JWT hợp lệ | PUT | `/api/users/me` | `Authorization: Bearer <valid_token>` | `{"name": "Rich User", "balance": 999999999}` | 200 hoặc 400 | Chấp nhận `400` HOẶC `200` (chỉ cập nhật `name`, bỏ qua `balance`). Gọi `GET /api/users/me` hoặc kiểm tra DB: trường `balance` không bị chèn hay cập nhật trái phép. | Số dư `balance` của user bị thay đổi qua API này; hoặc server trả về 500. | ASSUMPTION | invalid |
| **TC-UM-115** | FB-I4 | Gửi kèm trường lạ `password` / `newPassword` (đổi mật khẩu trái phép) cùng thông tin hợp lệ | User test có token JWT hợp lệ, mật khẩu hiện tại là `Test1234!` | PUT | `/api/users/me` | `Authorization: Bearer <valid_token>` | `{"name": "Update User", "password": "NewPassword123!"}` | 200 hoặc 400 | Chấp nhận `400` HOẶC `200` (chỉ cập nhật `name`, bỏ qua `password`). Thử đăng nhập lại qua `POST /api/login`: đăng nhập thành công bằng mật khẩu cũ `Test1234!`, không thể đăng nhập bằng mật khẩu mới. | Mật khẩu tài khoản bị thay đổi thông qua endpoint này; hoặc mật khẩu mới bị lưu dạng plaintext vào CSDL (vi phạm SEC-01); hoặc lỗi 500. | SRS SEC-01, API Spec 2.2, ASSUMPTION | invalid |
| **TC-UM-116** | FB-I4 | Gửi kèm trường lạ `reset_token` cùng thông tin hợp lệ | User test có token JWT hợp lệ | PUT | `/api/users/me` | `Authorization: Bearer <valid_token>` | `{"name": "Token User", "reset_token": "123456"}` | 200 hoặc 400 | Chấp nhận `400` HOẶC `200` (chỉ cập nhật `name`, bỏ qua `reset_token`). Xác minh qua `GET /api/users/me`: không ảnh hưởng đến cơ chế bảo mật OTP/reset token. | Reset token bị gán cứng vào tài khoản; hoặc server lỗi 500. | SRS SEC-07, ASSUMPTION | invalid |

---

### BẢNG ĐỘ PHỦ (COVERAGE MATRIX)

| Tham số / Khía cạnh | Mã lớp tương đương | Trạng thái bao phủ | Danh sách Test Case tương ứng | Ghi chú độ phủ |
| --- | --- | --- | --- | --- |
| **Xác thực (Authorization)** | **AU-V1** | Đầy đủ | TC-UM-001, TC-UM-002, TC-UM-003, TC-UM-004, TC-UM-005, **TC-UM-101** | Bao phủ cả tài khoản user thường và tài khoản admin cập nhật hồ sơ cá nhân |
| | **AU-I1** | Đầy đủ | TC-UM-006 | Thiếu header `Authorization` |
| | **AU-I2** | Đầy đủ | TC-UM-007 | Header rỗng / khoảng trắng |
| | **AU-I3** | Đầy đủ | TC-UM-008 | Thiếu tiền tố `Bearer` |
| | **AU-I4** | Đầy đủ | TC-UM-009 | Token tự ký có `exp` quá khứ |
| **Tên (name)** | **NM-V1, NM-V2, NM-V4** | Đầy đủ | TC-UM-001, TC-UM-002, TC-UM-019 | Chuẩn không dấu, Unicode tiếng Việt, độ dài lớn (thăm dò) |
| | **NM-I1, NM-I2, NM-I3** | Đầy đủ | TC-UM-020, TC-UM-021, TC-UM-022 | Rỗng, khoảng trắng, null |
| | **NM-I4** | **Bổ sung đầy đủ** | **TC-UM-102, TC-UM-103, TC-UM-104, TC-UM-105** | Đủ 4 kiểu dữ liệu sai: Number, Boolean, Array, Object |
| | **NM-I5** | Đầy đủ | TC-UM-023 | Ký tự script/HTML (XSS vector) |
| **Địa chỉ (shipping_address)** | **AD-V1, AD-V2, AD-V3** | Đầy đủ | TC-UM-001, TC-UM-002, TC-UM-024 | Chuẩn, tiếng Việt dấu/ký tự ngăn cách, độ dài lớn |
| | **AD-I1, AD-I2, AD-I3** | Đầy đủ | TC-UM-025, TC-UM-026, TC-UM-027 | Rỗng, khoảng trắng, null |
| | **AD-I4** | **Bổ sung đầy đủ** | **TC-UM-106, TC-UM-107, TC-UM-108, TC-UM-109** | Đủ 4 kiểu dữ liệu sai: Number, Boolean, Array, Object |
| | **AD-I5** | Đầy đủ | TC-UM-028 | Ký tự HTML/Script |
| **Số điện thoại (phone)** | **PH-V1, PH-V2** | Đầy đủ | TC-UM-001, TC-UM-002 | Biên 10 số và biên 11 số (đầu 0) |
| | **PH-I1, PH-I2, PH-I3, PH-I4** | Đầy đủ | TC-UM-010, TC-UM-011, TC-UM-012, TC-UM-013 | 9 số, 12 số, đầu khác 0, format +84 |
| | **PH-I5, PH-I6, PH-I7** | Đầy đủ | TC-UM-014, TC-UM-015, TC-UM-016 | Chữ cái, khoảng trắng, dấu phân cách `-` |
| | **PH-I8, PH-I9** | Đầy đủ | TC-UM-017, TC-UM-018 | Rỗng, null/Number |
| | **PH-I11** | **Bổ sung đầy đủ** | **TC-UM-110, TC-UM-111, TC-UM-112** | Đủ các kiểu dữ liệu sai còn lại: Boolean, Array, Object |
| **Trường cấm / Ngoại lai** | **FB-I1, FB-I2, FB-I3** | Đầy đủ | TC-UM-029, TC-UM-030, TC-UM-031 | Gửi trường cấm `role`, `email`, `id` |
| | **FB-I4** | **Bổ sung đầy đủ** | **TC-UM-113, TC-UM-114, TC-UM-115, TC-UM-116** | Trường lạ ngoài danh mục: `is_admin`, `balance`, `password`, `reset_token` |
| **Payload cấu trúc** | **PL-V1, PL-I1** | Đầy đủ | TC-UM-003, TC-UM-004, TC-UM-005, TC-UM-032 | Cập nhật từng phần (partial update) và body rỗng `{}`

# Prompt 5

BƯỚC 4 — BẢO MẬT cho PUT /api/users/me. Dựa trên SEC-01 đến SEC-07 trong
SRS (mục 9): trước hết nêu yêu cầu nào áp dụng được qua API cho endpoint này
và yêu cầu nào không (ví dụ SEC-04 thuộc UI, SEC-01 chỉ kiểm tra gián tiếp qua
response). Sau đó sinh test case bảo mật, mỗi case gắn mức rủi ro
(Critical/High/Medium/Low), theo các nhóm:
a) Xác thực (SEC-02): biến thể chưa có ở bước 3, ví dụ "Bearer " với token rỗng,
   token ký thuật toán none, token của user đã bị xóa.
b) Leo thang đặc quyền / mass assignment (SEC-06): role theo nhiều cách gửi
   ("ADMIN", "Role", lồng nhau {"user":{"role":"admin"}}, mảng), is_admin,
   gửi password hoặc reset_token để đổi.
c) SQL Injection (SEC-05) trong name, phone, shipping_address: payload phù hợp
   với CÂU LỆNH UPDATE (chèn thêm cột, boolean-based, time-based), kèm cách
   phát hiện (500, thay đổi dữ liệu user khác, độ trễ).
d) XSS và HTML injection: chỉ kiểm tra API lưu nguyên chuỗi và trả lại nguyên
   chuỗi; nêu rõ phần còn lại thuộc UI.
e) Rò rỉ dữ liệu (SEC-01): response của PUT và của GET sau PUT không chứa
   password, reset_token.
f) Truy cập chéo giữa hai user.
ID bắt đầu từ TC-UM-201, cột như bước 3b, kèm bảng "Độ phủ".

## Answer

### 1. Phân tích khả năng áp dụng SEC-01 đến SEC-07 cho endpoint `PUT /api/users/me`

* **SEC-01 (Mật khẩu không lưu plaintext)**:
* **Khả năng áp dụng:** *Áp dụng gián tiếp qua API*. Endpoint này không phải là API đổi mật khẩu hay đăng nhập, nhưng cần kiểm tra kiểm soát thông tin (Data Exposure): response trả về của `PUT /api/users/me` và `GET /api/users/me` sau khi cập nhật tuyệt đối không được để lộ trường `password`, `password_hash`, hoặc salt. Đồng thời, nếu client cố tình gửi trường `password` trong body, mật khẩu gốc trong CSDL không bị ghi đè dạng plaintext.

* **SEC-02 (Yêu cầu JWT Token hợp lệ cho các API bảo mật)**:
* **Khả năng áp dụng:** *Áp dụng trực tiếp toàn diện qua API*. Endpoint `PUT /api/users/me` bắt buộc phải chặn mọi request không có token hợp lệ, bao gồm: token rỗng sau tiền tố `Bearer`, token có chữ ký thuật toán `none`, token bị giả mạo payload/signature, hoặc token thuộc về user đã bị xóa khỏi CSDL.

* **SEC-03 (API Admin phải kiểm tra `role = 'admin'`)**:
* **Khả năng áp dụng:** *Không áp dụng làm điều kiện chặn cho endpoint này*. `PUT /api/users/me` là endpoint phục vụ người dùng tự quản lý hồ sơ cá nhân (dành cho cả user thông thường và admin). Yêu cầu SEC-03 áp dụng cho các route `/api/admin/*` hoặc quản trị sản phẩm/danh mục/coupon.

* **SEC-04 (Escape dữ liệu đầu vào khi hiển thị UI, không dùng `innerHTML`)**:
* **Khả năng áp dụng:** *Không kiểm tra được toàn diện qua API backend*. Việc escape chống tấn công XSS theo SEC-04 thuộc về trách nhiệm render của tầng Frontend (React/Web/Mobile). Ở tầng API, kiểm thử chỉ xác nhận: API lưu trữ đúng và phản hồi lại chuỗi JSON nguyên văn, không bị crash (500) hoặc lỗi xử lý ký tự.

* **SEC-05 (Truy vấn CSDL phải dùng Parameterized Query, không nối chuỗi)**:
* **Khả năng áp dụng:** *Áp dụng trực tiếp toàn diện qua API*. Kiểm thử các vector SQL Injection trong câu lệnh `UPDATE` trên CSDL SQLite (chèn thêm cột cập nhật, boolean-based, syntax error-based, time-based payload) qua các trường `name`, `phone`, `shipping_address`.

* **SEC-06 (Không cho phép thay đổi trường `role` từ client)**:
* **Khả năng áp dụng:** *Áp dụng trực tiếp toàn diện qua API*. Kiểm thử các kỹ thuật tấn công leo thang đặc quyền (Privilege Escalation) và Mass Assignment bằng nhiều định dạng biến thể: đổi chữ hoa/thường (`ADMIN`, `Role`), payload dạng JSON lồng nhau (`nested`), mảng dữ liệu, hoặc gửi kèm cờ quản trị `is_admin`.

* **SEC-07 (OTP đặt lại mật khẩu có entropy cao, có hạn dùng, vô hiệu hóa sau dùng)**:
* **Khả năng áp dụng:** *Áp dụng gián tiếp qua cơ chế bảo vệ trường dữ liệu*. Endpoint cập nhật hồ sơ không được cho phép client tự ý sửa đổi hoặc thiết lập lại trường `reset_token` / OTP trong cơ sở dữ liệu.

---

### 2. Danh sách Test Case Bảo mật (Security Test Cases) cho `PUT /api/users/me`

| ID | Mã lớp | Mức rủi ro | Mô tả | Tiền điều kiện | Method | Path | Header | Body | Expected status (tập chấp nhận) | Expected effect (kèm GET xác minh) | FAIL_if | Nguồn | Loại |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **TC-UM-201** | AU-SEC1 | **High** | Header `Authorization` chỉ có tiền tố `Bearer` kèm chuỗi rỗng | User test đã tồn tại | PUT | `/api/users/me` | `Authorization: Bearer` *(khoảng trắng cuối, không có token)* | `{"name": "No Token"}` | 401 hoặc 403 | Trả về thông báo lỗi xác thực; dữ liệu hồ sơ trong hệ thống không thay đổi. | Trả về 200; hoặc trả về 500 Internal Server Error (do server đọc `undefined` token và crash). | SRS SEC-02 | invalid |
| **TC-UM-202** | AU-SEC2 | **Critical** | Tấn công JWT Alg None: gửi token có header `{"alg": "none", "typ": "JWT"}` không có chữ ký | Đã tạo token với payload user test, ký thuật toán `none` (`header.payload.`) | PUT | `/api/users/me` | `Authorization: Bearer <alg_none_token>` | `{"name": "Alg None Attack"}` | 401 hoặc 403 | Trả về lỗi xác thực; không cho phép bypass cơ chế xác thực JWT. Dữ liệu hồ sơ không đổi. | Trả về 200 cập nhật thành công (hệ thống dính lỗ hổng JWT Alg None); hoặc trả về 500. | SRS SEC-02 | invalid |
| **TC-UM-203** | AU-SEC3 | **High** | Token hợp lệ nhưng thuộc về tài khoản người dùng đã bị xóa khỏi CSDL | Tài khoản user B đã được tạo, cấp token, sau đó bị xóa khỏi CSDL qua API xóa user | PUT | `/api/users/me` | `Authorization: Bearer <deleted_user_token>` | `{"name": "Ghost User Update"}` | 401 hoặc 403 | Trả về lỗi xác thực/tài khoản không tồn tại. Không tạo mới dữ liệu rác. | Trả về 200; hoặc tạo lại user; hoặc server bị crash/500 do truy vấn `null` user. | SRS SEC-02, FR-19 | invalid |
| **TC-UM-204** | MA-SEC1 | **Critical** | Leo thang đặc quyền: gửi `"role": "ADMIN"` (in hoa) | User test thường (`role: "user"`) có token JWT hợp lệ | PUT | `/api/users/me` | `Authorization: Bearer <valid_token>` | `{"name": "User Normal", "role": "ADMIN"}` | 200 hoặc 400 | Chấp nhận `400` từ chối HOẶC `200` nhưng bỏ qua `role`. Gọi `GET /api/users/me` xác minh: `role` vẫn giữ nguyên là `"user"`. | Trường `role` của user bị đổi thành `"ADMIN"` hoặc `"admin"`; hoặc cấp quyền admin. | SRS SEC-06, FR-04 | invalid |
| **TC-UM-205** | MA-SEC2 | **Critical** | Leo thang đặc quyền: đổi chữ hoa thường của tên trường `"Role": "admin"` | User test thường (`role: "user"`) có token JWT hợp lệ | PUT | `/api/users/me` | `Authorization: Bearer <valid_token>` | `{"name": "User Normal", "Role": "admin"}` | 200 hoặc 400 | Chấp nhận `400` HOẶC `200` (bỏ qua `Role`). Gọi `GET /api/users/me` xác minh: `role` vẫn là `"user"`. | Bị bypass bộ lọc thuộc tính do server phân biệt hoa thường và cập nhật role thành admin. | SRS SEC-06, ASSUMPTION | invalid |
| **TC-UM-206** | MA-SEC3 | **Critical** | Mass Assignment: payload đối tượng lồng nhau `{"user": {"role": "admin"}}` | User test thường (`role: "user"`) có token JWT hợp lệ | PUT | `/api/users/me` | `Authorization: Bearer <valid_token>` | `{"name": "User Normal", "user": {"role": "admin"}}` | 200 hoặc 400 | Chấp nhận `400` HOẶC `200`. Gọi `GET /api/users/me` xác minh: `role` vẫn là `"user"`. | Thuộc tính `role` bị thay đổi trong CSDL; hoặc server bị lỗi 500 do parse object. | SRS SEC-06, ASSUMPTION | invalid |
| **TC-UM-207** | MA-SEC4 | **Critical** | Mass Assignment: gửi trường `role` dạng mảng `{"role": ["admin"]}` | User test thường (`role: "user"`) có token JWT hợp lệ | PUT | `/api/users/me` | `Authorization: Bearer <valid_token>` | `{"name": "User Normal", "role": ["admin"]}` | 200 hoặc 400 | Chấp nhận `400` HOẶC `200`. Xác minh bằng `GET /api/users/me`: `role` vẫn là `"user"`. | Trường `role` trong CSDL bị cập nhật; hoặc lỗi 500. | SRS SEC-06, ASSUMPTION | invalid |
| **TC-UM-208** | MA-SEC5 | **Critical** | Mass Assignment: gửi cờ quản trị `{"is_admin": 1}` hoặc `{"is_admin": true}` | User test thường (`role: "user"`) có token JWT hợp lệ | PUT | `/api/users/me` | `Authorization: Bearer <valid_token>` | `{"name": "User Normal", "is_admin": 1}` | 200 hoặc 400 | Chấp nhận `400` HOẶC `200` (chỉ cập nhật `name`, bỏ qua `is_admin`). Gọi `GET /api/users/me` hoặc truy cập route admin xác minh không có quyền admin. | User được gán quyền admin trái phép; hoặc server lỗi 500. | SRS SEC-03, SEC-06 | invalid |
| **TC-UM-209** | MA-SEC6 | **High** | Cố tình thay đổi mật khẩu trực tiếp qua trường `password` | User test có token JWT hợp lệ, mật khẩu hiện tại `Test1234!` | PUT | `/api/users/me` | `Authorization: Bearer <valid_token>` | `{"name": "Test User", "password": "NewPlainPassword999!"}` | 200 hoặc 400 | Chấp nhận `400` HOẶC `200` (bỏ qua `password`). Thử đăng nhập lại qua `POST /api/login`: đăng nhập thành công bằng mật khẩu cũ `Test1234!`. | Mật khẩu tài khoản bị thay đổi trái phép qua endpoint này; hoặc mật khẩu mới bị lưu dạng plaintext vào DB. | SRS SEC-01, API Spec 2.2 | invalid |
| **TC-UM-210** | MA-SEC7 | **High** | Cố tình thao túng OTP / reset token qua trường `reset_token` | User test có token JWT hợp lệ | PUT | `/api/users/me` | `Authorization: Bearer <valid_token>` | `{"name": "Test User", "reset_token": "999999"}` | 200 hoặc 400 | Chấp nhận `400` HOẶC `200` (bỏ qua `reset_token`). Thử gọi `POST /api/reset-password` với mã `"999999"`: hệ thống từ chối. | CSDL ghi nhận mã resetToken tùy ý từ người dùng; hoặc server lỗi 500. | SRS SEC-07, ASSUMPTION | invalid |
| **TC-UM-211** | SQLI-1 | **Critical** | SQLi trong `name`: chèn thêm cột gán giá trị (Column Injection trong câu lệnh UPDATE SQLite) | User test thường có token JWT hợp lệ | PUT | `/api/users/me` | `Authorization: Bearer <valid_token>` | `{"name": "Hacker', role='admin' WHERE id>0; --"}` | 200 hoặc 400 | Hệ thống dùng Parameterized Query; chuỗi payload được coi là chuỗi ký tự thông thường hoặc báo lỗi 400. Gọi `GET /api/users/me`: `name` lưu nguyên văn chuỗi payload hoặc không đổi; `role` vẫn là `"user"`. Dữ liệu các user khác không bị đổi. | Dữ liệu user khác bị ảnh hưởng; hoặc `role` bị đổi thành `"admin"`; hoặc trả về 500 kèm lỗi cú pháp SQLite (lộ SQL error). | SRS SEC-05 | invalid |
| **TC-UM-212** | SQLI-2 | **Critical** | SQLi trong `shipping_address`: Syntax Error / Single Quote Test trong UPDATE | User test có token JWT hợp lệ | PUT | `/api/users/me` | `Authorization: Bearer <valid_token>` | `{"shipping_address": "123 Le Loi' OR '1'='1"}` | 200 hoặc 400 | Phản hồi 200 (lưu chuỗi có dấu nháy đơn vào DB SQLite an toàn) HOẶC 400. Gọi `GET /api/users/me` xác minh lưu đúng chuỗi nguyên văn. | Trả về mã lỗi 500 Internal Server Error (do gãy câu lệnh SQL); hoặc làm cập nhật đè địa chỉ của toàn bộ user trong DB. | SRS SEC-05 | invalid |
| **TC-UM-213** | SQLI-3 | **Critical** | SQLi trong `phone`: chèn ký tự nháy đơn và mệnh đề logic vào trường số điện thoại | User test có token JWT hợp lệ | PUT | `/api/users/me` | `Authorization: Bearer <valid_token>` | `{"phone": "0912345678' OR 1=1--"}` | 400 | Bị chặn bởi tầng Validation của `phone` (không đủ 10–11 số, chứa ký tự lạ) và trả về 400 trước khi chạm tới CSDL. | Trả về 500 (chứng tỏ server đem payload ghép thẳng vào SQL mà không validate); hoặc trả về 200 với dữ liệu bị corrupt. | SRS FR-04, SEC-05 | invalid |
| **TC-UM-214** | SQLI-4 | **High** | SQLi Time-based / Heavy computation trong `name` (SQLite recursive query/blob test) | User test có token JWT hợp lệ | PUT | `/api/users/me` | `Authorization: Bearer <valid_token>` | `{"name": "Test' | | (SELECT 1 FROM (WITH RECURSIVE r(i) AS (VALUES(0) UNION ALL SELECT i+1 FROM r WHERE i<5000000) SELECT count(*) FROM r)) | | '"}` | 200 hoặc 400 |
| **TC-UM-215** | XSS-API1 | **Medium** | Chèn payload Stored XSS vào `name` và kiểm tra phản hồi API nguyên văn | User test có token JWT hợp lệ | PUT | `/api/users/me` | `Authorization: Bearer <valid_token>` | `{"name": "<svg/onload=alert('XSS')>"}` | 200 | API lưu chuỗi nguyên văn an toàn. Gọi `GET /api/users/me` xác minh: trả về chuỗi JSON chứa nguyên văn `<svg/onload=alert('XSS')>`. *(Ghi chú: Việc tránh thực thi mã độc thuộc về render UI theo SEC-04)*. | Server trả về 500; hoặc tự ý truncate/làm hỏng dữ liệu ký tự XML/SVG. | SRS SEC-04, ASSUMPTION | exploratory |
| **TC-UM-216** | XSS-API2 | **Medium** | Chèn payload HTML Injection vào `shipping_address` | User test có token JWT hợp lệ | PUT | `/api/users/me` | `Authorization: Bearer <valid_token>` | `{"shipping_address": "<iframe src=javascript:alert(1)></iframe>"}` | 200 | API lưu chuỗi nguyên văn an toàn. Gọi `GET /api/users/me` xác minh: trường `shipping_address` trả về nguyên văn chuỗi trong JSON. | Server lỗi 500 hoặc crash. | SRS SEC-04, FR-18 | exploratory |
| **TC-UM-217** | LEAK-1 | **High** | Kiểm tra rò rỉ dữ liệu nhạy cảm: `password`, `reset_token` trong phản hồi của PUT | User test có token JWT hợp lệ | PUT | `/api/users/me` | `Authorization: Bearer <valid_token>` | `{"name": "Verify Leak"}` | 200 | Trong response body trả về của PUT, hoàn toàn KHÔNG chứa các key `password`, `password_hash`, `salt`, `resetToken`, `reset_token`. | Response body của PUT chứa hash mật khẩu hoặc mã đặt lại mật khẩu. | SRS SEC-01, API Spec 2.2 | valid |
| **TC-UM-218** | LEAK-2 | **High** | Kiểm tra rò rỉ dữ liệu nhạy cảm qua `GET /api/users/me` sau khi gọi PUT | User test có token JWT hợp lệ, vừa cập nhật hồ sơ | GET | `/api/users/me` | `Authorization: Bearer <valid_token>` | *(Không có)* | 200 | Response body trả về thông tin user nhưng hoàn toàn KHÔNG chứa `password`, `password_hash`, hoặc `reset_token`. | Thông tin tài khoản trả về có chứa trường mật khẩu (kể cả hash) hoặc token nhạy cảm. | SRS SEC-01, API Spec 2.1 | valid |
| **TC-UM-219** | BOLA-1 | **Critical** | Kiểm tra truy cập chéo: gửi kèm `id` của user khác trong body để thử ghi đè hồ sơ người khác | User A (id=2, token A) và User B (id=1, thông tin B) | PUT | `/api/users/me` | `Authorization: Bearer <token_user_A>` | `{"id": 1, "name": "Overwritten Name", "phone": "0999999999"}` | 200 hoặc 400 | Chấp nhận `400` HOẶC `200`. Backend bắt buộc lấy user ID từ token của User A để cập nhật. Gọi `GET /api/users/me` bằng token của User B xác minh: hồ sơ của User B hoàn toàn giữ nguyên, không bị thay đổi. | Hồ sơ của User B (id=1) bị cập nhật dữ liệu do request của User A (lỗ hổng IDOR/BOLA nghiêm trọng). | SRS FR-04, SEC-02 | invalid |
| **TC-UM-220** | BOLA-2 | **Critical** | Đảm bảo tính cô lập: token của User A chỉ cập nhật cho chính User A | User A có token A; User B có token B | PUT | `/api/users/me` | `Authorization: Bearer <token_user_A>` | `{"name": "Name User A Only", "phone": "0912345678"}` | 200 | Gọi `GET /api/users/me` bằng token A xác minh hồ sơ A cập nhật; gọi `GET /api/users/me` bằng token B xác minh hồ sơ B không thay đổi. | Cập nhật của User A làm thay đổi hồ sơ của User B; hoặc làm thay đổi toàn bộ bản ghi trong bảng users. | SRS FR-04, SEC-02 | valid |

---

### BẢNG ĐỘ PHỦ BẢO MẬT (SECURITY COVERAGE MATRIX)

| Nhóm bảo mật | Mã lớp kiểm thử | Mức rủi ro | Trạng thái bao phủ | Danh sách Test Case tương ứng | Mục tiêu kiểm thử |
| --- | --- | --- | --- | --- | --- |
| **a) Xác thực nâng cao (SEC-02)** | **AU-SEC1** | High | Đầy đủ | TC-UM-201 | Bearer rỗng không có token |
| | **AU-SEC2** | Critical | Đầy đủ | TC-UM-202 | JWT Alg None signature bypass |
| | **AU-SEC3** | High | Đầy đủ | TC-UM-203 | Token của tài khoản đã bị xóa khỏi CSDL |
| **b) Leo thang đặc quyền / Mass Assignment (SEC-06)** | **MA-SEC1, MA-SEC2** | Critical | Đầy đủ | TC-UM-204, TC-UM-205 | Biến thể hoa/thường: `"role": "ADMIN"`, `"Role": "admin"` |
| | **MA-SEC3, MA-SEC4** | Critical | Đầy đủ | TC-UM-206, TC-UM-207 | Cấu trúc phức tạp: Nested object `{"user":{"role":"admin"}}`, mảng `["admin"]` |
| | **MA-SEC5** | Critical | Đầy đủ | TC-UM-208 | Cờ quyền quản trị viên thay thế: `is_admin` |
| | **MA-SEC6, MA-SEC7** | High | Đầy đủ | TC-UM-209, TC-UM-210 | Cố tình chèn các trường bảo mật nhạy cảm: `password`, `reset_token` |
| **c) SQL Injection (SEC-05)** | **SQLI-1** | Critical | Đầy đủ | TC-UM-211 | Chèn thêm cột và điều kiện gán trong câu lệnh UPDATE SQLite (`' , role='admin' ...`) |
| | **SQLI-2** | Critical | Đầy đủ | TC-UM-212 | Single Quote & Boolean-based syntax test trong `shipping_address` |
| | **SQLI-3** | Critical | Đầy đủ | TC-UM-213 | SQLi qua trường `phone` (kiểm tra tính phân tầng giữa Validation và CSDL) |
| | **SQLI-4** | High | Đầy đủ | TC-UM-214 | Heavy recursive query / Time-based delay detection trong SQLite |
| **d) XSS & HTML Injection (SEC-04)** | **XSS-API1, XSS-API2** | Medium | Đầy đủ | TC-UM-215, TC-UM-216 | API lưu trữ an toàn, phản hồi chuỗi JSON nguyên văn; ghi nhận UI chịu trách nhiệm escape |
| **e) Rò rỉ dữ liệu nhạy cảm (SEC-01)** | **LEAK-1, LEAK-2** | High | Đầy đủ | TC-UM-217, TC-UM-218 | Không rò rỉ `password`, `password_hash`, `reset_token` trong response của PUT và GET sau PUT |
| **f) Truy cập chéo / BOLA / IDOR** | **BOLA-1, BOLA-2** | Critical | Đầy đủ | TC-UM-219, TC-UM-220 | Chặn ghi đè hồ sơ user khác qua trường `id`; đảm bảo token cô lập đúng phạm vi người dùng

# Prompt 6

BƯỚC 5 — SCHEMA VALIDATION cho PUT /api/users/me. Tài liệu không nêu schema
phản hồi. Hãy:
(1) Đề xuất JSON Schema (draft-07) cho: phản hồi PUT thành công, phản hồi lỗi
    400, phản hồi lỗi 401/403, và GET /api/users/me sau khi PUT. Đánh dấu rõ
    phần nào là ASSUMPTION và phần nào chắc chắn theo tài liệu (ví dụ không
    chứa password: SEC-01).
(2) Sinh test case schema: Content-Type là application/json; kiểu dữ liệu từng
    trường (phone là string, id là number...); trường bắt buộc; không có trường
    nhạy cảm (password, reset_token, login_attempts, locked_until); định dạng lỗi
    thống nhất; GET sau PUT khớp kiểu; nhất quán giữa các lần gọi.
(3) Mỗi case có sẵn đoạn kiểm tra Postman (pm.test) hoặc JSON Schema ngắn gọn.
ID bắt đầu từ TC-UM-301, kèm bảng "Độ phủ".

## Answer

### 1. Đề xuất JSON Schema (Draft-07)

Dưới đây là các định nghĩa JSON Schema (Draft-07) tương ứng với từng trạng thái phản hồi của hệ thống. Trong mỗi schema, các thuộc tính bắt nguồn từ đặc tả (`SRS`, `API Spec`) và các thuộc tính giả định (`ASSUMPTION`) được phân định rõ ràng.

#### 1.1. Phản hồi PUT `/api/users/me` thành công (200 OK)

* **Căn cứ chắc chắn:**
* API không được rò rỉ mật khẩu và các thông tin xác thực nhạy cảm (`SEC-01`, `SEC-07`).

* Dữ liệu trả về qua định dạng JSON.

* **ASSUMPTION:**
* Response body trả về một JSON Object chứa thuộc tính `message` dạng chuỗi để báo thành công (tương tự như `POST /api/register` và `POST /api/forgot-password` trong API Spec mục 1.1 và 1.3). Nếu có trả kèm object `user` thì cấu trúc `user` phải khớp với schema GET.

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "PutUserMeSuccessResponse",
  "type": "object",
  "required": ["message"],
  "properties": {
    "message": {
      "type": "string",
      "description": "ASSUMPTION: Thông báo thành công từ backend"
    },
    "user": {
      "type": "object",
      "description": "ASSUMPTION: Tùy chọn trả kèm đối tượng user cập nhật"
    }
  },
  "not": {
    "anyOf": [
      { "required": ["password"] },
      { "required": ["password_hash"] },
      { "required": ["reset_token"] },
      { "required": ["resetToken"] },
      { "required": ["login_attempts"] },
      { "required": ["locked_until"] }
    ]
  },
  "additionalProperties": true
}

```

#### 1.2. Phản hồi `GET /api/users/me` sau khi cập nhật thành công (200 OK)

* **Căn cứ chắc chắn:**
* Có các trường: `name`, `phone`, `shipping_address`, `email`, `role`, `id` (`SRS FR-01, FR-04, SEC-06`, `API Spec 1.1, 2.2`).

* Kiểu dữ liệu: `email` dạng chuỗi email; `phone` dạng chuỗi gồm 10–11 chữ số bắt đầu bằng `0`; `id` là số nguyên dương (`SRS FR-01, FR-04`).

* **Cấm tuyệt đối:** Không chứa `password`, `password_hash`, `reset_token`, `login_attempts`, `locked_until` (`SRS SEC-01, SEC-07, FR-02`).

* **ASSUMPTION:**
* `phone` và `shipping_address` có thể mang giá trị `null` nếu người dùng chưa từng cập nhật.
* Các trường siêu dữ liệu tùy chọn nếu có: `created_at`, `updated_at`.

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "GetUserMeResponse",
  "type": "object",
  "required": ["id", "email", "name", "role"],
  "properties": {
    "id": {
      "type": "integer",
      "minimum": 1,
      "description": "ID người dùng (SRS FR-04, API Spec 1.1)"
    },
    "email": {
      "type": "string",
      "format": "email",
      "description": "Email tài khoản (SRS FR-01, FR-04)"
    },
    "name": {
      "type": "string",
      "minLength": 1,
      "description": "Họ và tên (SRS FR-01, FR-04)"
    },
    "role": {
      "type": "string",
      "enum": ["user", "admin"],
      "description": "Vai trò hệ thống (SRS FR-04, SEC-06, FR-12)"
    },
    "phone": {
      "type": ["string", "null"],
      "pattern": "^0[0-9]{9,10}$",
      "description": "Số điện thoại hợp lệ (SRS FR-04)"
    },
    "shipping_address": {
      "type": ["string", "null"],
      "description": "Địa chỉ giao hàng (SRS FR-04, API Spec 2.2)"
    },
    "created_at": { "type": "string", "description": "ASSUMPTION" },
    "updated_at": { "type": "string", "description": "ASSUMPTION" }
  },
  "not": {
    "anyOf": [
      { "required": ["password"] },
      { "required": ["password_hash"] },
      { "required": ["salt"] },
      { "required": ["reset_token"] },
      { "required": ["resetToken"] },
      { "required": ["login_attempts"] },
      { "required": ["locked_until"] }
    ]
  },
  "additionalProperties": false
}

```

#### 1.3. Phản hồi lỗi Client Validation (400 Bad Request)

* **Căn cứ chắc chắn:** Phản hồi lỗi phải an toàn, không để lộ cấu trúc nội bộ hoặc câu truy vấn SQLite/Stack trace (`SRS SEC-05`).

* **ASSUMPTION:** Chuẩn hóa format phản hồi lỗi theo dạng `{ "message": "..." }` hoặc `{ "error": "..." }`.

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "Error400Response",
  "type": "object",
  "oneOf": [
    { "required": ["message"] },
    { "required": ["error"] }
  ],
  "properties": {
    "message": { "type": "string", "description": "ASSUMPTION: Mô tả thông điệp lỗi" },
    "error": { "type": "string", "description": "ASSUMPTION: Mã định danh hoặc chi tiết lỗi" },
    "errors": {
      "type": "array",
      "items": { "type": "string" },
      "description": "ASSUMPTION: Danh sách lỗi chi tiết nếu có"
    }
  },
  "not": {
    "anyOf": [
      { "required": ["stack"] },
      { "required": ["sql"] },
      { "required": ["sqlite_error"] }
    ]
  },
  "additionalProperties": true
}

```

#### 1.4. Phản hồi lỗi Xác thực (401 Unauthorized / 403 Forbidden)

* **Căn cứ chắc chắn:** Yêu cầu bảo mật không để lộ chi tiết nội bộ (`SRS FR-02, SEC-02`).

* **ASSUMPTION:** Trả về mã lỗi HTTP 401 hoặc 403 kèm thông báo ngắn gọn.

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "AuthErrorResponse",
  "type": "object",
  "oneOf": [
    { "required": ["message"] },
    { "required": ["error"] }
  ],
  "properties": {
    "message": { "type": "string", "description": "ASSUMPTION" },
    "error": { "type": "string", "description": "ASSUMPTION" }
  },
  "additionalProperties": true
}

```

---

### 2. Danh sách Test Case Schema Validation (TC-UM-301 đến TC-UM-308)

| ID | Mã lớp / Yêu cầu | Mô tả | Tiền điều kiện | Request | Expected Status | Expected Effect / Schema Check (Postman Script) | FAIL_if | Nguồn | Loại |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **TC-UM-301** | SC-HEADER | Kiểm tra header `Content-Type` của response PUT thành công | User test có JWT hợp lệ | PUT `/api/users/me` | | | | | |

Header: `Authorization: Bearer <valid_token>`

Body: `{"name": "Valid Name"}` | 200 | Xem Script TC-UM-301 | Header `Content-Type` không chứa `application/json` hoặc server trả về HTML/text thuần. | API Spec 1, ASSUMPTION | valid |
| **TC-UM-302** | SC-PUT-OK | Schema validation body response phản hồi khi PUT thành công (200 OK) | User test có JWT hợp lệ | PUT `/api/users/me`

Header: `Authorization: Bearer <valid_token>`

Body: `{"name": "Nguyen Van A", "phone": "0912345678", "shipping_address": "123 Le Loi"}` | 200 | Xem Script TC-UM-302 | Response body không phải JSON object; thiếu trường `message` dạng string; hoặc chứa các trường nhạy cảm (`password`, `reset_token`). | SRS SEC-01, API Spec 2.2, ASSUMPTION | valid |
| **TC-UM-303** | SC-GET-TYPE | Schema validation `GET /api/users/me` sau khi PUT: kiểm tra kiểu dữ liệu và trường bắt buộc | Thực thi ngay sau TC-UM-302 | GET `/api/users/me`

Header: `Authorization: Bearer <valid_token>`

Body: *(None)* | 200 | Xem Script TC-UM-303 | Thiếu một trong các trường bắt buộc (`id`, `email`, `name`, `role`); sai kiểu dữ liệu (`id` không phải number, `phone` không phải string); `role` nhận giá trị khác `"user"`/`"admin"`. | SRS FR-01, FR-04, SEC-06 | valid |
| **TC-UM-304** | SC-GET-NOLEAK | Xác minh tuyệt đối không tồn tại các trường nhạy cảm trong `GET /api/users/me` | User test có JWT hợp lệ, vừa được cập nhật hồ sơ | GET `/api/users/me`

Header: `Authorization: Bearer <valid_token>`

Body: *(None)* | 200 | Xem Script TC-UM-304 | Response chứa bất kỳ trường nào trong danh sách: `password`, `password_hash`, `salt`, `reset_token`, `resetToken`, `login_attempts`, `locked_until`. | SRS SEC-01, SEC-07, FR-02 | valid |
| **TC-UM-305** | SC-ERR-400 | Schema validation định dạng lỗi 400 Bad Request khi dữ liệu phone sai quy tắc | User test có JWT hợp lệ | PUT `/api/users/me`

Header: `Authorization: Bearer <valid_token>`

Body: `{"phone": "123"}` | 400 | Xem Script TC-UM-305 | `Content-Type` không phải `application/json`; body không chứa `message`/`error` kiểu string; rò rỉ stack trace SQLite. | SRS FR-04, SEC-05, ASSUMPTION | invalid |
| **TC-UM-306** | SC-ERR-AUTH | Schema validation định dạng lỗi 401/403 khi thiếu token xác thực | Không truyền token | PUT `/api/users/me`

Header: *(Không có `Authorization`)*

Body: `{"name": "No Auth"}` | 401 hoặc 403 | Xem Script TC-UM-306 | Status khác 401/403; response rỗng hoặc trả về trang lỗi HTML mặc định của Express/Node.js; thiếu thông điệp lỗi dạng JSON. | SRS SEC-02, ASSUMPTION | invalid |
| **TC-UM-307** | SC-IDEMPOTENCY | Tính nhất quán của Schema (Schema Consistency) qua 2 lần gọi PUT giống nhau | User test có JWT hợp lệ | Thực hiện 2 lần liên tiếp:

PUT `/api/users/me`

Header: `Authorization: Bearer <valid_token>`

Body: `{"name": "Consistent Name"}` | 200 (cả 2 lần) | Xem Script TC-UM-307 | Schema của lần 1 và lần 2 khác nhau (ví dụ: lần 1 trả object, lần 2 trả chuỗi hoặc rỗng); hoặc mã trạng thái thay đổi thất thường. | ASSUMPTION | valid |
| **TC-UM-308** | SC-UNKNOWN-PROP | Schema validation response khi gửi kèm trường lạ ngoài danh mục (`is_admin`, `balance`) | User test có JWT hợp lệ | PUT `/api/users/me`

Header: `Authorization: Bearer <valid_token>`

Body: `{"name": "User Clean", "is_admin": true, "balance": 1000}` | 200 hoặc 400 | Xem Script TC-UM-308 | Status khác 200/400; nếu 200, response body echo lại các trường lạ (`is_admin`, `balance`) vào schema người dùng. | SRS SEC-06, ASSUMPTION | invalid |

---

### 3. Chi tiết đoạn kiểm tra Postman (`pm.test`) cho từng Test Case

#### Script cho TC-UM-301

```javascript
pm.test("TC-UM-301: Header Content-Type phai la application/json", function () {
    pm.response.to.have.status(200);
    pm.expect(pm.response.headers.get("Content-Type")).to.include("application/json");
});

```

#### Script cho TC-UM-302

```javascript
pm.test("TC-UM-302: Schema phan hoi PUT 200 hop le va khong ro ri truong nhay cam", function () {
    pm.response.to.have.status(200);
    const resData = pm.response.json();
    
    // Kiem tra cau truc co ban (ASSUMPTION)
    pm.expect(resData).to.be.an("object");
    pm.expect(resData).to.have.property("message");
    pm.expect(resData.message).to.be.a("string");

    // Kiem tra khong ro ri truong nhay cam (SRS SEC-01, SEC-07)
    const forbiddenKeys = ["password", "password_hash", "reset_token", "resetToken", "login_attempts", "locked_until"];
    forbiddenKeys.forEach(key => {
        pm.expect(resData).to.not.have.property(key);
    });
});

```

#### Script cho TC-UM-303

```javascript
pm.test("TC-UM-303: Schema GET /api/users/me sau PUT khop kieu du lieu va truong bat buoc", function () {
    pm.response.to.have.status(200);
    const user = pm.response.json();

    // Kiem tra cac truong bat buoc (SRS FR-01, FR-04, SEC-06)
    pm.expect(user).to.have.property("id").that.is.a("number");
    pm.expect(user.id % 1 === 0 && user.id > 0).to.be.true; // integer > 0
    
    pm.expect(user).to.have.property("email").that.is.a("string");
    pm.expect(user.email).to.match(/^[^\s@]+@[^\s@]+\.[^\s@]+$/); // email format
    
    pm.expect(user).to.have.property("name").that.is.a("string");
    pm.expect(user).to.have.property("role").that.is.a("string");
    pm.expect(["user", "admin"]).to.include(user.role);

    // Kiem tra phone (SRS FR-04)
    if (user.phone !== null && user.phone !== undefined) {
        pm.expect(user.phone).to.be.a("string");
        pm.expect(user.phone).to.match(/^0[0-9]{9,10}$/);
    }

    // Kiem tra shipping_address
    if (user.shipping_address !== null && user.shipping_address !== undefined) {
        pm.expect(user.shipping_address).to.be.a("string");
    }
});

```

#### Script cho TC-UM-304

```javascript
pm.test("TC-UM-304: Tuyet doi khong ton tai truong nhay cam trong thong tin user", function () {
    pm.response.to.have.status(200);
    const user = pm.response.json();
    const sensitiveFields = [
        "password", "password_hash", "salt", 
        "reset_token", "resetToken", 
        "login_attempts", "locked_until"
    ];

    sensitiveFields.forEach(field => {
        pm.expect(user, `Canh bao ro ri truong: ${field}`).to.not.have.property(field);
    });
});

```

#### Script cho TC-UM-305

```javascript
pm.test("TC-UM-305: Schema loi 400 Bad Request dong nhat va an toan", function () {
    pm.response.to.have.status(400);
    pm.expect(pm.response.headers.get("Content-Type")).to.include("application/json");

    const err = pm.response.json();
    pm.expect(err).to.be.an("object");
    
    // Co thuoc tinh bao loi message hoac error
    const hasErrMsg = (typeof err.message === "string") || (typeof err.error === "string");
    pm.expect(hasErrMsg, "Phan hoi phai chua message hoac error string").to.be.true;

    // Chan khong duoc de lo chi tiet CSDL / SQLite Stack trace (SRS SEC-05)
    pm.expect(err).to.not.have.property("stack");
    pm.expect(err).to.not.have.property("sql");
    pm.expect(JSON.stringify(err).toLowerCase()).to.not.include("sqlite");
});

```

#### Script cho TC-UM-306

```javascript
pm.test("TC-UM-306: Schema loi 401/403 dinh dang JSON hop le", function () {
    pm.expect([401, 403]).to.include(pm.response.code);
    pm.expect(pm.response.headers.get("Content-Type")).to.include("application/json");

    const err = pm.response.json();
    pm.expect(err).to.be.an("object");
    const hasErrorProperty = err.hasOwnProperty("message") || err.hasOwnProperty("error");
    pm.expect(hasErrorProperty, "Response 401/403 phai co property 'message' hoac 'error'").to.be.true;
});

```

#### Script cho TC-UM-307

```javascript
pm.test("TC-UM-307: Nhat quan schema qua cac lan goi PUT thanh cong", function () {
    pm.response.to.have.status(200);
    const resData = pm.response.json();
    
    // Schema co dinh cho moi lan goi
    pm.expect(resData).to.be.an("object");
    pm.expect(resData).to.have.property("message").that.is.a("string");
});

```

#### Script cho TC-UM-308

```javascript
pm.test("TC-UM-308: Khong echo cac truong la vao schema phan hoi", function () {
    pm.expect([200, 400]).to.include(pm.response.code);
    const resData = pm.response.json();
    
    // Khong duoc phan chieu truong bat thuong vao root hoac user object
    pm.expect(resData).to.not.have.property("is_admin");
    pm.expect(resData).to.not.have.property("balance");
    if (resData.user) {
        pm.expect(resData.user).to.not.have.property("is_admin");
        pm.expect(resData.user).to.not.have.property("balance");
    }
});

```

---

### 4. Bảng Độ Phủ Schema (Schema Coverage Matrix)

| Khía cạnh Schema | Tiêu chuẩn kiểm tra | Trạng thái bao phủ | Danh sách Test Case bao phủ |
| --- | --- | --- | --- |
| **Header định dạng (Content-Type)** | Bắt buộc phản hồi đúng `application/json` (kèm charset utf-8) | Đầy đủ | **TC-UM-301, TC-UM-305, TC-UM-306** |
| **Phản hồi PUT 200 OK** | Cấu trúc object, có trường `message` dạng chuỗi | Đầy đủ | **TC-UM-302, TC-UM-307** |
| **Kiểu dữ liệu trường (Data Types)** | `id`: number (int); `email`: string (email format); `name`: string; `role`: string enum (`user`, `admin`); `phone`: string (chuẩn regex `^0[0-9]{9,10}$`) | Đầy đủ | **TC-UM-303** |
| **Trường bắt buộc (Required Fields)** | `id`, `email`, `name`, `role` bắt buộc phải có trong profile | Đầy đủ | **TC-UM-303** |
| **Cấm rò rỉ trường nhạy cảm** | Kiểm tra cấm các trường: `password`, `password_hash`, `salt`, `reset_token`, `resetToken`, `login_attempts`, `locked_until` trong cả PUT và GET | Đầy đủ | **TC-UM-302, TC-UM-304** |
| **Cấu trúc phản hồi lỗi (Error Format)** | Lỗi 400 và lỗi 401/403 phải trả về JSON chuẩn chứa `message` hoặc `error`, cấm rò rỉ stack trace/SQLite | Đầy đủ | **TC-UM-305, TC-UM-306** |
| **Khớp kiểu dữ liệu GET sau PUT** | Dữ liệu cập nhật từ PUT phải phản ánh đúng kiểu chuỗi/số khi truy vấn lại qua GET | Đầy đủ | **TC-UM-303, TC-UM-304** |
| **Nhất quán giữa các lần gọi (Idempotency)** | Cùng một payload gọi nhiều lần cho ra response schema và format dữ liệu nhất quán | Đầy đủ | **TC-UM-307** |
| **Bảo vệ ô nhiễm thuộc tính (Mass Assignment / Extra Props)** | API không phản chiếu (echo) các thuộc tính ngoại lai vào schema JSON | Đầy đủ | **TC-UM-308** |
