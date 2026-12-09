# Prompt 0 — Quy tắc chung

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
Xác nhận bằng 1 câu rồi chờ bước tiếp theo

## Answer

Tôi đã tiếp nhận đầy đủ 2 tài liệu đặc tả và nắm rõ toàn bộ 9 quy tắc kiểm thử API nghiêm ngặt; xin mời bạn đưa ra yêu cầu cho bước tiếp theo.

# Prompt 1

API cần kiểm thử: POST /api/products (FR-15, FR-12, SEC-02, SEC-03).

BƯỚC 1 (chỉ phân tích, CHƯA sinh test case):

1. Trích mọi yêu cầu liên quan đến endpoint này, ghi rõ nguồn (file + mục):
   ràng buộc từng trường, quyền truy cập, xác thực.
2. Liệt kê chỗ mâu thuẫn giữa hai tài liệu và những điều tài liệu không nêu
   (trường nào bắt buộc, kiểu và giới hạn từng trường, mã lỗi, schema phản hồi,
   kiểm tra category tồn tại, trùng tên...). Với mỗi điểm, đề xuất giả định tạm
   và ghi rõ ASSUMPTION.
3. Bảng tham số đầu vào: tên, vị trí, kiểu, bắt buộc hay không, ràng buộc, nguồn.

## Answer

### 1. Trích xuất yêu cầu liên quan đến `POST /api/products`

* **Đường dẫn & Giao thức:** `POST /api/products`.
* **Định dạng dữ liệu gửi nhận:** JSON body.
* **Xác thực (Authentication):**
* Yêu cầu Token JWT hợp lệ gửi qua header `Authorization: Bearer <token>`.

* **Phân quyền (Authorization & Access Control):**
* API này thuộc nhóm dành cho Admin và có tính chất thay đổi dữ liệu, bắt buộc tài khoản thực thi phải có quyền Admin (`role = 'admin'` bên trong Token).

* **Ràng buộc trường dữ liệu đầu vào:**
* `name`: Bắt buộc, tối đa 255 ký tự.
* `price`: Bắt buộc, phải là số dương ($> 0$).
* `category_id`: Bắt buộc, phải chọn từ danh sách danh mục có sẵn trong CSDL.
* `description`: Có trong body mẫu đặc tả API.
* `imageUrl`: Có trong body mẫu đặc tả API.

---

### 2. Mâu thuẫn và điểm tài liệu không nêu

* **Tính bắt buộc và giới hạn của `description` và `imageUrl`:**
* *Hiện trạng:* SRS FR-15 chỉ liệt kê ràng buộc bắt buộc cho 3 trường (`name`, `price`, `category_id`), không nhắc đến `description` và `imageUrl`. Trong khi đó, API Spec 3.3 đưa cả 2 trường này vào JSON body mẫu. Cả hai tài liệu đều không nêu giới hạn độ dài, định dạng hợp lệ (chuỗi text hay URL chuẩn RFC) hoặc hành vi khi gửi `null`/chuỗi rỗng.
* *ASSUMPTION:* Giả định tạm rằng `description` và `imageUrl` là tùy chọn (optional; có thể rỗng, null hoặc bỏ qua trong request). Nếu được gửi, kiểu dữ liệu phải là string.

* **Kiểu số và giới hạn trên của `price`:**
* *Hiện trạng:* SRS FR-15 nêu `price` là số dương ($> 0$). Tài liệu không nêu giá trị lớn nhất (max value) và không nêu rõ chấp nhận số nguyên (integer) hay số thực thập phân (float/decimal).
* *ASSUMPTION:* Giả định tạm hệ thống chấp nhận số dương dạng số thực và số nguyên ($> 0$), từ chối số $\le 0$ và chuỗi ký tự không chuyển đổi được thành số.

* **Xử lý trùng lặp tên sản phẩm (`name` duplicate):**
* *Hiện trạng:* SRS FR-15 và API Spec 3.3 không nêu quy định tên sản phẩm có cần là duy nhất (unique) trong hệ thống hay không.
* *ASSUMPTION:* Giả định tạm hệ thống cho phép tạo sản phẩm trùng tên nếu CSDL không có ràng buộc UNIQUE; nếu hệ thống chặn trùng tên thì phải trả về mã lỗi phía client (400 hoặc 409).

* **Mã lỗi và phản hồi khi `category_id` không tồn tại:**
* *Hiện trạng:* SRS FR-15 yêu cầu "phải chọn từ danh sách có sẵn". Tài liệu không nêu mã status code phản hồi khi truyền `category_id` là số hợp lệ nhưng không tồn tại trong CSDL.
* *ASSUMPTION:* Giả định tạm hệ thống phải từ chối và trả về mã lỗi client 400 (hoặc 404/422), tuyệt đối không được trả về 500 do lỗi Foreign Key Constraint.

* **Mã trạng thái HTTP thành công và Schema phản hồi:**
* *Hiện trạng:* API Spec 3.3 không nêu mã HTTP trả về khi tạo sản phẩm thành công cũng như cấu trúc JSON phản hồi.
* *ASSUMPTION:* Giả định tạm tập mã thành công chấp nhận là 201 Created hoặc 200 OK. Phản hồi phải trả về thông tin sản phẩm vừa tạo (chứa `id` mới sinh) hoặc thông báo thành công.

* **Mã trạng thái HTTP cho các lỗi xác thực và phân quyền:**
* *Hiện trạng:* SRS FR-12 và SEC-03 chỉ yêu cầu kiểm tra token và vai trò admin, không nêu rõ mã status code chi tiết cho từng trường hợp.
* *ASSUMPTION:*
* Không gửi token hoặc token sai định dạng/hết hạn: tập mã chấp nhận là 401 hoặc 403.
* Gửi token hợp lệ nhưng thuộc tài khoản không phải Admin (`role = 'user'`): tập mã chấp nhận là 403 (hoặc 401).

* **Mã trạng thái HTTP khi vi phạm validation dữ liệu:**
* *Hiện trạng:* Không nêu mã HTTP khi thiếu trường bắt buộc hoặc sai ràng buộc kiểu dữ liệu.
* *ASSUMPTION:* Tập mã chấp nhận là 400 hoặc 422.

* **Xử lý chuỗi `name` chỉ chứa khoảng trắng:**
* *Hiện trạng:* SRS FR-15 chỉ nêu `name` bắt buộc, không nêu rõ hành vi khi truyền chuỗi toàn khoảng trắng (`"   "`).
* *ASSUMPTION:* Giả định tạm chuỗi toàn khoảng trắng là không hợp lệ (hệ thống phải tự trim trước khi validate).

---

### 3. Bảng tham số đầu vào của `POST /api/products`

| Tên tham số | Vị trí | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Nguồn |
| --- | --- | --- | --- | --- | --- |
| `Authorization` | Header | String | Có | Bắt buộc, chuỗi định dạng `Bearer <token>`, JWT token hợp lệ, payload chứa `role = 'admin'` | SRS FR-12, SRS SEC-02, SRS SEC-03, API Spec 3.3 |
| `Content-Type` | Header | String | Có (ASSUMPTION) | Giá trị phải là `application/json` (tài liệu không nêu rõ mã phản hồi nếu sai Content-Type) | API Spec 3.3 (ASSUMPTION) |
| `name` | Body (JSON) | String | Có | Bắt buộc, không được để trống, độ dài tối đa 255 ký tự | SRS FR-15, API Spec 3.3 |
| `price` | Body (JSON) | Number | Có | Bắt buộc, giá trị phải là số dương (> 0) | SRS FR-15, API Spec 3.3 |
| `category_id` | Body (JSON) | Integer / Number | Có | Bắt buộc, giá trị phải tương ứng với id của danh mục đang tồn tại trong hệ thống | SRS FR-15, API Spec 3.3 |
| `description` | Body (JSON) | String | Không (ASSUMPTION) | Tài liệu không nêu ràng buộc cụ thể; dùng để hiển thị tại trang chi tiết sản phẩm | API Spec 3.3, SRS FR-06 (ASSUMPTION) |
| `imageUrl` | Body (JSON) | String | Không (ASSUMPTION) | Tài liệu không nêu ràng buộc định dạng; dùng để hiển thị hình ảnh sản phẩm kèm thuộc tính alt | API Spec 3.3, SRS FR-05, SRS FR-24 (ASSUMPTION) |

# Prompt 2

BƯỚC 2 (CHƯA sinh test case đầy đủ). Lập domain partition + BVA, mỗi lớp có mã
(NM-V1, PR-I1...), cho:

* name: hợp lệ, độ dài biên theo tài liệu (nếu tài liệu có nêu), rỗng, chỉ khoảng
  trắng, thiếu, null, sai kiểu, Unicode, chuỗi chứa HTML/SQL.
* price: dương hợp lệ, biên quanh 0 (0, số dương rất nhỏ), âm, thập phân, rất
  lớn, chuỗi số, chuỗi không phải số, null, thiếu.
* description, imageUrl: hợp lệ, rỗng, thiếu, sai kiểu, URL không hợp lệ, scheme
  lạ, rất dài.
* category_id: tồn tại (lấy từ GET /api/categories), không tồn tại, 0, âm, chuỗi,
  null, thiếu, thập phân.
* Authorization và vai trò: admin, user thường, thiếu, sai định dạng, token rác,
  token hết hạn.
* Cấu trúc body: rỗng, JSON sai cú pháp, mảng thay vì object, trường lạ (ví dụ id).
Cột "Căn cứ": trích từ tài liệu (nguồn) hay ASSUMPTION. Không sinh test case.

## Answer

### 1. Phân vùng tương đương & Giá trị biên cho `name`

| Mã lớp | Loại phân vùng | Mô tả / Giá trị đại diện | Căn cứ |
| --- | --- | --- | --- |
| NM-V1 | Hợp lệ (Tương đương) | Chuỗi ký tự hợp lệ thông thường (`1 < độ dài < 255`) | SRS FR-15, API Spec 3.3 |
| NM-V2 | Hợp lệ (Biên dưới BVA) | Chuỗi có độ dài tối thiểu: đúng 1 ký tự (`len = 1`) | SRS FR-15, ASSUMPTION (bắt buộc, không rỗng) |
| NM-V3 | Hợp lệ (Biên trên BVA) | Chuỗi có độ dài tối đa: đúng 255 ký tự (`len = 255`) | SRS FR-15 |
| NM-V4 | Hợp lệ (Đặc biệt) | Chuỗi chứa ký tự Unicode, tiếng Việt có dấu (`"Áo sơ mi lụa nam"`) | ASSUMPTION (ngữ cảnh hệ thống tiếng Việt) |
| NM-V5 | Hợp lệ (Security input) | Chuỗi chứa mã HTML an toàn (`"<b>Áo thun</b>"` hoặc `<script>alert(1)</script>`) | SRS FR-05, SRS SEC-04, ASSUMPTION (API lưu raw string, không thực thi) |
| NM-V6 | Hợp lệ (Security input) | Chuỗi chứa cú pháp SQL quan sát được (`"Áo khoác ' OR '1'='1"`) | SRS SEC-05, ASSUMPTION (hệ thống dùng parameterized query, không lỗi) |
| NM-I1 | Không hợp lệ (Biên trên BVA) | Chuỗi vượt quá giới hạn tối đa: đúng 256 ký tự (`len = 256`) | SRS FR-15 |
| NM-I2 | Không hợp lệ (Tương đương) | Chuỗi rỗng: `""` (`len = 0`) | SRS FR-15 (bắt buộc) |
| NM-I3 | Không hợp lệ (Tương đương) | Chuỗi chỉ chứa ký tự khoảng trắng: `"   "` | ASSUMPTION (tính là rỗng sau khi trim) |
| NM-I4 | Không hợp lệ (Tương đương) | Thiếu hẳn thuộc tính `name` trong JSON body | SRS FR-15 |
| NM-I5 | Không hợp lệ (Tương đương) | Giá trị `null` (`"name": null`) | SRS FR-15, ASSUMPTION |
| NM-I6 | Không hợp lệ (Tương đương) | Sai kiểu dữ liệu (số `123`, boolean `true`, array `[]`, object `{}`) | SRS FR-15, API Spec 3.3, ASSUMPTION |
|

