# Bước 1 – Mô hình tham số (EP/BVA): `PUT /api/admin/orders/:id/status`

- **API ID:** `order-status` (Pool C)
- **Prefix ID:** `ORDER`
- **Method & Path:** `PUT /api/admin/orders/:id/status`

---

## 1. Bảng EP / BVA / Robustness / Security cho các tham số API Contract

| Tham số | Lớp hợp lệ (Valid EP — *Căn cứ Spec*) | Lớp không hợp lệ (Invalid EP) | Giá trị biên (BVA) | Robustness & Security Testing *(Tách riêng)* | Nguồn Spec & Trạng thái |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`Authorization`** *(Header)* | - `Bearer <admin_jwt>` (JWT hợp lệ, có `role = 'admin'`) | - **Missing/Empty:** Thiếu header `Authorization`, giá trị `""`, hoặc chỉ có `"Bearer "`<br>- **Wrong scheme:** `Basic <token>`<br>- **Invalid token:** Token sai chữ ký / bị chỉnh sửa (`tampered`) / sai định dạng JWT<br>- **Expired token:** JWT hết hạn (`exp` trong quá khứ)<br>- **Missing role claim:** Token hợp lệ nhưng thiếu claim `role`<br>- **Insufficient role:** Token hợp lệ nhưng `role = 'user'` *(thiếu quyền Admin)*<br>*(Không giả định revoked token vì chưa có bằng chứng hệ thống hỗ trợ thu hồi JWT)* | Không áp dụng biên số học (cấu trúc JWT) | - **Security (`SEC-02`/`SEC-03`):** JWT chưa có hiệu lực (`nbf` trong tương lai), JWT `alg: none` / empty signature | `api_specification.md` §6 (L173); `SRS` FR-12 (L176–180), SEC-02 (L279), SEC-03 (L280)<br>*(`nbf`, `missing role claim` ở mức chi tiết: `SPEC-UNCLEAR`)* |
| **`:id`** *(Path param)* | - ID đơn hàng tồn tại trong CSDL (ở các trạng thái `pending`, `confirmed`, `shipping`, `delivered`, `canceled`) | - **Đúng cú pháp nhưng không tồn tại:** Số nguyên dương không có trong CSDL *(candidate: `999999`)*<br>- **Sai cú pháp:** Giá trị không phải định dạng ID hợp lệ *(xem phân loại chi tiết ở cột Robustness)* | - **Biên chính thức:** **`SPEC-UNCLEAR`** *(spec không định nghĩa kiểu dữ liệu và miền giá trị thực tế của `:id`)*<br>- **Candidate boundaries (giả định kiểm thử, chưa xác nhận bởi spec):** `0` (ngoài biên dưới), `1` (biên dưới giả định), `2` (sát trong) | - **Robustness:** Số âm (`-1`), số thập phân (`1.5`), chuỗi chữ (`"abc"`), chuỗi có khoảng trắng, số rất lớn (`999999999999999999` — *không xem `MAX_SAFE_INTEGER` là giới hạn trên thực tế của API*)<br>- **Security (`SEC-05`):** Ký tự đặc biệt / SQLi payload vô hại (`1' OR '1'='1`) | `api_specification.md` §6.2 (L181); `SRS` SEC-05 (L282)<br>*(Kiểu & miền giá trị thực tế: `SPEC-UNCLEAR`)* |
| **`status`** *(Body JSON — tách riêng Enum/Domain khỏi State Machine)* | - **5 giá trị enum hợp lệ** *(từng giá trị sẽ được kiểm tra độc lập ở Bước 2 & 3)*:<br>  1. `"pending"`<br>  2. `"confirmed"`<br>  3. `"shipping"`<br>  4. `"delivered"`<br>  5. `"canceled"` | - **Invalid enum:** Chuỗi ngoài danh sách (`"completed"`, `"unknown"`)<br>- **Missing field:** Thiếu key `status` trong JSON object<br>- **Empty string:** `""`<br>- **Whitespace-only:** `"   "`<br>- **Null:** `null`<br>- **Wrong primitive type:** `123`, `true`<br>- **Wrong composite type:** `[]`, `{}`<br>- **Case & Whitespace (`SPEC-UNCLEAR`):** `"CONFIRMED"`, `"Confirmed"`, `" confirmed "` | - **Enum rời rạc:** Không có biên số học liên tục (cần kiểm đủ cả 5 giá trị)<br>- **Độ dài chuỗi `min`/`max`:** **`SPEC-UNCLEAR`** *(không tự đặt `min-1..max+1`)* | - **Robustness:** Chuỗi quá dài (vd: 300 ký tự), chuỗi Unicode tiếng Việt (`"đã xác nhận"`)<br>- **Security (`SEC-04`/`SEC-05`):** Payload XSS vô hại (`<script>alert(1)</script>`), SQLi vô hại (`' OR '1'='1`) | `api_specification.md` §6.2 (L182); `SRS` SEC-05 (L282)<br>*(Case-sensitivity & whitespace normalization: `SPEC-UNCLEAR`)* |

