# Phân vùng tương đương và giá trị biên

## Cách làm cho mỗi tham số
1. Ghi kiểu, bắt buộc/tùy chọn, ràng buộc theo spec (độ dài, khoảng, định dạng, enum).
2. Lớp hợp lệ: ít nhất một đại diện cho mỗi lớp (enum: mỗi giá trị).
3. Lớp không hợp lệ: vi phạm từng ràng buộc MỘT lần mỗi test (không gộp lỗi).
4. Biên: min-1, min, min+1, max-1, max, max+1.

## Danh mục lớp thường gặp
| Kiểu | Lớp không hợp lệ gợi ý |
|---|---|
| Email | thiếu @, thiếu domain, hai dấu @, khoảng trắng, quá dài, Unicode, rỗng |
| Password | quá ngắn, thiếu chữ hoa/số/ký tự đặc biệt (theo spec), quá dài, chỉ khoảng trắng |
| Số tiền / price | 0, âm, số thập phân sai, chuỗi, rất lớn, null |
| Số lượng (qty) | 0, âm, thập phân, vượt tồn kho, vượt giới hạn tối đa theo spec |
| ID / path param | không tồn tại, sai định dạng, âm, rất lớn, chuỗi, ID của user khác |
| Chuỗi tên | rỗng, chỉ khoảng trắng, dài vượt giới hạn, ký tự đặc biệt, tiếng Việt có dấu, emoji |
| Enum / status | giá trị ngoài danh sách, sai chữ hoa/thường, rỗng |
| Ngày | sai định dạng, ngày không tồn tại, quá khứ/tương lai nếu spec cấm |
| Phân trang | page=0, page âm, limit=0, limit vượt tối đa, giá trị chuỗi |

## Quy tắc
- Giá trị biên lấy từ spec; nếu spec không nêu giới hạn thì ghi SPEC-UNCLEAR.
- Mỗi test chỉ vi phạm một ràng buộc để biết nguyên nhân khi fail.