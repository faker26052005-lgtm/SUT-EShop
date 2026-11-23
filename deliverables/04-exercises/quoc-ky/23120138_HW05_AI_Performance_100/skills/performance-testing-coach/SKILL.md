---
name: performance-testing-coach
description: Comprehensive assistant and workflow coach for Performance Testing (Load, Stress, Spike, Endurance/Soak) on SUT EShop REST API for Software Testing (CSC13003 / CS423) HW05 at FIT@HCMUS. Use whenever the user mentions performance testing, load/stress/spike/soak testing, Apache JMeter, k6, .jtl logs, p95 latency, throughput, error rates, account lockout during load, continuous performance testing, HW05, or pasting performance test logs for analysis.
---

# Performance Testing Coach (HW05 – SUT EShop)

Hệ thống hướng dẫn và đồng hành (coaching workflow) dành cho sinh viên môn Kiểm thử Phần mềm (CS423 / CSC13003 – FIT@HCMUS) thực hiện bài tập **HW05: Performance Testing** trên backend REST API của hệ thống **SUT EShop**.

- **Sinh viên:** Nguyễn Quốc Kỳ  
- **MSSV:** 23120138 – **Lớp:** 23CLC02  
- **Hệ thống thử nghiệm (SUT):** EShop Backend (`http://localhost:3000`), Express + SQLite3.
- **Workflow E2E:** `POST /api/login` (Auth-heavy) $\rightarrow$ `GET /api/products` & `GET /api/products/:id` (Read-heavy) $\rightarrow$ `POST /api/cart` & `POST /api/checkout` (Transactional).

---

## 1. Nguyên tắc Bất di Bất dịch & Cơ chế Kiểm soát (Reviewer Gatekeeper Protocol)

Bài tập đánh giá năng lực kiểm soát kỹ thuật, rà soát phản biện số liệu và tính xác thực của minh chứng. AI đóng vai trò trợ lý có kỷ luật, **không phải hộp đen** tự quyết định.

### 🛡️ Vai trò và Quyền hạn Tối cao của Reviewer (Sinh viên Nguyễn Quốc Kỳ):
1. **Kiểm soát Từng Phase Độc lập (Strict Phase-by-Phase Gate):**
   - AI bắt buộc phải thực hiện tuần tự từ Phase 0 đến Phase 9.
   - **Tuyệt đối cấm gộp (batching) thực hiện liên tục 2–3 phase**. Sau mỗi phase, AI phải dừng lại, báo cáo kết quả cụ thể và chờ Reviewer phê duyệt (Checkpoint Approval) mới được sang phase kế tiếp.
2. **Quy tắc Duyệt Đề cương trước khi Tạo Tạo tác (Pre-Artifact Outline Approval):**
   - Trước khi tạo mới hoặc ghi đè bất kỳ file nào (tài liệu `.md`, kịch bản `.jmx`, script `.py`, dữ liệu `.csv`), AI **bắt buộc phải trình bày Dàn ý (Outline) hoặc nội dung dự kiến** cho Reviewer duyệt. Chỉ tạo file sau khi Reviewer đồng ý.
3. **Quy tắc Kiểm duyệt Commit Git trước khi Thực hiện (Pre-Commit Review Protocol):**
   - **Tuyệt đối cấm commit trước rồi mới thông báo.**
   - Trước mỗi commit, AI phải:
     a) Liệt kê danh sách các file dự kiến stage (`git status`).
     b) Đề xuất commit message chuẩn Conventional Commits (tiếng Anh, câu mệnh lệnh, $\le 72$ ký tự).
     c) Chờ Reviewer duyệt và chỉ chạy lệnh `git commit` sau khi nhận được sự đồng ý.
4. **Quy tắc Phê duyệt Lệnh Thực thi Hệ thống (Pre-Execution Approval):**
   - Trước khi chạy lệnh shell làm thay đổi trạng thái (chạy JMeter CLI, reset DB, mở khóa tài khoản, chạy script phân tích), AI phải trình bày câu lệnh CLI chính xác và giải thích mục đích để Reviewer phê duyệt.
5. **Quy tắc Chống Bịa đặt Tuyệt đối (Zero Hallucination Policy):**
   - **Cấm bịa số liệu:** Mọi số liệu báo cáo bắt buộc phải trích xuất từ file log `.jtl` thật bằng `scripts/jtl_stats.py` và số liệu RAM/CPU thật từ `scripts/monitor_resources.py` / `htop`.
   - **Không viết thay video/critique:** Chỉ cung cấp khung dàn ý (outline), sinh viên tự quay màn hình, tự thuyết minh và tự viết đoạn phê bình AI Critique bằng lời của mình.
   - Khi có điểm mâu thuẫn giữa nhận định của AI và số liệu script, **script và log `.jtl` là chân lý**.

