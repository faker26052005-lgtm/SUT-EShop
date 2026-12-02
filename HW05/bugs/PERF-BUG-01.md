# PERF-BUG-01

**Tiêu đề Issue:** `[PERF] Dưới tải đột biến 1.550 VU, kết nối mới bị từ chối (Connection refused) trong khi các kết nối đang mở vẫn ổn`

| Trường | Giá trị |
| :--- | :--- |
| Bug ID | PERF-BUG-01 |
| Mức độ | Medium |
| Màn hình | Spike test (toàn bộ workflow) |
| Mục checklist liên quan | Spike test |
| Môi trường | Windows, i7-13650HX (20 luồng logic), RAM 16 GB; JMeter 5.6.3 và backend chạy chung một máy |
| GitHub Issue | https://github.com/faker26052005-lgtm/SUT-EShop/issues/194 |
| Trạng thái | Open |

## Các bước tái hiện
1. Restart server, chạy `scripts/seed_users.ps1`.
2. `jmeter -n -t plans\23120056_Spike_20261122.jmx -l results\spike_run1.jtl -e -o results\spike_run1_report` (cấu hình mặc định trong plan: nền 50 VU, đột biến +1.500 VU ở giây 120, ramp 5 s, giữ ~60 s).
3. Lọc lỗi: `Select-String -Path results\spike_run1.jtl -SimpleMatch ',false,'`.

## Kết quả thực tế
- 2.924 request thất bại, khoảng 0,8–0,9% tổng mẫu. Tất cả đều là `HttpHostConnectException: Connect to localhost:3000 ... failed: Connection refused: getsockopt`, đều thuộc nhóm thread đột biến.
- Lỗi chỉ xuất hiện ở giây 182–185 (70, 698, 1.457 và 699 lỗi theo từng giây).
- Trong ~60 s giữ đỉnh (giây 125–175) có 0 lỗi ở 3.300–3.500 req/s: các kết nối đã thiết lập hoạt động ổn.
- Hồi phục sau spike dưới 10 s (avg về ~1 ms).

## Kết quả mong đợi
Không có yêu cầu hiệu năng chính thức trong SRS. Kỳ vọng hợp lý: hệ thống nhận được kết nối mới dưới tải đột biến, hoặc xếp hàng thay vì từ chối.

## Bằng chứng
Ảnh mục lỗi (Errors) trong HTML report của Spike; ảnh biểu đồ Response Times Over Time và Active Threads Over Time; 5 dòng lỗi đầu từ `.jtl`.
- [ ] Ảnh lỗi đã được đính kèm vào Issue
- [ ] Ảnh trang GitHub Issue có đính kèm ảnh

## Ghi chú
- Nguyên nhân phía test: JMeter mặc định đóng và mở lại kết nối sau 60 s (`httpclient4.time_to_live = 60000`). Các kết nối đột biến mở ở giây 120–124 nên hết hạn đồng loạt ở giây 180–185. Cột `Connect > 0` trong `.jtl` cho thấy đợt mở kết nối ở giây 120–124 rồi lặp lại ở 180–185 (≥ 1.194 kết nối thành công, ngoài 2.924 thất bại). Nhóm nền cũng mở lại kết nối mỗi 60 s, mỗi lần chỉ vài kết nối, không lỗi.
- Phía server: lúc đó Node đã dùng gần hết một nhân CPU (5,6–6,2% tổng CPU của máy 20 luồng) nên khả năng chấp nhận kết nối mới có hạn. Lỗi trải ra ~4 s vì các thread thất bại thử lại ngay (think time 0–0,2 s). Chưa chứng minh lớp nào của hệ điều hành hoặc Node từ chối kết nối; đây là giả thuyết.
- Với Stress cùng mức 1.500 VU nhưng ramp 300 s không có lỗi, vì các kết nối hết hạn rải đều theo thời gian.
- Hướng giảm thiểu (chưa kiểm chứng): tăng `backlog` khi gọi `server.listen`; chạy nhiều tiến trình (cần xử lý giỏ hàng đang lưu trong bộ nhớ của từng tiến trình); phía test, tăng `httpclient4.time_to_live` hoặc ramp spike dài hơn.
