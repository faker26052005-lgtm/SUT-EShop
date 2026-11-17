# Kịch Bản Thuyết Minh & Thao Tác Video Demo Agent Skill
# (Agent Skill: `performance-testing-coach`)

> **Môn học:** Kiểm thử Phần mềm (CS423 / CSC13003) – FIT@HCMUS  
> **Sinh viên thực hiện:** Nguyễn Quốc Kỳ – **MSSV:** 23120138 – **Lớp:** 23CLC02  
> **Skill áp dụng:** [`.agents/skills/performance-testing-coach/`](.agents/skills/performance-testing-coach/README.md)  
> **Thời lượng video dự kiến:** 6–8 phút | **Hình thức:** YouTube Unlisted  
> **Mục tiêu video:** Trình diễn kiến trúc Workflow của Agent Skill, cách thức vận hành qua toàn bộ 10 Phase và kịch bản lời thoại chi tiết trích xuất trực tiếp từ lịch sử commit thật của sinh viên theo cấu trúc:  
> *Ra lệnh $\rightarrow$ AI cung cấp gì & Giải thích sơ bộ $\rightarrow$ Reviewer làm gì & Review những gì $\rightarrow$ Phân tích tiếp kết quả sau Review $\rightarrow$ Kết thúc cho ra sản phẩm gì*.

---

## PHẦN I: TỔNG QUAN VỀ AGENT SKILL & WORKFLOW

### 1. Giới thiệu Triết lý & Cấu trúc của Skill
* **Tên Skill:** `performance-testing-coach`
* **Triết lý nền tảng:** **AI-First có Kiểm soát Chặt chẽ của Con người (Human-in-the-loop)**. Skill đóng vai trò trợ lý dự thảo và cố vấn kỹ thuật (Coaching Assistant), tuyệt đối không phải "hộp đen" tự quyết định.
* **Cơ chế Chốt chặn (Reviewer Gatekeeper Protocol – 5 Quy tắc vi mô):**
  1. *Kiểm soát từng Phase độc lập:* Cấm chạy gộp Phase; kết thúc mỗi Phase phải dừng lại chờ Reviewer duyệt nghiệm thu Gate.
  2. *Duyệt đề cương trước khi tạo file (Pre-Artifact Outline Approval):* AI phải trình outline dự kiến, Reviewer đồng ý mới được ghi file.
  3. *Kiểm duyệt Git commit (Pre-Commit Review Protocol):* Phải kiểm tra `git status`, đề xuất commit message chuẩn Conventional Commits ($\le 72$ ký tự) và chờ Reviewer duyệt.
  4. *Phê duyệt lệnh thực thi (Pre-Execution Approval):* Trình câu lệnh CLI trước khi can thiệp làm thay đổi trạng thái hệ thống.
  5. *Chống bịa đặt tuyệt đối (Zero Hallucination with Ground Truth):* Mọi số liệu phải trích xuất từ file log `.jtl` thật bằng bộ công cụ script độc lập.
* **Cấu trúc Thư mục của Skill:**
  - `SKILL.md`: Quy tắc chỉ đạo và hướng dẫn chi tiết cho Agent.
  - `references/`: Cẩm nang kỹ thuật (Định luật Little, xử lý Lockout, Triage tối ưu, Lỗi AI hay mắc).
  - `templates/`: Bộ khung prompt chuẩn hóa (P1 $\rightarrow$ P8) và mẫu báo cáo.
  - `scripts/`: Bộ công cụ tự động hóa kiểm chứng (`manage_sut_db.py`, `validate_jmx.py`, `jtl_stats.py`, `jtl_compare.py`, `audit_log.py`, `monitor_resources.py`, `package_check.py`).

