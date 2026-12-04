# Bước 1 – Mô hình tham số (EP/BVA): `POST /api/apply-coupon`

*(Phân loại nguồn: `[SPEC-DEFINED]` = quy định trong spec; `[SPEC-UNCLEAR]` = spec chưa quy định đầy đủ; `[EXPLORATORY]` = thăm dò/bảo mật, không mặc định pass/fail theo spec).*

---

## 1. Bảng EP/BVA theo từng tham số

### 1.1. Tham số `code` (Body — tách 5 chiều độc lập)
*(Phân biệt rõ: `code` hợp lệ về định dạng/cú pháp ≠ coupon đủ điều kiện áp dụng về nghiệp vụ).*

| Chiều kiểm thử | Lớp hợp lệ (Valid EP) | Lớp không hợp lệ (Invalid EP) | Giá trị biên (BVA) | Phân loại & Nguồn |
| :--- | :--- | :--- | :--- | :--- |
| **1. Format & Input Validation** | Chuỗi khác rỗng hợp lệ về cú pháp (vd `"SAVE10"`) | - Chuỗi rỗng `""`, chỉ khoảng trắng `"   "`<br>- `null`, thiếu trường `code`<br>- Sai kiểu (`123`, `true`, `{}`, `[]`)<br>- Chuỗi quá dài, Unicode/emoji `[EXPLORATORY]`<br>- Normalization: chữ thường `"save10"`, khoảng trắng đầu/cuối `" SAVE10 "` `[SPEC-UNCLEAR]` | `min_length` / `max_length`: `[SPEC-UNCLEAR]` *(không tự đặt `min-1..max+1`; chỉ giữ độ dài `0` ở empty input)* | `[SPEC-DEFINED]` (kiểu chuỗi ở §5.1)<br>`[SPEC-UNCLEAR]` (normalization, độ dài) |
| **2. Code Existence** | Mã có tồn tại trong CSDL (`SAVE10`, `BIGBUY`, `VIP100`, `EXPIRED`) | Mã không tồn tại trong CSDL (`"NOTFOUND"`) | `N/A` | `[SPEC-DEFINED]` `SRS` FR-09 C1 (L116) |
| **3. Coupon Active / Inactive** | `is_active = 1` | `is_active = 0` *(cách phân biệt mã lỗi/thông báo với mã không tồn tại là `[SPEC-UNCLEAR]`)* | `N/A` | `[SPEC-DEFINED]` `SRS` FR-09 C1 (L116)<br>`[SPEC-UNCLEAR]` (error differentiation) |
| **4. Expiration Eligibility (C2)** | `expired_at > current_date` (vd `SAVE10`, `BIGBUY`, `VIP100` — `2099-12-31`) | `expired_at < current_date` (vd `EXPIRED` — `2020-01-01`) | - `expired_at < current_date` (Invalid)<br>- `expired_at = current_date` `[SPEC-UNCLEAR]`<br>- `expired_at > current_date` (Valid)<br>*(Chưa rõ date vs timestamp, timezone, inclusive `<=` vs exclusive `<`)* | `[SPEC-DEFINED]` `SRS` FR-09 C2 (L117)<br>`[SPEC-UNCLEAR]` (biên `=`, timezone, format) |
| **5. Usage Eligibility (C5)** | `usage_count < max_uses_per_user` | `usage_count >= max_uses_per_user` | Xem **Mục 3 (Stateful)** | `[SPEC-DEFINED]` `SRS` FR-09 C5 (L120) |

### 1.2. Tham số `total_amount` (Body — tách 2 chiều độc lập)
*(Giả định đơn vị tiền tệ là số nguyên VND theo bảng mẫu SRS `300,000 ₫`, `500,000 ₫`).*

