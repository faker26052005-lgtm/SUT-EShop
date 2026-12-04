# Bước 0 – Intake: `POST /api/apply-coupon`

- **API ID:** `apply-coupon` (Pool B)
- **Method & Path:** `POST /api/apply-coupon`
- **Student ID:** `23120138`
- **Base URL:** `http://localhost:3000`
- **FR & SEC liên quan:** `FR-09`, `SEC-02`, `SEC-05`
- **Test Basis:** `specs/api_specification.md` §5.1 (L153–163), `specs/system_requirements_specification.md` (`FR-09` L110–136, `SEC-02` L279, `SEC-05` L282)

---

## 1. API Contract Summary

| Hạng mục | Chi tiết | Phân loại nguồn & Tham chiếu |
| :--- | :--- | :--- |
| **Method & Path** | `POST /api/apply-coupon` | `[SPEC-DEFINED]` `api_specification.md` §5.1 (L154) |
| **Authentication & Authorization Preconditions** | Yêu cầu người dùng đã đăng nhập với JWT Token hợp lệ (`Authorization: Bearer <token>`). | `[SPEC-DEFINED]` `SRS` FR-09 C4 (L119), `SEC-02` (L279)<br>`[SPEC-UNCLEAR]` `api_specification.md` §5.1 không liệt kê header `Authorization` |
| **Headers** | - `Content-Type: application/json`<br>- `Authorization: Bearer <token>`<br>- `X-Student-Id: {{student_id}}` *(harness HW06)* | `[SPEC-DEFINED]` (`Content-Type`, `Authorization` từ SRS)<br>`[SPEC-DEFINED]` (Harness rule: `GEMINI.md` §5) |
| **Request Body (JSON)** | - `code`: chuỗi mã giảm giá (ví dụ `"SAVE10"`)<br>- `total_amount`: số tiền đơn hàng (ví dụ `500000`)<br>- `user_id`: ID người dùng (ví dụ `1`) | `[SPEC-DEFINED]` cấu trúc mẫu ở `api_specification.md` §5.1 (L156–163)<br>`[SPEC-UNCLEAR]` tính bắt buộc từng trường, kiểu số nguyên/thực |
| **Response thành công (Body)** | JSON chứa `discount_amount` và `final_amount`. | `[SPEC-DEFINED]` `api_specification.md` §5.1 (L155)<br>`[SPEC-UNCLEAR]` các trường bổ sung khác (nếu có) và schema đầy đủ |
| **Response thành công (HTTP Status)** | - **Expected status:** `SPEC-UNCLEAR`<br>- **Hypothesis:** `200 OK`<br>- **Verification:** Xác minh thông qua positive test khi thực thi SUT *(không dùng giả định này làm oracle chính thức trước khi xác minh)*. | `[SPEC-UNCLEAR]` (`api_specification.md` §5.1 không ghi status code)<br>`[IMPLEMENTATION-OBSERVATION]` *(chờ xác nhận khi chạy SUT)* |
| **Response lỗi (Status & Body)** | Chưa có đặc tả mã HTTP (`400`/`401`/`403`/`404`) và cấu trúc JSON lỗi. | `[SPEC-UNCLEAR]` |
| **Công thức tính giảm giá** | - `percent`: `discount_amount = total × discount_value / 100`<br>- `fixed`: `discount_amount = discount_value`<br>- `final_amount = total - discount_amount` | `[SPEC-DEFINED]` `SRS` FR-09 (L122–126)<br>`[SPEC-UNCLEAR]` làm tròn số thập phân, xử lý khi `discount_value > total` |

---

## 2. Coupon Business Eligibility Rules & Seed Data (`[SPEC-DEFINED]`)

*(Tách biệt hoàn toàn khỏi Authentication & Authorization Preconditions)*

- **C1 (Tồn tại & Active):** Mã phải có trong CSDL và đang hoạt động (`is_active = 1`) — `SRS` FR-09 (L116).
- **C2 (Còn hạn sử dụng):** Ngày hiện tại phải trước `expired_at` — `SRS` FR-09 (L117).
- **C3 (Đủ ngưỡng đơn hàng):** `total_amount >= min_order_amount` — `SRS` FR-09 (L118).
- **C5 (Chưa dùng hết lượt):** Số lần user đã dùng mã này `< max_uses_per_user` — `SRS` FR-09 (L120).

**Dữ liệu mẫu trong hệ thống (`SRS` FR-09, L128–136):**
- `SAVE10`: `percent`, `10%`, `min_order_amount = 300,000 ₫`, `expired_at = 2099-12-31`, `max_uses_per_user = 1`
- `BIGBUY`: `fixed`, `50,000 ₫`, `min_order_amount = 500,000 ₫`, `expired_at = 2099-12-31`, `max_uses_per_user = 1`
- `VIP100`: `fixed`, `100,000 ₫`, `min_order_amount = 300,000 ₫`, `expired_at = 2099-12-31`, `max_uses_per_user = 2`
- `EXPIRED`: `percent`, `20%`, `min_order_amount = 100,000 ₫`, `expired_at = 2020-01-01`, `max_uses_per_user = 1`

---

## 3. Danh sách `SPEC-UNCLEAR`

1. **HTTP Status Codes & Error Schema:** Chưa rõ status code thành công (`Expected status: SPEC-UNCLEAR`, `Hypothesis: 200 OK`), status code lỗi (`400`, `401`, `403`, `404`), và cấu trúc/thông điệp lỗi cho từng trường hợp vi phạm.
2. **Auth Header giữa 2 tài liệu:** `api_specification.md` §5.1 không ghi `Authorization: Bearer <token>`, trong khi `SRS` FR-09 C4 và `SEC-02` bắt buộc có JWT hợp lệ.
3. **Coupon code normalization:** Chưa rõ xử lý phân biệt chữ hoa/thường (case sensitivity) và việc cắt khoảng trắng đầu/cuối (trimming).
4. **Coupon state:** Chưa rõ hệ thống có phân biệt thông báo/mã lỗi giữa coupon không tồn tại và coupon tồn tại nhưng `is_active = 0` (inactive) hay không.
5. **User identity:** Chưa rõ cách xử lý khi `user_id` không tồn tại trong CSDL, `user_id` trong body không khớp với user trong JWT token, hoặc `user_id` bị bỏ trống.
6. **Concurrent usage:** Chưa rõ cơ chế chống vượt `max_uses_per_user` khi nhiều request áp dụng cùng một mã gửi đồng thời.
7. **Side-effect bộ đếm lượt dùng:** `api_specification.md` §5.1 mô tả API chỉ tính toán số tiền giảm; chưa rõ gọi `POST /api/apply-coupon` có tăng lượt dùng ngay hay chỉ tăng khi `POST /api/checkout`.
8. **Biên ngày & giá trị tính toán:** Chưa rõ biên so sánh ngày `expired_at` (`<` hay `<=`, theo múi giờ nào), quy tắc làm tròn khi tính `%`, và giới hạn `final_amount` nếu `fixed` `discount_value > total_amount`.