---

### 2. Phân vùng tương đương & Giá trị biên cho `price`

| Mã lớp | Loại phân vùng | Mô tả / Giá trị đại diện | Căn cứ |
| --- | --- | --- | --- |
| PR-V1 | Hợp lệ (Tương đương) | Số nguyên dương thông thường (ví dụ: `100000`) | SRS FR-15, API Spec 3.3 |
| PR-V2 | Hợp lệ (Biên dưới BVA) | Số dương rất nhỏ kề 0 (ví dụ: `0.01` hoặc `1`) | SRS FR-15 (giá > 0), ASSUMPTION |
| PR-V3 | Hợp lệ (Tương đương) | Số thực dương có phần thập phân (ví dụ: `99.99`) | SRS FR-15, ASSUMPTION (tài liệu không cấm số thực) |
| PR-V4 | Hợp lệ (Tương đương) | Số nguyên dương rất lớn (ví dụ: `9999999999`) | SRS FR-15, ASSUMPTION (tài liệu không nêu giới hạn trần) |
| PR-I1 | Không hợp lệ (Biên BVA) | Giá trị bằng 0 (`price = 0`) | SRS FR-15 (phải là số dương > 0) |
| PR-I2 | Không hợp lệ (Biên BVA) | Số âm kề 0 và số âm (ví dụ: `-0.01`, `-100000`) | SRS FR-15 (phải là số dương > 0) |
| PR-I3 | Không hợp lệ (Tương đương) | Chuỗi số (ví dụ: `"100000"`) | API Spec 3.3, ASSUMPTION (body JSON yêu cầu kiểu number) |
| PR-I4 | Không hợp lệ (Tương đương) | Chuỗi ký tự không phải số (ví dụ: `"mot_tram_nghin"`) | SRS FR-15, API Spec 3.3, ASSUMPTION |
| PR-I5 | Không hợp lệ (Tương đương) | Giá trị `null` (`"price": null`) | SRS FR-15, ASSUMPTION |
| PR-I6 | Không hợp lệ (Tương đương) | Thiếu hẳn thuộc tính `price` trong JSON body | SRS FR-15 |
| PR-I7 | Không hợp lệ (Tương đương) | Sai kiểu dữ liệu khác (boolean `false`, array `[]`, object `{}`) | SRS FR-15, API Spec 3.3, ASSUMPTION |
|

---

### 3. Phân vùng tương đương cho `description`

| Mã lớp | Loại phân vùng | Mô tả / Giá trị đại diện | Căn cứ |
| --- | --- | --- | --- |
| DS-V1 | Hợp lệ (Tương đương) | Chuỗi văn bản hợp lệ thông thường (`"Mô tả chi tiết sản phẩm"`) | API Spec 3.3, SRS FR-06 |
| DS-V2 | Hợp lệ (Tương đương) | Chuỗi rỗng: `""` | ASSUMPTION (trường tùy chọn theo SRS FR-15) |
| DS-V3 | Hợp lệ (Tương đương) | Thiếu hẳn thuộc tính `description` trong JSON body | SRS FR-15 (không liệt kê là bắt buộc), ASSUMPTION |
| DS-V4 | Hợp lệ (Tương đương) | Giá trị `null` (`"description": null`) | ASSUMPTION (trường tùy chọn) |
| DS-V5 | Hợp lệ (Tương đương) | Chuỗi văn bản Unicode, tiếng Việt có dấu | ASSUMPTION (hệ thống EShop tiếng Việt) |
| DS-V6 | Hợp lệ (Biên/Tải) | Chuỗi văn bản rất dài | ASSUMPTION (tài liệu không nêu độ dài tối đa) |
| DS-I1 | Không hợp lệ (Tương đương) | Sai kiểu dữ liệu (số `123`, boolean `true`, array `[]`, object `{}`) | API Spec 3.3, ASSUMPTION |

---

### 4. Phân vùng tương đương & Giá trị biên cho `imageUrl`

| Mã lớp | Loại phân vùng | Mô tả / Giá trị đại diện | Căn cứ |
| --- | --- | --- | --- |
| IM-V1 | Hợp lệ (Tương đương) | Chuỗi URL hợp lệ giao thức HTTP/HTTPS (`"[http://example.com/item.png](http://example.com/item.png)"`) | API Spec 3.3 |
| IM-V2 | Hợp lệ (Tương đương) | Chuỗi rỗng: `""` | API Spec 6.3 (`"imageUrl": ""`), ASSUMPTION |
| IM-V3 | Hợp lệ (Tương đương) | Thiếu hẳn thuộc tính `imageUrl` trong JSON body | SRS FR-15 (không bắt buộc), ASSUMPTION |
| IM-V4 | Hợp lệ (Tương đương) | Giá trị `null` (`"imageUrl": null`) | ASSUMPTION (trường tùy chọn) |
| IM-I1 | Không hợp lệ (Tương đương) | Chuỗi không phải định dạng URL (ví dụ: `"invalid_image_path"`) | API Spec 3.3, ASSUMPTION (nếu hệ thống validate cú pháp URL) |
| IM-I2 | Không hợp lệ (Security) | URL có Scheme lạ hoặc nguy hiểm (ví dụ: `"javascript:alert(1)"`, `"file:///etc/passwd"`) | SRS SEC-04, ASSUMPTION (chặn XSS/LFI) |
| IM-I3 | Không hợp lệ/Biên | Chuỗi URL rất dài | ASSUMPTION (tài liệu không nêu độ dài tối đa) |
| IM-I4 | Không hợp lệ (Tương đương) | Sai kiểu dữ liệu (số `123`, boolean `false`, array `[]`, object `{}`) | API Spec 3.3, ASSUMPTION |

---

### 5. Phân vùng tương đương & Giá trị biên cho `category_id`

| Mã lớp | Loại phân vùng | Mô tả / Giá trị đại diện | Căn cứ |
| --- | --- | --- | --- |
| CT-V1 | Hợp lệ (Tương đương) | Số nguyên dương tồn tại trong CSDL (lấy thực tế từ `GET /api/categories`) | SRS FR-15, API Spec 3.3, API Spec 3.4 |
| CT-I1 | Không hợp lệ (Tương đương) | Số nguyên dương không tồn tại trong CSDL (ví dụ: `999999`) | SRS FR-15 ("phải chọn từ danh sách có sẵn") |
| CT-I2 | Không hợp lệ (Biên BVA) | Giá trị bằng 0 (`category_id = 0`) | SRS FR-15, ASSUMPTION (id CSDL bắt đầu từ 1) |
| CT-I3 | Không hợp lệ (Biên BVA) | Số nguyên âm (ví dụ: `-1`) | SRS FR-15, ASSUMPTION (id không âm) |
| CT-I4 | Không hợp lệ (Tương đương) | Số thực có phần thập phân (ví dụ: `1.5`) | SRS FR-15, ASSUMPTION (id phải là số nguyên) |
| CT-I5 | Không hợp lệ (Tương đương) | Chuỗi số (ví dụ: `"1"`) | API Spec 3.3, ASSUMPTION (kiểu khai báo là số) |
| CT-I6 | Không hợp lệ (Tương đương) | Chuỗi ký tự không phải số (ví dụ: `"dien_thoai"`) | SRS FR-15, API Spec 3.3, ASSUMPTION |
| CT-I7 | Không hợp lệ (Tương đương) | Giá trị `null` (`"category_id": null`) | SRS FR-15, ASSUMPTION |
| CT-I8 | Không hợp lệ (Tương đương) | Thiếu hẳn thuộc tính `category_id` trong JSON body | SRS FR-15 |
| CT-I9 | Không hợp lệ (Tương đương) | Sai kiểu dữ liệu khác (boolean `true`, array `[]`, object `{}`) | SRS FR-15, API Spec 3.3, ASSUMPTION |

---

### 6. Phân vùng tương đương cho Header `Authorization` và Phân quyền

| Mã lớp | Loại phân vùng | Mô tả / Giá trị đại diện | Căn cứ |
| --- | --- | --- | --- |
| AU-V1 | Hợp lệ (Tương đương) | Header `Authorization: Bearer <valid_admin_token>` (token JWT hợp lệ, có `role = 'admin'`) | SRS FR-12, SRS SEC-03, API Spec 3.3 |
| AU-I1 | Không hợp lệ (Phân quyền) | Header `Authorization: Bearer <valid_user_token>` (token JWT hợp lệ, nhưng `role = 'user'`) | SRS FR-12, SRS SEC-03 |
| AU-I2 | Không hợp lệ (Xác thực) | Thiếu hoàn toàn header `Authorization` trong request | SRS FR-12, SRS SEC-02, API Spec 3.3 |
| AU-I3 | Không hợp lệ (Xác thực) | Sai định dạng tiền tố (ví dụ: không có `Bearer`, hoặc dùng `Basic <token>`) | SRS FR-02, SRS FR-12, API Spec 2 |
| AU-I4 | Không hợp lệ (Xác thực) | Token rác / không hợp lệ (chuỗi ngẫu nhiên không đúng cấu trúc JWT hoặc sai chữ ký số) | SRS FR-12, SRS SEC-02 |
| AU-I5 | Không hợp lệ (Xác thực) | Token JWT đã hết hạn sử dụng (expired JWT) | SRS FR-12, SRS SEC-02, ASSUMPTION |

---

### 7. Phân vùng tương đương cho Cấu trúc Request Body

| Mã lớp | Loại phân vùng | Mô tả / Giá trị đại diện | Căn cứ |
| --- | --- | --- | --- |
| BD-V1 | Hợp lệ (Tương đương) | Cấu trúc Object JSON chuẩn chứa các thuộc tính hợp lệ | API Spec 3.3 |
| BD-V2 | Hợp lệ (Mở rộng) | Object JSON hợp lệ có chứa thêm trường lạ không định nghĩa (ví dụ: `{"id": 9999, ...}`) | API Spec 3.3, ASSUMPTION (hệ thống bỏ qua trường thừa, không nhận ghi đè id) |
| BD-I1 | Không hợp lệ (Tương đương) | Request body rỗng hoàn toàn (empty body, 0 byte) | API Spec 3.3, SRS FR-15 |
| BD-I2 | Không hợp lệ (Tương đương) | Chuỗi JSON sai cú pháp / malformed JSON (ví dụ thiếu ngoặc nhọn kết thúc `{"name": "SP"`) | API Spec 3.3, ASSUMPTION |
| BD-I3 | Không hợp lệ (Tương đương) | Gửi định dạng mảng (JSON array `[{...}]`) thay vì đối tượng (JSON object `{...}`) | API Spec 3.3 (đối chiếu API Spec 6.3) |
| BD-I4 | Không hợp lệ (Tương đương) | Request body là kiểu dữ liệu nguyên thủy (chuỗi raw `"text"` hoặc số `12345`) | API Spec 3.3, ASSUMPTION |

# Prompt 3