### 2. Sơ đồ Luồng Hoạt động (Workflow Flowchart)
```mermaid
flowchart TD
    subgraph STAGE1 ["Giai đoạn 1: Chuẩn bị & Thiết kế"]
        P0["Phase 0: Intake & Chuẩn bị Môi trường<br/>(manage_sut_db.py seed CSV)"]
        P1["Phase 1: Thiết kế Kịch bản với AI<br/>(Little's Law & 3 Listeners)"]
        P2["Phase 2: Sinh Test Plan JMX (AI Draft)<br/>(Templates & Assertions)"]
        P0 --> P1 --> P2
    end

    subgraph STAGE2 ["Giai đoạn 2: Rà soát & Kiểm thử Khói"]
        P3["Phase 3: Human Review & Sửa Test Plan<br/>(validate_jmx.py & Smoke 1 VU)"]
        P2 --> P3
    end

    subgraph STAGE3 ["Giai đoạn 3: Thực thi & Ngâm tải"]
        P4["Phase 4: Chạy Load/Stress/Spike CLI<br/>(monitor_resources.py & Ảnh kép htop)"]
        P5["Phase 5: Kiểm thử Ngâm Endurance<br/>(11 phút, Max RPS, Rò rỉ RAM)"]
        P3 --> P4 --> P5
    end

    subgraph STAGE4 ["Giai đoạn 4: Phân tích & Bắt lỗi AI"]
        P6["Phase 6: AI Analysis & Misinterpretation Hunt<br/>(jtl_stats.py vs jtl_compare.py)"]
        P7["Phase 7: Thẩm định Tối ưu & Báo Bug SUT<br/>(Feasible vs Hallucinated, Issues #189, #190)"]
        P5 --> P6 --> P7
    end

    subgraph STAGE5 ["Giai đoạn 5: Đề xuất & Đóng gói"]
        P8["Phase 8: Continuous Perf Testing Proposal<br/>(CI/CD Mermaid FSM & Trade-offs)"]
        P9["Phase 9: Đóng gói, Video & Kiểm tra Nộp bài<br/>(AI Critique 257 từ & package_check.py PASS)"]
        P7 --> P8 --> P9
    end
```

---

## PHẦN II: LỜI THOẠI & REVIEW CHI TIẾT TRÍCH XUẤT TỪ COMMIT HISTORY (10 PHASES)

Cấu trúc chuẩn hóa 5 bước cho từng phase:
> **1. Ra lệnh $\rightarrow$ 2. AI cung cấp gì & Giải thích chi tiết $\rightarrow$ 3. Đoạn Review trực tiếp từ Commit $\rightarrow$ 4. Phân tích kết quả sau Review $\rightarrow$ 5. Sản phẩm kết thúc phase.**

---

### 📌 Phase 0: Intake & Chuẩn bị Môi trường

* **1. Ra lệnh (Prompting):**
  > *"Em ra lệnh yêu cầu Agent Skill rà soát đề bài HW05, kiểm tra môi trường backend SUT EShop đang chạy tại cổng 3000, cấu hình phần cứng máy và đề xuất chiến lược chuẩn bị dữ liệu thử nghiệm để tránh lỗi khóa tài khoản dây chuyền."*
* **2. AI cung cấp gì & Giải thích chi tiết:**
  > *"AI đề xuất khởi tạo cây thư mục gồm 10 thư mục con, cung cấp script `manage_sut_db.py` với tính năng `seed --users 200` để nạp 200 user vào SQLite và xuất ra 3 file CSV (`users.csv`, `products.csv`, `checkout.csv`). Đồng thời AI ghi nhận cấu hình phần cứng sơ bộ là RAM 16GB và đề xuất dùng 1 tài khoản mặc định `test@eshop.com` cho kịch bản."*
* **3. Đoạn Review trực tiếp từ Commit của em (Human Review):**
  > *"Trong commit `8b0da73` và nhật ký kiểm toán tương tác #4, #5, em đã trực tiếp đánh giá `INVALID` nhận định phần cứng của AI. Em đối soát lệnh `free -h` và `fastfetch`, chỉ ra rằng AI đã nhầm lẫn tai hại giữa Total RAM (14.75 GB) và Available RAM thực tế (chỉ còn 4.4 GB khả dụng) do máy đang chạy hệ điều hành và các tiến trình nền; em yêu cầu khống chế JVM của JMeter không được chiếm quá 4 GB.  
  > Tiếp theo, tại tương tác #6, em rà soát trực tiếp mã nguồn `backend/server.js` và `backend/database.js`. Em phát hiện SUT có cơ chế khóa tài khoản 180 giây khi đăng nhập sai 2 lần liên tiếp. Nếu để AI dùng chung 1 tài khoản mặc định `test@eshop.com`, hàng chục Virtual User chạy đồng thời sẽ lập tức gây ra hiện tượng khóa dây chuyền (Cascade Account Lockout - HTTP 403) và làm nghẽn khóa ghi SQLite trên cùng một dòng `users`. Do đó, em bắt buộc AI phải cấp phát 200 tài khoản kiểm thử độc lập cho từng Virtual User với tùy chọn `Recycle on EOF = False`."*
* **4. Phân tích tiếp kết quả sau Review:**
  > *"Sau khi em can thiệp review và sửa đổi, hệ thống dữ liệu kiểm thử được cô lập hoàn toàn: 200 user mới (`loaduser_001@eshop.com` ... `loaduser_200@eshop.com`, mật khẩu `Test1234!`) được nạp sạch vào database.sqlite. File `data/users.csv` có đúng 201 dòng hợp lệ, triệt tiêu hoàn toàn nguy cơ dính lỗi khóa tài khoản giả tạo trong các đợt chạy tải nặng."*
