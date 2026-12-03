## 2. Nghiên cứu & Thực nghiệm Paper 1: AutoRestTest (API Testing)
### 2.1. Chi tiết phương pháp & Kiến trúc công cụ
- Cơ chế xây dựng đồ thị phụ thuộc thuộc tính ngữ nghĩa (SPDG).
- Cách thức phối hợp 4 tác tử Q-Learning và sinh giá trị tham số qua LLM.
### 2.2. Kịch bản & Thao tác kiểm nghiệm
- **Giai đoạn 1 — Tái lập kết quả công bố:** Cấu hình và chạy trên dịch vụ mẫu trong thư mục `services/` của repo gốc (ví dụ: `features-service` / `ncs`).
- **Giai đoạn 2 — Thử nghiệm thực tế trên `SUT-EShop`:**
  - Ca 1: Kiểm thử chuỗi phụ thuộc CRUD trên nhóm API Sản phẩm/Danh mục.
  - Ca 2: Đánh giá khả năng sinh dữ liệu ngữ nghĩa (tên, giá, số lượng, địa chỉ) và phát hiện lỗi `HTTP 500`.
  - Ca 3: Khảo sát giới hạn xác thực trên các endpoint yêu cầu phân quyền của E-Shop.
### 2.3. Báo cáo kết quả chạy kiểm nghiệm
- Bảng đối chiếu số liệu tái lập với kết quả công bố trong bài báo ICSE 2025 (số request, độ phủ endpoint/đặc tả, số lỗi `HTTP 500`).
- Bảng tổng hợp kết quả chạy trên `SUT-EShop` kèm log/ảnh chụp minh chứng các ca lỗi hoặc chuỗi request thành công.
### 2.4. Nhận định & Đánh giá chuyên sâu
- Điểm mạnh thực tế của AutoRestTest khi áp dụng vào dự án JavaScript.
- Hạn chế gặp phải trong quá trình chạy (chi phí/thời gian hội tụ Q-table, giới hạn xác thực Header agent).