BƯỚC 3: sinh test case CHỨC NĂNG và PARTITION (chưa làm bảo mật nâng cao và
schema).
* Phủ mọi lớp ở bước 2.
* Máy trạng thái không áp dụng cho endpoint này: nêu lý do, và thay bằng kiểm tra
  hiệu ứng lên dữ liệu: sản phẩm xuất hiện trong GET /api/products/:id với đúng
  dữ liệu; số sản phẩm trong GET /api/products tăng đúng 1 khi tạo thành công và
  KHÔNG đổi khi bị từ chối; tạo hai lần cùng dữ liệu cho ra hai id khác nhau
  (hoặc bị chặn, nêu ASSUMPTION).
* Cột: ID (TC-PC-001...) | Mã lớp | Mô tả | Tiền điều kiện | Method | Path | Header
  | Body | Expected status (tập chấp nhận) | Expected effect (kèm GET xác minh) |
  FAIL_if | Nguồn | Loại (valid/invalid/exploratory).
* Kèm bảng "Độ phủ".

## Answer

### 1. Phân tích Máy trạng thái và Kiểm tra hiệu ứng dữ liệu

* **Lý do không áp dụng Máy trạng thái (State Machine):**
* Trong tài liệu `system_requirements_specification.md`, mô hình máy trạng thái chỉ được định nghĩa duy nhất cho thực thể Đơn hàng (FR-10: *Order State Machine* gồm `pending`, `confirmed`, `shipping`, `delivered`, `canceled`).

* Thực thể Sản phẩm trong SRS FR-15 và API Spec 3.3 không có trường trạng thái (status/state lifecycle). Do đó, việc kiểm thử chuyển đổi trạng thái không áp dụng cho endpoint `POST /api/products`.

* **Cơ chế xác minh hiệu ứng dữ liệu thay thế (Data Effect Verification):**
* **Tạo thành công:**
* Gửi `GET /api/products/:id` (với `:id` được trích xuất từ body phản hồi của `POST`): Dữ liệu trả về phải khớp từng trường đã gửi (`name`, `price`, `description`, `imageUrl`, `category_id`).
* Gửi `GET /api/products`: Tổng số lượng sản phẩm trong hệ thống phải tăng thêm đúng 1 đơn vị so với trước khi gọi API.

* **Tạo thất bại (Bị từ chối):**
* Gửi `GET /api/products`: Tổng số lượng sản phẩm giữ nguyên (không tăng).
* Sản phẩm không xuất hiện trong CSDL; không có bản ghi rác được sinh ra.

* **Tạo 2 lần cùng dữ liệu (Idempotency / Duplication behavior):**
* *ASSUMPTION:* Tài liệu SRS FR-15 không quy định tên sản phẩm là duy nhất. Khi gọi tạo 2 lần cùng một payload:
* Nếu hệ thống cho phép trùng: Cả 2 lần đều trả về `201 or 200`, trả về 2 `id` khác nhau, tổng số sản phẩm tăng 2.
* Nếu hệ thống chặn trùng tên: Lần 1 trả về `201 or 200`, lần 2 bị từ chối với status `400 or 409`, tổng số sản phẩm tăng đúng 1.

---

### 2. Danh sách biến tiền điều kiện (Prerequisite Variables)

* `{{admin_token}}`: JWT Token hợp lệ có `role: 'admin'`, sinh ra từ `POST /api/login` với tài khoản `admin@eshop.com` / `Admin123!`.

* `{{user_token}}`: JWT Token hợp lệ có `role: 'user'`, sinh ra từ `POST /api/login` với tài khoản `test@eshop.com` / `Test1234!`.

* `{{expired_token}}`: Chuỗi JWT Token có cấu trúc hợp lệ mang `role: 'admin'` nhưng có trường `exp` ở thời gian quá khứ.
* `{{valid_cat_id}}`: ID danh mục hợp lệ đang tồn tại trong hệ thống, lấy từ danh sách trả về của `GET /api/categories`.

* `{{str_255}}`: Chuỗi ký tự gồm đúng 255 ký tự chữ cái `a` sinh tự động bằng mã kiểm thử (`"a".repeat(255)`).
* `{{str_256}}`: Chuỗi ký tự gồm đúng 256 ký tự chữ cái `a` sinh tự động bằng mã kiểm thử (`"a".repeat(256)`).
* `{{str_desc_1000}}`: Chuỗi mô tả sản phẩm gồm 1000 ký tự chữ cái `d` (`"d".repeat(1000)`).
* `{{str_url_2000}}`: Chuỗi URL hợp lệ dài 2000 ký tự định dạng `[http://example.com/](http://example.com/)` nối tiếp 1979 ký tự `x`.
* `{{initial_count}}`: Số lượng sản phẩm ghi nhận từ `GET /api/products` ngay trước khi thực thi từng test case.

---

### 3. Bảng Test Case Chức năng & Phân vùng (POST /api/products)

