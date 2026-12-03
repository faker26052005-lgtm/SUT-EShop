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