| Chiều kiểm thử | Lớp hợp lệ (Valid EP) | Lớp không hợp lệ (Invalid EP) | Giá trị biên (BVA) | Phân loại & Nguồn |
| :--- | :--- | :--- | :--- | :--- |
| **1. Domain / Type Validation** | Số nguyên dương `> 0` (vd `100000`, `500000`)<br>*(Số thực dương: `[SPEC-UNCLEAR]`)* | - `0`, số âm (`-1`, `-50000`)<br>- `null`, thiếu trường `total_amount`<br>- Sai kiểu (`"500000"`, `"abc"`, `true`, `{}`)<br>- Số cực lớn `Number.MAX_SAFE_INTEGER + 1` `[EXPLORATORY]` | - Biên domain `0`/âm: `-1`, `0`, `1`<br>- `max_amount`: `[SPEC-UNCLEAR]` | `[SPEC-DEFINED]` (§5.1 mẫu `500000`)<br>`[SPEC-UNCLEAR]` (float, max) |
| **2. Business Eligibility (`min_order_amount` — C3)** | Giá trị hợp lệ về domain và `>= min_order_amount`:<br>- `>= 300,000` (`SAVE10`, `VIP100`)<br>- `>= 500,000` (`BIGBUY`) | Giá trị hợp lệ về domain nhưng `< min_order_amount` (không đạt C3):<br>- `1 .. 299,999` (`SAVE10`, `VIP100`)<br>- `1 .. 499,999` (`BIGBUY`) | - `SAVE10` / `VIP100` (`300,000`): `299999` (ngoài), `300000` (tại biên), `300001` (trong)<br>- `BIGBUY` (`500,000`): `499999` (ngoài), `500000` (tại biên), `500001` (trong) | `[SPEC-DEFINED]` `SRS` FR-09 C3 (L118, L130–135) |

### 1.3. Tham số `user_id` (Body — tách 5 chiều độc lập)

| Chiều kiểm thử | Lớp hợp lệ (Valid EP) | Lớp không hợp lệ (Invalid EP) | Giá trị biên (BVA) | Phân loại & Nguồn |
| :--- | :--- | :--- | :--- | :--- |
| **1. Type / Format** | Số nguyên (`integer`, vd `1`) | Sai kiểu (`"1"`, `"abc"`, `true`, `{}`), số thập phân (`1.5`), `null`, thiếu trường `user_id` `[SPEC-UNCLEAR]` | `N/A` | `[SPEC-DEFINED]` (§5.1 mẫu `1`)<br>`[SPEC-UNCLEAR]` (bắt buộc) |
| **2. Value Domain** | Số nguyên dương (`>= 1`) | `0`, số âm (`-1`) | Biên dương: `0`, `1`; `max_id`: `[SPEC-UNCLEAR]` | `[SPEC-UNCLEAR]` (domain ID) |
| **3. User Existence** | `user_id` tồn tại trong CSDL | `user_id` không tồn tại (`999999`) `[SPEC-UNCLEAR]` | `N/A` | `[SPEC-UNCLEAR]` |
| **4. Identity Consistency với JWT** | *(Chưa xác nhận Valid EP chính thức — xem `SPEC-UNCLEAR`)* | `user_id` khớp JWT vs `user_id` khác JWT (IDOR/BOLA probe) `[SPEC-UNCLEAR]` | `N/A` | `[SPEC-UNCLEAR]` (backend lấy từ JWT hay body?) |
| **5. Usage Eligibility (C5)** | User có `usage_count < max_uses_per_user` | User có `usage_count >= max_uses_per_user` | Xem **Mục 3 (Stateful)** | `[SPEC-DEFINED]` `SRS` FR-09 C5 (L120) |

### 1.4. Header `Authorization` (Auth Precondition)

| Tham số | Lớp hợp lệ (Valid EP) | Lớp không hợp lệ (Invalid EP) | BVA | Phân loại & Nguồn |
| :--- | :--- | :--- | :---: | :--- |
| **`Authorization`** | `Bearer <valid_user_jwt>` *(user thông thường làm baseline; không yêu cầu Admin)* | 1. Missing `Authorization` header<br>2. Wrong scheme (vd `Basic <token>`, hoặc `<token>` thiếu `Bearer `)<br>3. Empty Bearer token (`"Bearer "` / `""`)<br>4. Invalid token (malformed JWT / chuỗi rác)<br>5. Expired token (JWT hết hạn `exp`)<br>6. Invalid signature / tampered token (sửa payload hoặc sai chữ ký) | `N/A` | `[SPEC-DEFINED]` `SRS` FR-09 C4 (L119), `SEC-02` (L279)<br>`[SPEC-UNCLEAR]` (không ghi ở `api_specification.md` §5.1) |

### 1.5. Giao thức & Cấu trúc JSON (Tách 5 nhóm riêng)

| Nhóm kiểm thử | Lớp hợp lệ (Valid EP) | Lớp không hợp lệ / Thăm dò | Phân loại |
| :--- | :--- | :--- | :--- |
| **1. `Content-Type` validation** | `application/json` | `text/plain`, `application/x-www-form-urlencoded`, thiếu `Content-Type` | `[SPEC-DEFINED]` (JSON API) |
| **2. JSON syntax** | JSON cú pháp hợp lệ | Malformed JSON (vd `{ "code": "SAVE10", `) | `[SPEC-DEFINED]` |
| **3. Root JSON structure** | JSON Object `{...}` | JSON Array `[]`, `null`, primitive (`"str"`, `123`) | `[SPEC-DEFINED]` |
| **4. Individual body field validation** | Đủ 3 trường đúng kiểu/domain | Kiểm tra riêng từng trường ở các bảng 1.1–1.3 (mỗi test vi phạm 1 trường) | `[SPEC-DEFINED]` |
| **5. Unexpected extra properties** | Chỉ chứa `code`, `total_amount`, `user_id` | Gửi kèm `discount_value`, `is_active`, `role`, `final_amount` *(Không mặc định phải từ chối — đây là exploratory/security probe)* | `[EXPLORATORY]` |