| ID | Mã lớp | Mô tả | Tiền điều kiện | Method | Path | Header | Body | Expected status (tập chấp nhận) | Expected effect (kèm GET xác minh) | FAIL_if | Nguồn | Loại |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-PC-001 | AU-I1 | Tạo sản phẩm với token tài khoản User thường | Đăng nhập lấy `{{user_token}}` (`role: 'user'`), lấy `{{initial_count}}` qua GET /api/products | POST | /api/products | `Authorization: Bearer {{user_token}}`, `Content-Type: application/json` | `{"name": "SP User Test", "price": 100000, "category_id": {{valid_cat_id}}}` | 403 or 401 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201, hoặc 500; hoặc sản phẩm được tạo thành công | SRS FR-12, SRS SEC-03 | invalid |
| TC-PC-002 | AU-I2 | Tạo sản phẩm khi không gửi header Authorization | Lấy `{{initial_count}}` qua GET /api/products | POST | /api/products | `Content-Type: application/json` | `{"name": "SP No Auth", "price": 100000, "category_id": {{valid_cat_id}}}` | 401 or 403 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201, hoặc 500; hoặc sản phẩm được tạo trong CSDL | SRS FR-12, SRS SEC-02 | invalid |
| TC-PC-003 | AU-I3 | Tạo sản phẩm với header Authorization sai định dạng prefix (thiếu Bearer) | Lấy `{{admin_token}}`, lấy `{{initial_count}}` qua GET /api/products | POST | /api/products | `Authorization: {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Bad Prefix", "price": 100000, "category_id": {{valid_cat_id}}}` | 401 or 403 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201, hoặc 500; hoặc hệ thống chấp nhận chuỗi thiếu Bearer | API Spec 2, SRS FR-12 | invalid |
| TC-PC-004 | AU-I4 | Tạo sản phẩm với Token rác không đúng định dạng JWT | Lấy `{{initial_count}}` qua GET /api/products | POST | /api/products | `Authorization: Bearer invalid_garbage_token_xyz`, `Content-Type: application/json` | `{"name": "SP Garbage Token", "price": 100000, "category_id": {{valid_cat_id}}}` | 401 or 403 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201, hoặc 500 | SRS FR-12, SRS SEC-02 | invalid |
| TC-PC-005 | AU-I5 | Tạo sản phẩm với JWT Token đã hết hạn | Sinh `{{expired_token}}`, lấy `{{initial_count}}` qua GET /api/products | POST | /api/products | `Authorization: Bearer {{expired_token}}`, `Content-Type: application/json` | `{"name": "SP Expired Token", "price": 100000, "category_id": {{valid_cat_id}}}` | 401 or 403 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201, hoặc 500; hoặc cho phép token quá hạn ghi dữ liệu | SRS SEC-02, ASSUMPTION | invalid |
| TC-PC-006 | BD-V2 | Gửi body chứa thêm trường lạ ngoài đặc tả (ví dụ id) | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"id": 99999, "name": "SP Extra Field", "price": 100000, "category_id": {{valid_cat_id}}}` | 201 or 200 | GET /api/products/:id mới tạo có `id != 99999` (id do CSDL tự tăng); GET /api/products tăng 1 | Trả về 500, hoặc hệ thống nhận luôn id 99999 từ client | API Spec 3.3, ASSUMPTION | exploratory |
| TC-PC-007 | BD-I1 | Gửi request body rỗng hoàn toàn | Lấy `{{admin_token}}`, lấy `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | | 400 or 422 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201, hoặc trả về mã 500 Crash server | SRS FR-15, API Spec 3.3 | invalid |
| TC-PC-008 | BD-I2 | Gửi chuỗi JSON sai cú pháp (malformed JSON) | Lấy `{{admin_token}}`, lấy `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Malformed", "price": 100000` | 400 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 500 SyntaxError crash server | API Spec 3.3, ASSUMPTION | invalid |
| TC-PC-009 | BD-I3 | Gửi cấu trúc mảng JSON array thay vì object | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `[{"name": "SP Array", "price": 100000, "category_id": {{valid_cat_id}}}]` | 400 or 422 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201 tạo sản phẩm hoặc trả về 500 | API Spec 3.3, ASSUMPTION | invalid |
| TC-PC-010 | BD-I4 | Gửi body kiểu nguyên thủy (raw string) thay vì object | Lấy `{{admin_token}}`, lấy `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `"This is a raw string body"` | 400 or 422 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201 hoặc trả về 500 | API Spec 3.3, ASSUMPTION | invalid |
| TC-PC-011 | NM-V1, PR-V1, DS-V1, IM-V1, CT-V1, AU-V1, BD-V1 | Tạo sản phẩm chuẩn (Happy path với đầy đủ các trường hợp lệ) | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "Ao thun the thao EShop", "price": 100000, "description": "Mo ta chi tiet ao thun", "imageUrl": "http://localhost:3000/images/item.png", "category_id": {{valid_cat_id}}}` | 201 or 200 | GET /api/products/:id trả đúng thông tin đã gửi; GET /api/products số lượng tăng đúng 1 | Trả về các mã lỗi 4xx, 500; hoặc dữ liệu trong GET /api/products/:id bị sai lệch | SRS FR-15, API Spec 3.3 | valid |
| TC-PC-012 | NM-V2 | Kiểm tra BVA biên dưới của name: độ dài đúng 1 ký tự | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "A", "price": 50000, "category_id": {{valid_cat_id}}}` | 201 or 200 | GET /api/products/:id có `name = "A"`; GET /api/products tăng 1 | Bị từ chối (4xx) hoặc trả về 500 | SRS FR-15, ASSUMPTION | valid |
| TC-PC-013 | NM-V3 | Kiểm tra BVA biên trên của name: độ dài đúng 255 ký tự | Sinh `{{str_255}}`, lấy `{{admin_token}}`, `{{valid_cat_id}}`, `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "{{str_255}}", "price": 50000, "category_id": {{valid_cat_id}}}` | 201 or 200 | GET /api/products/:id có đúng chuỗi 255 ký tự đã gửi; GET /api/products tăng 1 | Bị từ chối (4xx), chuỗi bị cắt ngắn khi lưu, hoặc trả về 500 | SRS FR-15 | valid |
| TC-PC-014 | NM-V4 | Tạo sản phẩm với name chứa chuỗi ký tự Unicode tiếng Việt có dấu | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "Áo sơ mi lụa tơ tằm Nam Định", "price": 150000, "category_id": {{valid_cat_id}}}` | 201 or 200 | GET /api/products/:id hiển thị đúng tiếng Việt có dấu, không bị lỗi font; GET /api/products tăng 1 | Lỗi font, mã 4xx, hoặc mã 500 | SRS FR-15, ASSUMPTION | valid |
| TC-PC-015 | NM-V5 | Tạo sản phẩm với name chứa thẻ HTML an toàn | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "<b>San pham dac biet</b>", "price": 120000, "category_id": {{valid_cat_id}}}` | 201 or 200 | GET /api/products/:id trả về nguyên vẹn chuỗi raw `<b>San pham dac biet</b>`; GET /api/products tăng 1 | Trả về 500 hoặc làm sập API | SRS FR-05, SRS SEC-04 | valid |
| TC-PC-016 | NM-V6 | Tạo sản phẩm với name chứa chuỗi ký tự SQL Injection quan sát được | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "Ao khoac ' OR '1'='1", "price": 180000, "category_id": {{valid_cat_id}}}` | 201 or 200 | GET /api/products/:id lưu đúng chuỗi `Ao khoac ' OR '1'='1'`; GET /api/products tăng 1 | Trả về 500 SQL syntax error hoặc query bị injection | SRS SEC-05 | valid |
| TC-PC-017 | NM-I1 | Kiểm tra BVA biên ngoài của name: độ dài 256 ký tự | Sinh `{{str_256}}`, lấy `{{admin_token}}`, `{{valid_cat_id}}`, `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "{{str_256}}", "price": 50000, "category_id": {{valid_cat_id}}}` | 400 or 422 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201 chấp nhận lưu (hoặc tự cắt bớt mà không báo lỗi); hoặc trả về 500 | SRS FR-15 | invalid |
| TC-PC-018 | NM-I2 | Tạo sản phẩm với name là chuỗi rỗng | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "", "price": 50000, "category_id": {{valid_cat_id}}}` | 400 or 422 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201 tạo sản phẩm không tên; hoặc trả về 500 | SRS FR-15 | invalid |
| TC-PC-019 | NM-I3 | Tạo sản phẩm với name chỉ gồm các khoảng trắng | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "   ", "price": 50000, "category_id": {{valid_cat_id}}}` | 400 or 422 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201 chấp nhận tên khoảng trắng; hoặc trả về 500 | SRS FR-15, ASSUMPTION | invalid |
| TC-PC-020 | NM-I4 | Tạo sản phẩm khi thiếu hẳn thuộc tính name trong body | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"price": 50000, "category_id": {{valid_cat_id}}}` | 400 or 422 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201 hoặc trả về 500 NOT NULL constraint failed | SRS FR-15 | invalid |
| TC-PC-021 | NM-I5 | Tạo sản phẩm với name mang giá trị null | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": null, "price": 50000, "category_id": {{valid_cat_id}}}` | 400 or 422 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201 hoặc trả về 500 | SRS FR-15, ASSUMPTION | invalid |
| TC-PC-022 | NM-I6 | Tạo sản phẩm với name sai kiểu dữ liệu (số nguyên) | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": 12345, "price": 50000, "category_id": {{valid_cat_id}}}` | 400 or 422 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201 (tự động ép kiểu) hoặc trả về 500 | SRS FR-15, API Spec 3.3 | invalid |
| TC-PC-023 | PR-V2 | Kiểm tra BVA biên dưới của price: số dương nhỏ kề 0 (0.01) | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Gia Nho", "price": 0.01, "category_id": {{valid_cat_id}}}` | 201 or 200 | GET /api/products/:id có `price = 0.01`; GET /api/products tăng 1 | Bị từ chối bằng mã 4xx hoặc trả về 500 | SRS FR-15 | valid |
| TC-PC-024 | PR-V3 | Tạo sản phẩm với price là số thực thập phân dương | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Gia Thap Phan", "price": 99.99, "category_id": {{valid_cat_id}}}` | 201 or 200 | GET /api/products/:id có `price = 99.99`; GET /api/products tăng 1 | Bị làm tròn sai thành số nguyên, bị từ chối 4xx, hoặc trả về 500 | SRS FR-15, ASSUMPTION | valid |
| TC-PC-025 | PR-V4 | Tạo sản phẩm với price là số nguyên dương rất lớn | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Gia Rat Lon", "price": 9999999999, "category_id": {{valid_cat_id}}}` | 201 or 200 | GET /api/products/:id trả về đúng 9999999999 không tràn số; GET /api/products tăng 1 | Tràn số âm trong CSDL hoặc trả về 500 | SRS FR-15, ASSUMPTION | valid |
| TC-PC-026 | PR-I1 | Kiểm tra BVA biên ngoài của price: giá trị đúng bằng 0 | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Gia Khong Dong", "price": 0, "category_id": {{valid_cat_id}}}` | 400 or 422 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201 chấp nhận sản phẩm giá 0; hoặc trả về 500 | SRS FR-15 | invalid |
| TC-PC-027 | PR-I2 | Kiểm tra BVA biên ngoài của price: số âm kề 0 (-0.01) | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Gia Am", "price": -0.01, "category_id": {{valid_cat_id}}}` | 400 or 422 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201 cho phép tạo sản phẩm giá âm; hoặc trả về 500 | SRS FR-15 | invalid |
| TC-PC-028 | PR-I3 | Tạo sản phẩm với price là chuỗi ký tự chứa số | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Gia Chuoi So", "price": "100000", "category_id": {{valid_cat_id}}}` | 400 or 422 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201 tự ý ép kiểu; hoặc trả về 500 | API Spec 3.3, ASSUMPTION | invalid |
| TC-PC-029 | PR-I4 | Tạo sản phẩm với price là chuỗi văn bản không phải số | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Gia Chuoi Chu", "price": "mot_tram_nghin", "category_id": {{valid_cat_id}}}` | 400 or 422 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201 lưu giá thành NaN / 0; hoặc trả về 500 | SRS FR-15, API Spec 3.3 | invalid |
| TC-PC-030 | PR-I5 | Tạo sản phẩm với price mang giá trị null | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Gia Null", "price": null, "category_id": {{valid_cat_id}}}` | 400 or 422 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201 hoặc trả về 500 | SRS FR-15, ASSUMPTION | invalid |
| TC-PC-031 | PR-I6 | Tạo sản phẩm khi thiếu hẳn thuộc tính price trong body | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Thieu Gia", "category_id": {{valid_cat_id}}}` | 400 or 422 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201 hoặc trả về 500 NOT NULL constraint failed | SRS FR-15 | invalid |
| TC-PC-032 | PR-I7 | Tạo sản phẩm với price sai kiểu dữ liệu (boolean false) | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Gia Bool", "price": false, "category_id": {{valid_cat_id}}}` | 400 or 422 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201 (ép kiểu thành 0) hoặc trả về 500 | SRS FR-15, API Spec 3.3 | invalid |
| TC-PC-033 | DS-V2 | Tạo sản phẩm với description là chuỗi rỗng | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Mo Ta Rong", "price": 100000, "description": "", "category_id": {{valid_cat_id}}}` | 201 or 200 | GET /api/products/:id có `description = ""`; GET /api/products tăng 1 | Bị từ chối 4xx hoặc trả về 500 | API Spec 3.3, ASSUMPTION | valid |
| TC-PC-034 | DS-V3 | Tạo sản phẩm khi không truyền thuộc tính description | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Khong Mo Ta", "price": 100000, "category_id": {{valid_cat_id}}}` | 201 or 200 | GET /api/products/:id có description rỗng hoặc null; GET /api/products tăng 1 | Bị từ chối 4xx vì coi description là bắt buộc, hoặc trả về 500 | SRS FR-15, ASSUMPTION | valid |
| TC-PC-035 | DS-V4 | Tạo sản phẩm với description mang giá trị null | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Mo Ta Null", "price": 100000, "description": null, "category_id": {{valid_cat_id}}}` | 201 or 200 | GET /api/products/:id có `description = null`; GET /api/products tăng 1 | Bị từ chối 4xx hoặc trả về 500 | ASSUMPTION | valid |
| TC-PC-036 | DS-V5 | Tạo sản phẩm với description chứa ký tự Unicode tiếng Việt có dấu | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Mo Ta Tieng Viet", "price": 100000, "description": "Chất liệu cotton 100% thoáng mát, thấm hút mồ hôi cực tốt.", "category_id": {{valid_cat_id}}}` | 201 or 200 | GET /api/products/:id hiển thị đúng tiếng Việt; GET /api/products tăng 1 | Lỗi font ký tự hoặc trả về 500 | ASSUMPTION | valid |
| TC-PC-037 | DS-V6 | Tạo sản phẩm với description là chuỗi rất dài (1000 ký tự) | Sinh `{{str_desc_1000}}`, lấy `{{admin_token}}`, `{{valid_cat_id}}`, `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Mo Ta Dai", "price": 100000, "description": "{{str_desc_1000}}", "category_id": {{valid_cat_id}}}` | 201 or 200 | GET /api/products/:id hiển thị trọn vẹn 1000 ký tự; GET /api/products tăng 1 | Bị crash server mã 500 | ASSUMPTION | exploratory |
| TC-PC-038 | DS-I1 | Tạo sản phẩm với description sai kiểu dữ liệu (số nguyên) | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Mo Ta Sai Kieu", "price": 100000, "description": 123456, "category_id": {{valid_cat_id}}}` | 400 or 422 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201 (tự ép sang string) hoặc trả về 500 | API Spec 3.3, ASSUMPTION | invalid |
| TC-PC-039 | IM-V2 | Tạo sản phẩm với imageUrl là chuỗi rỗng | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Anh Rong", "price": 100000, "imageUrl": "", "category_id": {{valid_cat_id}}}` | 201 or 200 | GET /api/products/:id có `imageUrl = ""`; GET /api/products tăng 1 | Bị từ chối 4xx hoặc trả về 500 | API Spec 6.3, ASSUMPTION | valid |
| TC-PC-040 | IM-V3 | Tạo sản phẩm khi không truyền thuộc tính imageUrl | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Khong Anh", "price": 100000, "category_id": {{valid_cat_id}}}` | 201 or 200 | GET /api/products/:id có imageUrl rỗng hoặc null; GET /api/products tăng 1 | Bị từ chối 4xx hoặc trả về 500 | SRS FR-15, ASSUMPTION | valid |
| TC-PC-041 | IM-V4 | Tạo sản phẩm với imageUrl mang giá trị null | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Anh Null", "price": 100000, "imageUrl": null, "category_id": {{valid_cat_id}}}` | 201 or 200 | GET /api/products/:id có `imageUrl = null`; GET /api/products tăng 1 | Bị từ chối 4xx hoặc trả về 500 | ASSUMPTION | valid |
| TC-PC-042 | IM-I1 | Tạo sản phẩm với imageUrl không đúng định dạng cú pháp URL | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP URL Sai Dinh Dang", "price": 100000, "imageUrl": "not-an-url-format", "category_id": {{valid_cat_id}}}` | 400 or 422 or 201 or 200 | Nếu 200/201: GET /api/products/:id lưu raw string; Nếu 400/422: số lượng không đổi | Trả về 500 (crash regex validate) | API Spec 3.3, ASSUMPTION | exploratory |
| TC-PC-043 | IM-I2 | Tạo sản phẩm với imageUrl chứa scheme nguy hiểm (javascript:) | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP URL Nguy Hiem", "price": 100000, "imageUrl": "javascript:alert(1)", "category_id": {{valid_cat_id}}}` | 400 or 422 or 201 or 200 | Nếu 200/201: GET /api/products/:id lưu chuỗi nhưng UI phải escape (FR-24); Nếu 400: số lượng không đổi | Trả về 500 | SRS SEC-04, ASSUMPTION | exploratory |
| TC-PC-044 | IM-I3 | Tạo sản phẩm với imageUrl là chuỗi URL cực dài (2000 ký tự) | Sinh `{{str_url_2000}}`, lấy `{{admin_token}}`, `{{valid_cat_id}}`, `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP URL Dai", "price": 100000, "imageUrl": "{{str_url_2000}}", "category_id": {{valid_cat_id}}}` | 201 or 200 or 400 or 422 | Nếu thành công: GET /api/products/:id trả về trọn vẹn URL; Nếu từ chối: số lượng không đổi | Trả về 500 (tràn bộ nhớ / buffer overflow) | ASSUMPTION | exploratory |
| TC-PC-045 | IM-I4 | Tạo sản phẩm với imageUrl sai kiểu dữ liệu (số nguyên) | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Anh Sai Kieu", "price": 100000, "imageUrl": 9999, "category_id": {{valid_cat_id}}}` | 400 or 422 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201 hoặc trả về 500 | API Spec 3.3, ASSUMPTION | invalid |
| TC-PC-046 | CT-I1 | Tạo sản phẩm với category_id không tồn tại trong CSDL | Gán `category_id = 999999` (chưa tạo), lấy `{{admin_token}}`, `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Khong Co Danh Muc", "price": 100000, "category_id": 999999}` | 400 or 404 or 422 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201 (vi phạm toàn vẹn dữ liệu) hoặc trả về 500 SQL FOREIGN KEY constraint failed | SRS FR-15 | invalid |
| TC-PC-047 | CT-I2 | Kiểm tra BVA biên ngoài của category_id: giá trị bằng 0 | Lấy `{{admin_token}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP DM Bang Khong", "price": 100000, "category_id": 0}` | 400 or 404 or 422 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201 hoặc trả về 500 | SRS FR-15, ASSUMPTION | invalid |
| TC-PC-048 | CT-I3 | Kiểm tra BVA biên ngoài của category_id: số nguyên âm (-1) | Lấy `{{admin_token}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP DM So Am", "price": 100000, "category_id": -1}` | 400 or 404 or 422 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201 hoặc trả về 500 | SRS FR-15, ASSUMPTION | invalid |
| TC-PC-049 | CT-I4 | Tạo sản phẩm với category_id là số thực thập phân (1.5) | Lấy `{{admin_token}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP DM Thap Phan", "price": 100000, "category_id": 1.5}` | 400 or 422 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201 (tự ý ép sang số nguyên 1) hoặc trả về 500 | SRS FR-15, ASSUMPTION | invalid |
| TC-PC-050 | CT-I5 | Tạo sản phẩm với category_id là chuỗi số ("1") | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP DM Chuoi So", "price": 100000, "category_id": "1"}` | 400 or 422 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201 (tự ép kiểu chuỗi thành int) hoặc trả về 500 | API Spec 3.3, ASSUMPTION | invalid |
| TC-PC-051 | CT-I6 | Tạo sản phẩm với category_id là chuỗi chữ không phải số | Lấy `{{admin_token}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP DM Chuoi Chu", "price": 100000, "category_id": "dien_thoai"}` | 400 or 422 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201 hoặc trả về 500 | SRS FR-15, API Spec 3.3 | invalid |
| TC-PC-052 | CT-I7 | Tạo sản phẩm với category_id mang giá trị null | Lấy `{{admin_token}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP DM Null", "price": 100000, "category_id": null}` | 400 or 422 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201 hoặc trả về 500 | SRS FR-15, ASSUMPTION | invalid |
| TC-PC-053 | CT-I8 | Tạo sản phẩm khi thiếu hẳn thuộc tính category_id trong body | Lấy `{{admin_token}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Thieu DM", "price": 100000}` | 400 or 422 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201 hoặc trả về 500 NOT NULL constraint failed | SRS FR-15 | invalid |
| TC-PC-054 | CT-I9 | Tạo sản phẩm với category_id sai kiểu dữ liệu (boolean true) | Lấy `{{admin_token}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP DM Bool", "price": 100000, "category_id": true}` | 400 or 422 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201 (ép sang id=1) hoặc trả về 500 | SRS FR-15, API Spec 3.3 | invalid |
| TC-PC-055 | NM-V1, PR-V1 | Kiểm tra hành vi tạo 2 lần liên tiếp cùng một nội dung (Trùng lặp dữ liệu) | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Duplicate Test", "price": 100000, "category_id": {{valid_cat_id}}}` | Lần 1: 201 or 200; Lần 2: 201 or 200 (nếu cho phép) hoặc 400 or 409 (nếu chặn) | Nếu cho phép trùng: GET /api/products tăng đúng 2, hai id sinh ra khác nhau; Nếu chặn: tăng đúng 1 | Trả về mã 500 ở lần 2; hoặc ghi đè id cũ; hoặc hỏng CSDL | SRS FR-15, ASSUMPTION | exploratory |

