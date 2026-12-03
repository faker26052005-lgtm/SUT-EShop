# AI Audit Report – HW06 API Testing

- **Student ID:** `23120138`
- **Declaration:** *"I use AI tools for the following tasks,"*
  - Designing and refining the step-by-step API test generation workflow (`eshop-api-test-generator` Agent Skill).
  - Step-by-step test case generation from the EShop API Specification and SRS for 3 selected APIs (`POST /api/login`, `POST /api/apply-coupon`, `PUT /api/admin/orders/:id/status`).
  - Assisting with Postman/Newman JavaScript assertion templates and GitHub Actions YAML scaffolding.
- **Note on Human Responsibility:** All AI-generated outputs are manually reviewed, labeled (`VALID` / `INVALID` / `INCOMPLETE`), corrected, extended with human-designed cases, and verified against actual local execution on EShop (`http://localhost:3000`).

---

## Declared Tools

| Category | Tool Name | Purpose |
| :--- | :--- | :--- |
| AI Assistant | `<Tên AI Tool bạn dùng, vd: Antigravity / Gemini / Claude>` | Phân tích spec, thực thi Skill sinh test từng bước |
| API Execution | Postman + Newman + `newman-reporter-htmlextra` | Viết script, chạy test, xuất HTML report, Mock, Monitor |
| CI/CD | GitHub Actions | Tự động chạy Newman trên mọi push/PR |
| Diagramming | `<Draw.io / Excalidraw - Tự vẽ>` | Tự thiết kế và vẽ sơ đồ kiến trúc Test Generator |

---

## Interaction Log

> **Quy tắc ghi log:** Mỗi phiên tương tác với AI phải ghi đủ 4 thông tin: **AI Tool**, **Date & Time**, **Prompt**, và **AI Output** (tóm tắt nguyên văn hoặc đính kèm raw log).

### Interaction #01
- **AI Tool:** `<Antigravity / Model>`
- **Date & Time:** `2026-12-03 21:27`
- **Task:** Phân tích yêu cầu HW06 và đối chiếu kiến thức bài giảng API/Contract Testing để lập kế hoạch triển khai.
- **Prompt:**
  > Phân tích bài tập tuần 6 api testing tại `materials/hw06_api_testing.md` cùng với các kiến thức trong `materials/api-contract-testing-lecture.md`. Hãy liệt kê toàn bộ các công việc cần làm để hoàn thành bài tập này.
- **AI Output (Summary):**
  - Xuất bảng phân tích yêu cầu, ánh xạ kỹ thuật bài giảng vào HW06 và danh sách công việc theo từng giai đoạn (`hw06_task_breakdown.md`).
- **Human Review / Action Taken:** Kiểm tra đối chiếu lại với `hw06_api_testing.md`, điều chỉnh thứ tự đưa thiết kế Agent Skill lên đầu để dùng trực tiếp ở giai đoạn sinh test, chốt bộ 3 API (`POST /api/login`, `POST /api/apply-coupon`, `PUT /api/admin/orders/:id/status`), công cụ `Postman + Newman`, và MSSV `23120138`.

---

<!-- Thêm các Interaction #02, #03... ngay bên dưới cho từng bước Generate (Stage 1..5) của API 1, API 2, API 3 -->
