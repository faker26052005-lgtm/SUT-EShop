# Khoa Công nghệ Thông tin (FIT) – Trường Đại học Khoa học Tự nhiên (HCMUS)
## CS423 / CSC13003 – Kiểm chứng Phần mềm (AI-augmented · 2026)
### CHÍNH SÁCH AI · BIỂU MẪU — 2026 v1.0
# AI Audit Report — Mẫu 5 mục cho mỗi Artifact

> **Phụ lục bắt buộc đính kèm cho bài tập HW#04.**  
> *Tài liệu được biên soạn lại từ Med Kharbach, PhD (2026) — Mẫu Chính sách Sử dụng AI cho Giáo dục Đại học. Giấy phép CC BY-NC-SA 4.0. Phiên bản này được FIT@HCMUS điều chỉnh cho môn CS423 / CSC13003 Kiểm chứng Phần mềm.*

---

## 1. Thông tin Sinh viên

| Mục | Giá trị |
| :--- | :--- |
| **Họ tên sinh viên (in hoa):** | NGUYỄN HOÀNG ANH TÚ |
| **MSSV:** | 23120183 |
| **Lớp / Khoá:** | 23CLC02 / K2023 |
| **Mã bài tập:** | HW#04 (AI-Augmented Automation Testing) |
| **Ngày làm bài:** | 12/11/2026 |
| **Công cụ AI đã dùng:** | Antigravity IDE (Agentic AI - Google Gemini 3.8 Flash) |
| **Có dùng AI:** | [x] Có &nbsp;&nbsp;&nbsp; [ ] Không |

---

## 2. Hướng dẫn (Đã tuân thủ)
- Mỗi artifact AI sinh tương ứng với 1 hàng trong bảng Audit (gồm cấu hình Playwright, Page Objects, Test Data JSON, và các kịch bản Spec đa trình duyệt).
- Giữ nguyên văn prompt và tóm lược chính xác output do AI tạo ra.
- Đánh giá Verdict theo 3 mức: `VALID` / `INVALID` / `INCOMPLETE`.
- Dẫn chiếu tiêu chuẩn kỹ thuật ISTQB FL §4.3 (Boundary Value Analysis), §4.4 (State Transition / Async Timing), RFC, và slide môn học CSC13003 (`S12_Automation testing.pdf`).
- Trình bày rõ các điểm sửa đổi của sinh viên qua quá trình Human Review.

---

## 3. Bảng Audit Artifacts