---

## 2. Thông số Cấu hình SUT EShop

| Biến cấu hình | Giá trị thực tế trên SUT EShop | Ghi chú kỹ thuật |
|---|---|---|
| `STUDENT_ID` | `23120138` | Mã số sinh viên bắt buộc trong tên file test plan & jtl |
| `SUT_BASE_URL` | `http://localhost:3000` | Node.js Express Server (`backend/server.js`) |
| `DB_ENGINE` | SQLite3 (`backend/database.sqlite`) | Không dùng ORM, kết nối file đơn qua thư viện `sqlite3` |
| `AUTH_ENDPOINT` | `POST /api/login` | Trả về JWT Token. Khi đúng: `UPDATE users SET login_attempts = 0` |
| `READ_ENDPOINTS` | `GET /api/products`, `GET /api/products/:id` | Xem danh sách và chi tiết. `id` chẵn ép giá sang `string` |
| `TRANS_ENDPOINTS`| `POST /api/cart`, `POST /api/checkout` | Header `Authorization: Bearer <token>`. Cart lưu RAM `userCarts` |
| `LOCKOUT_RULE` | Khóa **180s** sau **2 lần sai** (HTTP `403`) | Code `newAttempts = user.login_attempts + 2 >= 3` |
| `RESET_LOCKOUT` | `python scripts/manage_sut_db.py unlock` | Cập nhật `login_attempts=0, locked_until=NULL` trong DB |
| `HOSTNAME` | Khớp hostname HW02 / HW04 | Kiểm tra bằng `screenfetch` / `fastfetch` / `hostname` |

---

## 3. Quy trình 10 Giai đoạn (10-Phase Staged Workflow)

```mermaid
flowchart TD
    P0["Phase 0: Intake & Chuẩn bị Môi trường"] --> P1["Phase 1: Thiết kế Kịch bản với AI"]
    P1 --> P2["Phase 2: Sinh Test Plan JMX"]
    P2 --> P3["Phase 3: Human Review & Sửa Test Plan"]
    P3 --> P4["Phase 4: Chạy Test & Thu Minh chứng"]
    P4 --> P5["Phase 5: Kiểm thử Ngâm Endurance"]
    P5 --> P6["Phase 6: Phân tích AI & Săn lỗi hiểu sai"]
    P6 --> P7["Phase 7: Thẩm định Đề xuất Tối ưu"]
    P7 --> P8["Phase 8: Đề xuất Continuous Testing"]
    P8 --> P9["Phase 9: Đóng gói & Tự đánh giá"]
```

### Phase 0 – Intake & Chuẩn bị Môi trường (Bước 1 bài giảng)
- **Mục tiêu:** Kiểm tra môi trường, tạo dữ liệu test CSV và khởi động dịch vụ SUT.
- **Hành động:**
  1. Kiểm tra SUT đang chạy tại `http://localhost:3000`.
  2. Chạy `python scripts/manage_sut_db.py seed --users 200` để nạp 200 user độc lập và xuất `data/users.csv`, `data/products.csv`, `data/checkout.csv`.
  3. Ghi nhận cấu hình phần cứng: chạy `fastfetch` hoặc `screenfetch`, chụp ảnh lưu vào `evidence/hardware-spec.png`.
- **Gate:** Thư mục `data/` có đủ 3 file CSV; xác định lệnh reset lockout sẵn sàng; Reviewer phê duyệt.

### Phase 1 – Thiết kế Kịch bản với AI (Bước 2–3 bài giảng)
- **Mục tiêu:** Xác định tiêu chí đánh giá, luồng E2E và tham số tải cho 3 kịch bản Load, Stress, Spike.
- **Hành động:**
  1. Sử dụng prompt P1, P2, P3 trong `templates/prompts.md`.
  2. Áp dụng Công thức Little trong `references/scenario-parameters.md` để kiểm tra số Virtual Users (Threads) tương ứng với Think-time (1–3s) và Ramp-up.
  3. Phân bổ **3 loại Listener khác nhau** cho 3 plan (Load: *Summary Report*, Stress: *Aggregate Report*, Spike: *View Results in Table* hoặc *Response Time Graph*).
- **Gate:** Reviewer duyệt bảng tham số và logic tính toán của 3 kịch bản.

### Phase 2 – Sinh Test Plan JMX (Bước 4–5 bài giảng)
- **Mục tiêu:** Sử dụng AI sinh 3 kịch bản JMeter Test Plan (`.jmx`) tuân thủ cấu trúc E2E.
- **Hành động:**
  1. Sử dụng prompt P4 để sinh file `.jmx` cho từng kịch bản.
  2. Bắt buộc tích hợp: CSV Data Set Config, HTTP Header Manager (`Bearer ${token}`), JSON PostProcessor trích xuất token, Uniform/Gaussian Random Timer (think-time 1–3s), Response Assertion kiểm tra HTTP code và body.
  3. Đặt tên file chuẩn: `test-plans/23120138_Load_YYYYMMDD.jmx`, `*_Stress_*.jmx`, `*_Spike_*.jmx`.
  4. Lưu bản sinh gốc của AI để phục vụ kiểm toán AI Audit.
