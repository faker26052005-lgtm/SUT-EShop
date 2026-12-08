# BÁO CÁO NGHIÊN CỨU VÀ THỰC NGHIỆM: API & CONTRACT TESTING

## Thông tin chung (Trang bìa / Header)
- Tên đề tài Seminar
- Thông tin nhóm thực hiện & Giảng viên hướng dẫn
- Hệ thống mục tiêu (SUT): `SUT-EShop` (JavaScript / Node.js)

---

## 1. Tổng quan & Quyết định lựa chọn Paper
### 1.1. Tiêu chí sàng lọc Paper
- Tiêu chuẩn học thuật: Xếp hạng >= B (CORE / CCF / JCR), xuất bản trong vòng 5 năm trở lại (2022–2026).
- Tiêu chuẩn thực nghiệm: Có sẵn mã nguồn công khai, khả năng tái lập kết quả công bố, và tương thích với hệ thống `SUT-EShop` (JavaScript).
### 1.2. Bối cảnh hệ thống thực nghiệm (`SUT-EShop`)
- Tổng quan kiến trúc, công nghệ (Node.js/Express/...) và các luồng nghiệp vụ chính (Sản phẩm, Giỏ hàng, Đơn hàng).
- Hiện trạng đặc tả API (OpenAPI/Swagger) và cơ chế xác thực (JWT / Bearer Token / Basic Auth).
### 1.3. Chốt danh sách Paper lựa chọn & Lý do
- **Mảng API Testing:** *AutoRestTest: A Multi-Agent Approach for REST API Testing with Semantic Graphs and LLM-Driven Inputs* (ICSE 2025 Research Track — Tier-1 / CORE A*).
  - Khái quát nội dung cốt lõi (SPDG, MARL Q-Learning, sinh dữ liệu ngữ nghĩa bằng LLM).
  - Lý do lựa chọn & giới hạn kỹ thuật cần lưu ý (tương thích OpenAPI, lưu ý về Basic Auth).
- **Mảng Contract Testing:** *Schemathesis: Deriving Semantics-Aware Fuzzers from Web API Schemas* (ICSE Companion 2022 — Tier-1).
  - Khái quát nội dung cốt lõi (Property-based testing từ schema, Stateful links, Contract conformance oracles).
  - Lý do lựa chọn & vai trò bổ trợ cho `SUT-EShop` (hỗ trợ đầy đủ Bearer Token, đối chiếu lược đồ phản hồi).
### 1.4. Quy trình & Thao tác kiểm nghiệm tổng quát
- Sơ đồ quy trình 2 bước áp dụng cho cả hai paper: (1) Tái lập trên benchmark gốc → (2) Thử nghiệm trên `SUT-EShop`.
- Môi trường cài đặt (OS, Docker, Python/Poetry, Node.js, cấu hình LLM API/Local model).

---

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

---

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

---

## 4. Tổng hợp, So sánh & Kết luận
### 4.1. Bảng so sánh tổng hợp hiệu quả hai hướng tiếp cận trên `SUT-EShop`
- So sánh theo các tiêu chí: Mục tiêu kiểm thử, Độ dễ cài đặt/tích hợp JS, Xử lý xác thực, Loại lỗi phát hiện được, Thời gian chạy.
### 4.2. Kết luận & Hướng phát triển
- Tóm tắt mức độ hoàn thành mục tiêu nghiên cứu và thực nghiệm.
- Đề xuất cách kết hợp cả hai công cụ vào quy trình phát triển thực tế của `SUT-EShop` (dùng Schemathesis chặn breaking changes nhanh trong CI/CD; dùng AutoRestTest chạy định kỳ để săn lỗi sâu và sinh dữ liệu biên).

---

## 5. Tài liệu tham khảo (References)
- Trích dẫn chuẩn học thuật (IEEE/ACM) cho các bài báo đã sử dụng (*AutoRestTest — ICSE 2025*, *Schemathesis — ICSE Companion 2022*, và các bài đối chiếu liên quan).
- Liên kết kho mã nguồn công khai và bộ dữ liệu thực nghiệm (GitHub repositories của AutoRestTest, Schemathesis và `SUT-EShop`).