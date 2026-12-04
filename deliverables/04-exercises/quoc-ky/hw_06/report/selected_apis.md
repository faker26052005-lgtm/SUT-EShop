# Đặc Tả Bộ 3 API Được Chọn (Test Basis) — HW06

- **Student ID:** `23120138`
- **Base URL (Local):** `http://localhost:3000`
- **Nguồn đối chiếu:** `specs/api_specification.md` & `specs/system_requirements_specification.md`

---

## 1. Tổng Quan 3 API (1 API / Pool)

| STT | Pool | Feature ID | Endpoint | Trọng tâm kỹ thuật kiểm thử |
| :---: | :---: | :---: | :--- | :--- |
| **API 1** | Pool A | `FR-02` | `POST /api/login` | Domain Partitions (`email`, `password`), State Transitions (khóa tài khoản sau 3 lần sai), Security (`SEC-01`, `SEC-05`), Schema |
| **API 2** | Pool B | `FR-09` | `POST /api/apply-coupon` | Domain Partitions & BVA (5 điều kiện `C1–C5`, ngưỡng `>=`), State/Usage limit, Security (`SEC-02`, IDOR `user_id`), Schema |
| **API 3** | Pool C | `FR-18`, `FR-10`, `FR-12` | `PUT /api/admin/orders/:id/status` | State Machine 5×5 (`FR-10`), Access Control (`SEC-02`, `SEC-03` role admin), Domain Partitions (`:id`, `status`), Schema |

---

## 2. Chi Tiết Test Basis Cho Từng API

### API 1: `POST /api/login` (Pool A — `FR-02`)
- **Mô tả:** Đăng nhập vào hệ thống EShop bằng email và mật khẩu để nhận JWT token.
- **Request Body (JSON):**
  ```json
  {
    "email": "test@domain.com",
    "password": "Password123!"
  }
  ```
- **Phản hồi thành công (`200 OK`):** Trả về chuỗi JWT `token` và thông tin `user` (không được rò rỉ dữ liệu mật khẩu nhạy cảm theo `SEC-01`).
- **Quy tắc nghiệp vụ (`FR-02`) & Bảo mật (`SEC-01`, `SEC-05`):**
  - Sau mỗi lần đăng nhập sai, bộ đếm số lần sai (`login_attempts`) tăng **đúng 1 đơn vị**.
  - Nếu đăng nhập sai từ **3 lần trở lên liên tiếp**, tài khoản bị tạm khóa **30 giây** (môi trường demo).
  - Trả về thông báo lỗi phù hợp, **không để lộ chi tiết nguyên nhân** (ví dụ không phân biệt email sai hay password sai).
  - Đăng nhập thành công reset bộ đếm và trả về JWT token hợp lệ dùng cho header `Authorization: Bearer <token>`.
  - Truy vấn CSDL phải dùng Parameterized Query (`SEC-05`), mật khẩu không lưu/trả plaintext (`SEC-01`).
- **Tài khoản seed mặc định:**
  - User: `test@eshop.com` / `Test1234!`
  - Admin: `admin@eshop.com` / `Admin123!`

---

### API 2: `POST /api/apply-coupon` (Pool B — `FR-09`)
- **Mô tả:** Kiểm tra tính hợp lệ của mã giảm giá và tính toán số tiền giảm (`discount_amount`) cùng tổng tiền cuối (`final_amount`).
- **Request Body (JSON):**
  ```json
  {
    "code": "SAVE10",
    "total_amount": 500000,
    "user_id": 1
  }
  ```
- **5 Điều kiện áp dụng bắt buộc (`FR-09`):**
  - **C1 (Mã tồn tại):** Mã phải có trong CSDL và đang hoạt động (`is_active = 1`).
  - **C2 (Còn hạn sử dụng):** Ngày hiện tại phải trước `expired_at`.
  - **C3 (Đủ ngưỡng đơn hàng):** `total_amount >= min_order_amount` (lớn hơn hoặc bằng).
  - **C4 (Đã đăng nhập):** Người dùng phải có JWT Token hợp lệ (`Authorization: Bearer <token>`, `SEC-02`).
  - **C5 (Chưa dùng hết lượt):** Số lần đã dùng mã này của user `< max_uses_per_user`.
- **Công thức tính giảm giá:**
  - Loại `percent`: `discount_amount = total * discount_value / 100`
  - Loại `fixed`: `discount_amount = discount_value`
  - `final_amount = total - discount_amount`
- **Dữ liệu mã giảm giá mẫu:**
  - `SAVE10`: `percent`, `10%`, ngưỡng `300,000`, hạn `2099-12-31`, max `1`
  - `BIGBUY`: `fixed`, `50,000`, ngưỡng `500,000`, hạn `2099-12-31`, max `1`
  - `VIP100`: `fixed`, `100,000`, ngưỡng `300,000`, hạn `2099-12-31`, max `2`
  - `EXPIRED`: `percent`, `20%`, ngưỡng `100,000`, hạn `2020-01-01`, max `1`

---

### API 3: `PUT /api/admin/orders/:id/status` (Pool C — `FR-18`, `FR-10`, `FR-12`)
- **Mô tả:** Cho phép Admin cập nhật trạng thái của một đơn hàng theo đúng Order State Machine.
- **Headers bắt buộc:** `Authorization: Bearer <token>` (tài khoản phải có `role = 'admin'`).
- **Request Body (JSON):**
  ```json
  {
    "status": "confirmed"
  }
  ```
- **Tập trạng thái hợp lệ:** `pending`, `confirmed`, `shipping`, `delivered`, `canceled`.
- **Quy tắc State Machine (`FR-10`):**
  - `pending` $\to$ `confirmed` hoặc `canceled`
  - `confirmed` $\to$ `shipping` hoặc `canceled`
  - `shipping` $\to$ `delivered` *(hoặc Admin hủy nếu nghiệp vụ cho phép, nhưng User thường tuyệt đối không được hủy ở `shipping`)*
  - **Trạng thái kết thúc (Final States):** `delivered` và `canceled` — **không được phép chuyển sang bất kỳ trạng thái nào khác**.
  - Mọi chuyển đổi không hợp lệ (ví dụ nhảy cóc `pending` $\to$ `delivered`, đi lùi `shipping` $\to$ `confirmed`, hoặc thoát khỏi `delivered`/`canceled`) phải trả về lỗi kèm thông báo phù hợp.
- **Quy tắc kiểm soát truy cập (`FR-12`, `SEC-02`, `SEC-03`):**
  - Bắt buộc có JWT Token hợp lệ (`SEC-02`).
  - Bắt buộc kiểm tra `role = 'admin'` trong Token (`SEC-03`), không chỉ kiểm tra tồn tại token.
