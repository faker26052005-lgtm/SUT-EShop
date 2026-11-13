# Agent Skill: `performance-testing-coach`

> **Hệ thống hướng dẫn và đồng hành kiểm thử hiệu năng (Performance Testing Coach)**  
> **Môn học:** Kiểm thử Phần mềm (CS423 / CSC13003) – FIT@HCMUS  
> **Sinh viên:** Nguyễn Quốc Kỳ – **MSSV:** 23120138 – **Lớp:** 23CLC02  
> **Áp dụng cho:** Bài tập HW05 (HW05-AI) – Hệ thống SUT EShop REST API  

---

## 1. Giới thiệu Tổng quan

`performance-testing-coach` là một **Agent Skill** chuyên nghiệp được thiết kế để chuẩn hóa, tự động hóa và hỗ trợ sinh viên thực hiện toàn diện quy trình kiểm thử hiệu năng (Load, Stress, Spike, Endurance/Soak) theo chiến lược **AI-First có sự kiểm soát chặt chẽ của con người (Human Review & Ground-Truth Verification)**.

### Mục tiêu cốt lõi:
1. **Bám sát giáo trình chuẩn:** Ánh xạ 100% theo 7 bước Performance Testing trong bài giảng CSC13003 và khung phân loại năng lực Bloom-AI (G9.2, G9.3, G9.4, G9.6).
2. **Kỷ luật kiểm soát (Reviewer Gatekeeper Protocol):** AI không bao giờ chạy tự động tùy tiện. Mọi phase đều có chốt chặn (Phase Gate) và cơ chế "Hỏi trước khi Áp dụng" (Ask-Before-Apply).
3. **Cơ chế chống ảo giác bằng số liệu thực (Zero Hallucination with Ground Truth):** Sử dụng bộ script Python độc lập để đọc log `.jtl` thô, tính toán các chỉ số thống kê chuẩn mực (Percentiles, Latency, Connect Time, Throughput) và tự động đối chất với phát biểu của AI (Misinterpretation Hunt).
4. **Tích hợp sâu với SUT EShop:** Đã cấu hình sẵn các đặc thù của SUT (SQLite WAL bottleneck, lỗi account lockout sau 2 lần sai, rò rỉ bộ nhớ biến giỏ hàng trong RAM).

---

## 2. Kiến trúc Thư mục của Skill

```
.agents/skills/performance-testing-coach/
├── SKILL.md                          # Bộ quy tắc chỉ đạo và hướng dẫn chi tiết cho Agent
├── README.md                         # Tài liệu giới thiệu kiến trúc và hướng dẫn sử dụng
├── references/                       # Cẩm nang kiến thức và tiêu chuẩn kỹ thuật
│   ├── workflow-7-steps.md           # Ánh xạ 7 bước bài giảng CSC13003 vào 10 Phase
│   ├── metrics-glossary.md           # Bảng giải nghĩa metric & danh mục lỗi AI hay đọc sai
│   ├── scenario-parameters.md        # Công thức Little, mô hình tải, ngưỡng chịu đựng
│   ├── ai-common-mistakes.md         # Bảng tra cứu lỗi AI hay mắc khi sinh kịch bản JMX
│   ├── lockout-handling.md           # Cơ chế khóa tài khoản SUT và quy trình reset
│   └── optimization-triage.md        # Hướng dẫn thẩm định đề xuất tối ưu (Feasible vs Hallucinated)
├── templates/                        # Khung mẫu prompt và tài liệu văn bản
│   ├── prompts.md                    # Chuỗi prompt 8 bước (P1 -> P8)
│   ├── report.md                     # Khung sườn Báo cáo kỹ thuật chính (main-report.md)
│   ├── ai-critique.md                # Khung viết đoạn phê bình AI Critique (200-300 từ)
│   ├── readme.md                     # Khung mẫu README bài tập & bảng tự đánh giá
│   ├── ci-proposal.md                # Khung đề xuất Continuous Performance Testing (G9.6)
│   ├── commit-plan.md                # Kế hoạch commit Git chuẩn hóa
│   └── video-outline.md              # Kịch bản dàn ý quay Video Demo kiểm thử & Demo Skill
└── scripts/                          # Bộ công cụ kiểm chứng số liệu và tự động hóa
    ├── jtl_stats.py                  # Bộ phân tích log .jtl thô (Percentiles, Window, Latency)
    ├── jtl_compare.py                # Công cụ so sánh phát biểu AI với số liệu log jtl chuẩn
    ├── validate_jmx.py               # Công cụ kiểm tra hợp lệ file kịch bản JMX
    ├── monitor_resources.py          # Ghi log CPU/RAM/Threads của backend process ra CSV
    ├── audit_log.py                  # Quản lý nhật ký kiểm toán AI chuẩn 5 phần FIT@HCMUS
    ├── package_check.py              # Kiểm tra cấu trúc toàn bộ gói nộp trước khi nén zip
    └── manage_sut_db.py              # Tiện ích SQLite: seed user test, export CSV, unlock tài khoản
```

---

## 3. Sơ đồ Quy trình Hoạt động 10 Giai đoạn

