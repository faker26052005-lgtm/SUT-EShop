# Bài học từ HW05 (EShop SUT)

Mỗi mục: điều đã xảy ra, hậu quả và cách tránh.

1. **Tham số tải quá nhẹ.** 30 VU với think time 1-3 s cho 14 req/s, chỉ ~1% khả năng của server. Hậu quả: số liệu vô nghĩa cho Load và Stress. Cách tránh: ước lượng công suất bằng smoke và một lần chạy nhẹ rồi mới chọn VU.
2. **Ảnh chụp bằng chứng sai thời điểm.** Chụp sau khi tải kết thúc (`Active: 0`) hoặc không thấy tiến trình server. Cách tránh: chụp khi `Active` lớn, mở rộng nhóm Node trong Task Manager, thấy cả ba cửa sổ.
3. **Tải theo VU không phải tải theo throughput.** Throughput tăng tỷ lệ với VU nên chưa gãy dù tăng VU. Muốn tìm giới hạn thì giảm think time.
4. **Script tóm tắt cắt dòng làm mất mẫu lỗi.** Dòng lỗi của JMeter có `failureMessage` nhiều dòng trong ngoặc kép; đọc từng dòng và tách bằng dấu phẩy sẽ bỏ qua chúng và báo 0 lỗi. Cách tránh: dùng bộ phân tích CSV thật (module `csv`), đối chiếu tổng lỗi với `Select-String ',false,'` và dòng `summary =` của console.
5. **Đoán nguyên nhân khi mới thấy một phần dữ liệu.** Từ 5 dòng lỗi đầu suy ra lỗi xảy ra trong 11 ms; thực tế lỗi trải ra 4 giây. Cách tránh: nhóm lỗi theo giây và theo loại trước khi kết luận.
6. **Lỗi kết nối đồng loạt do TTL kết nối.** Mặc định JMeter đóng/mở lại kết nối sau 60 s. Nhóm thread khởi động trong 5 s sẽ hết hạn cùng lúc, và server bão hòa từ chối kết nối mới. Kiểm chứng bằng cột `Connect` (> 0 là kết nối mới) theo giây; nhớ là cận dưới vì kết nối localhost dưới 1 ms ghi là 0.
7. **Đọc sai tên cột percentile.** `pct1/2/3ResTime` là p90/p95/p99.
8. **Nhầm điểm bão hòa với điểm gãy.** Bão hòa: throughput đi ngang (~380 VU, ~3.400 req/s). Vượt SLA: p95 > 200 ms (~780 VU). Gãy: lỗi (không đạt tới 1.500 VU ở Stress).
9. **Nhiễu từ tiến trình ngoài.** Mở Firefox trong lúc chạy làm throughput tụt ~40% trong ~12 s mà không có lỗi. Cách tránh: đóng ứng dụng khác khi chạy; nếu có nhiễu thì nói rõ và loại khoảng đó khi tính trung bình.
10. **RAM working set dễ gây hiểu nhầm.** RAM Node tăng 184 → 264 MB trong 13 phút nhưng tụt về 131 MB sau khi dừng tải; không kết luận rò rỉ khi chưa có bằng chứng ở mức heap.
11. **Task Manager chuẩn hóa CPU.** 5% trên máy 20 luồng logic là một nhân đầy; Node chạy đơn luồng nên đây là trần.
12. **API trả 200 cho cả lỗi.** Assertion phải kiểm tra nội dung. Và API tính sai tiền (giảm giá trả số âm) thì không nên assert số tiền trong plan tải; ghi rõ lý do.