### 1.6. Test Harness HW06 *(Tách riêng khỏi API Contract)*
- **`X-Student-Id` (`23120138`):** Tiêm tự động qua Collection Pre-request Script (`GEMINI.md` §5), không phải tham số nghiệp vụ của SUT.

---

## 2. Bảng Cross-Parameter

| Cặp / Nhóm tương tác | Mục tiêu phân biệt | Mô tả kiểm thử | Phân loại & Nguồn |
| :--- | :--- | :--- | :--- |
| **`code` × `total_amount`** | **Business Eligibility (C3)** | Cùng `total_amount = 350,000`: hợp lệ với `SAVE10`/`VIP100` (`min = 300,000`), nhưng không đạt C3 với `BIGBUY` (`min = 500,000`). | `[SPEC-DEFINED]` `SRS` FR-09 C3 |
| **`code` × `total_amount` × `discount_type`** | **Calculation Correctness** *(tách khỏi eligibility)* | - `percent` (`SAVE10`, 10%): `500,000` $\to$ `discount_amount = 50,000`, `final_amount = 450,000`<br>- `fixed` (`BIGBUY`, 50k): `500,000` $\to$ `discount_amount = 50,000`, `final_amount = 450,000`<br>- Lưu ý `[SPEC-UNCLEAR]`: làm tròn số lẻ khi tính `%` và xử lý khi `fixed` `discount_value > total_amount`. | `[SPEC-DEFINED]` `SRS` FR-09 (L122–126)<br>`[SPEC-UNCLEAR]` (rounding, clamping) |
| **`Authorization` × `user_id`** | **Identity Consistency** | So sánh hành vi khi `user_id` trong body khớp vs khác với user ID trong JWT token. | `[SPEC-UNCLEAR]` |
| **`Concurrent requests` × `usage quota`** | **Race Condition** | Gửi nhiều request `POST /api/apply-coupon` (hoặc checkout) đồng thời cho cùng `(user_id, code)` để kiểm tra nguy cơ vượt `max_uses_per_user`. | `[EXPLORATORY]` / `[SPEC-UNCLEAR]` |
| **`Apply-coupon` × `checkout`** | **Thời điểm ghi nhận usage** | Xác minh `POST /api/apply-coupon` chỉ tính toán hay tự tăng `usage_count`, và `POST /api/checkout` mới tăng `usage_count`. | `[SPEC-UNCLEAR]` |

---

## 3. Bảng Stateful Considerations (Cho điều kiện C5)

*(Yêu cầu môi trường: Phải ghi rõ dữ liệu ban đầu và reset/seed CSDL trước khi chạy chuỗi test để đảm bảo tái lập. Không giả định `apply-coupon` tự tăng `usage_count`).*

| Trạng thái trước khi gọi (`usage_count`) | Điều kiện C5 (`< max_uses_per_user`) | Ví dụ dữ liệu seed / setup | Phân loại & Nguồn |
| :--- | :--- | :--- | :--- |
| **`usage_count = 0`** | Thỏa C5 (Valid) | User mới / chưa từng dùng `SAVE10` (`max = 1`) hoặc `VIP100` (`max = 2`). | `[SPEC-DEFINED]` `SRS` FR-09 C5 |
| **`usage_count = max_uses_per_user - 1`** | Thỏa C5 tại biên (Valid) | User đã hoàn tất 1 đơn dùng `VIP100` (`max = 2`, còn 1 lượt). | `[SPEC-DEFINED]` `SRS` FR-09 C5 |
| **`usage_count = max_uses_per_user`** | Không thỏa C5 (Invalid) | User đã dùng hết lượt `SAVE10` (`1/1`) hoặc `VIP100` (`2/2`). | `[SPEC-DEFINED]` `SRS` FR-09 C5 |
| **`usage_count > max_uses_per_user`** *(nếu dữ liệu tồn tại)* | Không thỏa C5 (Invalid) | Dữ liệu DB có `usage_count = 2` với `SAVE10` (`max = 1`) — kiểm tra chặn vượt ngưỡng. | `[EXPLORATORY]` |
