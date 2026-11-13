# GEMINI.md – HW05 Performance Testing (HW05-AI)

## 1. Bối cảnh & Thông tin sinh viên
- **Môn học:** Kiểm thử Phần mềm (CS423 / CSC13003) – FIT@HCMUS.
- **Bài tập:** **HW05** – Performance Testing trên backend API của SUT **EShop** (`https://github.com/ttbhanh/eshop-sut`).
- **Hình thức:** Cá nhân.
- **Sinh viên:** Nguyễn Quốc Kỳ  
- **MSSV:** 23120138 – **Lớp:** 23CLC02
- **Repository:** Dùng chung repository nhóm (`origin: git@github.com:faker26052005-lgtm/SUT-EShop.git`), thư mục làm việc: `deliverables/04-exercises/quoc-ky/hw_05/`. Repo bắt buộc ở chế độ **Public**.
- **Ngôn ngữ:**
  - Báo cáo chính, AI Audit, giải trình, thuyết minh video: **Tiếng Việt**.
  - Code, file cấu hình, kịch bản test (`.jmx`/script), tên biến, Git commit message: **Tiếng Anh**.

---

## 2. Phạm vi kiểm thử (Scope & Endpoint Workflow)
Thiết kế một kịch bản **End-to-End (E2E) Workflow** duy nhất đi xuyên suốt cả 3 nhóm endpoint, không được trùng lặp luồng với các thành viên khác trong nhóm seminar:
1. **Auth-heavy:** Đăng nhập (`POST /api/login`), lưu ý xử lý cơ chế khóa tài khoản sau 3 lần thất bại (*Account Lockout*).
2. **Read-heavy:** Duyệt danh mục/tìm kiếm sản phẩm (`GET /api/products`), xem chi tiết sản phẩm (`GET /api/products/:id`).
3. **Transactional:** Thêm sản phẩm vào giỏ (`POST /api/cart`), thực hiện đặt hàng / thanh toán (`POST /api/checkout`).

*Kịch bản mô phỏng Virtual User:* Đăng nhập tài khoản hợp lệ $\rightarrow$ Tìm kiếm / Xem chi tiết sản phẩm $\rightarrow$ Thêm vào giỏ hàng $\rightarrow$ Tiến hành Checkout tạo đơn hàng.

---

## 3. Nguyên tắc cộng tác AI (AI-First & Human Review)
- **Kỷ luật làm việc theo từng bước (Step-by-step):** Tuyệt đối **không** dùng một prompt chung chung dạng *"Hãy viết kịch bản JMeter load test và kiểm tra xem hệ thống có chạy tốt không"*. Quy trình phải qua từng bước: Thiết kế thông số $\rightarrow$ Sinh test plan $\rightarrow$ Sinh viên Review & Sửa $\rightarrow$ Thực thi thật $\rightarrow$ Phân tích log bằng AI $\rightarrow$ Phản biện lỗi AI (Misinterpretation Hunt) $\rightarrow$ Thẩm định đề xuất tối ưu.
- **Trách nhiệm của con người (Human Review):** Mọi file kịch bản, bảng số liệu hoặc đề xuất do AI đưa ra đều phải qua sinh viên thẩm định, phát hiện điểm yếu, chỉnh sửa và chịu trách nhiệm 100%.
- **Chống bịa đặt (Zero Hallucination Policy):**
  - Cấm can thiệp hoặc làm giả số liệu hiệu năng, file log `.jtl`, thư mục báo cáo HTML hoặc ảnh chụp tài nguyên.
  - Toàn bộ kết quả phải được trích xuất từ lần chạy thật trên môi trường máy cá nhân.
- **Hành vi SUT:** Khi có kết quả fail hoặc phản hồi lạ, phải đối chiếu mã nguồn backend và database trước khi quy kết là bug hoặc bottleneck.

