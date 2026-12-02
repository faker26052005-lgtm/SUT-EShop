# API-BUG-02

**Tiêu đề Issue:** `[API] POST /api/cart: thêm cùng một sản phẩm tạo thêm dòng mới thay vì tăng số lượng`

| Trường | Giá trị |
| :--- | :--- |
| Bug ID | API-BUG-02 |
| Mức độ | Low |
| Màn hình | POST /api/cart, GET /api/cart |
| Mục checklist liên quan | SRS FR-07 |
| Môi trường | Windows, Node.js (EShop SUT) tại http://localhost:3000 |
| GitHub Issue | https://github.com/faker26052005-lgtm/SUT-EShop/issues/193 |
| Trạng thái | Open |

## Các bước tái hiện
1. Restart server, chạy `scripts/seed_users.ps1` để giỏ hàng của user `perf002@eshop.com` còn trống.
2. Chạy `scripts/repro_B25_cart_duplicates.ps1`, hoặc thủ công với token của `perf002@eshop.com`:
   - `POST /api/cart` hai lần với cùng body `{"id":1,"name":"Product 1","price":100000,"quantity":1}`.
   - `GET /api/cart`.

## Kết quả thực tế
`GET /api/cart` trả hai dòng riêng cho cùng sản phẩm id 1 (mỗi dòng `quantity = 1`). Đây là hành vi đã ghi nhận ở lỗi B25 trong báo cáo Postman của bài API testing trước.

## Nguyên nhân (đọc mã nguồn `server.js`)
`POST /api/cart` (dòng 296–301) chỉ gọi `userCarts[userId].push(req.body)`, không tìm dòng cùng `id` để cộng `quantity`. `GET /api/cart` (dòng 290–294) trả thẳng mảng đó. Giỏ hàng là đối tượng `userCarts` nằm trong bộ nhớ tiến trình (dòng 20), không có giới hạn kích thước.

## Kết quả mong đợi
Theo SRS FR-07: "Thêm cùng một sản phẩm vào giỏ sẽ tăng số lượng, không tạo dòng mới". Giỏ chỉ có một dòng với `quantity = 2`.

## Bằng chứng
Ảnh chụp terminal sau khi chạy `repro_B25_cart_duplicates.ps1` (thấy số dòng THỰC TẾ so với KỲ VỌNG).
- [ ] Ảnh lỗi đã được đính kèm vào Issue
- [ ] Ảnh trang GitHub Issue có đính kèm ảnh

## Ghi chú
- Mỗi lần gọi `POST /api/cart` thêm một dòng mới nên giỏ hàng (lưu trong bộ nhớ của tiến trình Node) có thể lớn dần không giới hạn khi một người dùng thêm liên tục. Trong bài endurance (14 phút, 600 VU) có 538.066 lần `POST /api/cart` từ 100 tài khoản. Chưa có bằng chứng trực tiếp rằng việc này gây tăng RAM, nên đây chỉ là rủi ro cần theo dõi.
