# HW05 – Performance Testing (EShop Backend API)

* **Student ID**: `23120183`
* **Repository**: `https://github.com/faker26052005-lgtm/SUT-EShop` (Branch: `hw05/23120183`)
* **JMeter Performance Testing Demo Video (Task 1, ≥ 6 mins)**: `https://youtu.be/lULvMtaQHLA`
* **Agent Skill End-to-End Demo Video (Section 7)**: `https://youtu.be/vgBV_9iFga8`

---

## 1. Self-Assessment Table (Bảng Tự Đánh Giá)

| No. | Criteria | Grade | Self-Assessed Grade | Evidence / Location |
| :-: | :--- | :---: | :---: | :--- |
| **1** | **Task 1 — Load testing** | 30 | **30** | `plans/23120183_Load_20261120.jmx`, `results/23120183_Load_20261123_210137.jtl` & `_html/`, Listener: *Summary Report* |
| **2** | **Task 1 — Stress testing** | 20 | **20** | `plans/23120183_Stress_20261120.jmx` (Stepped 100→600 users), `results/23120183_Stress_20261123_210613.jtl` & `_html/`, Listener: *Aggregate Report* |
| **3** | **Task 1 — Spike testing** | 20 | **20** | `plans/23120183_Spike_20261120.jmx` (Baseline + 560 Spike + Recovery), `results/23120183_Spike_20261123_211135.jtl` & `_html/`, Listener: *View Results Tree* |
| **4** | **Task 2 — AI analysis + misinterpretation hunt (with correct values from raw logs)** | 10 | **10** | `docs/Task2_AI_Analysis_Critique.md` & `docs/Main_Report.md` (Section 4) |
| **5** | **Task 3 — Continuous Performance Testing proposal (G9.6)** | 10 | **10** | `docs/Task3_Continuous_Perf_Proposal.md` & `docs/Main_Report.md` (Section 5) |
| **6** | **Agent Skills** | 10 | **10** | `.agent/skills/performance-testing/` + Demo Video `https://youtu.be/vgBV_9iFga8` |
| | **Total** | **100** | **100** | |

---

## 2. Test Summary Report (Báo Cáo Tóm Tắt Kết Quả)

### 2.1. Endpoint Groups Covered (Luồng Web Admin E2E — Không trùng lặp với nhóm)
1. **Auth-heavy (`FR-02`, `FR-12`)**: `POST /api/login` (`OnceOnlyController`, CSV credentials, extract JWT `$.token`).
2. **Read-heavy (`FR-18`, `FR-19`)**: `GET /api/admin/orders` (`LEFT JOIN orders & users`) → `GET /api/admin/users`.
3. **Transactional & Cleanup (`FR-14`, `FR-15`)**: `POST /api/categories` (UUID) → `POST /api/products` → `DELETE /api/products/:id` → `DELETE /api/categories/:id`.

### 2.2. Scenarios Run & Quantitative Metrics (Trích xuất từ raw `.jtl`)

| Scenario | Threads / Pattern | Duration | HTTP Samples | Throughput (RPS) | Avg (ms) | p95 (ms) | p99 (ms) | Max (ms) | Error % (SLA) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Load** | `80` users (ramp `20s`) | `119.2s` | `8,682` | **`72.84 req/s`** | `11.1` | `25.0` | `48.0` | `742` | **`0.00%`** (`0`) |
| **Stress** | `100 → 200 → 400 → 600` (4 bậc × `30s`) | `121.2s` | `44,774` | **`369.29 req/s`** | `501.0` | `1,567.0` | `1,826.0` | `2,544` | **`0.27%`** (`120`) |
| **Spike** | `40` nền (`120s`) + `560` burst (`30–60s`, ramp `3s`) | `119.1s` | `18,304` | **`153.73 req/s`** | `789.8` | `1,464.0` | `1,736.0` | `1,875` | **`0.00%`** (`0`) |
| **Endurance** | `320` users (ramp `30s`, **10 phút**) | `599.6s` | `215,554` | **`359.51 req/s`** | `368.1` | `1,016.0` | `3,092.0` | `6,090` | **`2.87%`** (`6,184`) |

### 2.3. Endurance Threshold (Ngưỡng chịu đựng trên phần cứng `ANHTUSBLAZE` — Core i5-10300H, 8GB RAM)
* **Maximum Stable Throughput (10 phút, 0% HTTP 5xx)**: **`359.51 req/s`** tại **`320` concurrent users** (`215,554` HTTP requests, `100% HTTP 200`, `2.87%` vượt ngưỡng SLA `2,000 ms`).
* **Zero-SLA-Breach Sustained Threshold**: **`143.51 req/s`** tại **`80` concurrent users** trong 10 phút (`86,009` requests, `p95 = 286.0 ms`, `0.00%` lỗi).
* **Backend Resource Ceiling (`node.exe`)**:
  * **CPU Usage**: `4% – 6%` (Node.js Single-Thread Event Loop bị giới hạn bởi SQLite Disk I/O Wait).
  * **Memory Ceiling (RAM đỉnh)**: `1% – 2%` (`~90 – 150 MB` trên `8.0 GB` RAM), ổn định suốt 10 phút (**không có Memory Leak**).

### 2.4. Bugs & Performance Issues Identified
1. **SQLite Write-Lock Contention (Performance Issue)**: Chế độ journal mặc định của SQLite gây nghẽn đuôi (`p99 = 3,092 ms` ở Endurance `320` users) khi nhiều luồng `POST/DELETE` chạy đồng thời.
2. **Missing Role-Based Access Control Middleware (Security/Functional Issue in `server.js`)**: `POST /api/products`, `PUT /api/products/:id`, `DELETE /api/products/:id` thiếu middleware `authenticateToken`, và các route `/api/admin/*` chưa kiểm tra `req.user.role === 'admin'`.
3. **Aggressive Lockout Increment (`server.js` line 60)**: `newAttempts = user.login_attempts + 2` khiến tài khoản bị khóa chỉ sau **2 lần** nhập sai mật khẩu thay vì 3 lần.

---

## 3. Cấu trúc Thư mục Nộp bài (`tests/performance/`)

* `README.md` — Bảng tự đánh giá & báo cáo tóm tắt.
* `data/` — Dữ liệu CSV có quote chuẩn (`users.csv`, `categories.csv`, `products.csv`).
* `plans/` — Bộ 4 file JMeter Test Plans (`23120183_Load_20261120.jmx`, `Stress`, `Spike`, `Endurance`).
* `results/` — Raw `.jtl` logs đầy đủ và các thư mục HTML Dashboard Report (`_html`).
* `docs/Main_Report.md` — Báo cáo chính đầy đủ (Task 1, Task 2, Task 3, Agent Skill).
* `docs/Task2_AI_Analysis_Critique.md` — Chi tiết Task 2.
* `docs/Task3_Continuous_Perf_Proposal.md` — Chi tiết Task 3 & Mermaid Flowchart.
* `docs/AI_Critique.md` — Đoạn văn phê bình AI (280 từ).
* `docs/AI_Audit_Report.md` — Nhật ký kiểm toán AI bắt buộc.
* `docs/git_commit_log.txt` — Lịch sử Git commit theo từng bước thực hiện.
