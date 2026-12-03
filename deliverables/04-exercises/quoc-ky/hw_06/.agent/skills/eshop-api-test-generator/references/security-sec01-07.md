# Bảo mật (SEC-01..SEC-07)

Đọc định nghĩa SEC-01..07 trong api_specification.md TRƯỚC; không giả định
nội dung từng SEC-xx. Với mỗi SEC liên quan, sinh test theo gợi ý dưới đây,
gắn `sec_id`, và ghi `spec_ref`.

| Nhóm | Ý tưởng test |
|---|---|
| AuthN | không token, token sai định dạng, token hết hạn, token đã đăng xuất |
| AuthZ / role | user gọi endpoint admin, sửa trường `role` trong body (escalation) |
| IDOR / BOLA | user A đọc/sửa/hủy tài nguyên (đơn, giỏ, profile) của user B bằng cách đổi ID |
| Injection | SQLi dạng `' OR '1'='1`, `';--` ở tham số chuỗi/search/login; XSS `<script>` ở trường text |
| Mass assignment | gửi thêm trường không cho phép: `role`, `isAdmin`, `price`, `status`, `id` |
| Brute force / lockout | số lần login sai vượt ngưỡng, kiểm tra khóa và thông điệp (FR-02) |
| Lộ thông tin | thông điệp lỗi, stack trace ở 4xx/5xx, khác biệt thông điệp giữa "sai email" và "sai mật khẩu" |
| Giới hạn/DoS nhẹ | body rất lớn, tham số phân trang cực lớn |
| Header | thiếu/sai content-type, CORS, header bảo mật nếu spec yêu cầu |

Quy tắc: payload vô hại, chỉ chạy trên SUT demo trên máy cục bộ. Expected
phải theo spec (ví dụ 401/403/404/400); nếu spec không nêu mã cụ thể, ghi
SPEC-UNCLEAR và nêu các mã chấp nhận được.