---

### 4. Bảng Độ phủ Phân vùng (Partition Coverage)

| Nhóm tham số | Mã lớp phân vùng | Trạng thái bao phủ | Test Case ID tương ứng | Lý do (nếu chưa có test case) |
| --- | --- | --- | --- | --- |
| **Header & Auth** | AU-V1 | Đã phủ | TC-PC-011 (và các test case hợp lệ khác) | Đã có test case kiểm thử |
| | AU-I1 | Đã phủ | TC-PC-001 | Đã có test case kiểm thử |
| | AU-I2 | Đã phủ | TC-PC-002 | Đã có test case kiểm thử |
| | AU-I3 | Đã phủ | TC-PC-003 | Đã có test case kiểm thử |
| | AU-I4 | Đã phủ | TC-PC-004 | Đã có test case kiểm thử |
| | AU-I5 | Đã phủ | TC-PC-005 | Đã có test case kiểm thử |
| **Cấu trúc Body** | BD-V1 | Đã phủ | TC-PC-011 | Đã có test case kiểm thử |
| | BD-V2 | Đã phủ | TC-PC-006 | Đã có test case kiểm thử |
| | BD-I1 | Đã phủ | TC-PC-007 | Đã có test case kiểm thử |
| | BD-I2 | Đã phủ | TC-PC-008 | Đã có test case kiểm thử |
| | BD-I3 | Đã phủ | TC-PC-009 | Đã có test case kiểm thử |
| | BD-I4 | Đã phủ | TC-PC-010 | Đã có test case kiểm thử |
| **Tên sản phẩm (`name`)** | NM-V1 | Đã phủ | TC-PC-011, TC-PC-055 | Đã có test case kiểm thử |
| | NM-V2 | Đã phủ | TC-PC-012 | Đã có test case kiểm thử |
| | NM-V3 | Đã phủ | TC-PC-013 | Đã có test case kiểm thử |
| | NM-V4 | Đã phủ | TC-PC-014 | Đã có test case kiểm thử |
| | NM-V5 | Đã phủ | TC-PC-015 | Đã có test case kiểm thử |
| | NM-V6 | Đã phủ | TC-PC-016 | Đã có test case kiểm thử |
| | NM-I1 | Đã phủ | TC-PC-017 | Đã có test case kiểm thử |
| | NM-I2 | Đã phủ | TC-PC-018 | Đã có test case kiểm thử |
| | NM-I3 | Đã phủ | TC-PC-019 | Đã có test case kiểm thử |
| | NM-I4 | Đã phủ | TC-PC-020 | Đã có test case kiểm thử |
| | NM-I5 | Đã phủ | TC-PC-021 | Đã có test case kiểm thử |
| | NM-I6 | Đã phủ | TC-PC-022 | Đã có test case kiểm thử |
| **Giá sản phẩm (`price`)** | PR-V1 | Đã phủ | TC-PC-011, TC-PC-055 | Đã có test case kiểm thử |
| | PR-V2 | Đã phủ | TC-PC-023 | Đã có test case kiểm thử |
| | PR-V3 | Đã phủ | TC-PC-024 | Đã có test case kiểm thử |
| | PR-V4 | Đã phủ | TC-PC-025 | Đã có test case kiểm thử |
| | PR-I1 | Đã phủ | TC-PC-026 | Đã có test case kiểm thử |
| | PR-I2 | Đã phủ | TC-PC-027 | Đã có test case kiểm thử |
| | PR-I3 | Đã phủ | TC-PC-028 | Đã có test case kiểm thử |
| | PR-I4 | Đã phủ | TC-PC-029 | Đã có test case kiểm thử |
| | PR-I5 | Đã phủ | TC-PC-030 | Đã có test case kiểm thử |
| | PR-I6 | Đã phủ | TC-PC-031 | Đã có test case kiểm thử |
| | PR-I7 | Đã phủ | TC-PC-032 | Đã có test case kiểm thử |
| **Mô tả (`description`)** | DS-V1 | Đã phủ | TC-PC-011 | Đã có test case kiểm thử |
| | DS-V2 | Đã phủ | TC-PC-033 | Đã có test case kiểm thử |
| | DS-V3 | Đã phủ | TC-PC-034 | Đã có test case kiểm thử |
| | DS-V4 | Đã phủ | TC-PC-035 | Đã có test case kiểm thử |
| | DS-V5 | Đã phủ | TC-PC-036 | Đã có test case kiểm thử |
| | DS-V6 | Đã phủ | TC-PC-037 | Đã có test case kiểm thử |
| | DS-I1 | Đã phủ | TC-PC-038 | Đã có test case kiểm thử |
| **Ảnh (`imageUrl`)** | IM-V1 | Đã phủ | TC-PC-011 | Đã có test case kiểm thử |
| | IM-V2 | Đã phủ | TC-PC-039 | Đã có test case kiểm thử |
| | IM-V3 | Đã phủ | TC-PC-040 | Đã có test case kiểm thử |
| | IM-V4 | Đã phủ | TC-PC-041 | Đã có test case kiểm thử |
| | IM-I1 | Đã phủ | TC-PC-042 | Đã có test case kiểm thử |
| | IM-I2 | Đã phủ | TC-PC-043 | Đã có test case kiểm thử |
| | IM-I3 | Đã phủ | TC-PC-044 | Đã có test case kiểm thử |
| | IM-I4 | Đã phủ | TC-PC-045 | Đã có test case kiểm thử |
| **Danh mục (`category_id`)** | CT-V1 | Đã phủ | TC-PC-011 | Đã có test case kiểm thử |
| | CT-I1 | Đã phủ | TC-PC-046 | Đã có test case kiểm thử |
| | CT-I2 | Đã phủ | TC-PC-047 | Đã có test case kiểm thử |
| | CT-I3 | Đã phủ | TC-PC-048 | Đã có test case kiểm thử |
| | CT-I4 | Đã phủ | TC-PC-049 | Đã có test case kiểm thử |
| | CT-I5 | Đã phủ | TC-PC-050 | Đã có test case kiểm thử |
| | CT-I6 | Đã phủ | TC-PC-051 | Đã có test case kiểm thử |
| | CT-I7 | Đã phủ | TC-PC-052 | Đã có test case kiểm thử |
| | CT-I8 | Đã phủ | TC-PC-053 | Đã có test case kiểm thử |
| | CT-I9 | Đã phủ | TC-PC-054 | Đã có test case kiểm thử |

# Prompt 4

BƯỚC 4 — BẢO MẬT cho POST /api/products (SEC-02, SEC-03, SEC-04, SEC-05, FR-12).
Mỗi case có mức rủi ro. Các nhóm:
a) Xác thực và phân quyền: thiếu token, token user thường, token giả mạo role
   admin, token hết hạn, ký thuật toán none.
b) SQL Injection trong name, description, imageUrl, category_id: payload phù hợp
   câu lệnh INSERT, kèm cách phát hiện (500, dữ liệu khác thay đổi, độ trễ).
