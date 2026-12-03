## 3. Nghiên cứu & Thực nghiệm Paper 2: Schemathesis (Contract Testing)
### 3.1. Chi tiết phương pháp & Cơ chế kiểm chứng hợp đồng
- Sinh ca kiểm thử tự động từ đặc tả OpenAPI và kiểm thử có trạng thái (`stateful=links`).
- Các bộ kiểm tra hợp đồng (Status code, Header, Response JSON Schema conformance).
### 3.2. Kịch bản & Thao tác kiểm nghiệm
- **Giai đoạn 1 — Tái lập kết quả công bố:** Chạy kiểm thử đối chiếu hợp đồng trên dịch vụ API chuẩn và ghi nhận các nhóm vi phạm schema.
- **Giai đoạn 2 — Thử nghiệm thực tế trên `SUT-EShop`:**
  - Ca 1: Rà soát tuân thủ hợp đồng mặc định trên nhánh gốc của `SUT-EShop` (kèm xác thực Bearer Token).
  - Ca 2: Kiểm thử hợp đồng có trạng thái trên luồng Giỏ hàng (`POST` → `GET` → `PUT` → `DELETE`).
  - Ca 3: Giả lập *Breaking Change* ở mã nguồn JavaScript (đổi tên trường JSON / sai kiểu dữ liệu trả về nhưng không cập nhật OpenAPI) để kiểm chứng khả năng phát hiện sai lệch hợp đồng.
  - Ca 4: Thử nghiệm tích hợp kiểm soát hồi quy hợp đồng vào CI/CD (`--baseline` / GitHub Actions).
### 3.3. Báo cáo kết quả chạy kiểm nghiệm
- Bảng thống kê số test case sinh ra, thời gian thực thi và phân loại các lỗi vi phạm hợp đồng tìm thấy trên `SUT-EShop` (kèm lệnh `curl` tái hiện).
- Minh chứng kết quả bắt lỗi ở kịch bản giả lập *Breaking Change*.
### 3.4. Nhận định & Đánh giá chuyên sâu
- Hiệu quả của kiểm thử hợp đồng dựa trên lược đồ (Schema-based Contract Testing) đối với hệ thống E-Shop.
- Hạn chế (chưa kiểm tra được logic nghiệp vụ sâu nếu phản hồi vẫn đúng định dạng JSON Schema và trả về `200 OK`).
