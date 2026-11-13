# Báo cáo Kỹ thuật Kiểm thử Hiệu năng (HW05 – Performance Testing)

> **Môn học:** Kiểm thử Phần mềm (CS423 / CSC13003) – FIT@HCMUS  
> **Sinh viên:** Nguyễn Quốc Kỳ  
> **MSSV:** 23120138 – **Lớp:** 23CLC02  
> **Hệ thống thử nghiệm (SUT):** EShop Backend REST API (`http://localhost:3000`)  
> **Repository:** [faker26052005-lgtm/SUT-EShop](https://github.com/faker26052005-lgtm/SUT-EShop) (Thư mục: `deliverables/04-exercises/quoc-ky/hw_05/`)  

---

## 1. Môi trường Kiểm thử & Cấu hình Phần cứng

### 1.1. Bảng Thông số Phần cứng & Phần mềm
| Thành phần | Thông số chi tiết | Ghi chú kỹ thuật |
| :--- | :--- | :--- |
| **Hệ điều hành (OS)** | Ubuntu 24.04 LTS (x86_64) | Khớp với môi trường HW02 & HW04 |
| **Hostname** | `{{HOSTNAME}}` | Bắt buộc trùng khớp với báo cáo trước |
| **CPU** | `{{CPU Model}}` | `{{Số Cores / Threads}}` |
| **RAM** | `{{Dung lượng RAM}}` GB | Giám sát qua `htop` |
| **Công cụ kiểm thử** | Apache JMeter 5.6.3 | Thực thi chế độ Non-GUI CLI |
| **Môi trường Runtime** | OpenJDK 17 / Node.js v20.x | Backend SUT EShop |

*(Đính kèm ảnh minh chứng phần cứng từ `evidence/hardware-spec.png`)*

---

## 2. Phạm vi Kiểm thử & Thiết kế Luồng E2E Workflow

### 2.1. Phủ 3 Nhóm Endpoint Nghiệp vụ
1. **Auth-heavy:** `POST /api/login` (Xác thực tài khoản, tạo JWT token, cập nhật bộ đếm lockout).
2. **Read-heavy:** `GET /api/products` (Duyệt danh sách sản phẩm) và `GET /api/products/:id` (Xem chi tiết).
3. **Transactional:** `POST /api/cart` (Thêm vào giỏ hàng) và `POST /api/checkout` (Tạo đơn hàng).

### 2.2. Kịch bản Mô phỏng Virtual User (E2E)
```mermaid
sequenceDiagram
    autonumber
    actor VU as Virtual User
    participant Auth as POST /api/login
    participant Read as GET /api/products/:id
    participant Cart as POST /api/cart
    participant Order as POST /api/checkout

    VU->>Auth: 1. Đăng nhập (email, password từ users.csv)
    Auth-->>VU: Trả về HTTP 200 + JWT Token
    VU->>Read: 2. Xem chi tiết sản phẩm (product_id từ products.csv)
    Read-->>VU: Trả về thông tin sản phẩm (HTTP 200)
    VU->>Cart: 3. Thêm sản phẩm vào giỏ (Header: Bearer Token)
    Cart-->>VU: Lưu vào biến RAM userCarts (HTTP 200)
    VU->>Order: 4. Đặt hàng thanh toán (Header: Bearer Token, total_amount)
    Order-->>VU: Ghi đơn hàng vào SQLite orders (HTTP 200)
```

---

## 3. Quy trình Thiết kế Kịch bản với AI & Kiểm soát Con người

### 3.1. Thiết kế Tham số Tải (Load Modeling)
*(Trình bày các bước làm việc với AI qua Prompt P1, P2, P3 và ứng dụng công thức Little)*

### 3.2. Đánh giá Phản biện & Hiệu chỉnh Test Plan (Phase 3 Human Review)
| STT | Lỗi AI thiết kế / sinh mã | Nguyên nhân sâu xa | Sinh viên trực tiếp sửa lại |
| :---: | :--- | :--- | :--- |
| 1 | Ramp-up = 1s cho Load Test | AI tối ưu chạy nhanh, gây sốc server | Nâng ramp-up lên 60s để tải tăng tuyến tính |
| 2 | Hardcode Bearer Token giả | AI không liên kết dữ liệu đăng nhập | Thêm JSONPostProcessor trích xuất `$.token` |
| 3 | Sai endpoint `/api/orders` | AI suy diễn API thông thường | Sửa thành `/api/checkout` đúng theo SUT |
| 4 | Trùng lặp Listener Reports | AI bỏ sót ràng buộc đề bài | Phân bổ 3 listener: Summary, Aggregate, Table |

---

## 4. Kết quả Thực thi Kiểm thử Hiệu năng (Task 1)

### 4.1. Kịch bản 1: Load Testing (30 điểm)
- **Kịch bản:** `test-plans/23120138_Load_YYYYMMDD.jmx` – **Listener:** *Summary Report*.
- **Bảng số liệu tổng hợp (Trích xuất từ file `.jtl` bằng `jtl_stats.py`):**
*(Dán bảng kết quả)*
- **Minh chứng:** Ảnh chụp màn hình kép `evidence/load-run-monitor.png`.
- **Nhận xét:** Đánh giá SLA, P95, Throughput ở trạng thái tải thông thường.

### 4.2. Kịch bản 2: Stress Testing & Điểm Gãy (20 điểm)
- **Kịch bản:** `test-plans/23120138_Stress_YYYYMMDD.jmx` – **Listener:** *Aggregate Report*.
- **Bảng số liệu tổng hợp:**
*(Dán bảng kết quả)*
- **Xác định Breaking Point:** Chỉ ra mức tải (RPS / Virtual Users) bắt đầu xuất hiện lỗi `SQLITE_BUSY` hoặc timeout.
- **Xử lý Account Lockout:** Ghi nhận các bước mở khóa qua `manage_sut_db.py unlock`.
- **Minh chứng:** Ảnh chụp màn hình kép `evidence/stress-run-monitor.png`.

### 4.3. Kịch bản 3: Spike Testing & Khả năng Phục hồi (20 điểm)
- **Kịch bản:** `test-plans/23120138_Spike_YYYYMMDD.jmx` – **Listener:** *View Results in Table*.
- **Bảng số liệu tổng hợp:**
*(Dán bảng kết quả)*
- **Đánh giá phản ứng & phục hồi:** Thời gian server trở về mức P95 bình thường sau khi xung tải kết thúc.
- **Minh chứng:** Ảnh chụp màn hình kép `evidence/spike-run-monitor.png`.

---

## 5. Xác định Ngưỡng Bền Hệ thống (Endurance / Soak Threshold)

- **Thời gian thực thi:** 10–15 phút liên tục ở mức tải ổn định.
- **Bảng số liệu theo cửa sổ trượt 60 giây (từ `jtl_stats.py --window 60`):**
*(Dán bảng số liệu cửa sổ)*
- **Số liệu định lượng phần cứng:**
  - **Max Stable Throughput:** `{{...}}` RPS.
  - **Memory Ceiling:** `{{...}}` MB (RAM đỉnh của Node.js process).
  - **Phát hiện rò rỉ bộ nhớ (Memory Leak):** Đánh giá việc biến `userCarts` trong `server.js` không được giải phóng sau checkout khiến RAM tăng dần.

---

## 6. Phân tích Kết quả bằng AI & Săn Lỗi Hiểu Sai (Task 2)

### 6.1. Bảng Đối chất Săn Lỗi Hiểu Sai của AI (Misinterpretation Hunt)
| STT | Phát biểu có số của AI | Số liệu thật từ file `.jtl` (Ground Truth) | Phân tích Lỗi Sai của AI |
| :---: | :--- | :--- | :--- |
| 1 | "Thời gian phản hồi là 180ms" | Average = 180ms nhưng P95 = 2450ms | AI nhầm Average với P95, bỏ qua đuôi trễ nghiêm trọng |
| 2 | "Độ trễ Response Time là 120ms" | Cột Latency = 120ms, Elapsed = 310ms | AI nhầm Latency (TTFB) với tổng Response Time |
| 3 | "Server sập do quá tải CPU" | HTTP 403 do lockout, CPU chỉ 35% | AI suy diễn ảo tưởng nguyên nhân mã lỗi |

### 6.2. Thẩm định Đề xuất Tối ưu Hiệu năng (Optimization Triage)
| STT | Đề xuất của AI | Phân loại | Bằng chứng Code / Dữ liệu SUT | Đánh giá Tính Khả thi |
| :---: | :--- | :---: | :--- | :--- |
| 1 | Bật SQLite WAL Mode | **Feasible** | `backend/database.js:5-11` | Khắc phục triệt để lỗi nghẽn khóa ghi SQLITE_BUSY |
| 2 | Tạo Index cho users(email) | **Feasible** | `backend/database.js:50-61` | Tránh Full Scan khi kiểm tra đăng nhập |
| 3 | Tăng Prisma Connection Pool | **Hallucinated** | `backend/package.json` | SUT dùng sqlite3 thuần túy, không có Prisma ORM |
| 4 | Cấu hình Redis Cache | **Hallucinated** | `backend/server.js:9,51` | Hệ thống dùng JWT stateless, không có hạ tầng Redis |

---

## 7. Đề xuất Mô hình Continuous Performance Testing (Task 3: G9.6 Disrupt)

*(Trích xuất từ template templates/ci-proposal.md: Sơ đồ luồng Mermaid và bảng phân tích Trade-offs chi phí, thời gian, false alarms)*

---

## 8. Kết luận & Phụ lục Bắt buộc
- **AI Critique (200–300 từ):** *(Đính kèm nội dung từ docs/ai-critique.md)*
- **Link Video Demo YouTube (Unlisted):** `{{URL}}`
- **Link Video Demo Agent Skill YouTube:** `{{URL}}`
- **Link GitHub Repository:** `{{URL}}`
- **Phụ lục đính kèm:** AI Audit Report, Git Commit Log, Báo cáo lỗi GitHub Issues.