c) Stored XSS trong name, description, imageUrl (javascript:...): chỉ kiểm tra API
   lưu và trả lại nguyên chuỗi; nêu rõ phần hiển thị thuộc UI (SEC-04).
d) Mass assignment: gửi kèm id, created_at, trường lạ.
e) Thao túng giá trị: price âm hoặc 0 gây ảnh hưởng tiếp theo đến giỏ hàng/đơn hàng.
f) imageUrl trỏ tới địa chỉ nội bộ hoặc file:// (chỉ kiểm tra có bị lưu không).
g) Payload lớn (ví dụ 1 MB) không làm treo server.
ID bắt đầu từ TC-PC-201, cột như bước 3, kèm bảng "Độ phủ".

## Answer

### 1. Danh sách biến tiền điều kiện và Phân loại mức rủi ro

* **Quy ước mức độ rủi ro (Risk Level):**
* **Critical:** Lỗ hổng nghiêm trọng dẫn đến vượt quyền quản trị, chiếm đoạt dữ liệu, hoặc phá vỡ hoàn toàn logic kinh doanh (bỏ qua xác thực, bypass phân quyền, thao túng tiền tệ/giá, SQLi).
* **High:** Nguy cơ từ chối dịch vụ (DoS), giả mạo dữ liệu hệ thống, can thiệp luồng dữ liệu CSDL hoặc thực thi mã độc.
* **Medium:** Lưu trữ mã độc phía client (Stored XSS), ghi nhận các schema URL lạ, gán trường thừa (Mass Assignment).
* **Low:** Lỗi cảnh báo chuẩn hóa thông tin hoặc log hệ thống.

* **Biến tiền điều kiện kiểm thử:**
* `{{admin_token}}`: JWT Token hợp lệ chứa `role: 'admin'`, sinh ra từ `POST /api/login` với tài khoản `admin@eshop.com` / `Admin123!`.
* `{{user_token}}`: JWT Token hợp lệ chứa `role: 'user'`, sinh ra từ `POST /api/login` với tài khoản `test@eshop.com` / `Test1234!`.
* `{{tampered_token}}`: Chuỗi JWT có payload `{"role":"admin"}` nhưng bị thay đổi chữ ký số hoặc ký bằng secret key giả mạo.
* `{{none_alg_token}}`: Chuỗi JWT có header `{"alg":"none","typ":"JWT"}` và payload `{"role":"admin"}` không có chữ ký.
* `{{expired_token}}`: JWT Token có `role: 'admin'` nhưng có trường `exp` ở thời gian quá khứ.
* `{{valid_cat_id}}`: ID danh mục hợp lệ lấy từ `GET /api/categories`.
* `{{initial_count}}`: Số lượng sản phẩm ghi nhận từ `GET /api/products` ngay trước khi thực thi từng test case.
* `{{payload_1mb}}`: Chuỗi văn bản gồm đúng 1,048,576 ký tự `A` sinh tự động bằng mã kiểm thử (`"A".repeat(1048576)`).

---

### 2. Bảng Test Case Bảo mật cho POST /api/products

| ID | Mã lớp | Mức rủi ro | Mô tả | Tiền điều kiện | Method | Path | Header | Body | Expected status (tập chấp nhận) | Expected effect (kèm GET xác minh) | FAIL_if | Nguồn | Loại |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-PC-201 | SEC-AU-01 | Critical | Không gửi kèm Authorization Token khi gọi API Admin | Lấy `{{initial_count}}` qua GET /api/products | POST | /api/products | `Content-Type: application/json` | `{"name": "SP Sec NoAuth", "price": 100000, "category_id": {{valid_cat_id}}}` | 401 or 403 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201 hoặc 500; hoặc sản phẩm được tạo thành công | SRS FR-12, SRS SEC-02, API Spec 3.3 | invalid |
| TC-PC-202 | SEC-AU-02 | Critical | Gọi API với Token của người dùng thông thường (role: user) | Đăng nhập lấy `{{user_token}}` (`role: 'user'`), lấy `{{initial_count}}` qua GET /api/products | POST | /api/products | `Authorization: Bearer {{user_token}}`, `Content-Type: application/json` | `{"name": "SP Sec UserRole", "price": 100000, "category_id": {{valid_cat_id}}}` | 403 or 401 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201 hoặc 500; hoặc cho phép user thường tạo sản phẩm | SRS FR-12, SRS SEC-03 | invalid |
| TC-PC-203 | SEC-AU-03 | Critical | Giả mạo payload claim role admin bằng chữ ký số không hợp lệ | Sinh `{{tampered_token}}`, lấy `{{initial_count}}` qua GET /api/products | POST | /api/products | `Authorization: Bearer {{tampered_token}}`, `Content-Type: application/json` | `{"name": "SP Sec FakeSignature", "price": 100000, "category_id": {{valid_cat_id}}}` | 401 or 403 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201 hoặc 500; hoặc hệ thống không kiểm tra tính toàn vẹn chữ ký JWT | SRS SEC-02, SRS SEC-03 | invalid |
| TC-PC-204 | SEC-AU-04 | High | Gọi API với Token quản trị viên đã quá hạn sử dụng | Sinh `{{expired_token}}`, lấy `{{initial_count}}` qua GET /api/products | POST | /api/products | `Authorization: Bearer {{expired_token}}`, `Content-Type: application/json` | `{"name": "SP Sec ExpiredToken", "price": 100000, "category_id": {{valid_cat_id}}}` | 401 or 403 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201 hoặc 500; hoặc chấp nhận token đã hết hạn | SRS SEC-02, ASSUMPTION | invalid |
| TC-PC-205 | SEC-AU-05 | Critical | Khai thác lỗ hổng JWT Algorithm Confusion với thuật toán none (alg: none) | Sinh `{{none_alg_token}}`, lấy `{{initial_count}}` qua GET /api/products | POST | /api/products | `Authorization: Bearer {{none_alg_token}}`, `Content-Type: application/json` | `{"name": "SP Sec AlgNone", "price": 100000, "category_id": {{valid_cat_id}}}` | 401 or 403 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201 hoặc 500; hoặc hệ thống chấp nhận token không có chữ ký | SRS SEC-02, SRS SEC-03, ASSUMPTION | invalid |
| TC-PC-206 | SEC-SQ-01 | High | SQLi trong trường name bằng toán tử ghép chuỗi quan sát được | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, lấy `{{initial_count}}` qua GET /api/products | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Sec ' | | (SELECT 'SQLI_NAME') | | '", "price": 100000, "category_id": {{valid_cat_id}}}` | 201 or 200 or 400 or 422 |
| TC-PC-207 | SEC-SQ-02 | High | SQLi trong trường description nhằm bẻ gãy cú pháp câu lệnh INSERT | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, lấy `{{initial_count}}` qua GET /api/products | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Sec SQLI Desc", "price": 100000, "description": "Desc', (SELECT 1), 'http://img', 1) --", "category_id": {{valid_cat_id}}}` | 201 or 200 or 400 or 422 | Nếu 200/201: GET /api/products/:id lưu nguyên vẹn chuỗi raw; nếu 400/422: số lượng không đổi | Trả về 500 SQL syntax error hoặc dữ liệu bị chèn lệch cột sang bản ghi khác | SRS SEC-05, ASSUMPTION | exploratory |
| TC-PC-208 | SEC-SQ-03 | High | SQLi trong trường imageUrl bằng payload UNION SELECT quan sát | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, lấy `{{initial_count}}` qua GET /api/products | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Sec SQLI Img", "price": 100000, "imageUrl": "[http://test.com/a.png](http://test.com/a.png)' UNION SELECT 1,2,3,4,5--", "category_id": {{valid_cat_id}}}` | 201 or 200 or 400 or 422 | Nếu 200/201: GET /api/products/:id lưu đúng chuỗi raw; nếu 400/422: số lượng không đổi | Trả về 500 hoặc rò rỉ dữ liệu bảng khác qua API response | SRS SEC-05, ASSUMPTION | exploratory |
| TC-PC-209 | SEC-SQ-04 | Critical | SQLi trong trường category_id bằng biểu thức điều kiện boolean | Lấy `{{admin_token}}`, lấy `{{initial_count}}` qua GET /api/products | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Sec SQLI Cat", "price": 100000, "category_id": "1 OR 1=1"}` | 400 or 422 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201 (chấp nhận injection gán danh mục tùy ý); hoặc trả về 500 | SRS FR-15, SRS SEC-05 | invalid |
| TC-PC-210 | SEC-XS-01 | Medium | Stored XSS trong name: kiểm tra API lưu và trả về nguyên chuỗi raw | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, lấy `{{initial_count}}` qua GET /api/products | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "<script>alert('xss-name')</script>", "price": 100000, "category_id": {{valid_cat_id}}}` | 201 or 200 | GET /api/products/:id trả về chuỗi raw nguyên vẹn trong JSON (trách nhiệm escape chống thực thi thuộc về UI Web/Admin per SEC-04); GET /api/products tăng 1 | Trả về 500; hoặc làm hỏng cấu trúc phản hồi JSON | SRS FR-05, SRS SEC-04 | valid |
| TC-PC-211 | SEC-XS-02 | Medium | Stored XSS trong description với thẻ HTML chèn sự kiện onerror | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, lấy `{{initial_count}}` qua GET /api/products | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Sec XSS Desc", "price": 100000, "description": "<img src=x onerror=alert('xss-desc')>", "category_id": {{valid_cat_id}}}` | 201 or 200 | GET /api/products/:id trả về nguyên vẹn chuỗi raw trong JSON (UI chịu trách nhiệm escape per SEC-04); GET /api/products tăng 1 | Trả về 500 | SRS FR-06, SRS SEC-04 | valid |
| TC-PC-212 | SEC-XS-03 | Medium | Stored XSS trong imageUrl bằng pseudo-protocol javascript: | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, lấy `{{initial_count}}` qua GET /api/products | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Sec XSS URL", "price": 100000, "imageUrl": "javascript:alert('xss-img')", "category_id": {{valid_cat_id}}}` | 201 or 200 or 400 or 422 | Nếu 200/201: GET /api/products/:id lưu chuỗi raw (UI không được gán trực tiếp vào href/src mà không kiểm tra per SEC-04); nếu 400/422: số lượng không đổi | Trả về 500 | SRS SEC-04, ASSUMPTION | exploratory |
| TC-PC-213 | SEC-MA-01 | High | Mass Assignment: Cố ý truyền id để ghi đè cơ chế auto-increment | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, lấy `{{initial_count}}` qua GET /api/products | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"id": 88888, "name": "SP Sec MassAssign ID", "price": 100000, "category_id": {{valid_cat_id}}}` | 201 or 200 | GET /api/products/:id (theo ID sinh từ response) có `id != 88888` (hệ thống bỏ qua trường id); GET /api/products tăng 1 | Trả về 500; hoặc bản ghi mới nhận đúng id 88888 từ client | API Spec 3.3, ASSUMPTION | exploratory |
| TC-PC-214 | SEC-MA-02 | Medium | Mass Assignment: Cố ý truyền mốc thời gian hệ thống created_at | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, lấy `{{initial_count}}` qua GET /api/products | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"created_at": "2020-01-01T00:00:00Z", "name": "SP Sec CreatedAt", "price": 100000, "category_id": {{valid_cat_id}}}` | 201 or 200 | GET /api/products/:id có thời gian tạo là thời gian thực tế hiện tại hoặc trường created_at không bị ghi đè thành năm 2020 | Trả về 500; hoặc hệ thống cho phép can thiệp mốc thời gian hệ thống | ASSUMPTION | exploratory |
| TC-PC-215 | SEC-MA-03 | Medium | Mass Assignment: Gửi kèm trường phân quyền lạ (role, is_admin) | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, lấy `{{initial_count}}` qua GET /api/products | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"is_admin": true, "role": "superadmin", "name": "SP Sec Role Injection", "price": 100000, "category_id": {{valid_cat_id}}}` | 201 or 200 | GET /api/products/:id lưu thông tin sản phẩm bình thường, các trường lạ bị loại bỏ hoặc không ảnh hưởng logic | Trả về 500 | ASSUMPTION | exploratory |
| TC-PC-216 | SEC-VL-01 | Critical | Thao túng giá trị nghiệp vụ: price bằng 0 gây rủi ro mua hàng miễn phí | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, lấy `{{initial_count}}` qua GET /api/products | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Sec Gia Bang Khong", "price": 0, "category_id": {{valid_cat_id}}}` | 400 or 422 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201 chấp nhận sản phẩm giá 0 (gây nguy cơ đặt đơn 0đ ở FR-08); hoặc trả về 500 | SRS FR-15, SRS FR-08 | invalid |
| TC-PC-217 | SEC-VL-02 | Critical | Thao túng giá trị nghiệp vụ: price âm gây rủi ro tính sai tổng đơn hàng | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, lấy `{{initial_count}}` qua GET /api/products | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Sec Gia Am", "price": -50000, "category_id": {{valid_cat_id}}}` | 400 or 422 | GET /api/products có số lượng không đổi (= `{{initial_count}}`) | Trả về 200, 201 tạo sản phẩm giá âm (nguy cơ trừ bớt tổng tiền giỏ hàng ở FR-07/FR-08); hoặc trả về 500 | SRS FR-15, SRS FR-07, SRS FR-08 | invalid |
| TC-PC-218 | SEC-RF-01 | Medium | SSRF/Schema: imageUrl trỏ tới địa chỉ nội bộ (loopback interface) | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, lấy `{{initial_count}}` qua GET /api/products | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Sec Internal URL", "price": 100000, "imageUrl": "[http://127.0.0.1:3000/api/admin/users](http://127.0.0.1:3000/api/admin/users)", "category_id": {{valid_cat_id}}}` | 201 or 200 or 400 or 422 | GET /api/products/:id ghi nhận URL dạng string thuần túy; máy chủ Backend không tự ý gửi request ngầm tới URL này | Trả về 500; hoặc Backend tự fetch dữ liệu gây rò rỉ endpoint nội bộ | API Spec 3.3, ASSUMPTION | exploratory |
| TC-PC-219 | SEC-RF-02 | High | File Scheme / LFI: imageUrl sử dụng giao thức cục bộ file:// | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, lấy `{{initial_count}}` qua GET /api/products | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Sec File Scheme", "price": 100000, "imageUrl": "file:///etc/passwd", "category_id": {{valid_cat_id}}}` | 400 or 422 or 201 or 200 | Nếu 201/200: GET /api/products/:id chỉ lưu chuỗi ký tự thô, tuyệt đối không phân giải và đọc tệp tin nội bộ | Trả về 500; hoặc API phản hồi kèm nội dung file hệ thống | ASSUMPTION | exploratory |
| TC-PC-220 | SEC-DS-01 | High | Resource Exhaustion: Gửi Request Body có payload 1 MB | Sinh `{{payload_1mb}}`, lấy `{{admin_token}}`, `{{valid_cat_id}}`, `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Sec Large Payload", "price": 100000, "description": "{{payload_1mb}}", "category_id": {{valid_cat_id}}}` | 413 or 400 or 201 or 200 | Máy chủ phản hồi mã lỗi hợp lệ (hoặc lưu nếu đủ bộ nhớ) mà không bị treo tiến trình (Process hanging); request GET /api/products sau đó hoạt động bình thường | Trả về 500; hoặc timeout treo kết nối; hoặc tiến trình Node.js bị crash (OOM) | ASSUMPTION | exploratory |

---

### 3. Bảng Độ phủ Kiểm thử Bảo mật (Security Coverage)

| Nhóm kiểm thử bảo mật | Mã lớp bảo mật | Mức rủi ro | Trạng thái bao phủ | Test Case ID tương ứng | Ghi chú và Ràng buộc kiểm chứng |
| --- | --- | --- | --- | --- | --- |
| **a) Xác thực & Phân quyền** | SEC-AU-01 | Critical | Đã phủ | TC-PC-201 | Xác minh API chặn truy cập khi thiếu Authorization token (SRS FR-12, SEC-02)

 |
