# Kịch Bản Thuyết Minh & Thao Tác Video Demo Agent Skill
# (Agent Skill: `performance-testing-coach`)

> **Môn học:** Kiểm thử Phần mềm (CS423 / CSC13003) – FIT@HCMUS  
> **Sinh viên thực hiện:** Nguyễn Quốc Kỳ – **MSSV:** 23120138 – **Lớp:** 23CLC02  
> **Skill áp dụng:** [`.agents/skills/performance-testing-coach/`](.agents/skills/performance-testing-coach/README.md)  
> **Link Video YouTube (Unlisted):** [https://www.youtube.com/watch?v=V3zvWtElmCA](https://www.youtube.com/watch?v=V3zvWtElmCA)  
> **Thời lượng video dự kiến:** 6–8 phút | **Hình thức:** YouTube Unlisted  
> **Mục tiêu video:** Trình diễn toàn diện kiến trúc và quy trình làm việc (Workflow) của Agent Skill `performance-testing-coach`, cách thức vận hành tuần tự qua trọn vẹn 10 Phase và kịch bản thuyết minh chi tiết đối soát trực tiếp từ lịch sử commit thật của sinh viên theo cấu trúc:  
> *Mục đích $\rightarrow$ AI làm gì $\rightarrow$ Reviewer review gì $\rightarrow$ Tôi đã thực hiện review thực tế những gì ở phase này dựa trên lịch sử commit (Vấn đề ban đầu, Nội dung chỉnh sửa, Kết quả) $\rightarrow$ Kết thúc phase thu được những gì*.

---

## PHẦN I: TỔNG QUAN VỀ AGENT SKILL & WORKFLOW

### 1. Giới thiệu Triết lý & Cấu trúc của Skill
* **Tên Skill:** `performance-testing-coach` (Đặt tại thư mục [`.agents/skills/performance-testing-coach/`](.agents/skills/performance-testing-coach/README.md))
* **Vai trò Kỹ thuật:** Cố vấn Kiểm thử Hiệu năng AI & Chốt chặn Chất lượng Tự động (AI Performance Testing Coach & Automated Quality Gatekeeper).
* **Triết lý Nền tảng:** **AI-First có Kiểm soát Chặt chẽ của Con người (Human-in-the-loop) & Chống Bịa đặt Tuyệt đối (Zero Hallucination with Ground Truth)**. 
  - Mô hình AI (Gemini / LLMs) chỉ đóng vai trò trợ lý đề xuất, dự thảo kịch bản và phân tích sơ bộ.
  - Sinh viên giữ vai trò Trưởng nhóm Kiểm thử (Test Lead / Reviewer), trực tiếp phản biện toán học, kiểm toán mã nguồn SUT, rà soát log thô và chịu trách nhiệm 100% cho mọi kết quả kỹ thuật.
* **Cơ chế Chốt chặn Độc quyền (Reviewer Gatekeeper Protocol – 5 Quy tắc vi mô tại `GEMINI.md`):**
  1. *Phê duyệt Đề cương Tạo tác trước khi Tạo file (Pre-Artifact Outline Approval):* AI bắt buộc phải trình bày Dàn ý (Outline) hoặc nội dung dự kiến cho Reviewer duyệt trước khi ghi đè hoặc tạo mới bất kỳ file nào.
  2. *Kiểm duyệt Commit Git trước khi Thực hiện (Pre-Commit Review Protocol):* Liệt kê danh sách file stage (`git status`), đề xuất commit message chuẩn Conventional Commits ($\le 72$ ký tự) và chỉ chạy lệnh sau khi Reviewer phê duyệt.
  3. *Phê duyệt Lệnh Thực thi Hệ thống (Pre-Execution Approval):* Trình câu lệnh CLI chính xác và giải thích mục đích trước khi thực thi lệnh làm thay đổi trạng thái hệ thống.
  4. *Quyền Phản biện & Bắt buộc Dẫn chứng (Critical Disagreement & Citation):* Mọi chất vấn và sửa đổi của Reviewer đều phải dẫn chứng cụ thể từ slide bài giảng CSC13003, giáo trình ISTQB, RFC hoặc mã nguồn SUT.
  5. *Nghiệm thu Chốt Cổng Phase (Strict Phase Gate Sign-off):* Cấm AI tự ý nhảy cóc sang phase mới; kết thúc mỗi phase phải dừng lại báo cáo và chờ lệnh nghiệm thu chốt cổng.
* **Hệ sinh thái 7 Công cụ Python Tự động hóa trong `.agents/skills/performance-testing-coach/scripts/`:**
  - `manage_sut_db.py`: Quản trị CSDL SQLite, seed 200 users, xuất 3 file CSV, mở khóa tài khoản tự động.
  - `validate_jmx.py`: Linter tĩnh kiểm định 12 quy tắc bắt buộc của JMeter Test Plan (Naming, Timers, Assertions, CSV config, JWT token extractor).
  - `jtl_stats.py`: Trích xuất số liệu Ground Truth từ log thô `.jtl` (Percentiles, Latency, Throughput, Error Rate, Sliding Windows 60s/70s).
  - `jtl_compare.py`: Công cụ đối soát tự động giữa tuyên bố của AI (`claims.json`) với Ground Truth log thô (`ground_truth.json`).
  - `audit_log.py`: Tự động hóa ghi nhận nhật ký kiểm toán AI Audit 5 phần theo chuẩn FIT@HCMUS.
  - `monitor_resources.py`: Giám sát chuỗi thời gian liên tục mức chiếm dụng CPU/RAM (RSS) của tiến trình Node.js mỗi 2 giây.
  - `package_check.py`: Quét tự động 27 tiêu chuẩn hồ sơ nộp bài, kiểm tra tính toàn vẹn trước khi đóng gói nộp bài.
* **Cẩm nang Tham khảo (`references/`) & Mẫu Chuẩn hóa (`templates/`):**
  - Chứa cẩm nang quy trình 7 bước (`workflow-7-steps.md`), tính toán định luật Little (`scenario-parameters.md`), cơ chế khóa tài khoản (`lockout-handling.md`), bộ thuật ngữ hiệu năng (`metrics-glossary.md`), cẩm nang phân loại tối ưu (`optimization-triage.md`), và danh mục lỗi AI hay mắc (`ai-common-mistakes.md`).
  - Các mẫu prompt chuẩn hóa từ P0 đến P8 và mẫu báo cáo kỹ thuật.

---

### 2. Sơ đồ Luồng Hoạt động (Workflow Flowchart)
```mermaid
flowchart TD
    subgraph STAGE1 ["Giai đoạn 1: Khảo sát & Thiết kế Kịch bản"]
        P0["Phase 0: Intake, Khảo sát Môi trường & Khởi tạo CSV<br/>(manage_sut_db.py seed 200 users)"]
        P1["Phase 1: Thiết kế Kịch bản Tải với AI<br/>(Little's Law N=X*R & 3 Listeners)"]
        P2["Phase 2: Sinh Kịch bản Kiểm thử JMX (AI Draft)<br/>(Templates XML & Safety Gate)"]
        P0 --> P1 --> P2
    end

    subgraph STAGE2 ["Giai đoạn 2: Kiểm định Tĩnh & Kiểm thử Khói"]
        P3["Phase 3: Rà soát Kỹ thuật, Bắt lỗi IfController & Chạy Khói 1 VU<br/>(validate_jmx.py & smoke_test_1vu.jmx)"]
        P2 --> P3
    end

    subgraph STAGE3 ["Giai đoạn 3: Thực thi Kiểm thử Tải & Ngâm Ngưỡng Bền"]
        P4["Phase 4: Chạy Load/Stress/Spike CLI Non-GUI<br/>(monitor_resources.py & Ảnh kép htop)"]
        P5["Phase 5: Kiểm thử Ngâm Endurance Test 11 Phút<br/>(Max Stable RPS, Memory Ceiling, Rò rỉ RAM)"]
        P3 --> P4 --> P5
    end

    subgraph STAGE4 ["Giai đoạn 4: Kiểm toán AI, Săn Lỗi & Báo Cáo Lỗi SUT"]
        P6["Phase 6: AI Analysis & Misinterpretation Hunt (Task 2)<br/>(jtl_stats.py vs jtl_compare.py đối soát claims)"]
        P7["Phase 7: Thẩm định Tối ưu & Báo Bug SUT (Task 2 Triage)<br/>(Feasible vs Hallucinated, Issues #189, #190)"]
        P5 --> P6 --> P7
    end

    subgraph STAGE5 ["Giai đoạn 5: Đề xuất CI/CD & Đóng gói Hồ sơ"]
        P8["Phase 8: Continuous Perf Testing Proposal (Task 3)<br/>(CI/CD Mermaid FSM, Dual-Baseline & Trade-offs)"]
        P9["Phase 9: Đóng gói, Video Demo & Kiểm tra Nộp bài<br/>(AI Critique 257 từ & package_check.py ĐẠT 27/27)"]
        P7 --> P8 --> P9
    end
```

---

## PHẦN II: CHI TIẾT 10 PHASES – NHẬT KÝ REVIEW THỰC TẾ DỰA TRÊN COMMIT HISTORY

---

### 📌 Phase 0: Intake, Khảo sát Môi trường & Khởi tạo Dữ liệu Data-driven

* **1. Mục đích (Objective):**  
  Khảo sát môi trường thực thi của backend SUT EShop (cổng 3000), cấu hình phần cứng máy trạm, thiết lập cây thư mục chuẩn và khởi tạo bộ dữ liệu thử nghiệm độc lập qua 3 file CSV (`users.csv`, `products.csv`, `checkout.csv`) để loại trừ triệt để nguy cơ khóa tài khoản dây chuyền (*Cascade Account Lockout*).
* **2. AI làm gì (AI Actions / Proposed Outputs):**  
  AI đề xuất khởi tạo cấu trúc 10 thư mục con, cung cấp script `manage_sut_db.py`, ghi nhận cấu hình phần cứng sơ bộ là RAM 16GB, và đề xuất dùng chung 1 tài khoản mặc định `test@eshop.com` cho toàn bộ các Virtual Users trong kịch bản E2E.
* **3. Reviewer review gì (Review Criteria & Checklist):**  
  - Tiêu chuẩn phần cứng và định danh Anti-Cheat: Hostname máy trạm bắt buộc phải khớp với các bài nộp HW02 và HW04 (`quocky-linux`).
  - Phân biệt chuẩn xác giữa Total RAM vật lý và Available RAM thực tế theo lệnh `free -h`.
  - Kiểm tra mã nguồn cơ chế bảo mật của SUT: `server.js` (dòng 54) và `database.js` về cơ chế khóa tài khoản khi đăng nhập thất bại.
  - Kiểm tra tính toàn vẹn của tệp dữ liệu CSV: Số lượng dòng tài khoản độc lập, định dạng mã hóa UTF-8, dấu phân cách phẩy.
* **4. Tôi đã thực hiện review thực tế những gì ở phase này dựa trên lịch sử commit (Real Human Review):**  
  - *Vấn đề ban đầu (Initial Problem / AI Hallucination):*  
    Trong commit `8b0da73` và nhật ký kiểm toán Artifact #5, #7, em phát hiện AI mắc 2 sai lầm nghiêm trọng: (1) AI đọc nhầm Total RAM (14.75 GB) thành bộ nhớ khả dụng, bỏ qua việc Available RAM thực tế chỉ còn 4.4 GB do máy đang chạy hệ điều hành Ubuntu và các tiến trình nền; (2) AI đề xuất dùng chung 1 tài khoản `test@eshop.com`. Tuy nhiên, khi kiểm tra mã nguồn `backend/server.js`, em phát hiện SUT có cơ chế khóa tài khoản 180 giây khi đăng nhập sai. Nếu để nhiều luồng dùng chung 1 tài khoản, các luồng sẽ gây khóa dây chuyền (HTTP 403) và làm nghẽn khóa ghi SQLite trên cùng một dòng `users`.
  - *Nội dung tôi chỉnh sửa (Action Taken / Refinement):*  
    - Trực tiếp chạy lệnh `free -h` và `fastfetch`, chụp ảnh minh chứng `evidence/hardware-spec.png` xác nhận hostname `quocky-linux`, khống chế dung lượng JVM của JMeter không vượt quá 4 GB để bảo đảm tính ổn định.
    - Chạy script `manage_sut_db.py seed --users 200` để nạp 200 tài khoản người dùng độc lập mới (`loaduser_001@eshop.com` đến `loaduser_200@eshop.com`, mật khẩu `Test1234!`) vào `database.sqlite`.
    - Xuất dữ liệu ra 3 file CSV chuẩn trong `data/`, cấu hình cấp phát độc lập `Recycle on EOF = False`.
    - Soạn thảo và ban hành cẩm nang `GEMINI.md` thiết lập 5 quy tắc vi mô của Reviewer Gatekeeper Protocol (commit `8b0da73`).
  - *Kết quả là gì (Outcome / Impact):*  
    Hệ thống CSDL có sẵn 201 user hợp lệ, môi trường kiểm thử được cô lập sạch sẽ, triệt tiêu 100% nguy cơ xảy ra lỗi khóa tài khoản giả tạo trong suốt quá trình chạy tải.
* **5. Kết thúc phase thu được những gì (Deliverables & Gate Sign-off):**  
  - 3 file CSV trong `data/` (`users.csv` 201 dòng, `products.csv` 5 dòng, `checkout.csv` 20 dòng).
  - Ảnh minh chứng phần cứng: `evidence/hardware-spec.png` (khớp hostname `quocky-linux`).
  - Cẩm nang chỉ đạo dự án: `GEMINI.md`.
  - Nghiệm thu Chốt Cổng Phase 0 qua Commit: `1ac9a80` (`chore(hw05): complete phase 0 environment setup and test datasets`) và `8b0da73` (`docs(guidelines): enforce strict reviewer gatekeeper rules and pre-commit protocols`).

---

### 📌 Phase 1: Thiết kế Kịch bản Tải với AI (Little's Law & Ma trận SLA)

* **1. Mục đích (Objective):**  
  Ứng dụng Định luật Little ($N = X \times R$) để mô hình hóa tải người dùng đóng (Closed Workload), thiết kế ma trận thông số kiểm thử cho 3 kịch bản cốt lõi (Load, Stress, Spike), phân bổ 3 loại Listener độc quyền không trùng lặp và xác lập hệ thống tiêu chuẩn đánh giá SLA đa tầng.
* **2. AI làm gì (AI Actions / Proposed Outputs):**  
  AI cung cấp ma trận tham số ban đầu: Load Test 30 VUs, Stress Test tăng dần đến 200 VUs, Spike Test bùng phát 200 VUs trong 10s. Tuy nhiên, AI đề xuất ramp-up của Load Test chỉ có 2 giây, tính thông lượng bằng cách chia cào bằng tổng số request cho 5, sử dụng Gaussian Timer ngẫu nhiên có độ lệch lớn và đưa ra các tiêu chí đánh giá định tính chung chung (Artifact #8, #9, #10, #18).
* **3. Reviewer review gì (Review Criteria & Checklist):**  
  - Kiểm toán tính toán Định luật Little: $N = X_{\text{E2E}} \times (T_{\text{service}} + T_{\text{think}})$.
  - Phân định rạch ròi giữa Request Throughput ($X_{\text{req}}$ req/s) và E2E Iteration Throughput ($X_{\text{E2E}}$ it/s) theo chuẩn ISTQB.
  - Rà soát thời gian ramp-up: Đảm bảo thời gian tăng tải đủ dài để Event Loop của Node.js cấp phát socket mà không gây sốc server ảo.
  - Kiểm tra tính phân bổ độc lập của 3 Listeners: Tuân thủ nghiêm ngặt quy chế Task 1 của đề bài HW05.
* **4. Tôi đã thực hiện review thực tế những gì ở phase này dựa trên lịch sử commit (Real Human Review):**  
  - *Vấn đề ban đầu (Initial Problem / AI Hallucination):*  
    Trong commit `c3d0029` và nhật ký kiểm toán Artifact #8, #9, #10, #18, #19, em đã trực tiếp chất vấn và đánh giá `INVALID` các đề xuất của AI:  
    (1) AI mắc lỗi cào bằng khái niệm Throughput: AI chia tổng số request cho 5 để tính số chu trình E2E hoàn tất. Em chỉ ra rằng nếu một chu trình bị đứt gãy ở bước $k < 5$ (do lỗi mạng hoặc thiếu token), việc chia cào bằng sẽ làm sai lệch nghiêm trọng số liệu giao dịch;  
    (2) AI đề xuất ramp-up 2s cho 30 VUs là phi thực tế, vi phạm nguyên tắc mô phỏng người dùng thật;  
    (3) AI nhầm lẫn mọi mã HTTP 4xx đều là lỗi hiệu năng;  
    (4) AI sử dụng Gaussian Timer khiến ~31.7% mẫu rơi ra ngoài dải thời gian mong muốn 1.5s–2.5s.
  - *Nội dung tôi chỉnh sửa (Action Taken / Refinement):*  
    - Bắt buộc phân định toán học: $X_{\text{req}} = 5 \times X_{\text{E2E}}$, quy định dùng Transaction Controller (`Generate parent sample = true`) để đo lường giao dịch toàn trình.
    - Nâng thời gian ramp-up của Load Test lên 60 giây (mỗi 2 giây kích hoạt 1 VU); thiết kế Stress Test theo mô hình 5 bậc thang lũy tiến dứt khoát (20 $\rightarrow$ 50 $\rightarrow$ 100 $\rightarrow$ 150 $\rightarrow$ 200 VUs) với Startup Delays (0s, 70s, 140s, 210s, 280s) để bắt chính xác Điểm gãy.
    - Thay thế Gaussian Timer bằng **Uniform Random Timer** (Constant Delay = 1500 ms, Deviation = 1000 ms) để bảo đảm 100% mẫu think-time rơi trọn vẹn trong khoảng 1.5s–2.5s ($E[T_{\text{think}}] = 2.0\text{s}$).
    - Phân bổ 3 Listeners độc quyền: Load dùng **Summary Report**, Stress dùng **Aggregate Report**, Spike dùng **Response Time Graph**.
  - *Kết quả là gì (Outcome / Impact):*  
    Ma trận thông số đạt tính nhất quán toán học tuyệt đối: Với 30 VUs và think-time 8.0s/chu trình, thông lượng danh định được dự báo chính xác là **18.4 req/s** (HTTP) và **3.68 trans/s** (E2E).
* **5. Kết thúc phase thu được những gì (Deliverables & Gate Sign-off):**  
  - Bảng thiết kế tham số tải và tiêu chuẩn SLA đa tầng trong Mục 2 `docs/main-report.md`.
  - Nghiệm thu Chốt Cổng Phase 1 qua Commit: `c3d0029` (`docs(perf): finalize Phase 1 test design, Little's Law and SLA parameters`) và `b91978c`.

---

### 📌 Phase 2: Sinh Kịch bản Kiểm thử JMX (AI Draft Test Plans)

* **1. Mục đích (Objective):**  
  Hiện thực hóa ma trận thông số đã duyệt ở Phase 1 thành 3 tệp kịch bản kiểm thử định dạng XML chuẩn của Apache JMeter (`23120138_Load_20261114.jmx`, `Stress`, `Spike`).
* **2. AI làm gì (AI Actions / Proposed Outputs):**  
  AI sinh mã XML cho cả 3 kịch bản, cấu hình Thread Group, CSV Data Set Config đọc tài khoản, HTTP Request Defaults, Header Manager mang Bearer token, JSON PostProcessor trích xuất token, và Response Assertions. Tuy nhiên, AI tự ý chèn HTTP Cookie Manager và đặt Timer ở cấp root (Artifact #15, #16, #17, #20, #22).
* **3. Reviewer review gì (Review Criteria & Checklist):**  
  - Kiểm tra tính phi trạng thái của REST API: Xác minh SUT dùng Stateless JWT Header, cấm dùng HTTP Cookie Manager.
  - Kiểm tra cơ chế Scoping của Timer: Timer phải là Child Element của từng Sampler con, không được đặt ở cấp Root làm chậm tiến trình hệ thống.
  - Kiểm tra cấu hình CSV Data Set Config: `Ignore first line = True`, `Allow quoted data = True`, `Sharing mode = All threads`.
  - Rà soát cơ chế tương quan động (JWT Correlation) và cổng an toàn (Safety Gate) bọc quanh các sampler mua hàng.
* **4. Tôi đã thực hiện review thực tế những gì ở phase này dựa trên lịch sử commit (Real Human Review):**  
  - *Vấn đề ban đầu (Initial Problem / AI Hallucination):*  
    Trong commit `c0ddb48` và nhật ký kiểm toán Artifact #15, #17, #20, em đã kiểm tra cấu trúc XML và bắt được các lỗi sai nguyên lý của AI:  
    (1) AI chèn module `CookieManager` vào Test Plan. SUT EShop là kiến trúc REST API phi trạng thái thuần túy (Stateless JWT qua Header `Authorization: Bearer <token>` theo RFC 7519), việc đưa Cookie Manager vào là dư thừa và làm sai lệch hành vi của Virtual User;  
    (2) CSV Data Set Config của AI quên bật `Ignore first line = True`, khiến dòng đầu tiên gửi chuỗi `"email"` và `"password"` gây lỗi HTTP 401 giả tạo; quên bật `Allow quoted data = True` khiến trường địa chỉ có dấu phẩy bị cắt vụn;  
    (3) AI cấu hình Transaction Controller bật `Include duration of timer = true`, làm cộng dồn think-time vào response time của máy chủ.
  - *Nội dung tôi chỉnh sửa (Action Taken / Refinement):*  
    - Loại bỏ hoàn toàn `CookieManager` ra khỏi cây Test Plan.
    - Sửa đổi cấu hình `CSVDataSet`: Bật `Ignore first line = True`, `Allow quoted data = True`, `Recycle on EOF = False`, `Stop thread on EOF = True`.
    - Chuyển 4 Timers thành Child Elements của Sampler 2, 3, 4, 5 (không đặt Timer ở Sampler 1 Login).
    - Tắt tùy chọn `Include duration of timer` trong Transaction Controller để bảo đảm đo lường thời gian phản hồi máy chủ thuần túy.
    - Thiết kế Safety Gate bằng `IfController` bọc quanh `/api/cart` và `/api/checkout` để cô lập lỗi khi login thất bại.
  - *Kết quả là gì (Outcome / Impact):*  
    Bản XML JMX được chuẩn hóa đúng nguyên lý kỹ thuật, lưu nguyên vẹn vào `test-plans/` để chuẩn bị bước sang khâu kiểm thử khói.
* **5. Kết thúc phase thu được những gì (Deliverables & Gate Sign-off):**  
  - 3 tệp kịch bản kiểm thử ban đầu: `test-plans/23120138_Load_20261114.jmx`, `Stress`, `Spike`.
  - Nghiệm thu Chốt Cổng Phase 2 qua Commit: `c0ddb48` (`test(plan): generate AI drafts for Load, Stress and Spike JMX plans`).

---

### 📌 Phase 3: Rà soát Kỹ thuật, Bắt Lỗi Phản Tác dụng & Chạy Thử Khói (Smoke Test 1 VU)

* **1. Mục đích (Objective):**  
  Sử dụng công cụ kiểm định tĩnh `validate_jmx.py` và thực thi kịch bản kiểm thử khói hộp xám 1 Virtual User (`smoke_test_1vu.jmx`) để phát hiện các cạm bẫy ngầm trong file JMX trước khi gia tải nặng; đối soát bản ghi đơn hàng trực tiếp trong CSDL SQLite.
* **2. AI làm gì (AI Actions / Proposed Outputs):**  
  AI cung cấp script `validate_jmx.py` quét 12 quy tắc tĩnh, đề xuất kịch bản smoke test và tự tin khẳng định 100% kịch bản JMX đã hoàn toàn sẵn sàng chạy tải chính thức (Artifact #24, #26, #27, #28).
* **3. Reviewer review gì (Review Criteria & Checklist):**  
  - Phân tích độ bao phủ và điểm mù của static validator (phân biệt well-formed XML vs runtime semantic integrity).
  - Chạy smoke test 1 VU, phân tích số lượng sample trong file log thô `.jtl`.
  - Đối soát tính kiên cố ACID trong CSDL SQLite: Truy vấn bản ghi `orders` khớp với `orderId` sinh ra trong test run.
* **4. Tôi đã thực hiện review thực tế những gì ở phase này dựa trên lịch sử commit (Real Human Review):**  
  - *Vấn đề ban đầu (Initial Problem / AI Hallucination):*  
    Trong các commit `adffe9d`, `965da91`, `0745ac6`, và đặc biệt là commit bước ngoặt `225c417` (Artifact #28), em đã thực hiện kiểm thử hộp xám và phát hiện **Cạm bẫy Silent Skipping của IfController**:  
    Khi chạy thử Smoke Test 1 VU, tệp log JTL chỉ ghi nhận đúng 3 samples (`1. POST /api/login`, `2. GET /api/products`, `3. GET /api/products/:id`), hoàn toàn **biến mất Sampler 4 (Cart) và Sampler 5 (Checkout)** mà kết quả JMeter vẫn báo xanh (HTTP 200, 0% error)!  
    Nguyên nhân kỹ thuật: AI đã bật `useExpression = true` trong `IfController` nhưng điều kiện lại ghi trơ trọi `${token}`. Trong JMeter, điều kiện này bị engine evaluate thành null/false, khiến JMeter âm thầm bỏ qua Sampler 4 và 5 mà không hề báo lỗi đỏ! Đây là cạm bẫy 'pass giả tạo' (False Green) nguy hiểm nhất: nếu không có bước này, các bài test tải nặng sẽ chỉ login rồi dừng lại mà kết quả vẫn báo 0% lỗi giả mạo!
  - *Nội dung tôi chỉnh sửa (Action Taken / Refinement):*  
    - Trực tiếp sửa điều kiện IfController trong file JMX thành `"${token}" != ""` (hoặc tắt `useExpression`, dùng Groovy expression chuẩn).
    - Tạo tệp test riêng biệt `test-plans/smoke_test_1vu.jmx` (1 VU, 1 loop, scheduler = false) kế thừa đầy đủ 5 samplers, tích hợp `DebugSampler` và trích xuất `$.orderId`.
    - Chạy lại Smoke Test: Log ghi nhận đầy đủ 5/5 HTTP samples + 1 parent sample E2E.
    - Chạy lệnh SQL kiểm tra trực tiếp: `sqlite3 backend/database.sqlite "SELECT * FROM orders WHERE id = ..."` xác nhận bản ghi đơn hàng đã chèn thành công với đúng `orderId`.
  - *Kết quả là gì (Outcome / Impact):*  
    Lỗi chí mạng IfController được triệt tiêu 100%, bảo đảm khi gia tải nặng toàn bộ 5 bước nghiệp vụ đều được thực thi thực sự xuống CSDL.
* **5. Kết thúc phase thu được những gì (Deliverables & Gate Sign-off):**  
  - Kịch bản chuẩn hóa `test-plans/smoke_test_1vu.jmx` và 3 kịch bản chính đã sửa lỗi triệt để.
  - Báo cáo phân tích điểm mù validator trong Mục 3.1 `docs/main-report.md`.
  - Nghiệm thu Chốt Cổng Phase 3 qua Commit: `225c417` (`fix(test-plan): resolve IfController condition and verify 1 VU smoke test`).

---

### 📌 Phase 4: Thực thi Kiểm thử Tải Chính thức (Load, Stress, Spike) & Thu Thập Minh Chứng

* **1. Mục đích (Objective):**  
  Thực thi 3 kịch bản kiểm thử tải ở chế độ Non-GUI CLI mode chuẩn mực, giám sát màn hình kép với `htop`, trích xuất Ground Truth từ log `.jtl` thô, sinh HTML Report và xác định Điểm gãy (Breaking Point).
* **2. AI làm gì (AI Actions / Proposed Outputs):**  
  AI cung cấp câu lệnh CLI cơ bản, script `monitor_resources.py`, và nhận định sơ bộ về kết quả chạy test (Artifact #29, #30, #31).
* **3. Reviewer review gì (Review Criteria & Checklist):**  
  - Kiểm tra cú pháp câu lệnh CLI: Đảm bảo có cờ `-Jsummariser.ignore_transaction_controller_sample_result=false`.
  - Kiểm tra tính xác thực của số liệu: Toàn bộ chỉ số phải được trích xuất từ file log `.jtl` thô nguyên vẹn bằng `jtl_stats.py`.
  - Kiểm tra màn hình kép Anti-Cheat: Terminal chạy test và `htop` phải hiển thị rõ ràng Hostname `quocky05@quocky-linux` và PID của `node server.js`.
  - Phân tích diễn biến cửa sổ trượt (Sliding Windows) và cơ sở khoa học xác định Breaking Point.
* **4. Tôi đã thực hiện review thực tế những gì ở phase này dựa trên lịch sử commit (Real Human Review):**  
  - *Vấn đề ban đầu (Initial Problem / AI Hallucination):*  
    Trong các commit `ea7a885`, `482c620`, `9e7bde1`, em trực tiếp thực thi và bắt được các vấn đề:  
    (1) **Ở Load Test (Artifact #29, commit `ea7a885`):** Terminal CLI hoàn toàn im lặng, không in ra dòng summariser định kỳ. Reviewer phát hiện nguyên nhân: Transaction Controller có `Generate parent sample = true` kết hợp cờ mặc định `summariser.ignore_transaction_controller_sample_result=true` khiến engine lọc bỏ log summariser. Khắc phục bằng cách truyền cờ JVM `-Jsummariser.ignore_transaction_controller_sample_result=false`;  
    (2) **Ở Stress Test (Artifact #30, commit `482c620`):** Khi tải lên 200 VUs, xuất hiện độ trễ bùng nổ lên 7,084 ms. AI ban đầu chỉ phỏng đoán chung chung do quá tải CPU. Reviewer mở mã nguồn đối soát, chỉ ra nguyên nhân là tranh chấp khóa ghi đơn luồng SQLite (`INSERT INTO orders` vs `UPDATE users`), xác lập Điểm gãy chính xác tại **Bậc 5 (200 VUs)** với Throughput đỉnh 146.9 req/s;  
    (3) **Ở Spike Test (Artifact #31, commit `9e7bde1`):** AI đề xuất mức tải spike chỉ 120 VUs (dưới điểm gãy của Stress Test). Reviewer bác bỏ và bắt buộc nâng lên **200 VUs trong 10s** để thử thách cực hạn; đo lường chính xác thời gian tự phục hồi $\Delta T_{\text{recovery}} \approx 15 - 20\text{s}$.
  - *Nội dung tôi chỉnh sửa (Action Taken / Refinement):*  
    - Trực tiếp chạy lệnh CLI Non-GUI trên máy `quocky-linux`, chụp ảnh màn hình kép `evidence/*-run-monitor.png` hiển thị đồng thời terminal và `htop` (PID 220824).
    - Phát triển công cụ `scripts/jtl_stats.py` trích xuất Ground Truth: Load Test (1,206 mẫu, 11.62 req/s, P95 = 13 ms), Stress Test (26,566 mẫu, 63.59 req/s, Max = 7,084 ms), Spike Test (11,266 mẫu, 44.29 req/s, Max = 8,327 ms). Tỷ lệ lỗi cả 3 bài đều là 0.00%.
    - Thực thi quy trình làm mới CSDL giữa các lần chạy bằng `refresh_database.sh`.
  - *Kết quả là gì (Outcome / Impact):*  
    Hoàn tất 100% yêu cầu Task 1 với dữ liệu thực nghiệm trung thực, khách quan và không gian lận.
* **5. Kết thúc phase thu được những gì (Deliverables & Gate Sign-off):**  
  - 3 file log `.jtl` thô đầy đủ trong `logs/` (`Load`, `Stress`, `Spike`).
  - 3 thư mục HTML Report trong `reports/load-html/`, `stress-html/`, `spike-html/`.
  - 3 ảnh chụp màn hình kép trong `evidence/`.
  - Nghiệm thu Chốt Cổng Phase 4 qua Commit: `ea7a885` (`test(load)`), `482c620` (`test(stress)`), `9e7bde1` (`test(spike)`).

---

### 📌 Phase 5: Kiểm thử Ngâm Endurance Test & Đo lường Ngưỡng Bền, Rò rỉ RAM

* **1. Mục đích (Objective):**  
  Thực thi bài test ngâm ổn định 11 phút ở mức tải danh định 30 VUs, thu thập chuỗi thời gian tài nguyên phần cứng liên tục qua `monitor_resources.py`, xác lập các chỉ số Ngưỡng bền định lượng (Max Stable RPS, Memory Ceiling) và kiểm chứng giả thuyết rò rỉ bộ nhớ (`userCarts`).
* **2. AI làm gì (AI Actions / Proposed Outputs):**  
  AI đề xuất kịch bản ngâm 11 phút (`23120138_Endurance_20261114.jmx`). Nhưng AI tự khẳng định "30 VUs là khoảng 60% tải danh định của Load Test" (ngộ nhận số học), đặt scheduler 600s kèm 60s ramp-up (vi phạm yêu cầu ngâm $\ge 10$ phút steady-state), và dự đoán vô căn cứ rằng server sẽ bị sập OOM (Artifact #32, #33).
* **3. Reviewer review gì (Review Criteria & Checklist):**  
  - Kiểm tra thời lượng Scheduler: Phân định rõ ràng thời gian ramp-up (60s) và thời gian ngâm steady-state tối thiểu (600s = 10 phút).
  - Đối soát chuỗi thời gian tài nguyên: Tệp CSV giám sát phải ghi nhận liên tục mỗi 2 giây mức chiếm dụng CPU và RAM RSS của PID `node server.js`.
  - Phân tích 11 cửa sổ trượt 60 giây ($w_0$ đến $w_{10}$) để phát hiện suy thoái hiệu năng lũy tiến.
  - Kiểm chứng mã nguồn `server.js` đối với các biến toàn cục lưu trữ trong RAM.
* **4. Tôi đã thực hiện review thực tế những gì ở phase này dựa trên lịch sử commit (Real Human Review):**  
  - *Vấn đề ban đầu (Initial Problem / AI Hallucination):*  
    Trong commit `e600816` và `37a0710` (Artifact #32, #33, #37), em kích hoạt Reviewer Gatekeeper Protocol và bắt được các lỗi ngộ nhận của AI:  
    (1) AI ngộ nhận 30 VUs là 60% Load Test, trong khi Load Test thực tế chạy 30 VUs (100%);  
    (2) AI cấu hình scheduler duration 600s gồm cả ramp-up 60s, khiến thời gian steady-state thực tế chỉ còn 540s (9 phút), vi phạm tiêu chuẩn đề bài;  
    (3) AI đánh đồng hiện tượng tăng bộ nhớ RSS vật lý với Confirmed Memory Leak trên V8 heap mà không có căn cứ.
  - *Nội dung tôi chỉnh sửa (Action Taken / Refinement):*  
    - Đóng băng kịch bản, buộc AI nâng duration lên 660s (11 phút) để đảm bảo thời gian ngâm steady-state đạt đúng 600s (10 phút tuyệt đối).
    - Kích hoạt `monitor_resources.py` ghi nhận 387 mẫu đo tài nguyên vào `logs/endurance-resources.csv`.
    - Phân tích 11 cửa sổ trượt 60 giây ($w_0$ đến $w_{10}$): Thông lượng phẳng lì ở 22.15 – 22.65 samples/s ($\sigma < 0.5\%$), P95 = 17 – 19 ms, chứng minh hệ thống không thoái hóa phân kỳ.
    - Công bố các chỉ số Ngưỡng bền định lượng: **Max Stable RPS = 18.4 req/s**, **Memory Ceiling = 143.56 MB**, **Memory Drift Rate = 0.2840 MB/phút** ($\Delta RSS = +2.84\text{ MB}$).
    - Mở mã nguồn `server.js` dòng 286–308, vạch trần nguyên nhân rò rỉ: Biến `userCarts[userId]` tích lũy 2,348 giỏ hàng trong heap sau 2,348 checkouts mà không có hàm dọn dẹp.
  - *Kết quả là gì (Outcome / Impact):*  
    Xác lập trọn vẹn thông số ngưỡng bền danh định và chứng minh lỗi rò rỉ bộ nhớ có bằng chứng mã nguồn.
* **5. Kết thúc phase thu được những gì (Deliverables & Gate Sign-off):**  
  - Tệp log thô `logs/23120138_Endurance_20261114.jtl` (14,181 mẫu), `logs/endurance-resources.csv`.
  - Thư mục báo cáo `reports/endurance-html/`, ảnh `evidence/endurance-run-monitor.png`.
  - Nghiệm thu Chốt Cổng Phase 5 qua Commit: `e600816` (`test(endurance)` plan) và `37a0710` (`test(endurance)` results).

---

### 📌 Phase 6: Phân tích Log Bằng AI & Săn Lỗi Hiểu Sai (Misinterpretation Hunt - Task 2)

* **1. Mục đích (Objective):**  
  Cung cấp log thô cho AI phân tích, sử dụng công cụ đối soát tự động `jtl_compare.py` để phát hiện các điểm AI hiểu sai, đọc sai số liệu và suy diễn ảo giác theo đúng yêu cầu Task 2.
* **2. AI làm gì (AI Actions / Proposed Outputs):**  
  AI đưa ra bản báo cáo phân tích hiệu năng nhưng mắc nhiều lỗi sai lệch nghiêm trọng: Nhầm Average với P95, nhầm Connect Time với Server Latency, bịa đặt tỷ lệ lỗi 15%, và nhầm lẫn nguyên nhân gây lỗi (Artifact #34).
* **3. Reviewer review gì (Review Criteria & Checklist):**  
  - Đối soát trực tiếp từng phát biểu trong `claims.json` với dữ liệu gốc `ground_truth.json` trích xuất từ file log thô `.jtl`.
  - Đối chiếu lý thuyết xác suất thống kê (phân phối chuẩn Gaussian vs phân phối lệch phải Heavy-tailed).
  - Đối chiếu mô hình mạng TCP/IP và RFC 9110 (phân biệt Connect Time Layer 4 và Latency Layer 7).
* **4. Tôi đã thực hiện review thực tế những gì ở phase này dựa trên lịch sử commit (Real Human Review):**  
  - *Vấn đề ban đầu (Initial Problem / AI Hallucination):*  
    Trong commit `fb4be89` (Artifact #34), em phát hiện AI mắc 3 sai lầm cốt lõi:  
    (1) **Lỗi 1 (P95 vs Average):** AI nhìn vào Average (31.2 ms ở Stress, 4 ms ở Load) và khẳng định hệ thống phản hồi cực nhanh, bỏ qua sự thật rằng tại P99 và Max, độ trễ bùng nổ lên 7,084 ms – 8,327 ms do phân phối lệch phải nặng (Heavy-tailed);  
    (2) **Lỗi 2 (Connect Time vs Latency):** AI đọc chỉ số Connect Time = 10.5 ms ở login đầu tiên và nhận định backend xử lý chậm, trong khi Connect Time là thời gian TCP Handshake Layer 4 giữa client và OS, Latency TTFB của server chỉ mất 2.4 ms;  
    (3) **Lỗi 3 (Bịa đặt nguyên nhân lỗi):** AI tuyên bố server bị sập do cạn kiệt CPU/RAM, trong khi log thô và mã nguồn chứng minh 100% lỗi xuất phát từ tranh chấp khóa file SQLite `SQLITE_BUSY`.
  - *Nội dung tôi chỉnh sửa (Action Taken / Refinement):*  
    - Trích xuất Ground Truth chuẩn xác bằng `jtl_stats.py`.
    - Chạy script đối soát tự động `jtl_compare.py logs/23120138_Stress_20261114.jtl claims.json` bắt trọn 3/3 lỗi sai lệch của AI kèm trích dẫn số dòng cụ thể trong log thô.
    - Hoàn thiện Bảng đối chất Task 2 gồm 5 cột chuẩn trong Mục 4 `docs/main-report.md`.
  - *Kết quả là gì (Outcome / Impact):*  
    Hoàn tất 100% yêu cầu Task 2 với lập luận phản biện sắc bén và trích dẫn số liệu thực tế không thể chối cãi.
* **5. Kết thúc phase thu được những gì (Deliverables & Gate Sign-off):**  
  - Bảng đối chất Task 2 trong Section 4 `docs/main-report.md`, file `claims.json`, `ground_truth_stress.json`.
  - Nghiệm thu Chốt Cổng Phase 6 qua Commit: `fb4be89` (`docs(task2): document AI log analysis and misinterpretation hunt`).

---

### 📌 Phase 7: Thẩm định Đề xuất Tối ưu Hóa & Báo Cáo Lỗi SUT EShop (Task 2 Triage)

* **1. Mục đích (Objective):**  
  Yêu cầu AI đề xuất giải pháp tối ưu hóa hiệu năng, thẩm định phân loại thành Feasible vs Hallucinated dựa trên kiến trúc thực tế của SUT EShop, và lập báo cáo lỗi (Bug Report) trên GitHub.
* **2. AI làm gì (AI Actions / Proposed Outputs):**  
  AI đề xuất 5 giải pháp: Bật SQLite WAL mode, tăng Connection Pool Prisma/TypeORM lên 50, tối ưu Redis Session Cache, tối ưu câu lệnh SQL JOIN giữa `orders` và `order_items`, cấu hình HTTP/2 Server Push (Artifact #35, #36, #37, #38).
* **3. Reviewer review gì (Review Criteria & Checklist):**  
  - Kiểm tra `backend/package.json` và `database.js` để xác minh thư viện thực tế: SUT dùng `sqlite3` thuần túy, hoàn toàn không có Prisma, TypeORM, Redis.
  - Kiểm tra schema CSDL: Bảng `orders` không có bảng con `order_items`, không có lệnh SQL JOIN phức tạp.
  - Thẩm định tính khả thi kỹ thuật: Phân biệt giải pháp thực tế và ảo giác công nghệ học vẹt.
* **4. Tôi đã thực hiện review thực tế những gì ở phase này dựa trên lịch sử commit (Real Human Review):**  
  - *Vấn đề ban đầu (Initial Problem / AI Hallucination):*  
    Trong các commit `63d73ee` và `7a3d33e` (Artifact #35, #36, #38), em phát hiện AI mắc lỗi ảo giác công nghệ nghiêm trọng:  
    (1) SUT EShop là ứng dụng Node.js nhỏ dùng SQLite đơn file cục bộ và Stateless JWT. AI đề xuất Connection Pool (Prisma), Redis Cache, SQL JOIN bảng không tồn tại, và HTTP/2 Server Push (đã bị xóa bỏ trên Chrome 106+, RFC 9113);  
    (2) AI ngộ nhận rằng bật WAL mode sẽ "loại bỏ hoàn toàn nghẽn ghi", bỏ qua nguyên lý Single-Writer của SQLite;  
    (3) AI bỏ sót các lỗi logic mã nguồn nghiêm trọng trong `server.js`.
  - *Nội dung tôi chỉnh sửa (Action Taken / Refinement):*  
    - Thiết lập bảng Triage phân loại 8 đề xuất:  
      * **Khả thi (Feasible):** Bật SQLite WAL mode (`PRAGMA journal_mode = WAL;`) và tăng `busy_timeout = 5000ms`.  
      * **Ảo giác / Không khả thi (Hallucinated / Out-of-scope):** Bác bỏ Connection Pool, Redis, Database Indexing cho bảng 5 sản phẩm.  
    - Trực tiếp kiểm toán mã nguồn phát hiện 2 bug chức năng và tạo 2 GitHub Issues chính thức trên repo nhóm:  
      * **GitHub Issue #189:** Lỗi logic khóa tài khoản - `newAttempts = user.login_attempts + 2` tại `server.js:54` khiến tài khoản bị khóa sau **2 lần nhập sai** (thay vì 3 lần theo SRS).  
      * **GitHub Issue #190:** Lỗi rò rỉ RAM do biến toàn cục `userCarts` không được giải phóng sau checkout.
  - *Kết quả là gì (Outcome / Impact):*  
    Hoàn thiện bảng Triage tối ưu hóa minh bạch và đóng góp 2 báo cáo bug giá trị cho repository nhóm.
* **5. Kết thúc phase thu được những gì (Deliverables & Gate Sign-off):**  
  - Bảng Triage tối ưu trong Section 5 `docs/main-report.md`, tài liệu `docs/bug-report.md`.
  - 2 GitHub Issues #189, #190 kèm ảnh minh chứng trong `evidence/bugs/`.
  - Nghiệm thu Chốt Cổng Phase 7 qua Commit: `63d73ee` (`docs(triage)`) và `7a3d33e` (`docs(bugs)`).

---

### 📌 Phase 8: Xây Dựng Đề Xuất Continuous Performance Testing (Task 3 - G9.6 Disrupt)

* **1. Mục đích (Objective):**  
  Xây dựng đề xuất tích hợp kiểm thử hiệu năng tự động vào quy trình CI/CD, thiết kế sơ đồ luồng Mermaid và phân tích đa chiều về Trade-offs.
* **2. AI làm gì (AI Actions / Proposed Outputs):**  
  AI đưa ra sơ đồ luồng đơn giản, đề xuất chạy load test 30 phút trên mọi commit trong GitHub Actions, phân tích trade-offs sơ sài (Artifact #39, #40, #41).
* **3. Reviewer review gì (Review Criteria & Checklist):**  
  - Kiểm tra kiến trúc CI/CD: Phân tầng PR Gating (kiểm tra nhanh) vs Nightly Benchmark (ngâm tải dài).
  - Phân tích rủi ro biến động độ trễ do hiện tượng Noisy Neighbors trên runner ảo hóa đám mây.
  - Đánh giá bất định thống kê của cỡ mẫu P95 và cơ chế chống ô nhiễm baseline (*Baseline Pollution*).
* **4. Tôi đã thực hiện review thực tế những gì ở phase này dựa trên lịch sử commit (Real Human Review):**  
  - *Vấn đề ban đầu (Initial Problem / AI Hallucination):*  
    Trong commit `746dac5` (Artifact #39, #40, #41), em đã kích hoạt Reviewer Gatekeeper Protocol qua 3 vòng phản biện và chỉ ra các điểm non nớt của AI:  
    (1) Thiết kế của AI làm tê liệt CI/CD: Chạy full load test trên mọi PR làm nghẽn runner và kéo dài thời gian build;  
    (2) Thiếu Health-check (Liveness/Readiness) khiến runner crash khi server chưa khởi động xong;  
    (3) Đánh đồng lỗi hạ tầng mạng với suy thoái hiệu năng code;  
    (4) Tự động cập nhật baseline trên nhánh PR gây ô nhiễm baseline (*Baseline Pollution*) và suy thoái tiệm tiến (*Baseline Drift*);  
    (5) Bỏ qua hiện tượng Noisy Neighbors gây biến động độ trễ và báo động giả (False Alarms).
  - *Nội dung tôi chỉnh sửa (Action Taken / Refinement):*  
    - Thiết kế lại toàn diện sơ đồ luồng Mermaid phân tầng thành 3 pipelines độc lập: PR Gating (Smoke Perf Test 2 phút), Post-Merge Baseline, và Nightly Scheduled Benchmark.
    - Bổ sung cơ chế Health-check (`nc -z` port 3000, `GET /api/products`), Warm-up V8 JIT và Path Filtering chỉ kích hoạt khi sửa code `backend/` hoặc `database/`.
    - Xây dựng máy trạng thái hữu hạn FSM cho Retry ($N=2$) với cơ chế Majority Voting (2/3) để triệt tiêu báo động giả do Noisy Neighbors.
    - Xây dựng kiến trúc Dual-Baseline: Kết hợp Fixed Reference Baseline ($B_{\text{ref}}$) chống drift và Rolling Baseline ($B_{\text{roll}}$ K=10) bắt suy thoái cục bộ ($\Delta P95 > 15\% \land \Delta_{\text{abs}} > 20\text{ ms} \lor P95 > 500\text{ ms}$).
    - Mở rộng bài luận phân tích 8 trục Trade-offs chuyên sâu trong phát triển phần mềm.
  - *Kết quả là gì (Outcome / Impact):*  
    Đề xuất đạt chuẩn mực công nghiệp cao, giải quyết triệt để bài toán cân bằng giữa chi phí, tốc độ và độ tin cậy.
* **5. Kết thúc phase thu được những gì (Deliverables & Gate Sign-off):**  
  - Sơ đồ Mermaid FSM hoàn chỉnh, tài liệu chuyên khảo [`docs/continuous-performance-testing-proposal.md`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_05/docs/continuous-performance-testing-proposal.md).
  - Nghiệm thu Chốt Cổng Phase 8 qua Commit: `746dac5` (`docs(task3): propose continuous perf testing model and trade-offs`).

---

### 📌 Phase 9: Đóng Gói Hồ Sơ, Hoàn Thiện Video Demo & Nghiệm Thu Nộp Bài

* **1. Mục đích (Objective):**  
  Tự viết đoạn văn AI Critique 257 từ, chạy công cụ quét kiểm tra nộp bài `package_check.py`, xuất bản tài liệu PDF, xuất nhật ký Git và đóng gói file zip nộp bài.
* **2. AI làm gì (AI Actions / Proposed Outputs):**  
  AI cung cấp script `package_check.py` quét 27 tiêu chuẩn, hướng dẫn câu lệnh xuất nhật ký Git và script xuất PDF.
* **3. Reviewer review gì (Review Criteria & Checklist):**  
  - Đoạn văn AI Critique: Bắt buộc do chính sinh viên tự viết (200–300 từ), trả lời trực diện 3 câu hỏi cốt lõi, cấm dùng AI viết hộ.
  - Quét kiểm tra toàn bộ 27 tiêu chí hồ sơ nộp bài bằng script độc lập.
  - Kiểm tra tính toàn vẹn của file zip và quy ước đặt tên: `<MSSV>_HW05_AI_Performance_<Score>.zip`.
* **4. Tôi đã thực hiện review thực tế những gì ở phase này dựa trên lịch sử commit (Real Human Review):**  
  - *Vấn đề ban đầu (Initial Problem / AI Hallucination):*  
    AI đề xuất sinh đoạn văn phê bình bằng prompt tự động. Reviewer kiên quyết bác bỏ theo quy chế: Đoạn văn AI Critique bắt buộc phải do chính sinh viên tự suy ngẫm và viết ra để thể hiện năng lực tự nhận thức và bài học kinh nghiệm.
  - *Nội dung tôi chỉnh sửa (Action Taken / Refinement):*  
    - Tự tay viết đoạn văn AI Critique 257 từ vào `docs/ai-critique.md` trả lời 3 câu hỏi: (1) AI làm sai điều gì? (2) Tại sao AI thất bại? (3) Bài học rút ra khi phối hợp AI.
    - Xuất nhật ký commit chính chủ `Nguyen Quoc Ky` ra `docs/git-commit-log.txt`.
    - Chạy `python .agents/skills/performance-testing-coach/scripts/package_check.py . 100` quét 27 tiêu chí: Báo PASS 27/27 tiêu chuẩn tuyệt đối.
    - Hoàn thiện 2 kịch bản video demo chi tiết: `video-demo-script.md` (Video HW05) và `skill-demo-script.md` (Video Agent Skill).
    - Bổ sung các script tự động hóa preconditions và refresh database (`scripts/setup_preconditions.sh`, `scripts/refresh_database.sh`).
  - *Kết quả là gì (Outcome / Impact):*  
    Toàn bộ gói nộp bài đạt trạng thái hoàn mỹ 100%, sẵn sàng đóng gói file zip `23120138_HW05_AI_Performance_100.zip`.
* **5. Kết thúc phase thu được những gì (Deliverables & Gate Sign-off):**  
  - Đoạn văn `docs/ai-critique.md`, nhật ký `docs/git-commit-log.txt`.
  - 2 kịch bản video demo, các script hỗ trợ trong `scripts/`.
  - Nghiệm thu Chốt Cổng Phase 9 qua chuỗi Commit hoàn thiện: `692973a`, `7c135bf`, `48a3a5d`, `48bf20c`, `69b1d0b`, `7637360`.

---

## PHẦN III: KỊCH BẢN THAO TÁC DEMO THỰC CHIẾN TRÊN MÀN HÌNH (LIVE SKILL DEMO)
*(Thời lượng: 3–4 phút – Minh họa Skill vận hành trên nhóm endpoint Read-heavy `/api/products`)*

### 1. Tiền điều kiện trước khi quay
* Mở sẵn Terminal trên màn hình.
* Backend SUT đang chạy tại cổng 3000 (`node backend/server.js`).
* Thư mục làm việc: `deliverables/04-exercises/quoc-ky/hw_05/`.

### 2. Chuỗi thao tác demo từng bước:

| Phút | Cửa sổ thao tác | Lệnh / Hành động thực hiện trên màn hình | Mục đích trình diễn |
|---|---|---|---|
| **00:00 – 00:45** | **VS Code / Terminal** | 1. Mở file `.agents/skills/performance-testing-coach/SKILL.md`.<br>2. Chỉ chuột vào 5 quy tắc Reviewer Gatekeeper Protocol và sơ đồ 10 Phase.<br>3. Mở thư mục `scripts/` giới thiệu 7 công cụ Python bổ trợ. | Giới thiệu cấu trúc chuyên nghiệp của Agent Skill theo chuẩn HCMUS. |
| **00:45 – 01:30** | **Terminal** | 1. Chạy lệnh: `python .agents/skills/performance-testing-coach/scripts/manage_sut_db.py seed --users 50`<br>2. Mở file `data/products.csv` xem danh sách sản phẩm Read-heavy (ID 1–5).<br>3. Chạy lệnh: `python .agents/skills/performance-testing-coach/scripts/manage_sut_db.py status` | Chứng minh Skill tự động hóa khâu chuẩn bị dữ liệu kiểm thử hướng dữ liệu (CSV). |
| **01:30 – 02:15** | **Terminal & JMeter** | 1. Chạy lệnh: `python .agents/skills/performance-testing-coach/scripts/validate_jmx.py test-plans/23120138_Load_20261114.jmx`<br>2. Terminal in ra: `[PASS] ALL 12 CHECKS PASSED FOR LOAD TEST PLAN`.<br>3. Mở nhanh file JMX trên giao diện JMeter chỉ vào 2 Sampler Read-heavy: `GET /api/products` và `GET /api/products/:id`. | Chứng minh Skill có công cụ độc lập rà soát lỗi cú pháp trước khi bơm tải. |
| **02:15 – 03:00** | **Terminal** | 1. Chạy phân tích log thô bằng công cụ của Skill:<br>`python .agents/skills/performance-testing-coach/scripts/jtl_stats.py logs/23120138_Load_20261114.jtl`<br>2. Màn hình in ra bảng thống kê: Samples, Min, Mean, Median, P90, P95, Max, Error %, Throughput.<br>3. Chỉ chuột vào số liệu của nhóm Read-heavy: P95 chỉ có 5–8 ms, 0% lỗi. | Chứng minh Skill có khả năng tự trích xuất Ground Truth chính xác từ file log raw `.jtl`. |
| **03:00 – 03:45** | **Terminal** | 1. Chạy công cụ săn lỗi AI:<br>`python .agents/skills/performance-testing-coach/scripts/jtl_compare.py logs/23120138_Stress_20261114.jtl claims.json`<br>2. Terminal in ra các điểm cảnh báo lệch pha giữa AI và log thật.<br>3. Chạy lệnh kiểm tra nộp bài:<br>`python .agents/skills/performance-testing-coach/scripts/package_check.py . 100`<br>4. Màn hình in ra: `✅ [ĐẠT] 27/27 - GÓI NỘP BÀI HOÀN CHỈNH 100%!`. | Chứng minh năng lực phản biện, bắt lỗi AI và tự động hóa nghiệm thu bài tập. |

---

### 💡 Lời khuyên vàng khi quay Video Demo Agent Skill:
- **Tập trung vào tính kỷ luật của quy trình:** Luôn nhấn mạnh rằng mọi kết quả do AI tạo ra đều là "bản nháp", chính các công cụ Python độc lập trong Skill và tư duy phản biện của Reviewer mới là chốt chặn quyết định tính chính xác của bài kiểm thử.
- **Giọng nói tự tin, dứt khoát:** Đọc theo lời thoại 5 bước đã chuẩn bị sẵn để video mạch lạc, đúng chuẩn phong thái kỹ sư kiểm thử phần mềm chuyên nghiệp!
