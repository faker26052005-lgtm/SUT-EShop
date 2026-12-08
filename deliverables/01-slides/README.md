# Slide Thuyết Trình Seminar — Chủ Đề T06: API & Contract Testing

> **Môn học:** CS423 / CSC15003 — Kiểm thử Phần mềm (Software Testing) · FIT@HCMUS  
> **Nhóm thực hiện:** Nhóm 11 (Nguyễn Hoàng Anh Tú - Nguyễn Quốc Kỳ - Hà Quốc Kiên)  
> **Giảng viên hướng dẫn:** M.Sc Hồ Tuấn Thanh  
> **Vai trò tài liệu:** `presentation.md` là **Single Source of Truth** tổng hợp đầy đủ lý thuyết, khảo sát công cụ, thực nghiệm Postman/Karate/Pact, AI Agent, nghiên cứu 2 Paper khoa học và 9 Video Demo kèm thời lượng/mốc thời gian.

---

## Tập Tin Slide Trong Thư Mục

| Tập tin / Thư mục | Định dạng | Vai trò & Mô tả |
|---|---|---|
| [`presentation.md`](presentation.md) | **Markdown (Marp — 54 slides)** | **Bản slide chính thức duy nhất** được ghép đồng bộ từ 7 module trong `parts/`. Chuẩn 16:9, nền trắng chữ đen, không icon/emoji, đầy đủ số liệu và sơ đồ SVG. |
| [`parts/`](parts/) | **7 file Markdown thành phần** | Nguồn chỉnh sửa theo từng phần (`01-overview-theory-tools.md` $\rightarrow$ `07-demo-ops-governance.md`). |
| [`images/`](images/) | **Sơ đồ SVG / PNG** | Chứa 10 sơ đồ kiến trúc và luồng thực thi được nhúng trực tiếp trong `presentation.md`. |
| `presentation-{postman,karate,pact,agent}.md` | **Markdown (Legacy)** | Các bộ slide chuyên sâu từng mảng được xây dựng ở giai đoạn trước, giữ lại để tham khảo lịch sử. |

### Cách Xem Trước & Xuất Sang PowerPoint (`.pptx`) / PDF
1. **Xem trước (Preview):** Cài extension **Marp for VS Code**, mở `presentation.md` và nhấn `Ctrl + K, V`.
2. **Xuất PowerPoint / PDF:**
   ```bash
   npx @marp-team/marp-cli presentation.md --pptx -o presentation.pptx --allow-local-files
   npx @marp-team/marp-cli presentation.md --pdf -o presentation.pdf --allow-local-files
   ```

---

## Cấu Trúc 54 Slides Trong `presentation.md` (7 Thành Phần / 6 Khối Nội Dung)

| Thành phần nguồn (`parts/`) | Phạm vi Slide | Nội dung trọng tâm |
|---|:---:|---|
| [`01-overview-theory-tools.md`](parts/01-overview-theory-tools.md) | **Slide 01–12** | Trang bìa, Bản đồ tài liệu, **Phần I** (Lý thuyết API Testing, HTTP Anatomy SVG, API Drift & CDCT, Breaking Changes) & **Phần II** (SUT EShop `1 Provider–3 Consumers`, Khảo sát 8 công cụ, Chọn/Loại, Bổ trợ vs Thay thế & Decision Tree SVG). |
| [`02-postman-newman.md`](parts/02-postman-newman.md) | **Slide 13–19** | **Phần III-1 — Postman & Newman CLI:** Kiểm thử 4 tầng, Vòng đời SVG, `v3.1` (`68 req / 130 assert`) vs `all_tests` (`229 req / 131 assert`), **42 bugs (`B1–B42`) + `O2–O4`**, 4 bug `server.js`, CI `postman-ci.yml`, 3 Failure Modes & Video `P1` (`04:40`), `P2` (`02:51`). |
| [`03-karate-framework.md`](parts/03-karate-framework.md) | **Slide 20–27** | **Phần III-2 — Karate Framework:** Kiến trúc 2 tầng, Bao phủ EShop 3 cấp độ SVG, Fuzzy Matchers, K1–K3 (`k3-stateful-workflow.svg`), kết quả `mvn clean test` (`4P/2F`, `0.86s` / `1.52s`), `karate-ci.yml`, 3 Failure Modes & Video `K1–K3` (`27:11`). |
| [`04-pact-contract.md`](parts/04-pact-contract.md) | **Slide 28–35** | **Phần III-3 — Pact JS (`@pact-foundation/pact` `13.2.0`):** C1 (`ProductClient` + `EShopMobile-EShopBackend.json`), C2 (`verify.js` `:3000`, Postel), C3 Deployment Gate (`live-demo-c3.js` `:3000` & `pact-c3-runner.js` `:3005`), ma trận 5 pha, 3 Failure Modes (Rust FFI Coercion Trap) & Video `C1–C2` (`03:37–09:00`), `C3` (`26:43`). |
| [`05-comparison-ai-agent.md`](parts/05-comparison-ai-agent.md) | **Slide 36–42** | Ma trận so sánh 8 tiêu chí 3 công cụ & **Phần IV — AI Agent (`api-test-design`)**: `ai-agent-workflow.svg` 3 pha + 2 Stop Gates, Run 01 (`27 ca: 17P/10F` trong `3.24s`, lỗ hổng RBAC), 3 Failure Modes AI, *Test Architect* & Video `AI1` (`14:55`). |
| [`06-academic-papers.md`](parts/06-academic-papers.md) | **Slide 43–50** | **Phần V — Nghiên cứu 2 Paper:** Chuẩn hóa `eshop.openapi.yaml` (`24` paths / `31` ops), **AutoRestTest (ICSE 2025)** (`features-service` `91,303` reqs; EShop Default `29.03%` vs JWT `100%`, Fatal Crash `#L168`), **Schemathesis `v4.35.0` (ICSE 2022)** (PetStore `60` failures; EShop Ca 1–4 & `schemathesis-ci.yml`), Đối chứng & CI 3 lớp. |
| [`07-demo-ops-governance.md`](parts/07-demo-ops-governance.md) | **Slide 51–54** | **Phần VI — Quản trị & Tổng kết:** Bảng tổng hợp 9 Video Demo kèm thời lượng/mốc, Troubleshooting vận hành, Quản lý dự án & Minh chứng Git + AI Use Category 5, Tài liệu Tham khảo khoa học & kỹ thuật. |