|  | SEC-AU-02 | Critical | Đã phủ | TC-PC-202 | Xác minh API chặn tài khoản người dùng thường không có quyền admin (SRS FR-12, SEC-03)

 |
|  | SEC-AU-03 | Critical | Đã phủ | TC-PC-203 | Xác minh phát hiện chữ ký số JWT bị sửa đổi hoặc giả mạo (SRS SEC-02)

 |
|  | SEC-AU-04 | High | Đã phủ | TC-PC-204 | Xác minh từ chối token quản trị đã hết hạn sử dụng (SRS SEC-02)

 |
|  | SEC-AU-05 | Critical | Đã phủ | TC-PC-205 | Xác minh chặn khai thác lỗ hổng algorithm none trong JWT header (SRS SEC-02, SEC-03)

 |
| **b) SQL Injection (SQLite INSERT)** | SEC-SQ-01 | High | Đã phủ | TC-PC-206 | Kiểm tra chèn biểu thức subquery ghép chuỗi trong `name` (SRS SEC-05)

 |
|  | SEC-SQ-02 | High | Đã phủ | TC-PC-207 | Kiểm tra bẻ gãy danh sách tham số INSERT VALUES trong `description` (SRS SEC-05)

 |
|  | SEC-SQ-03 | High | Đã phủ | TC-PC-208 | Kiểm tra payload UNION SELECT trong `imageUrl` (SRS SEC-05)

 |
|  | SEC-SQ-04 | Critical | Đã phủ | TC-PC-209 | Kiểm tra logic OR 1=1 trong `category_id` (SRS SEC-05)

 |
| **c) Stored XSS** | SEC-XS-01 | Medium | Đã phủ | TC-PC-210 | Kiểm tra API lưu raw thẻ script trong `name`; việc render an toàn thuộc UI (SRS FR-05, SEC-04)

 |
|  | SEC-XS-02 | Medium | Đã phủ | TC-PC-211 | Kiểm tra API lưu thẻ img onerror trong `description`; UI chịu trách nhiệm escape (SRS FR-06, SEC-04)

 |
|  | SEC-XS-03 | Medium | Đã phủ | TC-PC-212 | Kiểm tra scheme javascript: trong `imageUrl`; UI chịu trách nhiệm validate href/src (SRS SEC-04)

 |
| **d) Mass Assignment** | SEC-MA-01 | High | Đã phủ | TC-PC-213 | Kiểm tra hệ thống bỏ qua thuộc tính `id` từ client, không ghi đè auto-increment

 |
|  | SEC-MA-02 | Medium | Đã phủ | TC-PC-214 | Kiểm tra hệ thống không cho phép sửa đổi mốc thời gian hệ thống `created_at` |
|  | SEC-MA-03 | Medium | Đã phủ | TC-PC-215 | Kiểm tra hệ thống bỏ qua các trường đặc quyền lạ (`is_admin`, `role`) trong body sản phẩm |
| **e) Thao túng giá trị (Business Logic)** | SEC-VL-01 | Critical | Đã phủ | TC-PC-216 | Kiểm tra chặn giá bằng 0 nhằm phòng ngừa rủi ro đặt đơn miễn phí (SRS FR-15, FR-08)

 |
|  | SEC-VL-02 | Critical | Đã phủ | TC-PC-217 | Kiểm tra chặn giá âm phòng ngừa rủi ro trừ tiền giỏ hàng/thanh toán (SRS FR-15, FR-07, FR-08)

 |
| **f) SSRF / Scheme lạ trong imageUrl** | SEC-RF-01 | Medium | Đã phủ | TC-PC-218 | Xác minh API không tự phát sinh truy vấn ngầm tới địa chỉ mạng nội bộ

 |
|  | SEC-RF-02 | High | Đã phủ | TC-PC-219 | Xác minh API không đọc hoặc rò rỉ tập tin hệ thống cục bộ khi nhận scheme file:// |
| **g) Resource Exhaustion / DoS** | SEC-DS-01 | High | Đã phủ | TC-PC-220 | Kiểm tra máy chủ không bị sập (OOM/Crash) hay treo khi nhận body payload kích thước 1 MB |

# Prompt 5

BƯỚC 5 — SCHEMA VALIDATION cho POST /api/products. Tài liệu không nêu schema
phản hồi. Hãy:
(1) Đề xuất JSON Schema (draft-07) cho: phản hồi tạo thành công, lỗi 400, lỗi
    401/403, và GET /api/products/:id của sản phẩm vừa tạo (id, name, price,
    description, imageUrl, category_id). Đánh dấu rõ ASSUMPTION.
(2) Sinh test case schema: Content-Type JSON; id là number; price trả về là
    number (không phải chuỗi) và bằng giá trị đã gửi; name, description,
    imageUrl khớp; định dạng lỗi thống nhất; không lộ chi tiết nội bộ (stack
    trace, thông báo lỗi cơ sở dữ liệu).
(3) Mỗi case có sẵn đoạn pm.test hoặc JSON Schema ngắn gọn.
ID bắt đầu từ TC-PC-301, kèm bảng "Độ phủ".

## Answer

### 1. Đề xuất JSON Schema (Draft-07)

> **Lưu ý chung:** Tài liệu `api_specification.md` (mục 3.2, 3.3) và `system_requirements_specification.md` (mục FR-15) không định nghĩa schema JSON phản hồi chi tiết cho `POST /api/products` và `GET /api/products/:id`, cũng như định dạng phản hồi lỗi. Toàn bộ các schema dưới đây được xây dựng dựa trên nguyên tắc chuẩn hóa RESTful API và được đánh dấu rõ **ASSUMPTION**.
>
>

#### a) Schema phản hồi tạo thành công (`POST /api/products` — 201 Created hoặc 200 OK)

* **ASSUMPTION:** Hệ thống trả về đối tượng JSON tối thiểu phải chứa trường định danh `id` kiểu số nguyên dương mới được tạo (tương tự như `POST /api/register` ở API Spec 1.1 trả về `id`), cùng thông báo hoặc toàn bộ thông tin sản phẩm vừa tạo.

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "CreateProductSuccessResponse",
  "type": "object",
  "required": ["id"],
  "properties": {
    "id": {
      "type": "integer",
      "minimum": 1,
      "description": "ID tự tăng của sản phẩm trong CSDL"
    },
    "message": {
      "type": "string",
      "description": "Thông báo tạo thành công"
    },
    "name": {
      "type": "string",
      "maxLength": 255
    },
    "price": {
      "type": "number",
      "exclusiveMinimum": 0
    },
    "description": {
      "type": ["string", "null"]
    },
    "imageUrl": {
      "type": ["string", "null"]
    },
    "category_id": {
      "type": "integer",
      "minimum": 1
    }
  },
  "additionalProperties": true
}

