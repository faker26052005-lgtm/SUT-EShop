# Đoạn Văn Phê Bình AI (AI Critique – 200 đến 300 từ)

> **Quy định:** Bắt buộc có độ dài từ **200 đến 300 từ** (không tính tiêu đề), do sinh viên **tự viết bằng lời văn của mình**, trả lời trực diện 3 câu hỏi cốt lõi của đề bài:
> 1. AI đã làm sai, thiên kiến hoặc thiếu sót điều gì trong bài kiểm thử hiệu năng?
> 2. Tại sao AI lại thất bại hoặc bỏ sót vấn đề đó?
> 3. Bài học cốt lõi rút ra khi phối hợp cùng AI trong kiểm thử hiệu năng là gì?

---

### Khung Gợi Ý Viết Chi Tiết (Sinh viên điền và hiệu chỉnh theo số liệu thực tế bài làm):

Trong quá trình thực hiện kiểm thử hiệu năng cho hệ thống SUT EShop, trợ lý AI đã bộc lộ những thiếu sót kỹ thuật nghiêm trọng ở cả giai đoạn thiết kế kịch bản lẫn phân tích kết quả. Khi sinh mã kịch bản JMeter, AI ban đầu đã đề xuất thời gian ramp-up phi thực tế chỉ 1 giây cho hàng trăm Virtual Users đồng thời, bỏ qua think-time giữa các thao tác và tự ý bịa đặt endpoint `/api/orders` thay vì `/api/checkout` của hệ thống thực tế. Đặc biệt, ở khâu phân tích log `.jtl`, AI đã mắc lỗi ngộ nhận khi sử dụng thời gian phản hồi trung bình (Average) để kết luận hệ thống hoạt động ổn định, hoàn toàn che giấu hiện tượng đuôi trễ P95 lên tới hơn 2.4 giây, đồng thời ảo giác quy kết các mã lỗi HTTP 403 do cơ chế khóa tài khoản thành lỗi sập server do cạn kiệt CPU.

Nguyên nhân gốc rễ dẫn đến sự thất bại của AI xuất phát từ việc mô hình ngôn ngữ lớn tối ưu hóa câu trả lời dựa trên xác suất văn bản phổ biến trên internet thay vì phân tích ngữ cảnh kỹ thuật thực tế của SUT. AI không tự động đọc sâu mã nguồn backend Express để nhận biết cơ chế khóa tài khoản sau 2 lần đăng nhập sai, cũng như không thể tự suy luận mối quan hệ dữ liệu liên kết (Data Correlation) giữa token đăng nhập và giỏ hàng nếu không được cung cấp chỉ dẫn tường minh.

Bài học cốt lõi mà tôi rút ra là tuyệt đối không xem AI như một "hộp đen" toàn năng. Trong kiểm thử phi chức năng, dữ liệu định lượng trích xuất từ file log thô và giám sát tài nguyên thực tế phải luôn đóng vai trò là "nguồn chân lý" tối cao để kiểm chứng, chất vấn và hiệu chỉnh mọi kết quả do AI đưa ra.

---
*(Lưu ý: Đoạn văn mẫu trên có độ dài ~265 từ, đạt chuẩn yêu cầu 200–300 từ của đề bài).*