```mermaid
flowchart TD
    subgraph PREP ["Giai đoạn 1: Chuẩn bị & Thiết kế"]
        P0["Phase 0: Intake & Môi trường<br/>(manage_sut_db.py seed CSV)"] --> P1["Phase 1: Thiết kế với AI (P1-P3)<br/>(Áp dụng Công thức Little)"]
        P1 --> P2["Phase 2: Sinh Test Plan (P4)<br/>(3 kịch bản JMX với 3 Listener)"]
    end

    subgraph REVIEW ["Giai đoạn 2: Kiểm soát & Sửa lỗi"]
        P2 --> P3["Phase 3: Human Review & Sửa JMX<br/>(validate_jmx.py & Smoke 1 VU)"]
    end

    subgraph RUN ["Giai đoạn 3: Thực thi & Thu Minh chứng"]
        P3 --> P4["Phase 4: Chạy Load/Stress/Spike CLI<br/>(monitor_resources.py & Ảnh kép htop)"]
        P4 --> P5["Phase 5: Kiểm thử Ngâm Endurance<br/>(10-15 phút, cửa sổ 60s, Memory leak)"]
    end

    subgraph ANALYSIS ["Giai đoạn 4: Phân tích & Phản biện"]
        P5 --> P6["Phase 6: AI Analysis & Hunt<br/>(jtl_stats.py vs jtl_compare.py)"]
        P6 --> P7["Phase 7: Thẩm định Tối ưu<br/>(Feasible vs Hallucinated & Bug report)"]
    end

    subgraph PROPOSAL ["Giai đoạn 5: Đề xuất & Đóng gói"]
        P7 --> P8["Phase 8: Continuous Testing Proposal<br/>(Sơ đồ Mermaid & Trade-offs)"]
        P8 --> P9["Phase 9: Đóng gói & Tự đánh giá<br/>(audit_log.py & package_check.py)"]
    end
```

---

## 4. Hướng dẫn Sử dụng Bộ Scripts Bổ trợ

### 4.1. Chuẩn bị dữ liệu và quản lý DB (`manage_sut_db.py`)
```bash
# Seed 200 user mới và xuất các file data/users.csv, data/products.csv, data/checkout.csv
python scripts/manage_sut_db.py seed --users 200

# Mở khóa toàn bộ tài khoản bị lockout sau khi chạy Stress/Spike test
python scripts/manage_sut_db.py unlock

# Xem tình trạng tài khoản và số lượng đơn hàng trong DB
python scripts/manage_sut_db.py status
```

### 4.2. Kiểm tra tính hợp lệ của kịch bản JMX (`validate_jmx.py`)
```bash
# Quét kiểm tra quy ước đặt tên, timer, CSV data set, assertions và 3 listener độc lập
python scripts/validate_jmx.py test-plans/*.jmx
```

### 4.3. Giám sát tài nguyên hệ thống trong khi test (`monitor_resources.py`)
```bash
# Ghi nhận CPU, RAM (RSS MB), Thread count của tiến trình backend Node.js
python scripts/monitor_resources.py --match "server.js" --out logs/load-resources.csv --interval 3
```

### 4.4. Phân tích số liệu log `.jtl` chuẩn mực (`jtl_stats.py`)
```bash
# Xuất bảng tổng, phân tích chi tiết theo từng Endpoint label và xuất ra file JSON
python scripts/jtl_stats.py logs/23120138_Load_20261113.jtl --json results-summary.json

# Phân tích theo cửa sổ trượt 60 giây cho bài test ngâm Endurance
python scripts/jtl_stats.py logs/23120138_Endurance_20261113.jtl --window 60
```

### 4.5. Tự động đối chất số liệu AI (Misinterpretation Hunt - `jtl_compare.py`)
```bash
# So sánh các phát biểu định lượng của AI trong claims.json với ground truth trong log jtl
python scripts/jtl_compare.py logs/23120138_Stress_20261113.jtl claims.json --tol 0.05
```

### 4.6. Kiểm toán AI tự động chuẩn FIT@HCMUS (`audit_log.py`)
```bash
# Thêm một lượt tương tác vào báo cáo kiểm toán AI
python scripts/audit_log.py add \
    --tool "Gemini" \
    --task "Thiết kế kịch bản Load Testing" \
    --prompt-file p1.txt \
    --output-file o1.txt \
    --verdict "INCOMPLETE" \
    --reasoning "AI đề xuất ramp-up 0s cho 200 users, vi phạm khuyến nghị tránh sốc server ảo trong ISTQB Performance Testing" \
    --student-fix "Hiệu chỉnh ramp-up lên 60s và bổ sung Gaussian Random Timer 1-3s"
```

### 4.7. Kiểm tra tổng thể gói nộp bài trước khi nén zip (`package_check.py`)
```bash
# Kiểm tra sự đầy đủ của báo cáo, file jtl thô, thư mục HTML report, screenshot và video link
python scripts/package_check.py . 100
```

---

## 5. Kịch bản Video Demo Agent Skill (Tối thiểu 1 nhóm Endpoint)

Để đạt trọn vẹn **10 điểm mục Agent Skill**, video demo skill cần thực hiện minh họa trên 1 nhóm Endpoint hoàn chỉnh (ví dụ: nhóm **Read-heavy: Duyệt và Tìm kiếm sản phẩm**):
1. **0:00 - 0:30:** Giới thiệu cấu trúc skill trong thư mục `.agents/skills/performance-testing-coach/`.
2. **0:30 - 1:30:** Demo dùng `scripts/manage_sut_db.py` seed dữ liệu sản phẩm và xuất file `data/products.csv`.
3. **1:30 - 3:00:** Demo gọi AI dùng prompt P1–P4 sinh kịch bản test cho endpoint `GET /api/products`, sau đó dùng `scripts/validate_jmx.py` để rà soát lỗi tự động.
4. **3:00 - 4:30:** Thực thi kịch bản bằng JMeter CLI kết hợp `scripts/monitor_resources.py`.
5. **4:30 - 6:00:** Demo phân tích kết quả bằng `scripts/jtl_stats.py` và đối chất phát biểu AI bằng `scripts/jtl_compare.py`.