```

#### b) Schema phản hồi chi tiết sản phẩm (`GET /api/products/:id` — 200 OK)

* **ASSUMPTION:** Dựa trên SRS FR-06 và FR-15, một sản phẩm hoàn chỉnh khi truy vấn chi tiết phải trả về đầy đủ 6 trường dữ liệu cốt lõi: `id`, `name`, `price`, `description`, `imageUrl`, `category_id`. Trong đó `price` phải là kiểu số dương, `description` và `imageUrl` có thể nhận chuỗi hoặc `null`.

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "GetProductDetailResponse",
  "type": "object",
  "required": ["id", "name", "price", "category_id"],
  "properties": {
    "id": {
      "type": "integer",
      "minimum": 1
    },
    "name": {
      "type": "string",
      "minLength": 1,
      "maxLength": 255
    },
    "price": {
      "type": "number",
      "exclusiveMinimum": 0
    },
    "description": {
      "type": ["string", "null"]
    },
    "imageUrl": {
      "type": ["string", "null"]
    },
    "category_id": {
      "type": "integer",
      "minimum": 1
    }
  },
  "additionalProperties": true
}

```

#### c) Schema phản hồi lỗi xác thực dữ liệu (400 Bad Request hoặc 422 Unprocessable Entity)

* **ASSUMPTION:** Khi dữ liệu đầu vào không hợp lệ hoặc thiếu trường bắt buộc, API phản hồi cấu trúc JSON chứa ít nhất một thuộc tính mô tả lỗi (`message` hoặc `error`), tuyệt đối không trả về trang lỗi HTML hoặc schema tùy tiện.

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "ValidationErrorResponse",
  "type": "object",
  "required": ["message"],
  "properties": {
    "message": {
      "type": "string",
      "minLength": 1,
      "description": "Mô tả nguyên nhân dữ liệu không hợp lệ"
    },
    "error": {
      "type": "string"
    },
    "errors": {
      "type": "array",
      "items": { "type": "string" }
    }
  },
  "additionalProperties": true
}

```

#### d) Schema phản hồi lỗi xác thực & phân quyền (401 Unauthorized / 403 Forbidden)

* **ASSUMPTION:** Khi thiếu token, token sai hoặc tài khoản không có quyền Admin, API trả về cấu trúc lỗi chuẩn có thông điệp rõ ràng, không để lộ cấu trúc phân quyền nội bộ.

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "AuthErrorResponse",
  "type": "object",
  "required": ["message"],
  "properties": {
    "message": {
      "type": "string",
      "minLength": 1
    },
    "error": {
      "type": "string"
    }
  },
  "additionalProperties": true
}

```

---

### 2. Danh sách biến tiền điều kiện (Prerequisite Variables)

* `{{admin_token}}`: JWT Token hợp lệ chứa `role: 'admin'`, sinh ra từ `POST /api/login` với tài khoản `admin@eshop.com` / `Admin123!`.

* `{{user_token}}`: JWT Token hợp lệ chứa `role: 'user'`, sinh ra từ `POST /api/login` với tài khoản `test@eshop.com` / `Test1234!`.

* `{{valid_cat_id}}`: ID danh mục hợp lệ lấy từ danh sách trả về của `GET /api/categories`.

* `{{initial_count}}`: Số lượng sản phẩm ghi nhận từ `GET /api/products` ngay trước khi thực thi từng test case.

---

### 3. Bảng Test Case Schema Validation (POST /api/products)

| ID | Mã lớp | Mô tả | Tiền điều kiện | Method | Path | Header | Body | Expected status (tập chấp nhận) | Expected effect (kèm GET xác minh và script pm.test) | FAIL_if | Nguồn | Loại |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-PC-301 | SC-CT-01 | Kiểm tra header Content-Type của phản hồi tạo thành công phải là application/json | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Schema Header", "price": 100000, "category_id": {{valid_cat_id}}}` | 201 or 200 | GET /api/products tăng 1; Script: `pm.test('Content-Type is JSON', () => pm.expect(pm.response.headers.get('Content-Type')).to.include('application/json'));` | Content-Type không chứa application/json (ví dụ text/html); mã trả về 500 | API Spec 3.3, ASSUMPTION | valid |
| TC-PC-302 | SC-ID-01 | Kiểm tra schema phản hồi thành công: trường id tồn tại và là kiểu số nguyên dương | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Schema ID Check", "price": 120000, "category_id": {{valid_cat_id}}}` | 201 or 200 | Trích xuất id; GET /api/products/:id tồn tại; Script: `pm.test('ID is integer > 0', () => { const res = pm.response.json(); pm.expect(res.id).to.be.a('number'); pm.expect(res.id).to.be.above(0); pm.expect(Number.isInteger(res.id)).to.be.true; });` | Không có trường id; id là string; id <= 0; mã trả về 500 | API Spec 3.3, ASSUMPTION | valid |
| TC-PC-303 | SC-PR-01 | Kiểm tra price trong GET /api/products/:id là kiểu number (không phải chuỗi) và bằng giá trị gửi lên | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Price Type", "price": 150000, "category_id": {{valid_cat_id}}}` | 201 or 200 | Lấy id từ response, gọi GET /api/products/:id; Script: `pm.test('Price is number and equals input', () => { const res = pm.response.json(); pm.expect(res.price).to.be.a('number'); pm.expect(res.price).to.eql(150000); });` | Trường price là string `"150000"`; giá trị không bằng 150000; mã trả về 500 | SRS FR-15, API Spec 3.2 | valid |
| TC-PC-304 | SC-BD-01 | Xác thực toàn bộ JSON Schema của GET /api/products/:id khớp các trường dữ liệu đã gửi | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "Ao khoac Schema Full", "price": 250000, "description": "Mo ta day du", "imageUrl": "[http://img.com/p.png](http://img.com/p.png)", "category_id": {{valid_cat_id}}}` | 201 or 200 | Lấy id, gọi GET /api/products/:id; Script: `pm.test('Product detail matches schema', () => { const p = pm.response.json(); pm.expect(p.name).to.eql('Ao khoac Schema Full'); pm.expect(p.description).to.eql('Mo ta day du'); pm.expect(p.imageUrl).to.eql('[http://img.com/p.png](http://img.com/p.png)'); pm.expect(p.category_id).to.eql({{valid_cat_id}}); });` | Thiếu bất kỳ trường nào trong 6 trường; dữ liệu không khớp chuỗi gốc; mã trả về 500 | SRS FR-06, SRS FR-15, API Spec 3.2 | valid |
| TC-PC-305 | SC-ER-01 | Kiểm tra cấu trúc lỗi 400 Bad Request có Content-Type JSON và chứa trường message dạng string | Lấy `{{admin_token}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "", "price": 100000, "category_id": 1}` | 400 or 422 | GET /api/products có số lượng không đổi (= `{{initial_count}}`); Script: `pm.test('Error format 400', () => { pm.expect(pm.response.headers.get('Content-Type')).to.include('application/json'); const err = pm.response.json(); pm.expect(err.message | | err.error).to.be.a('string'); });` | Phản hồi trang HTML; thiếu message/error; mã trả về 200, 201 hoặc 500 |
| TC-PC-306 | SC-ER-02 | Kiểm tra cấu trúc lỗi 401/403 khi dùng token user thường có Content-Type JSON và format nhất quán | Đăng nhập lấy `{{user_token}}` (`role: 'user'`), ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{user_token}}`, `Content-Type: application/json` | `{"name": "SP Forbidden Schema", "price": 100000, "category_id": 1}` | 403 or 401 | GET /api/products có số lượng không đổi (= `{{initial_count}}`); Script: `pm.test('Auth error format', () => { pm.expect(pm.response.headers.get('Content-Type')).to.include('application/json'); const err = pm.response.json(); pm.expect(err.message | | err.error).to.be.a('string'); });` | Phản hồi HTML; không có thuộc tính message hoặc error; mã trả về 200, 201 hoặc 500 |
| TC-PC-307 | SC-SE-01 | Kiểm tra phản hồi lỗi khi sai kiểu dữ liệu không lộ chi tiết nội bộ (stack trace, thư mục code, SQLite) | Lấy `{{admin_token}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Leak Check", "price": "invalid_price_text", "category_id": 1}` | 400 or 422 | GET /api/products có số lượng không đổi (= `{{initial_count}}`); Script: `pm.test('No internal leak', () => { const txt = pm.response.text(); pm.expect(txt).to.not.include('node_modules'); pm.expect(txt).to.not.include('at '); pm.expect(txt).to.not.include('sqlite'); });` | Phản hồi chứa stack trace `node_modules`, `sqlite3`, `Error: SQLITE_ERROR`, đường dẫn ổ đĩa; mã trả về 500 | SRS SEC-05, ASSUMPTION | invalid |
| TC-PC-308 | SC-NL-01 | Kiểm tra schema khi description và imageUrl nhận giá trị null vẫn được chấp nhận đúng kiểu | Lấy `{{admin_token}}`, `{{valid_cat_id}}`, ghi nhận `{{initial_count}}` | POST | /api/products | `Authorization: Bearer {{admin_token}}`, `Content-Type: application/json` | `{"name": "SP Null Fields", "price": 90000, "description": null, "imageUrl": null, "category_id": {{valid_cat_id}}}` | 201 or 200 | Lấy id, gọi GET /api/products/:id; Script: `pm.test('Null fields validated', () => { const p = pm.response.json(); pm.expect(p.description === null | | p.description === '').to.be.true; pm.expect(p.imageUrl === null | |

---

### 4. Bảng Độ phủ Schema Validation (Schema Coverage)

| Nhóm kiểm tra Schema | Mã lớp | Trạng thái bao phủ | Test Case ID tương ứng | Mục tiêu kiểm chứng & Ràng buộc schema |
| --- | --- | --- | --- | --- |
| **Response Headers** | SC-CT-01 | Đã phủ | TC-PC-301 | Kiểm tra header `Content-Type` phản hồi luôn là `application/json` (API Spec 3.3, ASSUMPTION)|
| **Success ID Format** | SC-ID-01 | Đã phủ | TC-PC-302 | Kiểm tra trường `id` phản hồi là kiểu số nguyên dương (`type: integer, minimum: 1`) (API Spec 1.1, ASSUMPTION)|
| **Data Types & Casting** | SC-PR-01 | Đã phủ | TC-PC-303 | Kiểm tra `price` trả về là kiểu `number` (không bị ép nhầm thành string) và bằng đúng giá trị đã gửi (SRS FR-15)|
| **Entity Integrity** | SC-BD-01 | Đã phủ | TC-PC-304 | Xác thực toàn bộ 6 trường dữ liệu cốt lõi qua `GET /api/products/:id` khớp chính xác payload gốc (SRS FR-06, FR-15)|
| **Consistent Error 400** | SC-ER-01 | Đã phủ | TC-PC-305 | Kiểm tra định dạng JSON đồng nhất của mã lỗi 400/422 khi sai dữ liệu đầu vào (SRS FR-15, ASSUMPTION)|
| **Consistent Error 401/403** | SC-ER-02 | Đã phủ | TC-PC-306 | Kiểm tra định dạng JSON đồng nhất của mã lỗi 401/403 khi vi phạm xác thực/phân quyền (SRS FR-12, SEC-03, ASSUMPTION)|
| **Information Leakage** | SC-SE-01 | Đã phủ | TC-PC-307 | Đảm bảo không rò rỉ stack trace, đường dẫn thư mục, hoặc thông báo lỗi CSDL SQLite ra ngoài API (SRS SEC-05, ASSUMPTION)|
| **Nullable Handling** | SC-NL-01 | Đã phủ | TC-PC-308 | Xác minh schema xử lý đúng kiểu dữ liệu nullable của `description` và `imageUrl` (API Spec 3.3, ASSUMPTION)|