* **5. Kết thúc Phase 0 cho ra sản phẩm gì:**
  > *"Kết thúc Phase 0, em thu được: 3 file CSV chuẩn trong `data/`, ảnh minh chứng phần cứng `evidence/hardware-spec.png` khớp hostname `quocky-linux`, cẩm nang `GEMINI.md`, và duyệt Commit 1: `chore(hw05): initialize directory structure and data-driven CSV datasets` (hash `1ac9a80`)."*

---

### 📌 Phase 1: Thiết kế Kịch bản với AI

* **1. Ra lệnh (Prompting):**
  > *"Em gửi chuỗi prompt P1, P2, P3 từ thư mục `templates/prompts.md`, yêu cầu AI thiết kế 3 kịch bản Load, Stress, Spike theo luồng E2E 5 bước duy nhất, áp dụng Định luật Little và phân bổ 3 loại Listener hoàn toàn khác nhau."*
* **2. AI cung cấp gì & Giải thích chi tiết:**
  > *"AI đề xuất ma trận tham số: Load Test chạy 30 VUs, Stress Test tăng dần đến 200 VUs, Spike Test đột biến 200 VUs trong 10 giây. AI tính toán số luồng theo công thức Little $N = RPS \times (T_{resp} + T_{think})$. Tuy nhiên, AI đề xuất ramp-up của Load Test chỉ có 2 giây, tính thông lượng bằng cách chia cào bằng tổng số request cho 5, và đặt các tiêu chí SLA định tính chung chung."*
* **3. Đoạn Review trực tiếp từ Commit của em (Human Review):**
  > *"Trong commit `c3d0029` và nhật ký kiểm toán tương tác #7, #8, #18, #22, em đã trực tiếp chất vấn và bác bỏ (`INVALID`) các đề xuất của AI:  
  > Thứ nhất: Em bắt lỗi AI cào bằng khái niệm thông lượng. Dựa trên ISTQB và lý thuyết hàng đợi, em bắt buộc AI phải phân định rạch ròi giữa **Request Throughput** (HTTP req/s) và **E2E Iteration Throughput** (iterations/s) theo tỷ lệ 5:1, và cảnh báo nguy cơ chu trình bị đứt gãy giữa chừng ($k < 5$) khiến số liệu iteration bị sai lệch.  
  > Thứ hai: Em bác bỏ thời gian ramp-up 2 giây của Load Test vì vi phạm nguyên tắc mô phỏng tải thực, bắt buộc nâng lên 15 giây. Đối với Stress Test, em bác bỏ mô hình tăng tải tuyến tính mơ hồ của AI, yêu cầu thiết kế mô hình bậc thang dứt khoát 5 nấc (30 $\rightarrow$ 60 $\rightarrow$ 90 $\rightarrow$ 120 $\rightarrow$ 150 $\rightarrow$ 200 VUs) để bắt chính xác điểm gãy Breaking Point.  
  > Thứ ba: Em chuẩn hóa phân bổ 3 Listeners độc lập không trùng lặp theo đúng quy chế: Load dùng Summary Report, Stress dùng Aggregate Report, và Spike dùng View Results in Table."*
* **4. Phân tích tiếp kết quả sau Review:**
  > *"Nhờ sự rà soát toán học chặt chẽ, ma trận kiểm thử đạt tính nhất quán cao: Định luật Little được kiểm chứng chính xác với 30 VUs, think-time 1.5s–2.5s sẽ tạo ra thông lượng danh định khoảng 15–18 req/s. Bảng API Contract 8 cột được hoàn thiện, phân định rõ bản chất kỹ thuật của từng endpoint đối chiếu mã nguồn: Login là CPU-bound (HMAC-SHA256), Products là I/O đọc SQLite, và Checkout là ghi độc quyền CSDL."*
* **5. Kết thúc Phase 1 cho ra sản phẩm gì:**
  > *"Kết thúc Phase 1, em thu được: Bảng thiết kế tham số tải và tiêu chí SLA chuẩn hóa trong `docs/main-report.md`, và duyệt Commit 2: `docs(perf): finalize Phase 1 test design, Little's Law and SLA parameters` (hash `c3d0029`)."*

---

### 📌 Phase 2: Sinh Test Plan JMX (AI Draft)

* **1. Ra lệnh (Prompting):**
  > *"Em ra lệnh bằng prompt P4 yêu cầu AI dựa trên ma trận thông số đã thống nhất ở Phase 1 để sinh toàn bộ mã XML của 3 file kịch bản JMeter Test Plan (`23120138_Load_20261114.jmx`, `Stress`, `Spike`)."*