---

## 2. Bảng Request Metadata & Phân tầng Validation Layer

| Validation Layer | Hạng mục kiểm tra | Hợp lệ (*Căn cứ Spec*) | Không hợp lệ / Candidate Test Values (`SPEC-UNCLEAR`) |
| :--- | :--- | :--- | :--- |
| **1. HTTP Header Validation** | `Content-Type` | `application/json` | Thiếu header `Content-Type`, `text/plain`, `application/x-www-form-urlencoded`; `application/json; charset=utf-8` *(chưa khẳng định được hỗ trợ — cần xác minh)* |
| **2. JSON Parsing** | Cú pháp JSON thô | Chuỗi JSON hợp lệ | Body rỗng hoàn toàn (`""`), JSON malformed (vd: `{"status": "confirmed"`) |
| **3. Request Schema Validation** | Cấu trúc JSON Body | JSON object có trường `status` | Body `null`, body không phải JSON object (`[]`, `"confirmed"`, `123`), JSON object rỗng `{}`, object có trường thừa (vd: `{"status": "confirmed", "user_id": 1}`) *(`[EXPLORATORY]`)* |
| **4. Field Validation** | Kiểu dữ liệu & định dạng từng trường | `:id` đúng định dạng tham số path; `status` là chuỗi không rỗng | `status` là `empty string`, `whitespace-only`, `null`, `wrong primitive/composite type`; `:id` sai cú pháp (`-1`, `1.5`, `abc`) |
| **5. Domain Validation** | Nghiệp vụ & State Machine | `status` thuộc 5 enum; `:id` tồn tại; transition `(current → target)` hợp lệ theo `FR-10` | `status` ngoài enum; `:id` không tồn tại; transition vi phạm `FR-10` *(chi tiết hóa ở Bước 3)* |

---

## 3. Execution Requirement / Test Harness (Ngoài API Contract)

| Tham số | Giá trị cấu hình | Ghi chú |
| :--- | :--- | :--- |
| **`X-Student-Id`** *(Header)* | `{{student_id}}` (`23120138`) | Tiêm tự động qua Collection Pre-request Script của Postman/Newman (`GEMINI.md` §5). Không thuộc phân vùng hợp lệ/không hợp lệ của SUT API Contract. |

---

## 4. Cross-Parameter & Stateful Considerations (2 nhóm độc lập)

1. **Nhóm a — `Authentication / Authorization × Resource ID`:**
   - Kiểm tra thứ tự ưu tiên giữa các tầng khi vi phạm đồng thời (ví dụ: thiếu token + `:id` không tồn tại; token `role = 'user'` + `:id` không tồn tại; token `admin` + `:id` không tồn tại + `status` ngoài enum) — hiện là **`SPEC-UNCLEAR`**.
2. **Nhóm b — `Current Status × Target Status` (State Machine `FR-10`):**
   - Mỗi test case State Machine ở Bước 3 phải xác định rõ 3 yếu tố: **`current status`**, **`target status`**, và **`expected persistence`** (trạng thái lưu trong CSDL sau request).
   - Giữ nguyên trạng thái **`SPEC-UNCLEAR`** cho 2 ambiguity: **idempotency** (`current_status == target_status`) và **`shipping → canceled`** bởi Admin.

---

## 5. Data Integrity Oracle (Chuẩn hóa cho mọi test case)

1. **Order tồn tại:** Trạng thái trong DB **không thay đổi** sau khi request bị từ chối.
2. **Order không tồn tại:** **Không phát sinh** bản ghi mới hoặc dữ liệu ngoài ý muốn trong DB.
3. **Request lỗi Authentication / Authorization:** **Không có** bất kỳ side effect nào lên đơn hàng hoặc dữ liệu hệ thống.
4. **Request lỗi Parsing / Validation:** **Không xảy ra** cập nhật một phần (partial update).
