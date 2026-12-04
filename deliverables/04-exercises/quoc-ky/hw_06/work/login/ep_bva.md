# Bước 1 – Mô hình tham số (EP/BVA): `POST /api/login`

- **API ID:** `login` (`POST /api/login`)
- **FR / SEC:** `FR-02`, `SEC-01`, `SEC-02`, `SEC-05`
- **Trạng thái:** Đã duyệt Bước 1

## 1. Bảng EP/BVA Tham Số Đầu Vào

### A. Tham số `email` *(Body JSON, `string`, bắt buộc)*
- **Nguồn spec:** `api_specification.md` §1.2 (L28); `SRS FR-02` (L40, L44); `SRS §1` (L23–24).

| Nhóm phân vùng | Các lớp / đại diện cụ thể | Phân loại nguồn | BVA & Ghi chú |
| :--- | :--- | :--- | :--- |
| **1. Đúng định dạng & đã đăng ký** | `test@eshop.com`, `admin@eshop.com` | **Spec-defined** (`SRS §1`) | Hợp lệ cú pháp & tồn tại trong hệ thống |
| **2. Đúng định dạng & chưa đăng ký** | Email dạng `user@domain.com` không có trong DB | **Test-design consideration** | Hợp lệ cú pháp, tách riêng để kiểm tra auth failure |
| **3. Thiếu thành phần / sai cấu trúc** | Thiếu `@`, thiếu domain (`test@`), thiếu local-part (`@eshop.com`), hai dấu `@` (`a@@b.com`), khoảng trắng giữa chuỗi (`a b@c.com`) | **Spec-defined** (`FR-02` `type="email"`) + **Test-design** | Không mặc định mọi lỗi cú pháp có cùng hành vi nếu chưa kiểm chứng SUT |
| **4. Empty, `null`, missing** | `""` *(độ dài 0)*, `null`, thiếu key `email` | **Spec-unclear** | Độ dài `0` thuộc nhóm empty input, không tính là BVA hoàn chỉnh |
| **5. Sai kiểu dữ liệu** | `number`, `boolean`, `array`, `object` | **Test-design consideration** (`Spec-unclear` phản hồi) | Kiểm tra type mismatch |
| **6. Whitespace & Character handling** | Chỉ khoảng trắng `"   "`, leading/trailing whitespace (`" test@eshop.com "`), chữ hoa/thường (`TEST@eshop.com`), Unicode | **Spec-unclear** | Không giả định trim hay case-insensitive |
| **BVA độ dài chính thức** | **Chưa xác định (`Spec-unclear`)** | **Spec-unclear** | Không thể xây dựng `min-1..max+1` do thiếu spec constraint; chuỗi quá dài thuộc kiểm thử **robustness** |

### B. Tham số `password` *(Body JSON, `string`, bắt buộc)*
- **Nguồn spec:** `api_specification.md` §1.2 (L29); `SRS FR-02` (L40, L42); `SRS §1` (L23–24).

| Nhóm phân vùng | Các lớp / đại diện cụ thể | Phân loại nguồn | BVA & Ghi chú |
| :--- | :--- | :--- | :--- |
| **1. Đúng với tài khoản tồn tại** | `Test1234!` (`test@eshop.com`), `Admin123!` (`admin@eshop.com`) | **Spec-defined** (`SRS §1`) | Khớp mật khẩu tài khoản hợp lệ |
| **2. Sai với tài khoản tồn tại** | Chuỗi `string` khác mật khẩu thật | **Spec-defined** (`SRS FR-02`) | Kích hoạt nhánh sai mật khẩu & tăng bộ đếm lockout |
| **3. Gửi cùng email chưa tồn tại** | Mật khẩu bất kỳ kèm email chưa đăng ký | **Test-design consideration** | Kiểm tra thông báo lỗi không lộ nguyên nhân (`FR-02`) |
| **4. Empty, `null`, missing** | `""` *(độ dài 0)*, `null`, thiếu key `password` | **Spec-unclear** | Độ dài `0` thuộc nhóm empty input, không tính là BVA hoàn chỉnh |
| **5. Sai kiểu dữ liệu** | `number`, `boolean`, `array`, `object` | **Test-design consideration** (`Spec-unclear` phản hồi) | Kiểm tra type mismatch |
| **6. Whitespace, Unicode & độ dài bất thường** | Chỉ khoảng trắng `"   "`, leading/trailing whitespace, Unicode, chuỗi rất ngắn (1 ký tự) hoặc rất dài | **Spec-unclear** / **Test-design (Robustness)** | **Không áp dụng `min-length >= 8` của `FR-01`** khi `FR-02` chưa quy định |
| **BVA độ dài chính thức** | **Chưa xác định (`Spec-unclear`)** | **Spec-unclear** | Không thể xây dựng `min-1..max+1` do thiếu spec constraint |

### C. `Content-Type` Header & JSON Body Syntax
- **Dimension 1 (`Content-Type`):** `application/json`, `application/json; charset=utf-8` (Valid); thiếu `Content-Type`, `text/plain`, `application/x-www-form-urlencoded` (Invalid / `Spec-unclear`).
- **Dimension 2 (JSON Body Syntax):** JSON hợp lệ vs **JSON body malformed** (tách riêng khỏi `Content-Type`).

### D. `X-Student-Id` *(Test Harness HW06)*
- Giá trị `23120138` (`GEMINI.md` §5), tách riêng khỏi business EP; cần kiểm chứng trên SUT xem thiếu/sai header này có ảnh hưởng đến request hay không (`Spec-unclear`).

## 2. Cross-Parameter / Business Rule Considerations (`email` × `password`)
1. Email tồn tại + Password đúng $\to$ xác thực thành công (khi chưa `Locked`).
2. Email tồn tại + Password sai $\to$ thất bại xác thực, tăng bộ đếm sai `+1`.
3. Email không tồn tại + Password bất kỳ $\to$ thất bại xác thực, kiểm tra không lộ nguyên nhân (`FR-02`).
4. Input `email`/`password` không hợp lệ (cú pháp/kiểu/rỗng/thiếu) $\to$ validation đầu vào (`Spec-unclear` mã HTTP).

## 3. Stateful Business Rule Considerations (`FR-02` Lockout)
- `Normal` $\to$ `Failed attempts` (+1/lần sai) $\to$ `Lockout threshold` (≥ 3 lần sai liên tiếp) $\to$ `Locked (30 giây)` $\to$ `Unlocked` (`Spec-unclear` cơ chế reset & tự mở khóa). Thiết kế chi tiết ở Bước 3.