* **2. AI cung cấp gì & Giải thích chi tiết:**
  > *"AI sinh 3 file JMX chứa đầy đủ cấu trúc: Thread Group, CSV Data Set Config đọc tài khoản, HTTP Request Defaults, Header Manager mang Bearer token, JSON PostProcessor trích xuất token, Uniform Random Timer và các Response Assertions. Tuy nhiên, AI tự ý thêm module HTTP Cookie Manager và đặt Timer ở mức toàn cục."*
* **3. Đoạn Review trực tiếp từ Commit của em (Human Review):**
  > *"Trong commit `c0ddb48` và nhật ký kiểm toán tương tác #14, #15, #16, em đã rà soát mã nguồn XML và chỉ ra các điểm sai nguyên lý của AI:  
  > Thứ nhất: Em đánh giá `INVALID` việc AI chèn HTTP Cookie Manager. SUT EShop là kiến trúc REST API phi trạng thái thuần túy (Stateless JWT qua Header `Authorization: Bearer <token>` theo RFC 7519), việc đưa Cookie Manager vào là dư thừa và làm sai lệch hành vi của Virtual User.  
  > Thứ hai: Em rà soát cấu hình `CSV Data Set Config`, bắt buộc AI phải đặt `Sharing mode = All threads`, `Recycle on EOF = False`, `Stop thread on EOF = True` để bảo đảm tính duy nhất của tài khoản.  
  > Thứ ba: Em chỉ đạo thiết kế cổng an toàn (Safety Gate) bằng `IfController` bọc quanh `/api/cart` và `/api/checkout` để cô lập lỗi, chỉ khi trích xuất được token hợp lệ mới chạy tiếp chu trình."*
* **4. Phân tích tiếp kết quả sau Review:**
  > *"Em không vội vàng đem các file XML này đi chạy test tải ngay. Em lưu trữ nguyên bản bản sinh thô của AI vào nhật ký kiểm toán AI Audit để ghi nhận bằng chứng đối soát, và chuẩn bị bước sang Phase 3 để chạy công cụ kiểm định tự động."*
* **5. Kết thúc Phase 2 cho ra sản phẩm gì:**
  > *"Kết thúc Phase 2, em thu được: 3 file kịch bản JMX ban đầu trong thư mục `test-plans/` và nghiệm thu Gate 2 qua Commit 3: `test(plan): generate AI drafts for Load, Stress and Spike JMX plans` (hash `c0ddb48`)."*

---

### 📌 Phase 3: Human Review & Sửa Test Plan

* **1. Ra lệnh (Prompting):**
  > *"Em yêu cầu Agent Skill cung cấp công cụ kiểm định tự động các quy tắc kỹ thuật của file JMX và hướng dẫn thiết kế kịch bản Smoke Test kiểm thử khói 1 Virtual User."*
* **2. AI cung cấp gì & Giải thích chi tiết:**
  > *"AI cung cấp script `validate_jmx.py` quét 12 tiêu chí bắt buộc (naming, timer, assertion, csv config, token correlation) và đề xuất kịch bản chạy thử khói 1 VU (`smoke_test_1vu.jmx`). AI tự tin khẳng định kịch bản JMX đã hoàn toàn sẵn sàng chạy tải."*
* **3. Đoạn Review trực tiếp từ Commit của em (Human Review):**
  > *"Trong các commit `965da91`, `0745ac6`, và đặc biệt là commit `225c417` (nhật ký tương tác #23, #25, #27), em đã thực hiện kiểm thử hộp xám (Grey-box audit) và bắt được 2 lỗi chí mạng của AI:  
  > **Lỗi thứ nhất (Thảm họa IfController):** Khi chạy thử Smoke Test 1 VU, em phát hiện trong file JMX do AI sinh, thuộc tính `useExpression` được bật `true` nhưng điều kiện lại ghi trơ trọi là `${token}`. Trong JMeter, khi `useExpression = true`, engine bắt buộc phải là biểu thức boolean (Javascript/Groovy). Việc ghi `${token}` khiến JMeter đánh giá thành null hoặc false, âm thầm bỏ qua (skip) toàn bộ sampler Cart và Checkout mà không hề báo lỗi đỏ! Đây là cạm bẫy 'pass giả tạo' (False Green) cực kỳ nguy hiểm.  
  > **Lỗi thứ hai (Scoping Timer):** AI đặt Uniform Random Timer ở cấp Test Plan (Root), làm delay cả các sampler hệ thống ngoài ý muốn.  
  > Em đã tự tay sửa lại điều kiện IfController thành `"${token}" != ""` (hoặc tắt useExpression), chuyển Timer vào đúng phạm vi Sampler, chạy lại Smoke test 1 VU và trực tiếp mở SQLite kiểm tra xem dòng đơn hàng `orders` có được tạo thật hay không."*
