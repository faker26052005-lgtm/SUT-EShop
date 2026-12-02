# API-BUG-01

**Tiêu đề Issue:** `[API] POST /api/apply-coupon: mã giảm giá phần trăm trả discount_amount âm, final_amount lớn hơn tổng ban đầu`

| Trường | Giá trị |
| :--- | :--- |
| Bug ID | API-BUG-01 |
| Mức độ | High |
| Màn hình | POST /api/apply-coupon |
| Mục checklist liên quan | SRS FR-09 |
| Môi trường | Windows, Node.js (EShop SUT) tại http://localhost:3000, workflow JMeter 5.6.3 của HW05 |
| GitHub Issue | https://github.com/faker26052005-lgtm/SUT-EShop/issues/192 |
| Trạng thái | Open |

## Các bước tái hiện
1. Khởi động backend, restart để dữ liệu sạch, chạy `scripts/seed_users.ps1` để có user `perf001@eshop.com` (mật khẩu `Perf1234!`).
2. Chạy `scripts/repro_B4_apply_coupon.ps1`, hoặc thủ công:
   - `POST /api/login` với `{"email":"perf001@eshop.com","password":"Perf1234!"}` để lấy `token` và `user.id`.
   - `POST /api/apply-coupon` (header `Authorization: Bearer <token>`) với `{"code":"SAVE10","total_amount":500000,"user_id":<user.id>}`.

## Kết quả thực tế
API trả HTTP 200, `success: true` nhưng số tiền sai:
- `discount_amount = -4500000` (số âm)
- `final_amount = 5000000` (lớn hơn tổng đơn 500.000 ₫)

Báo cáo Postman của bài API testing trước ghi cùng lỗi (B4) với đơn 1.000.000 ₫: `discount_amount = -9000000`, `final_amount = 10000000`. Giá trị lỗi tỷ lệ thuận với tổng đơn.

## Kết quả mong đợi
Theo SRS FR-09, loại `percent`: `discount_amount = total × discount_value / 100` và `final_amount = total − discount_amount`. SAVE10 (10%) trên đơn 500.000 ₫ phải cho `discount_amount = 50000`, `final_amount = 450000`.

## Nguyên nhân (đọc mã nguồn `server.js`)
Ở dòng 405–407 và 425–427, loại `percent` tính `Math.floor(total_amount * (1 - coupon.discount_value))`. `discount_value` của SAVE10 là 10 (không phải 0,1) nên kết quả là `total × (1 − 10) = −9 × total`: với 500.000 ₫ ra −4.500.000, với 1.000.000 ₫ ra −9.000.000, khớp đúng hai số quan sát được. Công thức đúng theo SRS là `total_amount * coupon.discount_value / 100`. Cùng hàm còn so sánh `total_amount > coupon.min_order_amount` (dòng 385) nên đơn bằng đúng mức tối thiểu bị từ chối (lỗi B14).

## Bằng chứng
Ảnh chụp terminal sau khi chạy `repro_B4_apply_coupon.ps1` (thấy request, response, dòng KỲ VỌNG và THỰC TẾ).
- [ ] Ảnh lỗi đã được đính kèm vào Issue
- [ ] Ảnh trang GitHub Issue có đính kèm ảnh

## Ghi chú
- Endpoint này không gọi `authenticateToken` (dòng 369), nên không cần token; kịch bản JMeter vẫn gửi header `Authorization` cho đồng nhất.
- Lỗi được phát hiện lại khi chạy bước 5 (`POST /api/apply-coupon`) của workflow HW05. Vì API vẫn trả 200 và `success: true`, kịch bản JMeter chỉ kiểm tra `success == true` và không tin vào số tiền ở bước này.
- Trùng với lỗi B4 đã báo cáo ở bài API testing, nhưng đây là một ca tái hiện độc lập với dữ liệu khác.
