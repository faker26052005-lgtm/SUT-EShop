# Kế Hoạch Chi Tiết Triển Khai HW06 – API Testing (EShop SUT)

> [!IMPORTANT]
> **Mục tiêu cốt lõi:** Hoàn thành bài tập cá nhân HW06 đạt mức tối đa (100/100 điểm, Bloom-AI G9.2 $\to$ G9.5) trong ngân sách thời gian **~10 giờ**, đảm bảo **đầy đủ 12 hạng mục nộp bài**, tuân thủ nguyên tắc **AI-First có kỷ luật (Human-in-the-loop)** và vượt qua toàn bộ kiểm tra **Anti-AI-Cheat**.
>
> **Điểm nhấn quy trình:** Giai đoạn thiết kế **AI-Driven Test Generator & Agent Skill** được đưa lên đầu (GĐ 1) để **trực tiếp áp dụng** cho bước sinh test case ở GĐ 3 cho cả 3 API, sau đó tinh chỉnh và quay video demo ở GĐ 6.

---

## Tổng Quan Lộ Trình & Phân Bổ Thời Gian (10 Giờ)

```mermaid
flowchart LR
    P0["GĐ 0: Khởi tạo & Môi trường (0.5h)"] --> P1["GĐ 1: Thiết kế Test Generator & Skill (0.75h)"]
    P1 --> P2["GĐ 2: Chọn 3 API & Chốt nhóm (0.5h)"]
    P2 --> P3["GĐ 3: Pipeline 5 bước x 3 API - Dùng Skill (5.0h)"]
    P3 --> P4["GĐ 4: Nâng cao Postman Features (1.0h)"]
    P4 --> P5["GĐ 5: Tích hợp CI/CD 2 Runs (1.0h)"]
    P5 --> P6["GĐ 6: Video Demo Skill, Tài liệu AI & Báo cáo (0.75h)"]
    P6 --> P7["GĐ 7: Đóng gói & Kiểm tra chéo (0.5h)"]
```

| Giai đoạn | Nội dung trọng tâm | Thời lượng | Số Git Commits tối thiểu | Trọng số điểm |
| :--- | :--- | :---: | :---: | :---: |
| **GĐ 0** | Kiểm tra SUT EShop local & Newman, cô lập thư mục trên Repo nhóm, bật `hw-ai-audit` | 0.5h | 1 | Nền tảng |
| **GĐ 1** | Thiết kế AI-driven Test Generator (Sơ đồ tự vẽ + Pseudocode + `SKILL.md` G9.5) | 0.75h | 1 | **10 điểm** (tạo công cụ) |
| **GĐ 2** | Phân tích [api_specification.md](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/specs/api_specification.md) & [SRS](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/specs/system_requirements_specification.md), chốt 3 API với nhóm | 0.5h | 1 | Điều kiện |
| **GĐ 3** | Thực thi Pipeline 5 bước (**dùng Skill sinh test** $\to$ Audit $\to$ Extend $\to$ Execute $\to$ Bug) cho **API 1, 2, 3** | 5.0h | 12 – 15 (4–5 commits/API) | **90 điểm** (30đ × 3) |
| **GĐ 4** | Khai thác tối đa tính năng Postman (Mock, Monitor, Data-driven, Console evidence) | 1.0h | 1 | Cộng hưởng GĐ 3 |
| **GĐ 5** | Cấu hình GitHub Actions chạy Newman (1 commit All-Pass + 1 commit 1-Fail) | 1.0h | 2 | Bắt buộc |
| **GĐ 6** | Tinh chỉnh Skill & quay Video Demo, hoàn thiện AI Audit, AI Critique, Main Report & Excel | 0.75h | 1 | Hoàn thiện G9.5 & AI docs |
| **GĐ 7** | Xuất `git-log.txt`, xuất PDF, rà soát 12 mục Anti-0-điểm & nén `.zip` | 0.5h | 1 | Kiểm soát rủi ro |

---

## Chi Tiết Từng Giai Đoạn Thực Hiện

### Giai đoạn 0: Chuẩn bị Hạ tầng, SUT & Hệ thống Ghi Log AI (30 phút)

