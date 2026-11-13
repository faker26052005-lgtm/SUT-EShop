**Faculty of Information Technology (FIT) – Ho Chi Minh City University of Science (HCMUS)**

**CS423 / CSC13003 – Software Testing (AI-augmented · 2026)**

# **AI Audit Report — 5-section Template per Artifact**

*Mandatory appendix for every AI-assisted homework (HW#01–HW#06, and Seminar).*

## **1. Student Information**

| Field | Value |
| :---- | :---- |
| **Student name (printed):** | Nguyễn Quốc Kỳ |
| **Student ID:** | 23120138 |
| **Class / Cohort:** | 23CLC02 |
| **Assignment ID:** | HW#05 (Performance Testing) |
| **Assignment date:** | 2026-11-13 |
| **AI tool(s) used:** | Gemini 3.8 / Claude 3.5 / ChatGPT |
| **AI declaration:** | [X] Yes  [ ] No |

## **2. Instructions (read before filling)**

* Add one row per AI-generated artifact (test plan, JMX script, parameters, analysis, triage).
* Paste the verbatim prompt — DO NOT paraphrase.
* Paste the verbatim AI output or key metrics.
* Tag the verdict: VALID / INVALID / INCOMPLETE.
* Reasoning must cite a course slide, ISTQB section, or technical RFC.
* Show the corrected artifact with the change highlighted.

## **3. Audit Table — one row per artifact**

| (1) Prompt + Tool | (2) AI Output | (3) Verdict | (4) Reasoning (ISTQB) | (5) Student Fix |
| :---- | :---- | :---: | :---- | :---- |
| **Artifact #1: Phân tích yêu cầu bài tập & Soạn thảo cẩm nang GEMINI.md**<br/>Tool: Gemini 3.8 Flash (High) (2026-11-13 14:14:57)<br/>*Prompt:* Đọc và phân tích yêu cầu bài tập tuần 5. Liệt kê chi tiết các công việc cần làm và sản phẩm cần nộp. Dựa trên các yêu cầu của bài tập, đề xuất nội dung cho file GEMINI.md để đảm bả... | Phân tích chi tiết 3 Task chính, các ràng buộc Anti-Cheat, thang điểm 100 và tạo file GEMINI.md thiết lập bộ khung chỉ đạo toàn diện cho sinh viên và AI.... | **VALID** | Tuân thủ chặt chẽ Mục 2 (Guiding Principles) và Mục 14 (Submission Regulations) trong đề bài HW05; kế thừa phong cách kỷ luật từ HW04. | Sinh viên trực tiếp review, phê duyệt đề xuất và yêu cầu tạo file GEMINI.md vào thư mục gốc hw_05/. |
| **Artifact #2: Đánh giá, tinh chỉnh và hiện thực hóa Agent Skill performance-testing-coach**<br/>Tool: Gemini 4 Argon / Gemini 3.8 Flash (2026-11-13 14:46:00)<br/>*Prompt:* Tôi có đề xuất skill dùng cho bài tập tại proposed-performance-testing-skill.md, hãy phân tích và đưa ra đánh giá. Thực hiện các điều chỉnh cho skill với các đề xuất và tiến hành t... | Chỉ ra 5 điểm thiếu sót của bản đề xuất ban đầu (sai endpoint /api/orders, cơ chế lockout +2, thiếu TTFB/connect time, thiếu script quản lý DB). Tạo bộ skill hoàn chỉnh tại .agents/skills/performance-... | **INCOMPLETE** | Bản nháp ban đầu của AI có một số điểm chưa khớp với kiến trúc SUT EShop (nhầm endpoint, thiếu đo lường TTFB/connect time, thiếu script reset DB). ISTQB Performance Testing yêu cầu hiểu rõ kiến trúc SUT và đo lường chính xác các chỉ số tầng mạng/server. | Sinh viên yêu cầu sửa đổi toàn bộ các điểm chưa hợp lý, bổ sung script manage_sut_db.py, nâng cấp jtl_stats.py, chuẩn hóa audit_log.py theo mẫu FIT@HCMUS và đóng gói vào .agents/skills/performance-testing-coach/. |
| **Artifact #3: Lập kế hoạch hành động 10 Phase và củng cố các điểm Review bắt buộc (plan.md)**<br/>Tool: Gemini 3.8 Flash (High) (2026-11-13 15:44:36)<br/>*Prompt:* Lập kế hoạch thực hiện chi tiết để hoàn thành bài tập dựa trên skill này, chia thành các phase, mỗi phase nêu rõ mục đích, agent sẽ làm gì, tôi cần làm gì, kết quả cho ra sẽ là gì.... | Kế hoạch 10 Phase chi tiết (Phase 0 đến Phase 9), quy định rõ các điểm kiểm soát của con người: rà soát Little's Law, bắt lỗi AI sinh mã, chạy thử khói 1 VU, theo dõi Breaking Point trên htop, đối chấ... | **VALID** | Đáp ứng hoàn toàn Mục 2 (Human Review), Mục 6 (Task 1, 2, 3) và Mục 11 (Anti-Cheat) của đề bài HW05; đảm bảo sinh viên chịu trách nhiệm 100% kết quả. | Sinh viên rà soát các khâu kiểm thử, yêu cầu bổ sung các bước review bắt buộc, chốt phương án E2E Workflow 5 FRs (FR-02 -> FR-05 -> FR-06 -> FR-07 -> FR-08) và lưu thành plan.md. |
| **Artifact #4: Chuẩn bị môi trường Phase 0, Seed 200 users và xuất dữ liệu data-driven CSV**<br/>Tool: Gemini 3.8 Flash (High) (2026-11-13 15:58:36)<br/>*Prompt:* Áp dụng phương án tối ưu đã đề xuất (E2E Workflow: FR-02 -> FR-05 -> FR-06 -> FR-07 -> FR-08). Khởi tạo thư mục, chạy script seed 200 user vào SQLite, xuất CSV, kiểm tra SUT backen... | Khởi tạo data/, test-plans/, logs/, reports/, evidence/, docs/; chạy manage_sut_db.py seed tạo 201 user trong database.sqlite; xuất data/users.csv, products.csv, checkout.csv; khởi động backend :3000;... | **VALID** | Đáp ứng yêu cầu Data-driven testing (Mục 6 Task 1) và chuẩn bị môi trường kiểm thử (Bước 1 bài giảng CSC13003); kiểm tra trước login API để tránh lỗi khi chạy tải. | Sinh viên kiểm tra API login hoạt động, chụp ảnh terminal phần cứng evidence/hardware-spec.png xác nhận hostname quocky-linux và phê duyệt hoàn tất Phase 0. |

## **4. Summary of AI Accuracy**

| Metric | Count | Percentage |
| :---- | :---: | :---: |
| **Total AI-generated artifacts audited** | **4** | **100%** |
| **VALID (correct, accepted as-is)** | 3 | 75.0% |
| **INVALID (wrong; rejected)** | 0 | 0.0% |
| **INCOMPLETE (acceptable after edits)** | 1 | 25.0% |

## **5. Conclusion — When should AI be used (or not)?**

Trợ lý AI thể hiện thế mạnh xuất sắc trong việc sinh khung kịch bản JMX ban đầu, cấu hình nhanh cây thành phần (ThreadGroup, HTTP Samplers, Header Manager) và tổng hợp đề xuất kiến trúc CI/CD. Tuy nhiên, AI thường xuyên thất bại ở khâu tính toán số học thực tế (thiếu think-time, ramp-up quá ngắn, bỏ qua đuôi trễ P95 để kết luận theo Average) và dễ ảo giác ra các công nghệ SUT không sử dụng (Redis, Postgres pool). Khuyến nghị cốt lõi: Luôn xem AI là đối tượng cần kiểm toán và bắt buộc dùng công cụ độc lập đối chiếu với log thô.

## **6. Mandatory Disclosure (paste verbatim)**

> *"The test plans and initial configurations were initially generated by Gemini 3.8; I reviewed and modified the ramp-up periods, think-times, token correlation extractors, and added comprehensive assertion rules; the raw execution data, hardware metrics, and final performance critique were conducted and written entirely by me. The detailed AI Audit Report is attached as Appendix A. I confirm I did not use AI to generate any artifact listed in the prohibited category."*

## **Signature**

| Field | Value |
| :---- | :---- |
| **Student name (printed):** | Nguyễn Quốc Kỳ |
| **Student ID:** | 23120138 |
| **Class / Cohort:** | 23CLC02 |
| **Course:** | CS423 / CSC13003 – Software Testing |
| **Date:** | 2026-11-13 |
| **Digital Signature:** | *Nguyen Quoc Ky (Signed)* |