| STT | (1) Prompt + Công cụ | (2) Output AI | (3) Verdict | (4) Lý do (ISTQB / S12 / W3C) | (5) Bản SV sửa (Human Fix) |
| :---: | :--- | :--- | :---: | :--- | :--- |
| **#1** | **Tool:** Antigravity (Gemini)<br>**Thời gian:** 11:23 12/11/2026<br>**Prompt:** "Khởi tạo Playwright TypeScript, cấu hình multi-browser (Chromium, Firefox, WebKit), webServer (:3000, :5173, :5174), HTML reporter có metadata 'Run by: 23120183' và ISO timestamp." | `playwright.config.ts` với `workers: 1`, 3 projects, và `metadata: { runBy: '23120183' }`. | **INCOMPLETE** | Playwright HTML Reporter mặc định không render custom metadata key lên giao diện UI (vi phạm Anti-Cheat của HW04). | Viết thêm `reporters/antiCheatReporter.ts` để can thiệp inject banner HTML `#hw04-anticheat-banner` và cập nhật thẻ `<title>` của `playwright-report/index.html`. |
| **#2** | **Tool:** Antigravity (Gemini)<br>**Thời gian:** 11:45 12/11/2026<br>**Prompt:** "Khảo sát DOM `Register.jsx`, `Checkout.jsx`, `frontend-admin/src/App.jsx` và thiết kế 3 Page Object classes tương ứng." | Tạo `RegisterPage.ts`, `CheckoutCouponPage.ts`, `AdminProductPage.ts` với các locator cơ bản. | **INCOMPLETE** | AI dùng `getByLabel()` trong khi `<label>` của SUT thiếu `htmlFor`; bảng sản phẩm Admin bị nhầm với bảng CSV preview (ISTQB FL §5.2 Object Identification). | Sửa selector sang CSS có cấu trúc: `form div:has(> label:text-is(...)) input` và giới hạn bảng Admin `table:has(th:text-is("Tên SP"))`. |
| **#3** | **Tool:** Antigravity (Gemini)<br>**Thời gian:** 12:15 12/11/2026<br>**Prompt:** "Tách 15 test cases mỗi chức năng (FR-01, FR-09, FR-15) từ HW02 sang file JSON data-driven độc lập, zero hardcode." | Sinh `fr01-register.json`, `fr09-coupons.json`, `fr15-products.json` kèm `utils/dataLoader.ts`. | **VALID** | Đáp ứng đúng ISTQB FL §4.2 Equivalence Partitioning & §4.3 Boundary Value Analysis (mỗi feature đủ 15 TCs: Positive, Negative, Boundary, Security). | Giữ nguyên và dùng chung qua `loadJsonData()`. |
| **#4** | **Tool:** Antigravity (Gemini)<br>**Thời gian:** 13:09 12/11/2026<br>**Prompt:** "Sinh `tests/fr01-register.spec.ts` chạy data-driven trên 3 trình duyệt với $\ge 3$ assertion patterns cho FR-01 Account Registration." | Sinh spec chạy 45 test runs (15 TCs × 3 browsers), dùng `checkValidity() === false` cho ca âm tính. | **INCOMPLETE** | Chỉ kiểm tra `checkValidity()` là chưa đủ chứng minh form đã chặn submit request (thiếu network verification theo Slide S12). Email động thiếu browser prefix gây xung đột dữ liệu. | Bổ sung kiểm tra `validationMessage.length > 0` và `registerApiCalled === false`; thêm `browserName` vào email đăng ký động để cô lập dữ liệu giữa các trình duyệt. |
| **#5** | **Tool:** Antigravity (Gemini)<br>**Thời gian:** 15:40 12/11/2026<br>**Prompt:** "Sinh `tests/fr09-coupons.spec.ts` chạy data-driven trên 3 trình duyệt cho FR-09 Discount Coupons." | Sinh spec và cập nhật `CheckoutCouponPage.ts` (gọi `page.goto('/')` sau khi đăng nhập khách hàng). | **INVALID** | **WebKit Auth Hydration Race:** `page.goto('/')` reload làm reset React `AuthContext` `user` về `null`; WebKit click nhanh hơn API `/api/users/me` nên văng về `/login` gây 4 timeout (30s). Thiếu response sync khi áp mã. | Xóa lệnh `page.goto('/')` thừa; chờ nút `Thoát` xuất hiện sau login; dùng `Promise.all([page.waitForResponse('/api/apply-coupon'), applyCoupon()])` đồng bộ (thời gian chạy giảm từ 4.5m xuống 2.4m, 0 flaky). |
| **#6** | **Tool:** Antigravity (Gemini)<br>**Thời gian:** 16:15 12/11/2026<br>**Prompt:** "Sinh `tests/fr15-products.spec.ts` cho FR-15 Admin Product Management CRUD trên 3 trình duyệt." | Sinh spec CRUD; kiểm tra negative name bằng `hasText: '   '`; assert kết quả ngay sau khi click Save. | **INVALID** | **Async False Positives & Matching:** Assertions chạy trước khi API `POST`/`PUT` hoàn tất nên pass giả; bộ lọc `hasText: '   '` bị khớp chuỗi con; WebKit bị race ở Admin login; thiếu cleanup DB. | Chờ `POST`/`PUT /api/products` trả response, assert HTTP `>= 400` & row count delta; thêm `Promise.race` cho WebKit login; thêm `DELETE` cleanup sau mỗi positive create test. |
| **#7** | **Tool:** Antigravity (Gemini)<br>**Thời gian:** 16:53 12/11/2026<br>**Prompt:** "Chạy toàn bộ 135 runs (`npm test`). Khắc phục lỗi WebKit DOM race ở `TC-FR15-12`." | Chạy suite gộp; phát hiện `TC-FR15-12` trên WebKit pass giả do `alert()` chạy trước khi React commit DOM. | **INCOMPLETE** | Vi phạm nguyên tắc kiểm thử bất đồng bộ UI React (DOM state commit timing). | Sửa `TC-FR15-12` chờ dòng 0 hiển thị tên mới trước khi kiểm tra dòng 1 giữ nguyên tên cũ; chuẩn hóa helper `annotateTestRun()` trong `utils/testHelpers.ts`. |
| **#8** | **Tool:** Antigravity (Gemini)<br>**Thời gian:** 22:11 12/11/2026<br>**Prompt:** "Xây dựng Agent Skill `web-automation-testing` đóng gói quy trình kiểm thử tự động, hỗ trợ tự sinh test data (Domain Testing) và chạy độc lập." | Tạo `SKILL.md`, `references/`, `examples/` với quy trình 6 bước và đường dẫn lưu trữ `./skill-demo/`. | **VALID** | Đóng gói đầy đủ lý thuyết bài giảng `S12_Automation testing.pdf` và các bài học Human Review (hỗ trợ cả Branch A có sẵn data và Branch B tự sinh data). | Thử nghiệm thành công E2E trên chức năng mới `FR-03` Login (30 passed / 6 failed, phát hiện 2 bug thật). |