1. **Cấu hình Repository GitHub Public của nhóm & cô lập thư mục làm bài:**
   - Làm việc trực tiếp trên repo nhóm **`https://github.com/faker26052005-lgtm/SUT-EShop`** (kiểm tra repo ở chế độ **Public**, có bật tab **Issues**, dùng đúng Git identity cá nhân của Quốc Kỳ - `23120138`).
   - Tuân thủ nghiêm ngặt ranh giới trong [GEMINI.md](./GEMINI.md): **không** tạo repo mới, **không** copy lại `backend/` hay `specs/`, và **không** chỉnh sửa mã nguồn SUT hay bài của thành viên khác.
   - Cây thư mục chuẩn trên repo nhóm:
     ```text
     SUT-EShop/
     ├── backend/                              # [SUT gốc] Không chỉnh sửa, chạy tại localhost:3000
     ├── specs/                                # [Spec gốc] api_specification.md, system_requirements_specification.md
     ├── .github/workflows/                    # Chứa workflow CI/CD Newman cho HW06 (ở GĐ 5)
     └── deliverables/04-exercises/quoc-ky/hw_06/
         ├── GEMINI.md                         # Quy tắc tuân thủ xuyên suốt bài làm
         ├── hw06_execution_plan.md            # Kế hoạch thực thi chi tiết
         ├── README.md                         # Bảng Self-Assessment + Test Summary tổng hợp
         ├── .agent/skills/eshop-api-test-generator/ # Agent Skill tái sử dụng (SKILL.md)
         ├── generator/                        # Sơ đồ tự vẽ (.png) + Pseudocode (.md/.py)
         ├── postman/                          # Collection JSON, Environment JSON, Data CSV/JSON
         ├── newman-reports/                   # Báo cáo HTML xuất từ Newman
         ├── testcases/                        # File Excel Test Cases & Summary (.xlsx)
         ├── report/                           # Main Report (.md + .pdf), CI/CD Report, Bug Report + ảnh Issues
         ├── ai-audit/                         # AI_Audit_Report (.md + .pdf), AI_Critique (.md + .pdf)
         └── git-log.txt                       # Xuất ở bước cuối cùng
     ```
2. **Khởi chạy và kiểm tra SUT Local & Newman CLI:**
   - Chạy Backend EShop từ `backend/` tại `http://localhost:3000`, xác nhận DB SQLite hoạt động và 2 tài khoản seed (`admin@eshop.com` / `Admin123!`, `test@eshop.com` / `Test1234!`) đăng nhập lấy được JWT token.
   - Lưu ý cơ chế reset DB: `backend/database.js` gọi `initDatabase()` mỗi lần khởi động `server.js`, nên restart server sẽ tự reset sạch dữ liệu seed.
   - Kiểm tra cài đặt `newman` và `newman-reporter-htmlextra` trên máy local.
3. **Kích hoạt cơ chế ghi nhận AI Audit ngay từ phút đầu:**
   - Sử dụng **skill `hw-ai-audit`** xuyên suốt mọi phiên tương tác AI (bao gồm các bước chạy `eshop-api-test-generator`) để ghi đủ **Tên công cụ, Ngày giờ, Prompt, và AI Output**.
   - Khởi tạo sẵn `ai-audit/AI_Audit_Report.md` với câu khai báo bắt buộc: *"I use AI tools for the following tasks,"* và liệt kê các công cụ sử dụng.
4. **Git Commit #1:** `chore(hw06): initialize workspace, compliance rules and audit setup` (chỉ stage trong `deliverables/04-exercises/quoc-ky/hw_06/`).

---

### Giai đoạn 1: Thiết Kế AI-Driven Test Generator & Xây Dựng Agent Skill — G9.5 (45 phút)

> [!IMPORTANT]
> Thiết kế Generator & xây dựng Skill ngay từ đầu giúp chuẩn hóa quy trình sinh test cho cả 3 API ở Giai đoạn 3 (giảm thao tác lặp, đảm bảo đủ ≥35 TC/API và giữ đúng kỷ luật dẫn dắt AI từng bước). Phần này chiếm **10/100 điểm** (Bloom-AI cấp độ **Create - G9.5**).