* **4. Phân tích tiếp kết quả sau Review:**
  > *"Hành động sửa lỗi trong commit `225c417` của em có ý nghĩa quyết định đối với toàn bộ bài tập HW05. Nếu không có bước review và sửa lỗi này của sinh viên, cả 3 kịch bản Load, Stress, Spike khi chạy tải nặng sẽ chỉ đăng nhập xong rồi dừng lại mà kết quả vẫn báo 0% lỗi giả tạo! Sau khi sửa, validator báo PASS 100% và token JWT được truyền mượt mà xuyên suốt cả 5 bước."*
* **5. Kết thúc Phase 3 cho ra sản phẩm gì:**
  > *"Kết thúc Phase 3, em thu được: 3 file kịch bản JMX chuẩn hóa 100%, kịch bản `smoke_test_1vu.jmx` kèm log xác thực, và duyệt Commit 4: `fix(test-plan): resolve IfController condition and verify 1 VU smoke test` (hash `225c417`)."*

---

### 📌 Phase 4: Chạy Test Load/Stress/Spike & Thu Minh Chứng

* **1. Ra lệnh (Prompting):**
  > *"Em yêu cầu AI cung cấp cú pháp câu lệnh CLI Non-GUI tối ưu và hướng dẫn quy trình chạy kiểm thử chính thức thu thập dữ liệu thật."*
* **2. AI cung cấp gì & Giải thích chi tiết:**
  > *"AI cung cấp câu lệnh CLI: `jmeter -n -t ... -l ... -e -o ...`, đồng thời cung cấp script `monitor_resources.py` để theo dõi mức chiếm dụng CPU/RAM của tiến trình Node.js."*
* **3. Đoạn Review trực tiếp từ Commit của em (Human Review):**
  > *"Trong các commit `ea7a885`, `482c620`, `9e7bde1` (nhật ký tương tác #28, #29, #30), em phê duyệt lệnh thực thi, mở màn hình chia đôi cùng `htop` và trực tiếp kiểm chứng kết quả chạy tải:  
  > - **Ở Load Test (commit `ea7a885`):** Em phát hiện sự lệch pha giữa Console Summariser và Listener do thuộc tính mặc định `summariser.ignore_transaction_controller_sample_result=true`. Em trực tiếp trích xuất số liệu ground truth từ file log `.jtl` thô: Throughput đạt 18.03 req/s, P95 = 22 ms, Error rate 0.00%.  
  > - **Ở Stress Test (commit `482c620`):** Khi tải vượt 120 VUs, hệ thống bắt đầu xuất hiện lỗi HTTP 500. AI nhận định sơ sài rằng do quá tải CPU, nhưng em mở log backend Node.js đối soát và phát hiện mã lỗi thực tế là `SQLITE_BUSY: database is locked`. Em xác định chính xác **Breaking Point tại 130 VUs** do tranh chấp khóa ghi SQLite giữa checkout và login. Đồng thời, em thực thi quy trình dọn dẹp mở khóa tài khoản bằng `manage_sut_db.py unlock` giữa các đợt chạy.  
  > - **Ở Spike Test (commit `9e7bde1`):** AI ban đầu đề xuất mức tải spike chỉ 120 VUs (dưới ngưỡng gãy). Em bác bỏ và chỉ đạo nâng đỉnh spike lên 200 VUs trong 10 giây để thử thách cực hạn. Em đo đạc chính xác thời gian tự phục hồi của hệ thống: Đúng 8 giây sau khi đợt spike lắng xuống, P95 tụt từ 450ms về lại 18–20ms."*
* **4. Phân tích tiếp kết quả sau Review:**
  > *"Toàn bộ kết quả của Task 1 được xác thực 100% từ môi trường thật máy `quocky-linux`. Hệ thống đã bộc lộ rõ giới hạn kiến trúc: Các endpoint đọc (`GET /api/products`) đạt 0.00% lỗi ngay cả ở đỉnh tải 200 VUs, trong khi các endpoint ghi (`POST /api/checkout`) bị sập khóa do SQLite đơn luồng."*
* **5. Kết thúc Phase 4 cho ra sản phẩm gì:**
  > *"Kết thúc Phase 4, em thu được: 3 file log `.jtl` thô nguyên vẹn, 3 thư mục HTML Report, 3 ảnh chụp màn hình kép hiển thị `htop`, và duyệt Commit 5, 6, 7 (hash `ea7a885`, `482c620`, `9e7bde1`)."*

---

### 📌 Phase 5: Kiểm thử Ngâm Endurance Test & Ngưỡng Bền

* **1. Ra lệnh (Prompting):**
  > *"Em yêu cầu AI thiết kế kịch bản kiểm thử ngâm ổn định trong 10–15 phút ở mức tải danh định (60–70% ngưỡng gãy) để tìm ngưỡng bền phần cứng và phân tích trôi dạt bộ nhớ."*
