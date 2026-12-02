# Danh sách kiểm tra khi dựng plan JMeter

## Cấu trúc
- [ ] HTTP Request Defaults (host, port, timeout kết nối và phản hồi) tham số hóa bằng `${__P(...)}`.
- [ ] Thread Group: số VU, ramp-up, thời lượng, vòng lặp vô hạn khi dùng scheduler; `on_sample_error = continue`.
- [ ] CSV Data Set Config cho dữ liệu đầu vào (tài khoản, sản phẩm, mã); đường dẫn tương đối.
- [ ] HTTP Header Manager (`Content-Type: application/json`).
- [ ] Think time ngẫu nhiên (Uniform Random Timer) tham số hóa để đổi giữa kịch bản.

## Xác thực và biến
- [ ] JSON Extractor lấy token, có giá trị mặc định khi lỗi.
- [ ] Reset biến token ở đầu mỗi vòng lặp (User Parameters) để không dùng token cũ khi login lỗi.
- [ ] If Controller dùng `${__jexl3(...)}` (không dùng JavaScript vì Java 17 không còn engine) để chỉ gọi request cần token khi đã có token.
- [ ] Chỉ dùng mật khẩu đúng nếu hệ thống khóa tài khoản sau vài lần sai.

## Assertion
- [ ] Kiểm tra nội dung (JSON path, trường quan trọng), không chỉ mã 200, vì hệ thống có thể trả 200 cho cả lỗi.
- [ ] Không tin vào giá trị tiền hay tính toán nếu đã biết lỗi; ghi chú lý do ngay trong plan.

## Listener
- [ ] Mỗi plan dùng loại listener khác nhau (ví dụ Aggregate Report, Summary Report, View Results Tree) nếu đề yêu cầu.
- [ ] Khi chạy non-GUI luôn ghi `.jtl` (`-l`) và HTML report (`-e -o`).
- [ ] Không chạy tải bằng GUI; chỉ dùng GUI để dựng và kiểm tra plan.

## Trước khi chạy
- [ ] Smoke 1 VU qua; không còn lỗi.
- [ ] Server vừa restart; dữ liệu seed đúng một lần (seed lại sẽ tạo bản ghi trùng nếu hệ thống không chặn).
- [ ] Thư mục output chưa tồn tại (`-o` yêu cầu thư mục trống).
- [ ] Task Manager hoặc htop và script giám sát đã mở; ba cửa sổ nằm cùng một khung hình để chụp bằng chứng.