### 🛡️ Quy chế Kiểm soát Thao tác của Reviewer (Reviewer Gatekeeper Protocol)
Nhằm đảm bảo tính xác thực, minh bạch và tuân thủ tuyệt đối quy định "Human-in-the-loop", AI và Sinh viên bắt buộc thực thi 5 quy tắc vi mô sau:
1. **Phê duyệt Đề cương Tạo tác trước khi Tạo file (Pre-Artifact Outline Approval):**
   - Trước khi tạo mới hoặc ghi đè bất kỳ file tạo tác nào (tài liệu `.md`, kịch bản `.jmx`, script `.py`, dữ liệu `.csv`), AI **bắt buộc phải trình bày Dàn ý (Outline) hoặc nội dung dự kiến** cho Reviewer duyệt.
   - Chỉ khi Reviewer xác nhận đồng ý hoặc yêu cầu chỉnh sửa xong, AI mới được phép ghi file vào đĩa.
2. **Kiểm duyệt Commit Git trước khi Thực hiện (Pre-Commit Review Protocol):**
   - **Tuyệt đối cấm commit trước rồi mới thông báo.**
   - Trước mỗi commit, AI phải:
     a) Liệt kê danh sách các file dự kiến stage (`git status`).
     b) Đề xuất commit message chuẩn Conventional Commits (tiếng Anh, câu mệnh lệnh, $\le 72$ ký tự).
     c) Chờ Reviewer duyệt và chỉ chạy lệnh `git commit` sau khi nhận được sự đồng ý.
3. **Phê duyệt Lệnh Thực thi Hệ thống (Pre-Execution Approval):**
   - Trước khi thực thi bất kỳ lệnh shell làm thay đổi trạng thái (chạy JMeter CLI, reset DB, mở khóa tài khoản, chạy script phân tích), AI phải trình bày câu lệnh CLI chính xác và giải thích mục đích để Reviewer phê duyệt.