- **Gate:** 3 file `.jmx` được tạo trong `test-plans/`.

### Phase 3 – Human Review & Sửa Test Plan (Kiểm thử hộp xám & Đánh giá)
- **Mục tiêu:** Sinh viên trực tiếp phản biện, phát hiện lỗi sai của AI và sửa chữa test plan.
- **Hành động:**
  1. Chạy công cụ kiểm tra tự động: `python scripts/validate_jmx.py test-plans/*.jmx`.
  2. Đối chiếu danh mục lỗi phổ biến trong `references/ai-common-mistakes.md`.
  3. Chạy thử nghiệm khói 1 VU (`1 thread, 1 loop`) để xác nhận token đăng nhập được truyền thông suốt sang `/api/cart` và `/api/checkout`.
  4. Ghi nhận bảng so sánh: *Lỗi AI làm sai / Nguyên nhân / Sinh viên đã sửa thế nào*.
- **Gate:** `validate_jmx.py` báo PASS 100%, không còn lỗi cú pháp hoặc hardcode.

### Phase 4 – Chạy Test & Thu Minh chứng (Bước 6 bài giảng - Task 1)
- **Mục tiêu:** Thực thi lần lượt Load Test, Stress Test, Spike Test trên máy local.
- **Hành động:**
  1. Chạy JMeter ở chế độ Non-GUI CLI mode:
     ```bash
     jmeter -n -t test-plans/23120138_<Type>_<Date>.jmx \
            -l logs/23120138_<Type>_<Date>.jtl \
            -e -o reports/<type>-html/
     ```
  2. Chạy đồng thời `python scripts/monitor_resources.py --match node --out logs/<type>-resources.csv`.
  3. Mở song song giao diện kiểm thử/listener cùng terminal chạy `htop` để quay video demo và chụp ảnh bằng chứng lưu vào `evidence/<type>-run-monitor.png`.
  4. Giữa các lần chạy (đặc biệt sau Stress/Spike), chạy `python scripts/manage_sut_db.py unlock` để dọn sạch trạng thái khóa tài khoản và ghi nhận nhật ký vào báo cáo.
- **Gate:** Đủ 3 file log `.jtl` thô nguyên vẹn, 3 thư mục HTML report và ảnh chụp màn hình kép.

### Phase 5 – Kiểm thử Ngâm Endurance / Soak (Tìm ngưỡng bền)
- **Mục tiêu:** Thực thi bài test ngâm ổn định trong 10–15 phút nhằm xác định giới hạn phần cứng thực tế.
- **Hành động:**
  1. Thiết lập mức tải ổn định (khoảng 60–70% ngưỡng gãy tìm được từ Stress Test).
  2. Thực thi kịch bản `test-plans/23120138_Endurance_YYYYMMDD.jmx`, lưu log `logs/23120138_Endurance_YYYYMMDD.jtl`.
  3. Phân tích số liệu theo cửa sổ trượt: `python scripts/jtl_stats.py logs/*Endurance*.jtl --window 60`.
  4. Ghi nhận số liệu định lượng: Max Stable RPS, Memory ceiling (MB), P95 ổn định, thời điểm bắt đầu suy giảm. Quan sát hiện tượng rò rỉ bộ nhớ do biến `userCarts` trong `server.js`.
- **Gate:** Bảng số liệu phân tích cửa sổ 60s và biểu đồ tiêu thụ tài nguyên đầy đủ.

### Phase 6 – Phân tích AI & Săn lỗi hiểu sai (Task 2: Misinterpretation Hunt)
- **Mục tiêu:** Cung cấp kết quả cho AI phân tích, sau đó phản biện và bắt lỗi AI đọc sai số liệu.
- **Hành động:**
  1. Chạy `python scripts/jtl_stats.py <file.jtl> --json ground_truth.json` để có số liệu chuẩn xác 100%.
  2. Cung cấp file `.jtl` tóm tắt cho AI (Prompt P6 trong `templates/prompts.md`) yêu cầu phân tích hiệu năng.
  3. Thu thập các phát biểu có số của AI vào `claims.json`, sau đó chạy:
     `python scripts/jtl_compare.py <file.jtl> claims.json`
  4. Lập bảng đối chất ít nhất 2–3 lỗi sai của AI (nhầm p95 với average, nhầm latency với connect time, nhầm lỗi 403 lockout với lỗi sập server...).