* **2. AI cung cấp gì & Giải thích chi tiết:**
  > *"AI đề xuất kịch bản 30 VUs ngâm trong 11 phút (`23120138_Endurance_20261114.jmx`) và bổ sung tính năng phân tích cửa sổ trượt 60 giây trong script `jtl_stats.py`. Tuy nhiên, AI đưa ra phỏng đoán vô căn cứ rằng server sẽ bị sập OOM tức thời khi chạy ngâm tải."*
* **3. Đoạn Review trực tiếp từ Commit của em (Human Review):**
  > *"Trong commit `e600816` và `37a0710` (nhật ký tương tác #31, #32), em đã kích hoạt Reviewer Gatekeeper Protocol và bác bỏ (`INVALID`) giả thuyết cào bằng của AI:  
  > Em trực tiếp chạy bài test ngâm 11 phút ở 30 VUs liên tục trên terminal, chạy song song `monitor_resources.py` ghi nhận tài nguyên và theo dõi `htop`. Kết quả thu thập hơn 14.000 samples với tỷ lệ lỗi tuyệt đối 0.00%, bác bỏ hoàn toàn giả thuyết sập OOM tức thời của AI.  
  > Em công bố 2 con số ngưỡng bền định lượng bắt buộc: **Max Stable RPS = 18.4 req/s** (P95 = 20 ms) và **Trần bộ nhớ (Memory Ceiling) = 143.56 MB**.  
  > Quan trọng nhất, em phát hiện tốc độ rò rỉ RAM tăng đều đặn **0.284 MB/phút**. Mở trực tiếp mã nguồn `backend/server.js`, em chỉ ra nguyên nhân gốc rễ là biến mảng toàn cục `userCarts[userId]` tích lũy items trong RAM sau mỗi lần gọi `/api/cart` nhưng không hề được giải phóng `delete userCarts[userId]` tại `/api/checkout`."*
* **4. Phân tích tiếp kết quả sau Review:**
  > *"Em đã bóc tách bản chất kỹ thuật: Ở ngắn hạn (11 phút), hệ thống duy trì được tính sẵn sàng cao (High Availability). Nhưng ở dài hạn trong môi trường sản xuất (sau 24–48 giờ chạy liên tục), hiện tượng trôi dạt RAM tuyến tính 0.284 MB/phút này sẽ tích tụ vượt ngưỡng bộ nhớ Node.js dẫn đến Fatal Crash `JavaScript heap out of memory`."*
* **5. Kết thúc Phase 5 cho ra sản phẩm gì:**
  > *"Kết thúc Phase 5, em thu được: File log `logs/*Endurance*.jtl`, file log tài nguyên `logs/endurance-resources.csv`, thư mục `reports/endurance-html/`, ảnh `evidence/endurance-run-monitor.png` và duyệt Commit 8: `test(endurance): document 10-min soak test results...` (hash `37a0710`)."*

---

### 📌 Phase 6: Phân tích AI & Săn Lỗi Hiểu Sai (Misinterpretation Hunt)

* **1. Ra lệnh (Prompting):**
  > *"Em cung cấp file log tóm tắt cho AI qua Prompt P6, yêu cầu AI phân tích hiệu năng và đưa ra các kết luận định lượng."*
* **2. AI cung cấp gì & Giải thích chi tiết:**
  > *"AI đưa ra báo cáo phân tích nhưng chứa đựng nhiều phát biểu nhầm lẫn số liệu và suy diễn sai lệch. Em thu thập toàn bộ các khẳng định có số của AI vào file `claims.json`."*
* **3. Đoạn Review trực tiếp từ Commit của em (Human Review):**
  > *"Trong commit `fb4be89` (nhật ký tương tác #33), em đã xây dựng công cụ đối soát tự động `jtl_compare.py` để so sánh trực tiếp các phát biểu trong `claims.json` với dữ liệu chuẩn `ground_truth.json` trích xuất từ file log thô. Em bắt trọn 3 lỗi sai nghiêm trọng của AI:  
  > **Lỗi thứ nhất (Ngộ nhận Average vs P95):** AI nhìn vào giá trị Average (4 ms) và vội vã khen hệ thống có hiệu năng siêu nhanh, nhầm lẫn tai hại với phân vị P95 (20 ms) và P99 (32 ms). Em chỉ ra rằng trong thương mại điện tử, Average luôn che giấu các request bị nghẽn ở đuôi trễ do bị kéo lại bởi các request đọc siêu nhanh.  
  > **Lỗi thứ hai (Nhầm Connect Time với Latency):** AI ngộ nhận thời gian bắt tay TCP (Connect Time) là độ trễ xử lý nội tại của server, trong khi môi trường kiểm thử chạy trên localhost nên Connect Time thực tế chỉ bằng 0–1 ms.  
  > **Lỗi thứ ba (Hiểu sai nguyên nhân sập lỗi):** AI tuyên bố server bị sập do quá tải CPU, trong khi số liệu log `.jtl` và mã nguồn chứng minh 100% lỗi HTTP 500 xuất phát từ tranh chấp khóa file SQLite `SQLITE_BUSY`."*