---

## 4. Tổng kết Độ chính xác AI

| Chỉ số | Số lượng | Tỉ lệ (%) |
| :--- | :---: | :---: |
| **Tổng artifact AI sinh đã audit** | **8** | **100%** |
| **VALID (đúng, dùng nguyên)** | **2** | **25.0%** |
| **INVALID (sai nghiêm trọng; phải viết lại luồng)** | **2** | **25.0%** |
| **INCOMPLETE (chấp nhận sau khi con người tinh chỉnh/bổ sung)** | **4** | **50.0%** |

---

## 5. Kết luận — Khi nào nên / không nên dùng AI?

Qua quá trình thực hiện bài tập HW#04, AI thể hiện thế mạnh vượt trội ở tốc độ khởi tạo khung Page Object Model, ánh xạ và chuẩn hóa hàng chục test cases từ HW02 sang JSON Data-Driven, và dựng nhanh cú pháp Playwright đa trình duyệt. Tuy nhiên, AI bộc lộ điểm yếu lớn ở việc **giả định lạc quan về tính bất đồng bộ**: AI không lường trước được sự khác biệt về tốc độ hydration state giữa các browser engine (gây race condition trên WebKit), dễ viết các assertion âm tính hời hợt dẫn đến pass giả (false positive), và không tự nhận biết giới hạn hiển thị của công cụ báo cáo. 

Khuyến nghị: **Nên** dùng AI để tăng tốc công việc lặp đi lặp lại (boilerplate code, test data synthesis, locator scaffolding); **Tuyệt đối không** phó mặc cho AI chạy và kết luận mà không có sự kiểm chứng thực nghiệm của con người (Human Review). Kỹ sư kiểm thử bắt buộc phải đọc trace, log mạng và trực tiếp siết chặt các điều kiện assertion theo hành vi thực tế của hệ thống.

---

## 6. Mandatory Disclosure (Cam đoan chính sách AI)

> *"Bộ kịch bản kiểm thử, dữ liệu Data-Driven và cấu hình Playwright này được sinh phiên bản đầu bởi mô hình Antigravity (Google Gemini 3.8 Flash); tôi đã rà soát và chỉnh sửa toàn diện các assertion âm tính, khắc phục lỗi WebKit Auth Hydration race condition, bổ sung cơ chế đồng bộ network API và giải quyết DOM commit race; toàn bộ custom HTML Anti-Cheat banner và các kịch bản kiểm thử cô lập dữ liệu do tôi trực tiếp nghiên cứu và hoàn thiện. AI Audit Report chi tiết đính kèm ở đây. Tôi cam đoan không dùng AI để sinh bất kỳ artifact nào thuộc danh mục bị cấm."*

---

## Chữ ký Xác thực

| Thông tin | Chi tiết |
| :--- | :--- |
| **Họ tên sinh viên (in hoa):** | **NGUYỄN HOÀNG ANH TÚ** |
| **MSSV:** | **23120183** |
| **Lớp / Khoá:** | 23CLC02 / K2023 |
| **Môn học:** | CS423 / CSC13003 – Kiểm chứng Phần mềm |
| **Giảng viên:** | ThS. Huỳnh Phước Thuận |
| **Ngày:** | 12/11/2026 |
| **Chữ ký:** | *Nguyễn Hoàng Anh Tú* |

---

## Tham khảo
1. Kharbach, M. (2026). *AI Use Policy Templates for Higher Education*. CC BY-NC-SA 4.0.
2. FIT@HCMUS (2026). *CS423 / CSC13003 Software Testing — Lecture S12: Automation Testing*.
3. ISTQB Foundation Level Syllabus v4.0 (2023) — §4.2 Equivalence Partitioning, §4.3 Boundary Value Analysis.
4. Playwright Documentation (2026). *Best Practices, Network Synchronization and Multi-Browser Testing*.