4. **Quyền Phản biện & Bắt buộc Dẫn chứng (Critical Disagreement & Citation):**
   - Reviewer có toàn quyền chất vấn và từ chối các đề xuất của AI nếu phát hiện tính toán sai lệch (Little's Law), suy diễn sai (nhầm endpoint, nhầm metric) hoặc nuốt lỗi. Mọi lập luận phản biện phải được đối chiếu với slide bài giảng CSC13003, ISTQB, RFC hoặc mã nguồn SUT.
5. **Nghiệm thu Chốt Cổng Phase (Strict Phase Gate Sign-off):**
   - Tuyệt đối cấm AI tự động nhảy sang phase kế tiếp. Kết thúc mỗi phase, AI phải dừng lại, báo cáo kết quả và chỉ bước sang phase mới khi Reviewer chính thức ra lệnh nghiệm thu Gate.

---

## 4. Công nghệ & Môi trường thực thi (Tech Stack)
- **Công cụ Performance Testing:** **Apache JMeter** (khuyến nghị chạy Non-GUI CLI mode để thu thập kết quả chính xác: `jmeter -n -t ... -l ... -e -o ...`). *(Hoặc k6 nếu chọn làm phương án bonus).*
- **Bộ giám sát tài nguyên:** `htop` (trên Linux) hoặc Task Manager.
- **Thông tin phần cứng:** `screenfetch` / `neofetch` / `fastfetch` / `dxdiag` (Hostname bắt buộc phải trùng khớp với hostname đã nộp ở HW02 và HW04).
- **Tham số hóa dữ liệu (Data-driven):** Dữ liệu động (tài khoản, product ID, payload giỏ hàng) được lưu trữ độc lập tại thư mục `data/*.csv`.
- **Dịch vụ SUT chạy local:**
  - Backend API: `http://localhost:3000`
  - Web Client: `http://localhost:5173`
  - Admin Web: `http://localhost:5174`
- **Xử lý Account Lockout:** SUT có cơ chế khóa tài khoản khi nhập sai 3 lần. Cần chuẩn bị script reset database (`node database.js` hoặc script SQL dọn bảng lockout) giữa các lần chạy Stress/Spike, ghi chép rõ quy trình trong báo cáo.

---

## 5. Cấu trúc thư mục chuẩn của `hw_05`
```
hw_05/
├── GEMINI.md
├── README.md                      # Bảng tự đánh giá + Test Summary Report (ngưỡng bền, bug count, link video)
├── materials/                     # Tài liệu đề bài, template báo cáo (hw05.md, AI_Audit_Report_Template.md...)
├── data/                          # File CSV cho data-driven testing (credentials.csv, products.csv, checkout.csv)
├── test-plans/                    # 3 kịch bản: <MSSV>_{ScenarioType}_{YYYYMMDD}.jmx
│   ├── 23120138_Load_20261113.jmx
│   ├── 23120138_Stress_20261113.jmx
│   └── 23120138_Spike_20261113.jmx
├── logs/                          # File jtl raw đầy đủ (không cắt xén)
│   ├── 23120138_Load_20261113.jtl
│   ├── 23120138_Stress_20261113.jtl
│   ├── 23120138_Spike_20261113.jtl
│   └── 23120138_Endurance_20261113.jtl
├── reports/                       # Thư mục HTML report sinh ra từ JMeter
│   ├── load-html/
│   ├── stress-html/
│   ├── spike-html/
│   └── endurance-html/
├── evidence/                      # Ảnh chụp màn hình minh chứng
│   ├── hardware-spec.png          # Screenfetch/fastfetch có hostname
│   ├── load-run-monitor.png       # Tool chạy + htop cùng khung hình
│   ├── stress-run-monitor.png
│   ├── spike-run-monitor.png
│   ├── endurance-run-monitor.png
│   └── bugs/                      # Ảnh bằng chứng lỗi SUT (nếu có)
├── docs/                          # Báo cáo và tài liệu văn bản
│   ├── main-report.md             # Báo cáo kỹ thuật chính
│   ├── main-report.pdf            # Bản xuất PDF
│   ├── ai-audit-report.md         # Phụ lục AI Audit 5 phần theo chuẩn FIT@HCMUS
│   ├── ai-audit-report.pdf        # Bản xuất PDF
│   ├── ai-critique.md             # Đoạn văn phê bình AI 200–300 từ
│   ├── bug-report.md              # Báo cáo lỗi SUT / Bottlenecks
│   └── git-commit-log.txt         # Nhật ký commit Git
├── .agents/skills/                # Agent Skill hỗ trợ kiểm thử hiệu năng
│   └── performance-testing-coach/ # Hướng dẫn, rules, scripts, prompt mẫu
└── scripts/                       # Các shell script hỗ trợ: chạy CLI, reset DB, mở khóa tài khoản
```

---

## 6. Quy tắc thực hiện từng Task

### Task 1 – AI-assisted Test Design & Execution (70 điểm)
1. **Thiết kế 3 kịch bản riêng biệt (E2E Workflow):**
   - **Load Test (30 điểm):** Kiểm tra tải dự kiến, tăng dần ramp-up, mô phỏng think-time thực tế (1–3s).
   - **Stress Test (20 điểm):** Tải tăng bậc thang cực hạn nhằm tìm ra **Breaking Point** (điểm bắt đầu xuất hiện lỗi 5xx hoặc trễ vượt ngưỡng).
   - **Spike Test (20 điểm):** Đột ngột tăng vọt lượng tải trong thời gian ngắn để đo lường độ chịu đựng và khả năng tự hồi phục sau spike.
2. **Quy tắc 3 Listener / Report Views riêng biệt:**
   - 3 kịch bản phải dùng **3 loại Listener khác nhau** (không lặp lại):
     - Ví dụ: Load dùng *Summary Report*, Stress dùng *Aggregate Report*, Spike dùng *View Results in Table* (hoặc *Response Time Graph*).
3. **Quy tắc đặt tên file test:**
   - Bắt buộc tuân thủ: `<MSSV>_{ScenarioType}_{YYYYMMDD}` (Ví dụ: `23120138_Load_20261113.jmx`).
4. **Human Review & Fix:**
   - Báo cáo rõ ràng những điểm AI làm sai hoặc còn thiếu (ramp-up quá ngắn gây sốc server ảo, thiếu think-time làm sai lệch RPS người dùng thật, assertion hời hợt, quên xử lý khóa tài khoản...).
5. **Xác định ngưỡng bền (Endurance / Soak Threshold):**
   - Thực thi bài test ngâm ổn định từ **10–15 phút**.
   - Báo cáo con số cụ thể: Mức RPS ổn định tối đa mà phần cứng chịu được, trần dung lượng RAM/CPU, dấu hiệu rò rỉ bộ nhớ (nếu có).
6. **Video Demo (Bắt buộc):**
   - Video Unlisted trên YouTube có độ dài **$\ge 6$ phút**.
   - Màn hình quay đồng thời: **Công cụ kiểm thử + Trình giám sát tài nguyên (`htop`) trong cùng 1 khung hình**.
   - Thuyết minh bằng **giọng tiếng Việt chính chủ** của sinh viên Nguyễn Quốc Kỳ (không dùng AI lồng tiếng).

### Task 2 – AI Analysis & Misinterpretation Hunt (10 điểm)
1. **AI Analysis:** Cung cấp log `.jtl` cho AI để yêu cầu đọc số liệu và đưa ra nhận định hiệu năng.
2. **Săn lỗi hiểu sai (Misinterpretation Hunt):**
   - Tìm ra ít nhất 2–3 điểm AI đọc sai, nhầm lẫn chỉ số (nhầm Connect Time với Latency, nhầm Average với p90/p95, hiểu sai nguyên nhân mã lỗi...).
   - **Trích dẫn số liệu chính xác từ file `.jtl` thô** để đối chất và giải thích rõ lỗi sai của AI.
3. **Thẩm định đề xuất tối ưu (Optimization Assessment):**
   - Thu thập các đề xuất từ AI (DB indexing, Connection pool, SQLite WAL mode, Cache...).
   - Đánh giá phân loại từng đề xuất thành: **Khả thi (Feasible)** hoặc **Ảo giác / Bất khả thi (Hallucinated)** dựa trên kiến trúc thực tế của SUT EShop.

### Task 3 – Continuous Performance Testing Proposal (10 điểm - G9.6 Disrupt)
1. Xây dựng đề xuất tích hợp kiểm thử hiệu năng vào quy trình CI/CD.
2. Cung cấp **Sơ đồ luồng (Flowchart)** bằng định dạng Mermaid: Trigger commit $\rightarrow$ Phân tích phạm vi thay đổi code $\rightarrow$ Quyết định chạy perf test $\rightarrow$ Kiểm tra hồi quy p95 (Regression detection) $\rightarrow$ Cảnh báo / Block release.
3. Phân tích đa chiều về **Trade-offs**: Chi phí hạ tầng CI, thời gian kéo dài của build pipeline, rủi ro báo động giả (False Alarms) do hạ tầng CI không ổn định.

### Agent Skill (10 điểm)
- Đóng gói quy trình kiểm thử hiệu năng & phân tích log thành một **Agent Skill** có thể tái sử dụng.
- Cung cấp link YouTube video demo cách dùng Agent Skill trên một nhóm endpoint cụ thể.

---

## 7. Quy định Git & Commit Log
- Tối thiểu 1 commit cho mỗi bước công việc:
  - `test(load): generate and refine Load Test scenario for E2E workflow`
  - `test(stress): add Stress Test plan with breaking point parameters`
  - `test(spike): configure Spike Test with burst traffic`
  - `fix(test-plan): adjust think-time and account lockout handling after review`
  - `docs(task2): document AI log analysis and misinterpretation hunt`
  - `docs(task3): propose continuous performance testing pipeline with flowchart`
  - `feat(skill): implement performance testing coach agent skill`
- Định dạng commit theo **Conventional Commits** (Tiếng Anh, câu mệnh lệnh, $\le 72$ ký tự).
- Xuất nhật ký commit ra file text:
  ```bash
  git log --author="Nguyen Quoc Ky" --pretty=format:"%h | %an | %ad | %s" --date=iso -- . > docs/git-commit-log.txt
  ```

---

## 8. Báo cáo kiểm toán AI (AI Audit Report & AI Critique)
1. **AI Audit Report:**
   - Điền đầy đủ vào `docs/ai-audit-report.md` theo mẫu chuẩn 5 phần tại `materials/AI_Audit_Report_Template.md`.
   - **Khai báo công cụ / Skill Audit:** Tự động hóa quá trình ghi nhận và kết xuất báo cáo bằng công cụ `audit_log.py` (tích hợp trong Agent Skill `.agents/skills/performance-testing-coach/scripts/audit_log.py`).
   - Bảng nhật ký kiểm toán ghi rõ: Prompt nguyên văn, Output nguyên văn, Đánh giá (VALID / INVALID / INCOMPLETE), Lý do đối chiếu slide bài giảng / ISTQB / RFC, và phần sinh viên trực tiếp sửa lại.
   - Thống kê tỷ lệ chính xác, kết luận, tuyên bố bắt buộc và chữ ký sinh viên.
2. **AI Critique (200–300 từ):**
   - Đặt tại `docs/ai-critique.md` (và tích hợp vào báo cáo chính).
   - Trả lời trực diện 3 câu hỏi:
     1. AI làm sai/thiếu điều gì trong bài kiểm thử hiệu năng?
     2. Tại sao AI lại thất bại/bỏ sót vấn đề đó?
     3. Bài học cốt lõi rút ra khi phối hợp cùng AI trong kiểm thử hiệu năng là gì?

---

## 9. Ràng buộc chống gian lận & Tiêu chí 0 điểm (Anti-Cheat)
- **Tên file test plan:** Bắt buộc tuân theo `<MSSV>_{ScenarioType}_{YYYYMMDD}`.
- **Log `.jtl` thô:** Phải đính kèm nguyên vẹn, không chỉnh sửa, không chỉ nộp bảng tóm tắt.
- **Video thuyết minh:** Bắt buộc có giọng nói tiếng Việt giải trình của sinh viên; quay đồng thời tool chạy và monitor `htop`.
- **Phần cứng:** Hostname của hệ thống trong ảnh chụp phải khớp với các bài nộp trước.
- **Sao chép bài / prompt:** Nhận 0 điểm cho cả hai bên.
- **Nộp trễ hoặc thiếu file bắt buộc:** 0 điểm toàn bài.

---

## 10. Danh mục kiểm tra nộp bài (Submission Checklist)
Tên gói nộp: `<MSSV>_HW05_AI_Performance_<ĐiểmTựChấm 3 chữ số>.zip`  
*(Ví dụ: `23120138_HW05_AI_Performance_100.zip`)*

- [ ] `README.md` (gồm Self-Assessment Table, Test Summary Report, số liệu ngưỡng bền, link video YouTube)
- [ ] `docs/main-report.md` và `docs/main-report.pdf`
- [ ] `docs/ai-audit-report.md` và `docs/ai-audit-report.pdf`
- [ ] `docs/ai-critique.md` (đoạn văn 200–300 từ)
- [ ] `docs/git-commit-log.txt`
- [ ] `docs/bug-report.md` kèm ảnh bằng chứng trong `evidence/bugs/` (nếu có bug)
- [ ] 3 file kịch bản test: `test-plans/23120138_Load_*.jmx`, `*_Stress_*.jmx`, `*_Spike_*.jmx`
- [ ] File dữ liệu test: `data/*.csv`
- [ ] 3 file log thô: `logs/23120138_Load_*.jtl`, `*_Stress_*.jtl`, `*_Spike_*.jtl` (+ endurance jtl)
- [ ] 3 thư mục HTML report: `reports/load-html/`, `reports/stress-html/`, `reports/spike-html/`
- [ ] Ảnh minh chứng: `evidence/hardware-spec.png` và các ảnh `*-run-monitor.png`
- [ ] Thư mục Agent Skill: `.agents/skills/performance-testing-coach/`
- [ ] Link YouTube Unlisted Video Demo kiểm thử ($\ge 6$ phút, thuyết minh tiếng Việt)
- [ ] Link YouTube Video Demo Agent Skill
- [ ] Link GitHub Repository công khai trỏ trực tiếp vào thư mục `hw_05/`
