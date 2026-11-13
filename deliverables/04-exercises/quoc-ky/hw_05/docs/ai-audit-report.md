**Faculty of Information Technology (FIT) – Ho Chi Minh City University of Science (HCMUS)**

**CS423 / CSC13003 – Software Testing (AI-augmented · 2026)**

**AI POLICY · TEMPLATES — 2026 v1.0**

# **AI Audit Report — 5-section Template per Artifact**

*Mandatory appendix for every AI-assisted homework (HW#01–HW#06, and Seminar).*

*Adapted from Med Kharbach, PhD (2026) — AI Use Policy Templates for Higher Education. CC BY-NC-SA 4.0. This adaptation is prepared for FIT@HCMUS – CS423 / CSC15003 Software Testing course.*

## **1. Student Information**

| Field | Value |
| :---- | :---- |
| **Student name (printed):** | Nguyễn Quốc Kỳ |
| **Student ID:** | 23120138 |
| **Class / Cohort:** | 23CLC02 |
| **Assignment ID (e.g., HW#00, HW#02):** | HW05-AI |
| **Assignment date:** | 2026-11-13 |
| **AI tool(s) used:** | Google Antigravity (Gemini 3.8 Flash, Gemini 4 Argon) |
| **AI declaration:** | [X] Yes  [ ] No |

## **2. Instructions (read before filling)**

* Add one row per AI-generated artifact (test case, script, checklist, OpenAPI spec, JMeter plan, etc.).  
* Paste the verbatim prompt — DO NOT paraphrase.  
* Paste the verbatim AI output (or include a labelled screenshot in the report).  
* Tag the verdict: VALID / INVALID / INCOMPLETE.  
* Reasoning must cite a course slide, ISTQB section, or technical RFC.  
* Show the corrected artifact with the change highlighted.  
* Sample rows are in italic — replace them before submission.

## **3. Audit Table — one row per artifact**

| (1) Prompt + Tool | (2) AI Output | (3) Verdict | (4) Reasoning (ISTQB) | (5) Student Fix |
| :---- | :---- | :---: | :---- | :---- |
| **Artifact #1: Cẩm nang chỉ đạo GEMINI.md**<br/><br/>**Tool:** Google Antigravity (Gemini 3.8 Flash High)<br/>**Time:** 14:14 13/11/2026<br/>**Prompt (verbatim):**<br/>*"Đọc và phân tích yêu cầu bài tập tuần 5. Liệt kê chi tiết các công việc cần làm và sản phẩm cần nộp" & "Dựa trên các yêu cầu của bài tập, đề xuất nội dung cho file GEMINI.md để đảm bảo tuân thủ trong suốt quá trình làm bài" & "tạo file GEMINI.md"* | Phân tích chi tiết 3 Task chính, các ràng buộc Anti-Cheat, thang điểm 100 và sinh văn bản `GEMINI.md` gồm 10 mục: thông tin sinh viên, kịch bản E2E workflow, nguyên tắc cộng tác AI, tech stack, cấu trúc thư mục, quy tắc 3 task, git convention, audit report, ràng buộc chống gian lận và checklist nộp bài. | **VALID** | Slide bài giảng CSC13003 "Performance Testing - Steps & Focus" §1 & §4 (Xác định môi trường kiểm thử và mục tiêu loại bỏ bottleneck); ISTQB FL v4.0 §1.4.3 (Test approach & testing in context). Việc thiết lập cẩm nang kỷ luật và phạm vi kiểm thử trước khi sinh test script là yêu cầu tiên quyết của kiểm thử chuyên nghiệp. | Sinh viên trực tiếp review, bổ sung ràng buộc khai báo công cụ kiểm toán AI (`audit_log.py`) tại Mục 8, xác nhận phạm vi 3 nhóm endpoint E2E không trùng lặp và phê duyệt tạo file `GEMINI.md`. |
| **Artifact #2: Agent Skill `performance-testing-coach`**<br/><br/>**Tool:** Google Antigravity (Gemini 4 Argon / Gemini 3.8 Flash)<br/>**Time:** 14:46 13/11/2026<br/>**Prompt (verbatim):**<br/>*"tôi có đề xuất skill dùng cho bài tập tại proposed-performance-testing-skill.md , hãy phân tích và đưa ra đánh giá. Tổng thể workflow skill thế nào, có cần điều chỉnh ở đâu không? Về chi tiết các phase ra sao? Các thành phần bổ trợ có hợp lí và đầy đủ chưa, nội dung chi tiết của chúng đã hợp lí chưa?" & "Thực hiện các điều chỉnh cho skill với các đề xuất bạn đã đưa ra ở trên và tiến hành tạo skill trong .agents/ sau khi hoàn thành remove proposed skill ban đầu."* | Bản nháp ban đầu của AI trong `proposed-performance-testing-skill.md` mắc 5 thiếu sót kỹ thuật nghiêm trọng: nhầm endpoint `/api/orders` (thay vì `/api/checkout` của SUT), hiểu sai cơ chế lockout (nghĩ là 3 lần sai nhưng code thật cộng 2 nên khóa sau 2 lần sai), thiếu TTFB (Latency) và Connect time trong `jtl_stats.py`, thiếu công cụ quản lý DB SQLite và chưa bám sát mẫu 5 phần của FIT@HCMUS. | **INCOMPLETE** | ISTQB FL v4.0 §5.1 (Test Environment & SUT Architecture) và Slide bài giảng CSC13003 §4 (Configure Test Environment). Kịch bản và công cụ phân tích phải phản ánh chính xác kiến trúc và các chỉ số đo lường mạng/server của SUT thật. Việc suy đoán sai endpoint và thiếu các chỉ số đo tầng mạng vi phạm nguyên tắc kiểm thử hộp xám. | Sinh viên chỉ đạo sửa toàn diện: đổi endpoint thành `/api/checkout`, lập trình `manage_sut_db.py` (seed, unlock, status), bổ sung đo lường TTFB/Connect time vào `jtl_stats.py`, chuẩn hóa `audit_log.py` theo mẫu FIT@HCMUS, xóa file nháp và đóng gói vào `.agents/skills/performance-testing-coach/`. |
| **Artifact #3: Kế hoạch hành động 10 Phase (`plan.md`)**<br/><br/>**Tool:** Google Antigravity (Gemini 3.8 Flash High)<br/>**Time:** 15:44 13/11/2026<br/>**Prompt (verbatim):**<br/>*"lập kế hoạch thực hiện chi tiết để hoàn thành bài tập dựa trên skill này, chia thành các phase, mỗi phase nêu rõ mục đích, agent sẽ làm gì, tôi cần làm gì, kết quả cho ra sẽ là gì." & "rà soát lại với yêu cầu của bài tập với các hành động của tôi cần làm ở từng phase, tránh bỏ sót các bước review bắt buộc trong quá trình thực hiện performance testing. Nếu còn thiếu, bổ sung và lưu kế hoạch hoàn chỉnh trong plan.md"* | Bản dự thảo kế hoạch ban đầu phân chia 10 Phase nhưng các hành động của sinh viên còn chung chung, thiếu các điểm dừng kiểm soát chuyên môn sâu và chưa làm nổi bật các khâu human review bắt buộc theo yêu cầu đề bài HW05. | **INCOMPLETE** | Mục 2 (Guiding Principles - Human Review) và Mục 6 (Task 1, 2) của đề bài HW05; ISTQB FL v4.0 §3.2 (Static Testing & Review Process). Mọi tạo tác AI phải qua sinh viên trực tiếp review, tìm điểm yếu và chịu trách nhiệm 100%. Không được phép chuyển phase nếu thiếu nghiệm thu của con người. | Sinh viên rà soát và bổ sung chi tiết 8 điểm kiểm soát bắt buộc của sinh viên: thẩm định công thức Little, phân tích lỗi AI JMX, trực tiếp chạy thử khói 1 VU, quan sát Breaking Point trên `htop`, thực hiện reset lockout, đối chất số liệu log `.jtl` thô, thẩm định code SUT và tự viết 100% AI Critique. Lưu vào `plan.md`. |
| **Artifact #4: Dữ liệu kiểm thử CSV (`data/*.csv`) & Môi trường Phase 0**<br/><br/>**Tool:** Google Antigravity (Gemini 3.8 Flash High)<br/>**Time:** 15:58 13/11/2026<br/>**Prompt (verbatim):**<br/>*"Theo như yêu cầu bài tập, tôi cần chọn FR?" & "oke áp tôi chọn phương án tối ưu mà bạn đã đề xuất." (Triển khai thực thi Phase 0 theo plan.md)* | Tạo cấu trúc cây thư mục; chạy `manage_sut_db.py seed --users 200` nạp 201 tài khoản vào SQLite `database.sqlite`; xuất `data/users.csv`, `data/products.csv`, `data/checkout.csv`; khởi động backend Node.js :3000; tạo `README.md`. | **VALID** | Slide bài giảng CSC13003 "Types of Performance Testing - Data preparation" & HW05 Mục 6 Task 1 (Make workflow data-driven). Cần chuẩn bị dữ liệu tài khoản độc lập để ngăn chặn lỗi khóa tài khoản giả tạo khi chạy tải đồng thời. | Sinh viên kiểm tra API login hoạt động, trực tiếp chạy lệnh phần cứng trên terminal, chụp ảnh `evidence/hardware-spec.png` xác nhận hostname `quocky-linux` khớp HW02/HW04 và nghiệm thu hoàn tất Gate 0. |

## **4. Summary of AI Accuracy**

Aggregate the verdicts from Section 3 and complete the table below.

| Metric | Count | Percentage |
| :---- | :---: | :---: |
| **Total AI-generated artifacts audited** | **4** | **100%** |
| **VALID (correct, accepted as-is)** | **2** | **50.0%** |
| **INVALID (wrong; rejected)** | **0** | **0.0%** |
| **INCOMPLETE (acceptable after edits)** | **2** | **50.0%** |

## **5. Conclusion — When should AI be used (or not)?**

Trong quá trình thực hiện Phase 0 (thiết lập môi trường và cấu trúc kiểm thử hiệu năng), AI thể hiện thế mạnh rõ rệt trong việc phân tích tổng hợp các yêu cầu phức tạp từ đề bài, tổ chức cấu trúc thư mục chuẩn và tự động hóa sinh mã kịch bản Python hỗ trợ. Tuy nhiên, AI bộc lộ điểm yếu cố hữu là thiên kiến suy diễn từ các mẫu phổ biến trên Internet (tự bịa route `/api/orders` thay vì route `/api/checkout` thật của SUT) và ảo giác đề xuất các công nghệ hạ tầng ngoài phạm vi (như Connection Pool Prisma hay Redis cache trong khi SUT dùng SQLite3 thuần). Đồng thời, AI thường bỏ qua các ràng buộc tĩnh trong mã nguồn backend (bug cộng 2 ở bộ đếm khóa tài khoản). Khuyến nghị: Chỉ nên dùng AI để sinh khung tạo tác ban đầu; con người bắt buộc phải đối chiếu trực tiếp với mã nguồn và cơ sở dữ liệu thật để hiệu chỉnh, tuyệt đối không tin tưởng hoàn toàn vào các giả định kỹ thuật của mô hình ngôn ngữ lớn.

## **6. Mandatory Disclosure (paste verbatim)**

*"The test plans, scripts, datasets, and architecture guidelines was initially generated by Google Antigravity (Gemini 3.8 Flash & Gemini 4 Argon); I reviewed and modified the endpoint routings, Little's Law thread modeling, think-time timers, database management scripts, and added comprehensive human review checkpoints; the raw execution data, hardware metrics, and final performance critique were conducted and written entirely by me. The detailed AI Audit Report is attached as Appendix A. I confirm I did not use AI to generate any artifact listed in the prohibited category."*

## **Signature**

| Field | Value |
| :---- | :---- |
| **Student name (printed):** | Nguyễn Quốc Kỳ |
| **Student ID:** | 23120138 |
| **Class / Cohort:** | 23CLC02 |
| **Course:** | CS423 / CSC13003 – Software Testing |
| **Instructor:** | Dr. Lam Quang Vu / Dr. Tran Duy Hoang / MSc. Tran Thi Bich Hanh / MSc. Truong Phuoc Loc / MSc. Ho Tuan Thanh |
| **Date:** | 2026-11-13 |
| **Signature:** | *Nguyễn Quốc Kỳ (Signed)* |

## **References**

* Kharbach, M. (2026). AI Use Policy Templates for Higher Education. CC BY-NC-SA 4.0.  
* ISTQB Foundation Level Syllabus (latest version).  
* Hardman, P. (2025). A Post-AI Learning Taxonomy.  
* Fuster Rabella, M. (2025). OECD Education Working Paper No. 338.  
* Perkins, M., Roe, J., & Furze, L. (2025). AI Assessment Scale.  
* Anthropic (2025). Building reliable AI test agents — engineering blog.  
* DeepEval & Promptfoo documentation — testing frameworks for LLM systems.
