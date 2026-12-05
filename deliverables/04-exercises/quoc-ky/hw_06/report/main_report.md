# HW06 – Báo Cáo Kiểm Thử API (EShop SUT)

| Thông tin | Chi tiết |
| :--- | :--- |
| **Sinh viên thực hiện** | Quốc Kỳ — `23120138` |
| **Môn học** | Kiểm thử Phần mềm (Software Testing) — FIT@HCMUS |
| **Hệ thống kiểm thử (SUT)** | EShop (`http://localhost:3000`) — [eshop-sut](https://github.com/ttbhanh/eshop-sut) |
| **Public GitHub Repository** | [faker26052005-lgtm/SUT-EShop](https://github.com/faker26052005-lgtm/SUT-EShop) (`deliverables/04-exercises/quoc-ky/hw_06/`) |
| **Video Demo Agent Skill** | _TBD (YouTube Link)_ |
| **Công cụ sử dụng** | Postman, Newman (`newman-reporter-htmlextra`), GitHub Actions, Antigravity AI |

---

## 1. Tóm Tắt Điều Hành & Tự Đánh Giá (Executive Summary)

### 1.1. Bảng Tổng Hợp Kết Quả Kiểm Thử (Test Summary)

| Chỉ số | API 1 (`POST /api/login`) | API 2 (`POST /api/apply-coupon`) | API 3 (`PUT /api/admin/orders/:id/status`) | Tổng cộng |
| :--- | :---: | :---: | :---: | :---: |
| Số TC do AI/Skill sinh (mục tiêu ≥ 35) | **43** | _TBD_ | **63** (65 sau tách bước) | _TBD_ |
| Audit: `VALID` / `PASS WITH NOTE` | **4** | _TBD_ | **51** (`PASS WITH NOTE`) | _TBD_ |
| Audit: `INVALID` | **1** | _TBD_ | **0** | _TBD_ |
| Audit: `INCOMPLETE` / `REVISE` | **38** | _TBD_ | **14** (`REVISE`) | _TBD_ |
| Số TC tự bổ sung — Extend (mục tiêu ≥ 5) | **9** | _TBD_ | **15** | _TBD_ |
| Tổng số TC đã thực thi | **52** (`226` assertions) | _TBD_ | **80** (`149` req / `396` assertions) | _TBD_ |
| Passed | **194** assertions | _TBD_ | **369** assertions | _TBD_ |
| Failed (Defects / Assertions) | **32** assertions | _TBD_ | **27** assertions | _TBD_ |
| Số Bug thật đã báo cáo (GitHub Issues) | **5** (`#196`–`#200`) | _TBD_ | **4** (`#206`–`#209`) | _TBD_ |

### 1.2. Bảng Tự Đánh Giá (Self-Assessment)

| STT | Tiêu chí | Điểm tối đa | Điểm tự đánh giá |
| :---: | :--- | :---: | :---: |
| 1 | API 1 (`POST /api/login`) — full pipeline (generate + audit + extend + execute + bugs) | 30 | _TBD_ |
| 2 | API 2 (`POST /api/apply-coupon`) — full pipeline (generate + audit + extend + execute + bugs) | 30 | _TBD_ |
| 3 | API 3 (`PUT /api/admin/orders/:id/status`) — full pipeline (generate + audit + extend + execute + bugs) | 30 | _TBD_ |
| 4 | Agent Skills (AI-driven test generator) | 10 | _TBD_ |
| | **Tổng cộng** | **100** | **_TBD_** |

---

## 2. Kiến Trúc SUT, Chiến Lược & Bộ 3 API Đã Chọn

### 2.1. Tổng Quan SUT EShop & Môi Trường Thực Thi

- **Backend Stack:** Node.js + Express + SQLite, chạy mặc định tại `http://localhost:3000`.
- **Cơ chế xác thực:** JWT Token gửi qua header `Authorization: Bearer <token>`.
- **Tài khoản seed mặc định:**
  - User thường: `test@eshop.com` / `Test1234!`
  - Admin: `admin@eshop.com` / `Admin123!`
- **Cơ chế reset dữ liệu:** `backend/database.js` gọi `initDatabase()` mỗi khi khởi động `server.js`, giúp đưa cơ sở dữ liệu về trạng thái seed sạch giữa các đợt chạy kiểm thử.

### 2.2. Danh Sách 3 API Đã Chọn (Pool A / B / C)

Bộ 3 API được chọn trải đều trên 3 Pool theo đúng quy định và đã đối chiếu với các thành viên trong nhóm để đảm bảo **không trùng bộ 3 API**:

| Pool | Feature ID | Endpoint | Yêu cầu bảo mật liên quan | Lý do chiến lược |
| :--- | :--- | :--- | :--- | :--- |
| **Pool A** *(Auth, Profile, Products)* | `FR-02` | `POST /api/login` | `SEC-01`, `SEC-05` | Có cơ chế trạng thái **khóa tài khoản sau ≥ 3 lần sai liên tiếp (30 giây)**, kiểm tra SQL Injection (`SEC-05`), bảo mật dữ liệu mật khẩu (`SEC-01`), thông báo lỗi không rò rỉ nguyên nhân. |
| **Pool B** *(Cart, Checkout, Coupon, Orders)* | `FR-09` | `POST /api/apply-coupon` | `SEC-02`, `SEC-05` | Giàu **Domain Partitions & Boundary Values** theo 5 điều kiện `C1–C5`, biên ngưỡng `>=`, hai công thức tính giảm giá (`percent` / `fixed`), kiểm tra JWT (`C4`, `SEC-02`) và nguy cơ IDOR qua `user_id`. |
| **Pool C** *(Web Admin)* | `FR-18`, `FR-10`, `FR-12` | `PUT /api/admin/orders/:id/status` | `SEC-02`, `SEC-03` | Bao phủ trọn vẹn **Order State Machine 5×5** (`FR-10`, với `delivered`/`canceled` là trạng thái kết thúc) và kiểm soát phân quyền **Admin Role (`SEC-03`)** chống leo thang đặc quyền. |

### 2.3. Tóm Tắt Test Basis Theo Đặc Tả Gốc

Chi tiết đầy đủ được đối chiếu từ `specs/api_specification.md` và `specs/system_requirements_specification.md` (lưu tham khảo tại `report/selected_apis.md`):

- **API 1 — `POST /api/login` (`FR-02`):**
  - Input: `{ "email", "password" }`.
  - Quy tắc: Sai mỗi lần tăng bộ đếm đúng 1 đơn vị; sai liên tiếp ≥ 3 lần tạm khóa 30 giây; thông báo lỗi không để lộ chi tiết nguyên nhân; đăng nhập thành công trả về `token` JWT và `user` (không lộ mật khẩu); truy vấn SQL dùng Parameterized Query (`SEC-05`).
- **API 2 — `POST /api/apply-coupon` (`FR-09`):**
  - Input: `{ "code", "total_amount", "user_id" }` + Header `Authorization: Bearer <token>`.
  - 5 điều kiện bắt buộc: **C1** mã tồn tại & `is_active = 1`, **C2** còn hạn (`expired_at`), **C3** `total_amount >= min_order_amount`, **C4** JWT hợp lệ, **C5** số lượt đã dùng `< max_uses_per_user`.
  - Công thức: `percent` (`total × discount_value / 100`), `fixed` (`discount_value`), `final_amount = total - discount_amount`.
  - Mã seed mẫu: `SAVE10` (10%, ngưỡng 300k, max 1), `BIGBUY` (50k, ngưỡng 500k, max 1), `VIP100` (100k, ngưỡng 300k, max 2), `EXPIRED` (20%, hạn 2020-01-01).
- **API 3 — `PUT /api/admin/orders/:id/status` (`FR-18`, `FR-10`, `FR-12`):**
  - Header: `Authorization: Bearer <token>` với `role = 'admin'`. Input: `{ "status" }` thuộc `{pending, confirmed, shipping, delivered, canceled}`.
  - Quy tắc chuyển trạng thái (`FR-10`):

```mermaid
stateDiagram-v2
    [*] --> pending
    pending --> confirmed : Admin xác nhận
    pending --> canceled : User / Admin hủy
    confirmed --> shipping : Admin giao hàng
    confirmed --> canceled : User / Admin hủy
    shipping --> delivered : Admin hoàn tất
    delivered --> [*] : Final State
    canceled --> [*] : Final State
```

---

## 3. Thiết Kế AI-Driven Test Generator & Agent Skill (G9.5)

### 3.1. Sơ Đồ Kiến Trúc (Self-Drawn Diagram)

![AI-Driven API Test Generator Architecture](../generator/architecture_diagram.png)

*(Sơ đồ kiến trúc tự thiết kế và tự vẽ, mô tả luồng xử lý từ đặc tả đầu vào qua các tầng phân rã, sinh test đa chặng có checkpoint, cổng kiểm chứng Human-in-the-loop và xuất Postman/Excel.)*

### 3.2. Pseudocode & Triển Khai Agent Skill

- **Pseudocode chi tiết:** Xem [pseudocode.md](../generator/pseudocode.md) — định nghĩa rõ cấu trúc dữ liệu (`EndpointSpec`, `TestCase`, `AuditFlag`), quy trình sinh test tuần tự theo từng kỹ thuật và cơ chế kiểm chứng chống hallucination.
- **Agent Skill tái sử dụng:** Triển khai tại `.agent/skills/eshop-api-test-generator/SKILL.md`, ép buộc quy trình từng chặng có checkpoint duyệt của người dùng:
  1. Intake & Test Basis Extraction
  2. Domain Partitions (EP & BVA)
  3. Functional Cases
  4. State Transitions & Side-effects
  5. Security (`SEC-01..07` & OWASP API Top 10)
  6. Contract & JSON Schema Validation
  7. Coverage Gate (≥ 35 TC) & Export

### 3.3. Video Demo & Cải Tiến Skill

- **Video Demo (YouTube):** _TBD_
- **Cải tiến rút ra sau khi áp dụng thực tế trên 3 API:** _TBD_

---

## 4. Kết Quả Kiểm Thử Chi Tiết Cho 3 API

### 4.1. API 1 — `POST /api/login` (Pool A — `FR-02`)

#### 4.1.1. Generate with AI (Agent Skill)
Áp dụng tuần tự `eshop-api-test-generator` qua 7 bước có `CHECKPOINT` (Bước 0 Intake $\to$ Bước 1 EP/BVA $\to$ Bước 2 FUNC $\to$ Bước 3 STATE `FR-02` $\to$ Bước 4 SEC-01..07 $\to$ Bước 5 SCHEMA $\to$ Bước 6 Coverage Check), thu được **43 test cases** (`work/login/testcases.json`):

| Nhóm (`group`) | Kỹ thuật (`technique`) | Số lượng TC | Nội dung trọng tâm |
| :--- | :--- | :---: | :--- |
| **`FUNC`** | `EP` (7) + `NEG` (16) | **23** | Đăng nhập user/admin seed, email chưa đăng ký, sai mật khẩu, case/whitespace, sai cấu trúc email, missing/`""`/`null`/type mismatch, robustness, Unicode, trường thừa, `Content-Type`, malformed JSON |
| **`STATE`** | `STATE` (8) | **8** | State machine `FR-02` Lockout: sai 2 lần chưa khóa, ngưỡng khóa 3 lần (30s), đăng nhập đúng/sai trong cửa sổ 30s, tự mở khóa sau 30s, reset bộ đếm, phạm vi lockout (account vs IP) |
| **`SEC`** | `SEC` (8) | **8** | SQLi (`SEC-05`), không rò rỉ `password`/`hash` (`SEC-01`), User Enumeration (`FR-02`), toàn vẹn JWT (`SEC-02`), XSS vô hại (`SEC-04`), chống lộ SQLite stack trace (`SEC-05`) |
| **`SCHEMA`** | `SCHEMA` (4) | **4** | JSON Schema `200 OK` (`tv4`), `Content-Type: application/json`, cấu trúc JSON lỗi, SLA `< 2000ms` |
| **Tổng cộng** | | **43** | Đạt chỉ tiêu `≥ 35` TC/API |

#### 4.1.2. Human Review & Audit (G9.3)
Kết quả rà soát 43 test cases do AI/Skill sinh ra ([login_testcases_reviewed.xlsx](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_06/testcases/login_testcases_reviewed.xlsx)):

| Nhãn Audit (`verdict`) | Số lượng | Tỷ lệ | Nguyên nhân chính & Cách hiệu chỉnh |
| :--- | :---: | :---: | :--- |
| **`VALID`** | **4** | 9.3% | `LOGIN-FUNC-001`, `LOGIN-STATE-001`, `LOGIN-SEC-004`, `LOGIN-SCHEMA-002` — đúng contract và assertion đầy đủ |
| **`INCOMPLETE`** | **38** | 88.4% | 35 ca còn `SPEC-UNCLEAR` ở `expected_status`/hành vi SUT; một số ca gộp đa bước (`SEC-005`, `SEC-006`), thiếu precondition (`FUNC-020`), chưa kiểm tra role thực tế (`FUNC-021`), hoặc payload bị email validator chặn trước tầng DB/sink (`SEC-001/002/007`). Đã probe SUT thực tế (`http://localhost:3000/api/login`) để chốt `401`/`403` và tinh chỉnh toàn bộ cấu trúc testcase (giữ nguyên các assertion bắt bug tiềm ẩn). |
| **`INVALID`** | **1** | 2.3% | `LOGIN-SCHEMA-004`: AI nhầm `responseTime < 2000ms` đơn lẻ với SLA P95 `< 2000ms`. Đã đổi mục tiêu sang *smoke check độ trễ đơn lẻ* theo `GEMINI.md` §3. |

#### 4.1.3. Extend — Human-Designed Test Cases (G9.4)
Bổ sung **9 test cases Manual** (`LOGIN-EXT-001` $\to$ `LOGIN-EXT-009`, nâng tổng số lên **52 test cases**: 43 AI + 9 Manual):

| ID | Nhóm | Nội dung kiểm thử | Lý do AI/Skill bỏ sót |
| :--- | :---: | :--- | :--- |
| `LOGIN-EXT-001` | `SEC` | Kiểm tra JWT claim `exp` (thời hạn token) | AI chỉ kiểm tra sự tồn tại và chữ ký token, chưa phân tích chính sách TTL/claims |
| `LOGIN-EXT-002` | `SEC` | Từ chối JWT với thuật toán `alg: none` | AI mới kiểm tra sửa 1 ký tự signature, bỏ qua tấn công algorithm confusion |
| `LOGIN-EXT-003` | `SEC` | Từ chối JWT có chữ ký rỗng (`header.payload.`) | Chưa tách riêng trường hợp signature bị xóa hoàn toàn |
| `LOGIN-EXT-004` | `FUNC` | Root JSON body là Array `[]` thay vì Object | Phân vùng của AI chỉ xét field trong JSON object, bỏ qua kiểu root body (dễ gây lỗi destructuring `req.body`) |
| `LOGIN-EXT-005` | `FUNC` | Root JSON body là `null` | Chưa kiểm tra JSON hợp lệ về cú pháp nhưng root là `null` (khác malformed JSON) |
| `LOGIN-EXT-006` | `SEC` | Nested object/operator (`{"$gt": ""}`) trong `email`/`password` | AI chỉ thử `null`/primitive type, bỏ qua object/operator lồng nhau |
| `LOGIN-EXT-007` | `SEC` | Không rò rỉ trường nội bộ (`login_attempts`, `locked_until`, `reset_token`) trong `user` | AI chỉ kiểm tra `password`/`password_hash`/`salt`, bỏ sót các trường trạng thái bảo mật nội bộ |
| `LOGIN-EXT-008` | `STATE` | Phân biệt Fixed vs Sliding Lockout Window (sai ở giây 25, đúng ở giây 32) | AI chỉ test trước/trong/sau 30s, chưa kiểm tra tác động gia hạn timer khi sai trong lúc đang khóa |
| `LOGIN-EXT-009` | `STATE` | Race Condition khi gửi đồng thời 3 request sai chạm ngưỡng khóa | Bộ test tuần tự của AI không bộc lộ lỗi lost update ở bộ đếm `login_attempts` |

#### 4.1.4. Execution (Postman & Newman)
- **Bộ script triển khai:** [login.postman_collection.json](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_06/postman/login.postman_collection.json) (52 test cases chia 4 folder: `SCHEMA`, `SEC`, `FUNC`, `STATE`) + [login.postman_environment.json](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_06/postman/login.postman_environment.json) (`base_url = http://localhost:3000`, `student_id = 23120138`).
- **Full API Test Anatomy:**
  - Collection Pre-request Script tiêm `X-Student-Id: 23120138` và ghi `console.log`.
  - Post-response Test Scripts kiểm tra đầy đủ: HTTP Status Code, Body Values, JSON Schema (`tv4`), Header `Content-Type: application/json`, Latency `< 2000ms`, và Side-effects (`pm.sendRequest` tới `GET /api/users/me`, đối chiếu User Enumeration, giả mạo JWT `alg: none` / chữ ký rỗng, gửi song song `Promise.all`).
- **Kết quả thực thi Newman (`newman-reporter-htmlextra` — [login_report.html](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_06/newman-reports/login_report.html)):**

| Chỉ số Newman (`04/12/2026 09:26:50`) | Giá trị |
| :--- | :---: |
| **Host / Environment** | `http://localhost:3000` (`login-env`) |
| **Total Requests** | **56** (`0` failed) |
| **Total Assertions** | **226** |
| **Passed Assertions** | **194** (85.8%) |
| **Failed Assertions** | **32** (14.2%) |
| **Skipped Tests** | **0** |
| **Total Run Duration / Avg Response Time** | `822ms` / `1ms` |

- **Phân tích các ca FAIL:**
  1. **Lỗi thật của SUT (`SEC-01`, `SEC-02`, Error Handling):**
     - `LOGIN-SCHEMA-001`, `LOGIN-SEC-004`, `LOGIN-FUNC-002`: Response `200 OK` trả về `user.password` dạng plaintext.
     - `LOGIN-EXT-007`: Response `200 OK` rò rỉ thêm các trường quản trị nội bộ (`login_attempts`, `locked_until`, `reset_token`).
     - `LOGIN-EXT-001`: JWT phát hành thiếu claim `exp` (chỉ có `id`, `role`, `iat`).
     - `LOGIN-FUNC-022` (`Content-Type: text/plain`): Trả `500` (`text/html`) lộ stack trace `TypeError`.
     - `LOGIN-FUNC-023` (malformed JSON) & `LOGIN-EXT-005` (root `null`): Trả `400` (`text/html`) lộ stack trace `SyntaxError`.
  2. **Lỗi khóa dây chuyền do bug `FR-02` của SUT:** SUT không reset `login_attempts` về `0` sau khi đăng nhập thành công (`200 OK`) hoặc sau khi hết khóa `30s`, nên ngay sau `LOGIN-SEC-003`, tài khoản `test@eshop.com` bị khóa `403` liên tiếp cho các ca sau đó (`SEC-005` dính `403` vs `401`, cụm `FUNC` và `STATE`).

#### 4.1.5. Defects Discovered
Chi tiết xem tại [bug_report.md](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_06/report/bug_report.md):

| Bug ID | Tóm tắt lỗi | Mức độ | Phát hiện bởi | GitHub Issue |
| :--- | :--- | :---: | :--- | :--- |
| `BUG-LOGIN-001` | Response `200 OK` lộ `user.password` plaintext & trường nội bộ (`login_attempts`, `locked_until`, `reset_token`) | Critical | AI (`SEC-004`, `SCHEMA-001`) + **Manual (`EXT-007`)** | [#196](https://github.com/faker26052005-lgtm/SUT-EShop/issues/196) |
| `BUG-LOGIN-002` | `Content-Type: text/plain` trả `500` HTML kèm stack trace `TypeError` | Major | AI (`FUNC-022`) | [#197](https://github.com/faker26052005-lgtm/SUT-EShop/issues/197) |
| `BUG-LOGIN-003` | Malformed JSON & root `null` trả `400` HTML kèm stack trace `SyntaxError` | Major | AI (`FUNC-023`) + **Manual (`EXT-005`)** | [#198](https://github.com/faker26052005-lgtm/SUT-EShop/issues/198) |
| `BUG-LOGIN-004` | Không reset `login_attempts` về `0` sau `200 OK` / hết khóa `30s` | Major | AI (`STATE-*`, `SEC-005`) | [#199](https://github.com/faker26052005-lgtm/SUT-EShop/issues/199) |
| `BUG-LOGIN-005` | JWT token phát hành thiếu claim thời hạn `exp` | Minor | **Manual (`EXT-001`)** *(AI bỏ sót)* | [#200](https://github.com/faker26052005-lgtm/SUT-EShop/issues/200) |

---

### 4.2. API 2 — `POST /api/apply-coupon` (Pool B — `FR-09`)

#### 4.2.1. Generate with AI (Agent Skill)
_TBD_

#### 4.2.2. Human Review & Audit (G9.3)
_TBD_

#### 4.2.3. Extend — Human-Designed Test Cases (G9.4)
_TBD_

#### 4.2.4. Execution (Postman & Newman)
_TBD_

#### 4.2.5. Defects Discovered
_TBD_

---

### 4.3. API 3 — `PUT /api/admin/orders/:id/status` (Pool C — `FR-18`, `FR-10`, `FR-12`)

#### 4.3.1. Generate with AI (Agent Skill)
Áp dụng tuần tự `eshop-api-test-generator` qua các bước có checkpoint (`Bước 0 Intake` $\to$ `Bước 1 EP/BVA` $\to$ `Bước 2 FUNC` $\to$ `Bước 3 STATE` $\to$ `Bước 4 SEC-01..07` $\to$ `Bước 5 SCHEMA` $\to$ `Bước 6 Coverage Check`):
- **Tổng số TC AI/Skill sinh ban đầu:** **63** (`FUNC`: 32, `STATE`: 14, `SEC`: 13, `SCHEMA`: 4), đạt $\ge 35$ TC.
- Bảo toàn danh sách **9 mục `SPEC-UNCLEAR`** (mã HTTP thành công/lỗi, schema response, thứ tự Auth/AuthZ/Existence, data integrity khi fail, ambiguity `shipping -> canceled`, kiểu `:id`, idempotency, case/whitespace `status`, và request metadata).

#### 4.3.2. Human Review & Audit (G9.3)
Toàn bộ 63 TC được rà soát thủ công tại [order-status_testcases_reviewed.xlsx](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_06/testcases/order-status_testcases_reviewed.xlsx):
- **Phân bố Verdict:** `PASS WITH NOTE`: **51** | `REVISE`: **12** (sau khi tách `ORDER-STATE-001` thành 3 bước tuần tự `001`/`015`/`016`, tổng số TC sau tinh chỉnh là **65** với `51` `PASS WITH NOTE` và `14` `REVISE`).
- **Các hiệu chỉnh chính:**
  - Bỏ nhãn `BVA` sai căn cứ ở `ORDER-FUNC-006/007/008` (`:id = 0, 1, 2`), chuyển thành robustness/fixture probe.
  - Tách `ORDER-STATE-001` (`pending -> confirmed -> shipping -> delivered`) thành 3 ca thực thi tuần tự (`ORDER-STATE-001`, `015`, `016`).
  - Gắn nhãn `[HTTP-METADATA]` (`ORDER-FUNC-027`), `[EXPLORATORY]` (`ORDER-SEC-010`, `013`, `ORDER-SCHEMA-001`, `002` — bỏ schema placeholder `{additionalProperties:true}`), và `[OUT OF SCOPE - PERF]` (`ORDER-SCHEMA-004`).

#### 4.3.3. Extend — Human-Designed Test Cases (G9.4)
Sinh viên tự thiết kế bổ sung **15 test cases** (`ORDER-EXT-001` $\to$ `ORDER-EXT-015`) tại [order-status_testcases_extended.xlsx](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_06/testcases/order-status_testcases_extended.xlsx), nâng tổng suite lên **80 test cases**:
- **Các góc khuất khai thác & lý do AI bỏ sót:**
  - *State-pair & Terminal matrix (`ORDER-EXT-001..005`):* AI chỉ chọn ví dụ đại diện, bỏ sót idempotency `pending/shipping/canceled` và tổ hợp **`canceled -> delivered`** (`EXT-005`).
  - *JSON root shape & Duplicate key (`ORDER-EXT-006..009`):* AI chỉ test `[]` ở root, bỏ sót scalar `"confirmed"`, `123`, `null` và duplicate key `{"status":"confirmed","status":"delivered"}`.
  - *HTTP Contract (`ORDER-EXT-010..011`):* `application/x-www-form-urlencoded` và method mismatch `PATCH`.
  - *Concurrency, Replay & Recovery (`ORDER-EXT-012..014`):* 2 request song song (`confirmed` vs `canceled`), replay sau `pending -> confirmed`, và recovery sau transition lỗi.
  - *Validation Precedence (`ORDER-EXT-015`):* Admin token + `:id = 999999` + `status = "completed"`.

#### 4.3.4. Execution (Postman & Newman)
- **Bộ script triển khai:** [order-status.postman_collection.json](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_06/postman/order-status.postman_collection.json) (**83 requests**: 3 Setup + 80 Testcases chia 4 folder `SCHEMA`, `SEC`, `FUNC`, `STATE`) + [order-status.postman_environment.json](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_06/postman/order-status.postman_environment.json).
- **Kết quả thực thi Newman (`newman-reporter-htmlextra` — [order-status_report.html](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_06/newman-reports/order-status_report.html)):**
  - **Host / Environment:** `http://localhost:3000` (`order-status-env`)
  - **Total Requests:** **149** (`0` failed)
  - **Total Assertions:** **396** — **Passed:** **369** (93.2%) | **Failed:** **27** (6.8% trên **10 test cases**, đều là lỗi thật của SUT)

#### 4.3.5. Defects Discovered
Chi tiết xem tại [bug_report.md](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_06/report/bug_report.md):

| Bug ID | Tóm tắt lỗi | Mức độ | Phát hiện bởi | GitHub Issue |
| :--- | :--- | :---: | :--- | :--- |
| `BUG-ORDER-001` | Broken Function-Level AuthZ (`SEC-03`): User thường (`role="user"`) gọi được API Admin | Critical | AI (`SEC-008`, `SEC-010`) | [#206](https://github.com/faker26052005-lgtm/SUT-EShop/issues/206) |
| `BUG-ORDER-002` | Terminal State Bypass (`FR-10`): Đơn `canceled` vẫn chuyển được sang `delivered` | Major | **Human Extend (`EXT-005`)** *(AI bỏ sót)* | [#207](https://github.com/faker26052005-lgtm/SUT-EShop/issues/207) |
| `BUG-ORDER-003` | `Content-Type: text/plain` / `form-urlencoded` gây crash `500 TypeError` & lộ HTML | Major | AI (`FUNC-028`) + **Manual (`EXT-010`)** | [#208](https://github.com/faker26052005-lgtm/SUT-EShop/issues/208) |
| `BUG-ORDER-004` | Malformed JSON, Top-level Scalar/Null hoặc `PATCH` trả về HTML thay vì JSON | Minor | AI (`FUNC-030`) + **Manual (`EXT-006..008, 011`)** | [#209](https://github.com/faker26052005-lgtm/SUT-EShop/issues/209) |

---

## 5. Khai Thác Tính Năng Postman & Bằng Chứng Anti-AI-Cheat

### 5.1. Bằng Chứng Header `X-Student-Id: 23120138`

- Collection-level Pre-request Script tự động gắn `X-Student-Id: 23120138` cho mọi request và ghi log ra Postman Console (`X-Student-Id = 23120138`, `Host = localhost:3000`).
- Ảnh chụp Postman Console: ![Postman Console X-Student-Id](images/postman_console_x_student_id.png)

### 5.2. Tổng Hợp Các Tính Năng Postman Đã Sử Dụng

| Tính năng Postman | Phạm vi áp dụng trong bài | Minh chứng |
| :--- | :--- | :--- |
| Workspaces & Collections/Folders | Phân tầng theo 3 API và nhóm kỹ thuật kiểm thử | Xem chi tiết Mục 5.5 |
| Environments & Variables | `base_url`, `student_id`, `mock_base_url`/`url`, trích xuất động `user_token`, `admin_token`, `order_id` | Xem chi tiết Mục 5.6 |
| Pre-request & Post-response Scripts | Gắn `X-Student-Id`, cô lập dữ liệu, assert 5 lớp kiểm chứng | Xem chi tiết Mục 5.1 & 5.7 |
| JSON Schema Validation | Kiểm chứng contract dữ liệu trả về bằng `tv4` | Xem chi tiết Mục 5.8 |
| Data-Driven Testing (CSV/JSON) | Chạy 30 bộ dữ liệu Domain Partitions & BVA qua CSV + Newman `-d` cho cả 3 API | Xem chi tiết Mục 5.3 |
| Mock Server | Giả lập phản hồi chuẩn theo đặc tả API | Xem chi tiết Mục 5.4 |
| Monitor | Theo dõi định kỳ health/contract của bộ kiểm thử | Xem chi tiết Mục 5.4 |
| OpenAPI 3.0 & Specs | Chuyển đổi đặc tả 3 API sang chuẩn OpenAPI 3.0.3 & sinh API Documentation | Xem chi tiết Mục 5.9 |
| Saved Examples (Multi-status) | Bổ sung response mẫu `200 OK` và các mã lỗi `401`, `400`, `403` | Xem chi tiết Mục 5.4 & 5.10 |
| Postman Visualizer & Workflow | Render bảng HTML bằng `pm.visualizer.set()` và rẽ nhánh `pm.execution.setNextRequest()` | Xem chi tiết Mục 5.10 |

### 5.3. Chi Tiết Triển Khai Data-Driven Testing (CSV + Newman `-d`)

Triển khai bộ dữ liệu CSV tách biệt theo từng API với cơ chế **cô lập dữ liệu (Test Isolation)** trong Pre-request Script (tự đăng ký tài khoản mới cho mỗi iteration của `POST /api/login` để tránh khóa 30s dây chuyền; tự tạo đơn hàng mới và đưa về trạng thái nền cho mỗi iteration của `PUT /api/admin/orders/:id/status`):

| API | Iterations | Requests | Assertions | Passed | Failed |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `POST /api/login` | 8 | 12 | 40 | **40** (100%) | **0** |
| `POST /api/apply-coupon` | 12 | 13 | 65 | **58** (89.2%) | **7** |
| `PUT /api/admin/orders/:id/status` | 10 | 32 | 44 | **44** (100%) | **0** |

- **Danh sách tệp cấu hình & báo cáo Data-Driven:**
  - **API 1 (`POST /api/login`):**
    - Data CSV: [login_ddt.csv](../postman/data/login_ddt.csv)
    - Collection: [data-driven-login.postman_collection.json](../postman/data-driven-login.postman_collection.json)
    - Newman Report: [ddt_login_report.html](../newman-reports/ddt_login_report.html)
  - **API 2 (`POST /api/apply-coupon`):**
    - Data CSV: [apply_coupon_ddt.csv](../postman/data/apply_coupon_ddt.csv)
    - Collection: [data-driven.postman_collection.json](../postman/data-driven.postman_collection.json)
    - Newman Report: [ddt_apply_coupon_report.html](../newman-reports/ddt_apply_coupon_report.html)
  - **API 3 (`PUT /api/admin/orders/:id/status`):**
    - Data CSV: [order_status_ddt.csv](../postman/data/order_status_ddt.csv)
    - Collection: [data-driven-order-status.postman_collection.json](../postman/data-driven-order-status.postman_collection.json)
    - Newman Report: [ddt_order_status_report.html](../newman-reports/ddt_order_status_report.html)

- **Phát hiện từ bộ Data-Driven `apply-coupon`:** 7 assertion fail đều phản ánh đúng **2 lỗi thật của SUT** tại `http://localhost:3000`:
  1. `DDT-01` (`SAVE10`, `total_amount = 500,000`): SUT tính sai công thức giảm giá `%`, trả về `discount_amount = -4500000` thay vì `50000`.
  2. `DDT-02` (`SAVE10`, `300,000`) & `DDT-05` (`BIGBUY`, `500,000`): Lỗi off-by-one (`>` thay vì `>=`) khiến đơn hàng đạt đúng ngưỡng `min_order_amount` bị từ chối với HTTP `400`.

### 5.4. Chi Tiết Triển Khai Mock Server & Postman Monitor

- **Collection & Saved Examples:** [mock-contract.postman_collection.json](../postman/mock-contract.postman_collection.json) (mô phỏng phản hồi `200 OK` chuẩn đặc tả cho cả 3 API: `POST /api/login`, `POST /api/apply-coupon`, `PUT /api/admin/orders/1/status`).
- **Postman Mock Server (`HW06-EShop-Mock`):**
  - Mock URL: `https://cd579a41-3e9b-4780-a8de-3ec0a96e3a2a.mock.pstmn.io`
  - Kết quả chạy qua Collection Runner: **1 Iteration, 3 Requests, 12/12 Tests Passed (0 Failed, 0 Errors)**, Avg. Response Time `688 ms`, Postman Console ghi nhận đầy đủ `X-Student-Id = 23120138`.
  - Ảnh minh chứng: ![Postman Mock Server](images/postman_mock_server.png)
- **Postman Monitor (`HW06 – Contract Mock & Monitor`):**
  - Trạng thái: **`Healthy`**, đã thực thi **3 runs** (`08:51 AM` – `08:52 AM, 05/12/2026`) tại region `US (East)`.
  - Kết quả lần chạy mới nhất: **0 failed tests, 0 errors, 3 total requests, 12/12 Passed**.
  - Ảnh minh chứng: ![Postman Monitor](images/postman_monitor.png)

### 5.5. Chi Tiết Workspaces, Collections & Folders

- **Workspace:** Toàn bộ bộ kiểm thử được quản lý tập trung trong `Quốc Kỳ Nguyễn's Workspace` (hiển thị ở thanh điều hướng trái trong [postman_mock_server.png](images/postman_mock_server.png)).
- **Cấu trúc Collections:**
  - **3 Collection chính theo từng API:**
    - [login.postman_collection.json](../postman/login.postman_collection.json) (`POST /api/login`)
    - [apply-coupon.postman_collection.json](../postman/apply-coupon.postman_collection.json) (`POST /api/apply-coupon`)
    - [order-status.postman_collection.json](../postman/order-status.postman_collection.json) (`PUT /api/admin/orders/:id/status`)
  - **3 Collection Data-Driven:** `data-driven-login`, `data-driven` (`apply-coupon`), `data-driven-order-status`.
  - **1 Collection Contract Mock & Monitor:** [mock-contract.postman_collection.json](../postman/mock-contract.postman_collection.json).
- **Quy ước phân tầng Folders:** Mỗi collection chính được tổ chức nhất quán theo thứ tự thực thi: `00_Setup` (khởi tạo token & seed data) $\to$ `SCHEMA` $\to$ `SEC` $\to$ `FUNC` $\to$ `STATE`.

### 5.6. Chi Tiết Environments & Variables

Tách biệt các file Environment theo phạm vi thực thi để tránh xung đột biến giữa các bộ chạy:
- [login.postman_environment.json](../postman/login.postman_environment.json)
- [apply-coupon.postman_environment.json](../postman/apply-coupon.postman_environment.json)
- [order-status.postman_environment.json](../postman/order-status.postman_environment.json)
- Environment `HW06-EShop-Mock` trên Postman Cloud/App (phục vụ Mock Server & Monitor).

| Nhóm biến | Tên biến tiêu biểu | Cơ chế gán & Mục đích |
| :--- | :--- | :--- |
| **Biến tĩnh (Static)** | `base_url`, `student_id`, `url` / `mock_base_url` | Cấu hình host SUT (`http://localhost:3000` hoặc Mock URL) và MSSV (`23120138`). |
| **Biến động trích xuất (`pm.environment.set`)** | `token`, `user_token`, `user_id`, `admin_token`, `order_pending_id`, `order_confirmed_id`, `order_shipping_id`, `order_delivered_id`, `order_canceled_id`, `fresh_order_id` | Tự động lưu JWT và ID đơn hàng từ `00_Setup` hoặc Pre-request để truyền cho các bước kiểm thử kế tiếp. |
| **Biến bảo mật & DDT (`pm.environment.set` / `pm.variables.set`)** | `alg_none_admin_token`, `expired_admin_token`, `future_nbf_admin_token`, `no_role_token`, `ddt_code`, `ddt_total_amount`, `ddt_login_email`, `ddt_order_id` | Tạo JWT biến dị phục vụ kiểm thử `SEC-02/03` và nạp tham số từng dòng CSV trong Data-Driven Testing. |

### 5.7. Chi Tiết Pre-request & Post-response Scripts (Full API Test Anatomy)

- **Pre-request Scripts:**
  1. **Collection-level (Anti-AI-Cheat):** Tự động `upsert` header `X-Student-Id: 23120138` cho mọi request và ghi log `X-Student-Id` + `Host` ra Postman Console.
  2. **Request-level (`pm.sendRequest`):** Cô lập dữ liệu kiểm thử trước khi gọi endpoint chính (tự đăng ký tài khoản mới qua `POST /api/register` cho `login` DDT; tự tạo đơn hàng mới qua `POST /api/cart` + `POST /api/checkout` và chuyển trạng thái nền cho `order-status`).
- **Post-response Scripts (5 lớp kiểm chứng chuẩn):**

| Thành phần kiểm chứng | Kỹ thuật triển khai trong `pm.test(...)` |
| :--- | :--- |
| **1. HTTP Status Code** | `pm.response.to.have.status(...)` hoặc `pm.expect(pm.response.code).to.be.within(400, 499)` (với các nhánh `SPEC-UNCLEAR`). |
| **2. Body Values** | Kiểm tra giá trị nghiệp vụ (`discount_amount`, `final_amount`, `order.status`, `message`) và chặn thông báo lỗi rò rỉ stack trace (`TypeError`, `SyntaxError`, `SQLITE_ERROR`, `<html`). |
| **3. JSON Schema** | `tv4.validate(pm.response.json(), schema)` kiểm tra cấu trúc, kiểu dữ liệu và trường bắt buộc. |
| **4. Headers & Latency** | Kiểm tra `Content-Type` chứa `application/json` và `pm.expect(pm.response.responseTime).to.be.below(2000)`. |
| **5. Side-effects** | Gọi `pm.sendRequest` đối chiếu trạng thái thực tế trong hệ thống (ví dụ kiểm tra `GET /api/users/me`, đối chiếu persistence sau transition lỗi). |

### 5.8. Chi Tiết JSON Schema Validation (`tv4`)

- Sử dụng thư viện `tv4` tích hợp sẵn trong cả Postman Runner và Newman CLI để kiểm chứng hợp đồng cấu trúc dữ liệu trả về của cả 3 API chính, 3 bộ Data-Driven và bộ Contract Mock.
- Ngoài kiểm tra các trường bắt buộc (`required`) và kiểu dữ liệu (`type`), schema còn dùng ràng buộc phủ định `"not": {"anyOf": [...]}` để tự động phát hiện rò rỉ dữ liệu nhạy cảm (`SEC-01`). Ví dụ trích từ `LOGIN-SCHEMA-001`:

```json
{
  "type": "object",
  "required": ["message", "token", "user"],
  "properties": {
    "message": { "type": "string" },
    "token": { "type": "string", "minLength": 1 },
    "user": {
      "type": "object",
      "required": ["id", "name", "email", "role"],
      "properties": {
        "id": { "type": "integer" },
        "name": { "type": "string" },
        "email": { "type": "string" },
        "role": { "type": "string" }
      },
      "not": {
        "anyOf": [
          { "required": ["password"] },
          { "required": ["password_hash"] },
          { "required": ["salt"] }
        ]
      }
    }
  }
}
```

### 5.9. Chuyển Đổi Đặc Tả OpenAPI 3.0 & API Documentation

- **Tệp đặc tả:** [openapi.yaml](../postman/openapi.yaml) (chuẩn **OpenAPI 3.0.3**, version `1.0.0`).
- **Nội dung bao phủ:**
  - Khai báo `servers` (`http://localhost:3000` và Mock Server URL `https://cd579a41-3e9b-4780-a8de-3ec0a96e3a2a.mock.pstmn.io`), `securitySchemes` (`bearerAuth` JWT), và header `X-Student-Id` (`23120138`).
  - Định nghĩa đầy đủ `paths` và `components.schemas` (8 schemas) cho 3 API (`POST /api/login`, `POST /api/apply-coupon`, `PUT /api/admin/orders/{id}/status`), đánh dấu rõ các điểm chưa đặc tả bằng `x-spec-unclear` (không tự suy diễn contract).
- **Kiểm chứng trên Postman (`Specs` tab):** Import thành công vào Postman App, vượt qua kiểm tra cú pháp OpenAPI 3.0 và tự sinh tài liệu API Documentation cho 3 endpoint.
- **Ảnh minh chứng:** ![Postman OpenAPI 3.0 Spec](images/postman_openapi_spec.png)

### 5.10. Tính Năng Nâng Cao: Visualizer, Conditional Workflow & Multi-status Examples

- **Multi-status Saved Examples:** Bổ sung đầy đủ các cặp response mẫu (happy path `200 OK` + error path `401 Unauthorized`, `400 Bad Request`, `403 Forbidden`) vào [mock-contract.postman_collection.json](../postman/mock-contract.postman_collection.json) cho cả 3 API.
- **Conditional Workflow (`pm.execution.setNextRequest`) & Postman Visualizer (`pm.visualizer.set`):**
  - **Collection triển khai:** [advanced-workflow.postman_collection.json](../postman/advanced-workflow.postman_collection.json) (`apply-coupon-env`, `http://localhost:3000`).
  - **Luồng rẽ nhánh động:** `Step 1` (`POST /api/login`) xác thực thành công `200 OK` $\to$ tự động trích xuất `user_token`/`user_id` và gọi `pm.execution.setNextRequest('Step 2 – Apply Coupon (Visualizer)')`; sau khi `Step 2` hoàn tất, gọi `pm.execution.setNextRequest(null)` để kết thúc, **bỏ qua `Step 3 – Fallback Error Handler`**. Kết quả Runner (`09:15:02 AM`): **1 Iteration, 2 Requests, 6/6 Tests Passed (`407ms`)**.
  - **Postman Visualizer:** Tại `Step 2` (`VIP100`, `total_amount = 350,000`), script dùng `pm.visualizer.set(...)` render bảng HTML trực quan ngay trong tab **Visualization** (`Discount: 100,000 VND`, `Final Amount: 250,000 VND`, `X-Student-Id: 23120138`).
  - **Ảnh minh chứng:**
    - Tab Visualize: ![Postman Visualizer](images/postman_visualizer.png)
    - Collection Runner (`setNextRequest`): ![Postman Workflow Runner](images/postman_workflow_runner.png)

### 5.11. Ý Nghĩa Các Tính Năng & Quy Trình API-First Trên Postman

Các tính năng Postman đã triển khai không hoạt động rời rạc mà liên kết thành một **quy trình kiểm thử API khép kín (API-First Testing Workflow)** từ lúc chuẩn hóa đặc tả đến khi giám sát sau triển khai:

```mermaid
flowchart LR
    A["OpenAPI 3.0 (Spec)"] --> B["Workspace, Collections & Examples"]
    B --> C["Mock Server (Shift-Left)"]
    C --> D["Environments, Scripts & Data-Driven"]
    D --> E["Runner / Newman (SUT Thực Tế)"]
    E --> F["CI/CD (GitHub Actions)"]
    F --> G["Monitor (Giám Sát Định Kỳ)"]
```

| Tính năng Postman | Vai trò & Giá trị mang lại trong API Testing |
| :--- | :--- |
| **OpenAPI 3.0 (`openapi.yaml`)** | Chuẩn hóa bản hợp đồng (API Contract) máy đọc được làm Single Source of Truth; phát hiện sớm lỗ hổng đặc tả (`x-spec-unclear`) và tự sinh tài liệu API. |
| **Workspaces, Collections & Folders** | Tổ chức test suite theo thứ tự phụ thuộc (`00_Setup` $\to$ `SCHEMA` $\to$ `SEC` $\to$ `FUNC` $\to$ `STATE`), dễ bảo trì và chạy hồi quy theo từng nhóm kỹ thuật. |
| **Mock Server & Saved Examples** | Hỗ trợ **Shift-Left Testing**: giả lập phản hồi backend theo đặc tả (cả `200` và `400`/`401`/`403`) để kiểm chứng sớm test script trước khi backend xong hoặc đối chứng khi SUT có bug. |
| **Environments & Dynamic Variables** | Tách cấu hình môi trường (`localhost:3000`, Mock, CI/CD) khỏi logic test; tự động truyền token và ID động (`user_token`, `admin_token`, `order_id`) giữa các request. |
| **Pre-request & Post-response Scripts** | Tự động hóa chuẩn bị dữ liệu cô lập (**Test Isolation**), gắn header `X-Student-Id`, và kiểm chứng đủ 5 lớp Anatomy (Status, Body, Schema, Headers/Latency, Side-effects). |
| **JSON Schema Validation (`tv4`)** | Phát hiện nhanh breaking changes về cấu trúc/kiểu dữ liệu và ngăn rò rỉ trường nhạy cảm (`password`, `password_hash`, `salt`) thông qua ràng buộc phủ định. |
| **Data-Driven Testing (CSV + Newman `-d`)** | Tách test data khỏi test script, cho phép 1 script chạy lặp qua nhiều bộ EP/BVA để mở rộng độ phủ và bắt lỗi tính toán/biên. |
| **Conditional Workflow & Visualizer** | `setNextRequest()` điều hướng luồng E2E động theo kết quả thực tế; `visualizer.set()` biến JSON thô thành bảng báo cáo trực quan ngay trong Postman. |
| **Postman Monitor** | Tự động hóa **Synthetic Monitoring** theo lịch từ cloud để phát hiện sớm API downtime, suy giảm độ trễ hoặc lệch contract sau khi triển khai. |

---

## 6. Tích Hợp CI/CD (GitHub Actions + Newman)

- **Workflow file:** [`.github/workflows/hw06-newman-ci.yml`](../../../../.github/workflows/hw06-newman-ci.yml)
- **Báo cáo CI/CD chi tiết:** [`report/cicd_report.md`](./cicd_report.md)
- **Cơ chế hoạt động:** Pipeline tự động cài đặt `backend/` (`npm ci`), khởi chạy `node server.js` và chờ cổng `3000` sẵn sàng (`wait-on`), sau đó chạy Newman kèm `newman-reporter-htmlextra` cho cả 3 API (`data-driven-login`, `advanced-workflow`, `data-driven-order-status`) và upload báo cáo HTML lên GitHub Actions Artifacts (`if: always()`).

![Kiến trúc Pipeline CI/CD Newman trên GitHub Actions](./images/ci-newman-workflow.png)

| Kịch bản | Commit | GitHub Actions Run | Trạng thái | Assertions (Pass / Fail) | Minh chứng |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **Sample Run 1 (All Passing)** | [`d1e45c5`](https://github.com/faker26052005-lgtm/SUT-EShop/commit/d1e45c5) | [Run #47469961117](https://github.com/faker26052005-lgtm/SUT-EShop/actions/runs/47469961117) | **PASS** | **90 / 0** | `ci_run1_pass_summary.png`, `ci_run1_pass_logs.png` |
| **Sample Run 2 (1 Failing Test Case)** | [`ab8b710`](https://github.com/faker26052005-lgtm/SUT-EShop/commit/ab8b710) | [Run #47470526287](https://github.com/faker26052005-lgtm/SUT-EShop/actions/runs/47470526287) | **FAIL** | **90 / 1** | `ci_run2_fail_summary.png`, `ci_run2_fail_logs.png` |

> **Giải thích Run 2 (`1 Failure`):** Step `Run Strict Defect Assertion` chạy [`postman/ci-strict-defect-check.postman_collection.json`](../postman/ci-strict-defect-check.postman_collection.json) với assertion `[CI-DEFECT-01]` kiểm tra biên `SAVE10` (`order_amount = 300000`) theo SRS `FR-09`. SUT trả `400 Bad Request` thay vì `200 OK` (do lỗi so sánh `>`), khiến pipeline dừng với exit code `1` và vẫn upload artifact báo cáo HTML.

---

## 7. Tổng Hợp Lỗi (Bug Report & GitHub Issues)

- **Báo cáo bug chi tiết:** Xem `report/bug_report.md`
- **Trang GitHub Issues:** [SUT-EShop Issues](https://github.com/faker26052005-lgtm/SUT-EShop/issues)

| Bug ID | Endpoint | Mức độ (Severity) | Nguồn phát hiện (AI / Human Extend) | Link GitHub Issue |
| :---: | :--- | :---: | :---: | :--- |
| _TBD_ | _TBD_ | _TBD_ | _TBD_ | _TBD_ |

---

## 8. Hướng Dẫn Chạy Lại (Reproducibility)

Hướng dẫn ngắn giúp giảng viên/TA tái lập toàn bộ quá trình thực thi bộ kiểm thử trên máy local:

### Bước 1: Khởi động EShop SUT Backend
```bash
cd backend
npm install
node server.js
```
Xác nhận server lắng nghe tại `http://localhost:3000` (mỗi lần restart sẽ tự động reset DB SQLite về dữ liệu seed mặc định).

### Bước 2: Import vào Postman (Chạy tương tác & xem Console)
1. Mở Postman → **Import** file Collection (`postman/HW06_EShop_23120138.postman_collection.json`) và Environment (`postman/HW06_EShop_Local.postman_environment.json`).
2. Chọn Environment `HW06_EShop_Local` (chứa `base_url = http://localhost:3000`, `student_id = 23120138`).
3. Mở **Postman Console** (`Ctrl+Alt+C`), chạy Collection hoặc từng folder và kiểm tra header `X-Student-Id: 23120138`.

### Bước 3: Chạy tự động bằng Newman CLI & Xuất HTML Report
```bash
# Cài đặt Newman và htmlextra reporter (nếu chưa có)
npm install -g newman newman-reporter-htmlextra

# Chạy toàn bộ bộ kiểm thử và xuất báo cáo HTML
newman run postman/HW06_EShop_23120138.postman_collection.json \
  -e postman/HW06_EShop_Local.postman_environment.json \
  -r cli,htmlextra \
  --reporter-htmlextra-export newman-reports/HW06_Newman_Report_23120138.html
```
*(Nếu chạy bộ Data-Driven riêng, bổ sung cờ `-d postman/data/<file>.csv` cho folder tương ứng.)*

---

## 9. AI Critique & AI Audit Report (Phụ Lục Bắt Buộc)

### 9.1. AI Critique (200–300 từ)

_TBD — Đồng bộ nguyên văn từ `ai-audit/AI_Critique.md` (đã kiểm đếm số từ chính xác trong khoảng 200–300 từ)._

### 9.2. AI Audit Report

- **Khai báo:** *"I use AI tools for the following tasks,"* — chi tiết danh sách công cụ và nhật ký đầy đủ mọi phiên tương tác (Tool, Ngày giờ, Prompt, AI Output) được lưu tại [AI_Audit_Report.md](../ai-audit/AI_Audit_Report.md) (và bản PDF đính kèm trong gói nộp).

---

## 10. Tài Liệu Tham Khảo & Chỉ Mục Artifacts Đính Kèm

### 10.1. Tài Liệu Tham Khảo
- ISTQB Foundation Level Syllabus (Latest Edition).
- Hardman, P. (2025). *A Post-AI Learning Taxonomy*.
- Anthropic (2025). *Building Reliable AI Test Agents*.
- EShop SUT Specifications: `specs/api_specification.md` & `specs/system_requirements_specification.md`.

### 10.2. Danh Mục Artifacts Trong Gói Nộp
- `README.md` — Bảng Self-Assessment & Test Summary.
- `report/main_report.md` & `report/main_report.pdf` — Báo cáo chính.
- `report/cicd_report.md` — Báo cáo cấu hình CI/CD & 2 pipeline runs.
- `report/bug_report.md` & `report/images/issues/` — Báo cáo lỗi & ảnh chụp GitHub Issues.
- `testcases/HW06_TestCases_23120138.xlsx` — Bảng Test Cases & Summary.
- `postman/` & `newman-reports/` — Collection JSON, Environment, Data files & Newman HTML Report.
- `generator/` & `.agent/skills/eshop-api-test-generator/SKILL.md` — Sơ đồ tự vẽ, Pseudocode & Agent Skill.
- `ai-audit/AI_Critique.{md,pdf}` & `ai-audit/AI_Audit_Report.{md,pdf}` — Phê bình AI & Nhật ký kiểm toán AI.
- `git-log.txt` — Lịch sử commit Git theo từng bước.