* **4. Phân tích tiếp kết quả sau Review:**
  > *"Bảng đối chất Task 2 được hình thành với trích dẫn từng dòng số liệu thô từ file `.jtl`, minh chứng năng lực phản biện vượt trội của người kỹ sư kiểm thử trước các ảo giác của mô hình ngôn ngữ lớn."*
* **5. Kết thúc Phase 6 cho ra sản phẩm gì:**
  > *"Kết thúc Phase 6, em thu được: Bảng đối chất Task 2 hoàn chỉnh trong Mục 4 báo cáo chính, file `claims.json`, `ground_truth_stress.json`, và duyệt Commit 9: `docs(task2): document AI log analysis and misinterpretation hunt` (hash `fb4be89`)."*

---

### 📌 Phase 7: Thẩm định Đề xuất Tối ưu & Báo Bug SUT

* **1. Ra lệnh (Prompting):**
  > *"Em ra lệnh bằng Prompt P7 yêu cầu AI đề xuất các giải pháp kỹ thuật nhằm tối ưu hóa hiệu năng và gỡ bỏ các nút thắt cổ chai của SUT EShop."*
* **2. AI cung cấp gì & Giải thích chi tiết:**
  > *"AI đưa ra 5 khuyến nghị: Bật WAL mode cho SQLite, tăng busy_timeout, tạo Database Indexing, thiết lập Connection Pooling, và dùng Redis Cache."*
* **3. Đoạn Review trực tiếp từ Commit của em (Human Review):**
  > *"Trong các commit `63d73ee` và `7a3d33e`, em mở trực tiếp mã nguồn `backend/database.js` và `backend/server.js` để đối soát tính khả thi:  
  > - **Khả thi (Feasible):** Em phê chuẩn đề xuất bật SQLite WAL mode (`PRAGMA journal_mode = WAL;`) và tăng `busy_timeout = 5000ms`. Đây là giải pháp chính xác 100% vì WAL mode cho phép concurrent readers và 1 writer hoạt động đồng thời mà không nghẽn khóa ghi.  
  > - **Ảo giác (Hallucinated):** Em đanh thép bác bỏ đề xuất Database Indexing và Connection Pooling của AI. Em chỉ ra rằng SQLite là embedded database kết nối file đơn cục bộ, không dùng TCP connection pool; bảng sản phẩm chỉ có 5 dòng thì việc tạo chỉ mục B-Tree là hoàn toàn vô nghĩa và thể hiện sự ảo giác học vẹt của AI.  
  > Đồng thời, em lập 2 GitHub Issues chính thức trên repository nhóm: **Issue #189** (Lỗi logic khóa tài khoản sau 2 lần sai thay vì 3 lần theo SRS) và **Issue #190** (Lỗi rò rỉ RAM do mảng `userCarts` không được dọn dẹp)."*
* **4. Phân tích tiếp kết quả sau Review:**
  > *"Toàn bộ các đề xuất tối ưu được phân loại minh bạch dựa trên thực tế kiến trúc SUT, loại bỏ các ảo giác phi thực tế và đóng góp 2 báo cáo lỗi giá trị cho dự án nhóm."*
* **5. Kết thúc Phase 7 cho ra sản phẩm gì:**
  > *"Kết thúc Phase 7, em thu được: Bảng Triage tối ưu hóa, tài liệu `docs/bug-report.md`, 2 GitHub Issues #189, #190 kèm ảnh minh chứng trong `evidence/bugs/`, và duyệt Commit 10: `docs(triage): complete optimization triage and SUT defect report` (hash `63d73ee`, `7a3d33e`)."*

---

### 📌 Phase 8: Đề xuất Continuous Performance Testing (G9.6 Disrupt)

* **1. Ra lệnh (Prompting):**
  > *"Em yêu cầu AI xây dựng mô hình tích hợp kiểm thử hiệu năng tự động vào quy trình CI/CD nhằm phát hiện sớm suy thoái hiệu năng P95 trên mỗi commit."*
* **2. AI cung cấp gì & Giải thích chi tiết:**
  > *"AI đưa ra sơ đồ luồng chung và đề xuất chạy load test so sánh P95 tự động trên mọi commit trong GitHub Actions."*