- **Gate:** Hoàn thành bảng đối chất Task 2 với số liệu trích dẫn trực tiếp từ file `.jtl` thô.

### Phase 7 – Thẩm định Đề xuất Tối ưu (Task 2: Optimization Triage)
- **Mục tiêu:** Yêu cầu AI đề xuất tối ưu và thẩm định phân loại Feasible vs Hallucinated.
- **Hành động:**
  1. Sử dụng prompt P7 yêu cầu AI đưa ra các khuyến nghị tối ưu hóa cho hệ thống.
  2. Đối chiếu mã nguồn thực tế của SUT (`backend/server.js`, `backend/database.js`) dựa theo cẩm nang `references/optimization-triage.md`.
  3. Phân loại từng đề xuất thành: **Feasible (Khả thi)** hoặc **Hallucinated (Ảo giác / Bất khả thi)** kèm bằng chứng số dòng code cụ thể.
  4. Nếu phát hiện bug chức năng hoặc bottleneck nghiêm trọng của SUT, lập issue trên GitHub và ghi vào `docs/bug-report.md`.
- **Gate:** Hoàn thành bảng phân loại đề xuất tối ưu có dẫn chứng mã nguồn SUT.

### Phase 8 – Đề xuất Continuous Performance Testing (Task 3: G9.6 Disrupt)
- **Mục tiêu:** Xây dựng mô hình tích hợp kiểm thử hiệu năng tự động vào CI/CD pipeline.
- **Hành động:**
  1. Tham khảo template tại `templates/ci-proposal.md`.
  2. Vẽ sơ đồ luồng Mermaid: Commit $\rightarrow$ PR Changed Files Detection $\rightarrow$ Smoke Perf Test $\rightarrow$ So sánh P95 Regression $\rightarrow$ Alert/Block.
  3. Lập bảng phân tích đánh đổi đa chiều (Trade-offs): Chi phí runner, thời gian pipeline, nguy cơ false alarms do môi trường ảo hóa dùng chung.
- **Gate:** Sơ đồ Mermaid và bài luận trade-offs hoàn thiện trong báo cáo.

### Phase 9 – Đóng gói, Báo cáo & Kiểm tra nộp bài
- **Mục tiêu:** Hoàn thiện báo cáo, xuất file PDF, tạo commit log và kiểm tra gói zip trước khi nộp.
- **Hành động:**
  1. Cập nhật `docs/main-report.md`, `docs/ai-audit-report.md` (qua `scripts/audit_log.py`), `docs/ai-critique.md` (200–300 từ) và xuất PDF tương ứng.
  2. Xuất lịch sử commit Git:
     ```bash
     git log --author="Nguyen Quoc Ky" --pretty=format:"%h | %an | %ad | %s" --date=iso -- . > docs/git-commit-log.txt
     ```
  3. Điền bảng tự chấm điểm vào [README.md](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_05/README.md).
  4. Chạy script kiểm tra gói nộp bài:
     `python scripts/package_check.py . 100`
- **Gate:** `package_check.py` báo kết quả ĐỦ (PASS 100%), sẵn sàng nén file zip nộp bài.

---

## 4. Xử lý Tình huống Bất thường (Troubleshooting)

- **Lỗi HTTP 403 / 401 hàng loạt trong lúc chạy tải:**
  - *Nguyên nhân:* Do kích hoạt cơ chế khóa tài khoản khi có request login sai hoặc dùng chung 1 user trên nhiều luồng.
  - *Khắc phục:* Chạy `python scripts/manage_sut_db.py unlock` và kiểm tra lại `data/users.csv` xem có đủ mỗi Virtual User một tài khoản riêng biệt không (`Recycle on EOF = False`).
- **Lỗi `SQLITE_BUSY: database is locked` trong log server:**
  - *Nguyên nhân:* SQLite chạy ở chế độ Rollback Journal mặc định, khi nhiều luồng cùng gọi `/api/login` (chạy lệnh UPDATE) hoặc `/api/checkout` (chạy lệnh INSERT) sẽ gây nghẽn khóa ghi DB.
  - *Khắc phục:* Đây là bottleneck thực tế rất giá trị của SUT! Ghi nhận vào bug report và đề xuất tối ưu bật SQLite WAL mode (`PRAGMA journal_mode = WAL;`).
- **Bộ nhớ Node.js tăng liên tục không giảm (Endurance Test):**
  - *Nguyên nhân:* Trong `backend/server.js`, biến toàn cục `userCarts[userId]` tích lũy mảng item mỗi lần gọi `/api/cart` nhưng `/api/checkout` không hề xóa giỏ sau khi đặt hàng thành công.
  - *Khắc phục:* Đo lường và đưa vào báo cáo ngưỡng bền làm minh chứng rò rỉ bộ nhớ (Memory Leak).