1. **Tự thiết kế và tự vẽ sơ đồ kiến trúc (Anti-AI-Cheat #3):**
   - **Tuyệt đối không dùng AI sinh trực tiếp sơ đồ.** Tự thiết kế luồng xử lý và tự vẽ bằng công cụ như Draw.io / Excalidraw / Lucidchart (hoặc tự viết mã Mermaid theo thiết kế của mình), xuất ra `generator/architecture_diagram.png` (kèm file gốc).
   - **Kiến trúc đề xuất cho Generator:**
     - *Input Layer:* Đọc đoạn trích `api_specification.md` + `system_requirements_specification.md` (kèm `SEC-01..07`) cho một endpoint mục tiêu.
     - *Parser & Context Extractor:* Tách Endpoint, Method, Auth Role, Request Schema, Business Rules, State Graph (`FR-10`).
     - *Multi-Stage Prompt Orchestrator (bắt buộc chạy từng chặng, không gộp 1 prompt chung):*
       - Stage 1: Phân tích Test Basis (Inputs, Ràng buộc, Preconditions, Expected Schema).
       - Stage 2: Sinh TC **Domain Partitions** (EP & BVA cho từng tham số).
       - Stage 3: Sinh TC **State Transitions** & Side-effects.
       - Stage 4: Sinh TC **Security** (`SEC-01..07`, BOLA/IDOR, Role Escalation, SQLi/XSS).
       - Stage 5: Sinh TC **Schema Validation**, Content-Type & Latency (`< 2000ms`).
     - *Self-Critique / Validator Gate (Human-in-the-loop):* Đối chiếu output với Spec để lọc bỏ hallucination, kiểm đếm đủ ≥35 TC, gắn cờ những ca cần con người Audit.
     - *Exporter:* Xuất ra bảng Test Matrix (Markdown/CSV để nhập Excel) và khung Postman Collection v2.1 (`.json`) kèm sẵn Pre-request `X-Student-Id`.
2. **Viết Pseudocode chi tiết (`generator/pseudocode.md` hoặc `generator/test_generator.py`):**
   - Trình bày rõ cấu trúc dữ liệu (`EndpointSpec`, `TestCase`, `AuditFlag`), hàm phân rã spec, vòng lặp sinh test qua 5 stages, hàm kiểm chứng (validator) và hàm xuất kết quả.
3. **Hiện thực hóa thành Agent Skill tái sử dụng:**
   - Tự viết file `.agent/skills/eshop-api-test-generator/SKILL.md` (không copy từ repo mẫu để tuân thủ quy định chống sao chép ở Mục 17).
   - Quy định rõ trong `SKILL.md`:
     - Quy trình bắt buộc 5 bước tuần tự (không được bỏ qua bước nào hoặc gộp thành 1 lần sinh).
     - Định dạng cột output chuẩn phục vụ trực tiếp cho Bước Audit ở GĐ 3 (`TC_ID`, `Category`, `Technique`, `Precondition`, `Request`, `Expected_Status`, `Expected_Body_Schema`, `Side_Effect_Check`).
     - Yêu cầu lưu log prompt/output phục vụ `AI_Audit_Report.md`.
4. **Git Commit #2:** `feat(generator): design self-drawn diagram, pseudocode and reusable Agent Skill`

---

### Giai đoạn 2: Chiến lược Chọn 3 API & Đối chiếu Nhóm (30 phút)

Đề bài yêu cầu chọn **3 API** từ 3 Pool khác nhau (**Pool A, Pool B, Pool C**) và **không trùng bộ 3 API** với các thành viên trong nhóm (Kiên, Tú). Bộ 3 API đã chốt cho bài làm:

| Pool | API đã chốt | Phương án dự phòng | Lý do chiến lược (Dựa trên SRS & API Spec) |
| :--- | :--- | :--- | :--- |
| **Pool A** *(Auth, Profile, Products)* | **`POST /api/login`** *(FR-02)* | `PUT /api/users/me` *(FR-04)* | Có state **khóa tài khoản sau ≥3 lần sai liên tiếp**, kiểm tra SQLi (`SEC-05`), bảo mật dữ liệu trả về (`SEC-01`), thông báo lỗi không lộ nguyên nhân, độ trễ phản hồi. |
| **Pool B** *(Cart, Checkout, Coupon, Orders)* | **`POST /api/apply-coupon`** *(FR-09)* | `PUT /api/orders/:id/cancel` *(FR-10)* hoặc `POST /api/checkout` *(FR-08)* | Rất giàu **Domain Partitions & Boundary** theo 5 điều kiện `C1–C5` (`FR-09`), kiểm tra xác thực (`C4`, `SEC-02`), IDOR `user_id`, ngưỡng `>=` và công thức tính giảm giá `%` / `fixed`. |
| **Pool C** *(Web Admin)* | **`PUT /api/admin/orders/:id/status`** *(FR-18 & FR-10)* | `POST /api/products` *(FR-15)* | Bao trọn ma trận chuyển trạng thái 5×5 của **`FR-10`** (`delivered`/`canceled` là final states) + kiểm tra **`SEC-02, SEC-03`** (User thường dùng JWT hợp lệ gọi API Admin). |

- **Hành động:** Đối chiếu lại lần cuối với Kiên và Tú để đảm bảo không trùng bộ 3 API, ghi bảng lựa chọn vào `report/main_report.md`.
- **Git Commit #3:** `docs: document selected 3 APIs across Pool A, B, C and spec mapping`

---

### Giai đoạn 3: Thực Thi Pipeline 5 Bước Cho Từng API — Áp Dụng Agent Skill (5.0 giờ — ~1h40p / API)

> [!WARNING]
> **Nguyên tắc bắt buộc:** Tuyệt đối **KHÔNG** gọi Skill bằng 1 prompt chung chung kiểu *"Sinh hết 35 TC đi"*. Khi chạy Skill ở Bước 3.1, phải cho Skill thực thi **tuần tự từng chặng kỹ thuật** (Test Basis $\to$ Domain Partitions $\to$ State Transitions $\to$ Security $\to$ Schema) để bạn kiểm soát chất lượng từng bước, và **commit Git riêng cho từng bước** của từng API.

Thực hiện vòng lặp 5 bước dưới đây lần lượt cho **API 1 (Pool A)** $\to$ **API 2 (Pool B)** $\to$ **API 3 (Pool C)**:

#### Bước 3.1: Generate with AI bằng Agent Skill đã thiết kế ở GĐ 1 (Target: ≥ 35 TC / API)
Kích hoạt `.agent/skills/eshop-api-test-generator/SKILL.md` kèm đoạn trích [api_specification.md](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/specs/api_specification.md) và [system_requirements_specification.md](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/specs/system_requirements_specification.md) của API tương ứng, chạy tuần tự qua các bước có CHECKPOINT của Skill:
1. **Stage 1 (Test Basis Analysis):** Skill trích xuất toàn bộ Input parameters (headers, path, query, body), kiểu dữ liệu, ràng buộc nghiệp vụ, preconditions và Response schema dự kiến.
2. **Stage 2 (Domain Partitions – EP & BVA):** Skill lập bảng Phân vùng tương đương (Valid/Invalid) và Giá trị biên cho từng trường (rỗng, null, sai kiểu, vượt độ dài 255, âm/0/dương, sai format email/phone...) rồi sinh ~12–15 TC.
3. **Stage 3 (State Transitions & Side-effects):** Skill dựng bảng chuyển trạng thái (Valid/Invalid transitions theo `FR-10`, hoặc trạng thái giỏ hàng/khóa tài khoản) và sinh ~8–10 TC kèm cách kiểm chứng side-effect.
4. **Stage 4 (Security – `SEC-01..07` & OWASP API Top 10):** Skill sinh ~8–10 TC bảo mật: không có Token, Token sai/hết hạn (`SEC-02`), Token của User thường gọi quyền Admin (`SEC-03`), BOLA/IDOR truy cập `:id` của người khác, Mass Assignment (`SEC-06`), SQL Injection/XSS payload (`SEC-04`, `SEC-05`), kiểm tra không lộ Stack Trace ở lỗi 500.
5. **Stage 5 (Contract & Schema Validation):** Skill định nghĩa JSON Schema chuẩn và sinh ~4–5 TC kiểm tra cấu trúc dữ liệu, kiểu trường, header `Content-Type: application/json`, không rò rỉ trường nhạy cảm (`password`), và độ trễ `responseTime < 2000ms`.
- *Lưu toàn bộ prompt gọi Skill + raw output vào `ai-audit/`, lưu danh sách TC thô do Skill xuất ra.*
- **Git Commit (mỗi API):** `feat(api-X): step 1 - generate raw test cases using Agent Skill step-by-step`

#### Bước 3.2: Human Review & Audit (Phân tích G9.3)
- Duyệt từng TC do Skill sinh ra, đối chiếu khắt khe với SRS, API Spec và hành vi HTTP chuẩn.
- Gán nhãn từng TC vào cột `Audit_Status` trong bảng Excel và Markdown:
  - `VALID`: Đúng đầu vào, đúng precondition, đúng HTTP status code và assertion đầy đủ.
  - `INVALID`: Skill/AI bịa đặt endpoint/trường không tồn tại (hallucination), kỳ vọng sai mã HTTP (ví dụ nhầm `401` với `403`), hoặc vi phạm logic SRS.
  - `INCOMPLETE`: Thiếu bước setup dữ liệu (chưa tạo đơn đã đòi hủy), chỉ assert `status == 200` mà quên kiểm tra body/side-effect/schema.
- Viết cột `Audit_Reasoning` giải thích lý do và chỉnh sửa lại toàn bộ các ca `INVALID` / `INCOMPLETE` thành bản chuẩn hóa. *(Ghi chú lại những điểm yếu của Skill để cải tiến ở GĐ 6 và viết AI Critique).*
- **Git Commit (mỗi API):** `audit(api-X): step 2 - human review, label and refine AI test cases`

#### Bước 3.3: Extend – Tự bổ sung ≥ 5 Test Cases nâng cao (Phối hợp G9.4)
- Thiết kế thêm **ít nhất 5 TC/API** mà AI/Skill đã bỏ sót. Các góc khuất chất lượng cao nên khai thác trên EShop:
  - **Cross-user BOLA / IDOR tinh vi:** User B xem/hủy đơn hàng vừa tạo của User A; gửi `user_id` của người khác trong body.
  - **Business Logic Manipulation:** Sửa `total_amount: 1` hoặc số âm khi Checkout (`FR-08`); gửi `role: "admin"` kèm trong body `PUT /api/users/me` (`SEC-06`).
  - **State Transition kép / Idempotency:** Gửi 2 request hủy đơn hoặc checkout liên tiếp (double-submit), hoặc chuyển ngược từ `delivered` $\to$ `pending`, hoặc User tự hủy đơn đang `shipping`.
  - **Time-based / Lockout Boundary:** Đăng nhập sai đúng 2 lần $\to$ đăng nhập đúng lần 3 (kiểm tra reset bộ đếm), hoặc đăng nhập sai 3 lần $\to$ thử đăng nhập ĐÚNG mật khẩu ngay ở giây thứ 10 (phải vẫn bị từ chối vì đang khóa 30s).
  - **Error Handling & Protocol Edge Cases:** Gửi JSON sai cú pháp (malformed JSON), sai `Content-Type: text/plain`, số nguyên cực lớn (`Number.MAX_SAFE_INTEGER + 1`), kiểm tra server không trả về SQLite stack trace.
- Giải thích rõ nguyên nhân AI/Skill bỏ sót cho từng ca (do cấu trúc prompt trong Skill, giới hạn ngữ cảnh đơn endpoint của LLM, thiên lệch happy-path, hay thiếu hiểu biết về trạng thái liên chuỗi).
- **Git Commit (mỗi API):** `feat(api-X): step 3 - extend suite with 5+ human-designed edge/security cases`

#### Bước 3.4: Execute với Postman & Newman
- Đưa toàn bộ ≥ 40 TC/API (≥35 AI đã sửa + ≥5 tự thêm) vào Postman Collection, chia folder rõ ràng.
- Viết **Test Scripts (Post-response)** theo đúng Anatomy trong bài giảng:
  1. HTTP Status Code (`pm.response.to.have.status(...)`)
  2. Body Values (`pm.expect(jsonData.field).to.eql(...)`)
  3. JSON Schema (`pm.response.to.have.jsonSchema(schema)`)
  4. Headers (`Content-Type`) & Latency (`pm.expect(pm.response.responseTime).to.be.below(2000)`)
  5. Side-effects (dùng request kế tiếp hoặc `pm.sendRequest` xác nhận dữ liệu trong hệ thống thực sự đổi/không đổi).
- Chạy thử nghiệm bằng Newman CLI với reporter `newman-reporter-htmlextra` kết nối vào `http://localhost:3000`.
- **Git Commit (mỗi API):** `test(api-X): step 4 - implement Postman scripts and execute Newman report`

#### Bước 3.5: Bug Reporting (Markdown + GitHub Issues)
- Mọi ca kiểm thử **FAIL** do hệ thống EShop làm sai so với SRS (không phải do viết sai test):
  - Ghi nhận chi tiết vào `report/bug_report.md` (Bug ID, Title, Endpoint, Severity, Preconditions, Request cURL/JSON, Expected per SRS, Actual Response, cho biết bug này do TC của AI/Skill hay TC tự Extend phát hiện).
  - Tạo **Issue thật trên trang GitHub Issues** của repo nhóm `https://github.com/faker26052005-lgtm/SUT-EShop/issues`, đính kèm ảnh chụp request/response làm bằng chứng.
  - Chụp ảnh màn hình danh sách Issues và chi tiết từng Issue lưu vào `report/images/issues/`.
- **Git Commit (mỗi API):** `docs(api-X): step 5 - log discovered defects and GitHub issue screenshots`

---

### Giai đoạn 4: Khai Thác Tối Đa Tính Năng Postman & Bằng Chứng Anti-Cheat (1.0 giờ)

Đảm bảo bao phủ rộng các tính năng của Postman theo yêu cầu kỹ thuật chung và thu thập bằng chứng bắt buộc:

1. **Pre-request Script bắt buộc cho `X-Student-Id` (Anti-AI-Cheat #1):**
   - Tại cấp **Collection Pre-request Script**, cấu hình tự động gắn header cho **mọi** request:
     ```javascript
     const studentId = pm.environment.get("student_id") || "23120138";
     pm.request.headers.add({ key: "X-Student-Id", value: studentId });
     console.log(`[Anti-Cheat] Request to ${pm.request.url} | X-Student-Id: ${studentId}`);
     ```
   - Mở **Postman Console**, chạy các request, mở rộng chi tiết Request Headers cho thấy dòng `X-Student-Id: 23120138` cùng dòng `console.log`, **chụp ảnh màn hình sắc nét** lưu vào báo cáo.
2. **Danh sách tính năng Postman cần triển khai và chụp minh chứng:**
   - **Workspaces & Collections/Folders:** Tổ chức theo cấu trúc API 1 / API 2 / API 3 và nhóm kỹ thuật.
   - **Environments & Variables (Collection/Environment/Dynamic):** Lưu `base_url` (`http://localhost:3000`), `student_id`, tự động trích xuất `user_token`, `admin_token`, `created_order_id` bằng script.
   - **Data-Driven Testing (Collection Runner + CSV/JSON file):** Gom nhóm các ca Domain Partitions (ví dụ 15 bộ dữ liệu input validation) vào file `postman/data/api1_partitions.csv`, chạy qua Collection Runner và Newman (`-d`).
   - **JSON Schema Validation (Ajv / `tv4`):** Kiểm chứng hợp đồng cấu trúc dữ liệu.
   - **Mock Server:** Tạo 1 Postman Mock Server từ Collection/Example để mô phỏng phản hồi chuẩn theo đặc tả (phục vụ kiểm thử contract khi tách rời backend), chụp ảnh URL và kết quả gọi Mock.
   - **Monitor:** Thiết lập 1 Postman Monitor định kỳ kiểm tra health/contract trên Mock hoặc môi trường public, chụp màn hình biểu đồ Monitor run.
3. *(Tùy chọn cộng điểm)* Chuyển đổi phần đặc tả của 3 API sang chuẩn **OpenAPI 3.0 (`specs/openapi.yaml`)**; nếu nhờ AI chuyển đổi thì thực hiện thêm bảng Audit cho file OpenAPI này.
4. **Git Commit:** `feat(postman): add data-driven files, mock/monitor configs and X-Student-Id evidence`

---

### Giai đoạn 5: Tích Hợp CI/CD Trên GitHub Actions (1.0 giờ)

Xây dựng pipeline tự động hóa hoàn toàn và tạo đủ **2 sample commits** theo đúng đề bài:

1. **Thiết kế `.github/workflows/hw06-newman-ci.yml` (tại root repo `SUT-EShop`):**
   - Trigger khi `push` hoặc `pull_request` (cẩn thận tránh xung đột nếu repo nhóm đã có workflow khác).
   - Steps:
     1. Checkout repository.
     2. Setup Node.js (v18/v20), cài đặt dependencies cho `backend/` (`npm ci`).
     3. Khởi động EShop Backend ở chế độ background (`node backend/server.js &`) và đợi port `3000` sẵn sàng (`npx wait-on http://localhost:3000/api/products`).
     4. Cài đặt `newman` và `newman-reporter-htmlextra`.
     5. Thực thi Newman chạy Collection + Environment (`localhost:3000`) + Data files trong `deliverables/04-exercises/quoc-ky/hw_06/postman/`.
     6. Upload file báo cáo HTML lên **GitHub Actions Artifacts** (`if: always()`).
2. **Tạo 2 kịch bản Pipeline Runs bắt buộc:**
   - *Lưu ý thực tế:* Vì SUT EShop có sẵn các lỗi cố ý (bugs), nếu giữ nguyên assertion theo SRS thì Newman sẽ báo fail ở các ca bắt được bug. Để vừa giữ được bộ test chuẩn bắt bug, vừa minh họa đúng 2 lần chạy CI theo yêu cầu đề bài:
     - **Run 1 – All Passing Commit:** Chạy bộ Regression/Contract hoặc cấu hình environment/collection kiểm chứng hành vi hiện hành ổn định sao cho **100% assertions trong pipeline PASS** (màu xanh lá). Lưu lại Commit URL, Actions Run URL và chụp màn hình.
     - **Run 2 – One Failing Test Case Commit:** Tạo commit tiếp theo kích hoạt/thêm đúng **1 test case bị FAIL** (màu đỏ, ví dụ bật assertion bắt lỗi bảo mật hoặc breaking contract). Lưu lại Commit URL, Actions Run URL và chụp màn hình chi tiết dòng lỗi trong log CI.
3. **Viết `report/cicd_report.md`:** Mô tả sơ đồ workflow, giải thích cấu hình YAML, đính kèm link trực tiếp và ảnh chụp của cả 2 lần chạy.
4. **Git Commits (×2):**
   - `ci: add GitHub Actions Newman pipeline (sample run 1 - all tests passing)`
   - `test(ci): enable strict defect assertion to demonstrate failing pipeline (sample run 2 - 1 failure)`

---

### Giai đoạn 6: Tinh Chỉnh Skill, Quay Video Demo & Tổng Hợp Hồ Sơ AI / Báo Cáo (45 phút)

1. **Tinh chỉnh Skill & Quay Video Demo (G9.5):**
   - Cập nhật lại `SKILL.md`, sơ đồ kiến trúc và pseudocode (nếu sau quá trình Audit ở GĐ 3 bạn phát hiện điểm cần cải thiện, ví dụ bổ sung rule ép kiểm tra BOLA/Idempotency).
   - Quay 1 video ngắn (3–5 phút) trình diễn **Agent Skill thực tế đọc đặc tả của 1 API và tự động sinh bộ test chuẩn hóa**, upload lên YouTube (Unlisted/Public) và gắn link vào `README.md` và `report/main_report.md`.
2. **Hoàn thiện `testcases/HW06_TestCases_23120138.xlsx`:**
   - Gồm 1 sheet **Summary** (thống kê theo từng API: số TC AI/Skill sinh, VALID/INVALID/INCOMPLETE, số TC tự Extend, Executed, Passed, Failed, số Bug) + 3 sheets chi tiết cho **API 1, API 2, API 3**.
3. **Viết `ai-audit/AI_Critique.md` (Bắt buộc đúng khoảng 200–300 từ):**
   - Kiểm đếm chính xác số từ (`wc -w` phải nằm trong khoảng `200–300` từ).
   - Trả lời trực diện 3 câu hỏi: (1) AI/Skill đã sai, thiên lệch hay bỏ sót cụ thể ở đâu trong 3 API của bạn? (2) Nguyên nhân kỹ thuật khiến LLM mắc lỗi đó là gì? (3) Nguyên tắc cốt lõi bạn rút ra khi cộng tác với AI là gì?
4. **Kiểm tra đầy đủ `ai-audit/AI_Audit_Report.md`:**
   - Tổng hợp/đồng bộ toàn bộ bản ghi từ **skill `hw-ai-audit`** vào `ai-audit/AI_Audit_Report.md`, đảm bảo có khai báo *"I use AI tools for the following tasks,"*, danh sách toàn bộ công cụ đã dùng (Antigravity/AI Model, Postman, Newman, GitHub Actions...) và nhật ký đầy đủ mọi tương tác (Tool, Timestamp, Prompt, Output).
5. **Hoàn thiện `report/main_report.md` & `README.md`:**
   - Trong `README.md`: Đặt bảng **Self-Assessment** (tự chấm điểm từng tiêu chí trên thang 100) + bảng **Test Summary Report** + link tới Public GitHub Repo và video YouTube.
6. **Git Commit:** `docs: refine Agent Skill, add demo link, Excel test matrix, reports and AI audit`

---

### Giai đoạn 7: Xuất PDF, Trích Xuất Git Log & Kiểm Tra Chống 0 Điểm (30 phút)

1. **Xuất Git Commit Log ra file văn bản:**
   - Chạy lệnh `git log --stat --pretty=fuller > git-log.txt` (hoặc `--oneline --graph` kèm chi tiết ngày giờ, tác giả) sau khi đã hoàn tất các commit chính, và cập nhật vào gói nộp.
2. **Chuyển đổi các báo cáo bắt buộc sang PDF:**
   - Đề bài yêu cầu nộp **cả bản Markdown lẫn bản PDF** cho:
     - `Main Report` (`.md` + `.pdf`)
     - `AI Critique` & `AI Audit Report` (`.md` + `.pdf`)
3. **Rà soát bảng kiểm Anti-Cheat & Anti-Zero-Grade lần cuối:**
   - [ ] Ảnh chụp Postman Console có rõ header `X-Student-Id: 23120138`?
   - [ ] File Newman HTML report có hiển thị đúng hostname `localhost:3000` / `127.0.0.1:3000` thực tế, khớp số lượng TC trong Excel?
   - [ ] Sơ đồ Test Generator chắc chắn là bản tự thiết kế, không phải ảnh do AI vẽ tự động?
   - [ ] Mỗi API đủ ≥ 35 TC từ AI/Skill + ≥ 5 TC tự thêm?
   - [ ] AI Critique nằm đúng trong biên **200 – 300 từ**?
   - [ ] GitHub Repository đang để chế độ **Public** và mở được trang **Issues** có ảnh chụp bug?
   - [ ] Đủ tất cả 12 đầu mục file trong thư mục nén?
4. **Đóng gói chuẩn quy ước tên file:**
   - Nén thành `23120138_HW06_AI_API_<SelfAssessedGrade>.zip` (ví dụ: `23120138_HW06_AI_API_095.zip`) và nộp lên Moodle trước hạn.
   - Ghi chú tóm tắt 5 ý chính (3 API đã chọn, lỗi nghiêm trọng nhất tìm được, lý do AI/Skill sót lỗi, cấu hình CI/CD, kiến trúc Generator/Skill) để sẵn sàng cho **5–7 phút vấn đáp (Oral Defense)**.

---

## Cấu Hình Đã Chốt

| Thông số | Giá trị đã chốt |
| :--- | :--- |
| **Mã số sinh viên (`StudentID`)** | `23120138` |
| **Repo GitHub Public (Nhóm)** | `https://github.com/faker26052005-lgtm/SUT-EShop` (`deliverables/04-exercises/quoc-ky/hw_06/`) |
| **AI Audit Logging** | `hw-ai-audit` skill + `ai-audit/AI_Audit_Report.md` |
| **Compliance Rules** | `deliverables/04-exercises/quoc-ky/hw_06/GEMINI.md` |
| **API 1 (Pool A)** | `POST /api/login` (`FR-02`) |
| **API 2 (Pool B)** | `POST /api/apply-coupon` (`FR-09`) |
| **API 3 (Pool C)** | `PUT /api/admin/orders/:id/status` (`FR-18`, `FR-10`, `FR-12`) |
| **Công cụ thực thi & báo cáo** | **Postman + Newman** (`newman-reporter-htmlextra`) |