* **3. Đoạn Review trực tiếp từ Commit của em (Human Review):**
  > *"Trong commit `746dac5`, em đã trực tiếp thiết kế lại toàn diện mô hình của AI:  
  > Em chỉ ra rằng thiết kế ban đầu của AI quá ngây thơ và sẽ làm tê liệt pipeline phát triển phần mềm. Em xây dựng mô hình theo chuẩn máy trạng thái hữu hạn FSM (Finite State Machine) với cơ chế Dual-Baseline: kết hợp Rolling Baseline 7 ngày để bắt suy thoái tương đối ($\Delta P95 > 15\%$) và Absolute SLA threshold để chặn vi phạm tuyệt đối ($P95 > 2000\text{ ms}$).  
  > Đặc biệt, em đưa ra bài luận phân tích 8 trục Trade-offs sâu sắc, vạch trần hiện tượng **Noisy Neighbors** trên các runner ảo hóa dùng chung của GitHub Actions gây biến động độ trễ và báo động giả (False Alarms), từ đó đề xuất cơ chế retry 2 lần và chiến lược path filtering chỉ chạy test khi có thay đổi ở mã nguồn backend."*
* **4. Phân tích tiếp kết quả sau Review:**
  > *"Đề xuất của em đã nâng tầm từ một kịch bản CI/CD lý thuyết thành một kiến trúc thực tế có tính khả thi cao, bảo đảm cân bằng giữa chi phí hạ tầng, thời gian kéo dài của build pipeline và độ tin cậy của cảnh báo suy thoái hiệu năng."*
* **5. Kết thúc Phase 8 cho ra sản phẩm gì:**
  > *"Kết thúc Phase 8, em thu được: Sơ đồ Mermaid FSM hoàn chỉnh, tài liệu đề xuất chuyên sâu `docs/continuous-performance-testing-proposal.md`, và duyệt Commit 11: `docs(task3): propose continuous perf testing model and trade-offs` (hash `746dac5`)."*

---

### 📌 Phase 9: Đóng gói, Video Demo & Kiểm tra Nộp bài

* **1. Ra lệnh (Prompting):**
  > *"Em yêu cầu AI hỗ trợ kiểm tra tính đầy đủ của toàn bộ gói hồ sơ nộp bài theo tiêu chuẩn nghiêm ngặt của đề bài HW05 và cẩm nang `GEMINI.md`."*
* **2. AI cung cấp gì & Giải thích chi tiết:**
  > *"AI cung cấp script `package_check.py` để quét tự động 27 tiêu chuẩn kiểm tra, hướng dẫn câu lệnh xuất nhật ký Git, và cung cấp script xuất PDF chuẩn A4."*
* **3. Đoạn Review trực tiếp từ Commit của em (Human Review):**
  > *"Em áp dụng nguyên tắc Human Review tối cao:  
  > Em tự tay viết đoạn văn AI Critique dài 257 từ trả lời trực diện 3 câu hỏi cốt lõi vào `docs/ai-critique.md`, tuyệt đối không để AI viết thay.  
  > Em chạy lệnh xuất nhật ký Git chuẩn tác giả `Nguyen Quoc Ky` ra file `docs/git-commit-log.txt`.  
  > Em chạy lệnh `python scripts/package_check.py . 100` để quét toàn bộ cây thư mục. Em chủ động loại bỏ các file PDF do môi trường snap sinh tạm để tự mình xuất bằng công cụ Playwright chuẩn trên host, bảo đảm định dạng trang nhã nhất."*
* **4. Phân tích tiếp kết quả sau Review:**
  > *"Kết quả quét kiểm tra báo **PASS 100% (ĐẠT 27/27 tiêu chí)**: Tất cả kịch bản JMX, file log raw `.jtl`, thư mục HTML report, ảnh minh chứng kép htop đều nguyên vẹn và hợp lệ. Độ dài AI Critique (257 từ) nằm gọn trong khoảng 200–300 từ quy định."*
* **5. Kết thúc Phase 9 cho ra sản phẩm gì:**
  > *"Kết thúc Phase 9, em hoàn tất toàn bộ sản phẩm bài tập: Gói nộp bài **`23120138_HW05_AI_Performance_100.zip`** (18 MB), các tài liệu báo cáo đầy đủ, và 2 video demo trên YouTube."*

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
- **Tập trung vào tính kỷ luật của quy trình:** Luôn nhấn mạnh rằng mọi kết quả do AI tạo ra đều là "bản nháp", chính các công cụ Python độc lập trong Skill và tư duy phản biện của bạn (Reviewer) mới là chốt chặn quyết định tính chính xác của bài kiểm thử.
- **Giọng nói tự tin, dứt khoát:** Đọc theo lời thoại 5 bước đã chuẩn bị sẵn để video mạch lạc, đúng chuẩn phong thái kỹ sư kiểm thử phần mềm chuyên nghiệp!
