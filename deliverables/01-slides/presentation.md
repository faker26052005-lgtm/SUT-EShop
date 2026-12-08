---
marp: true
theme: default
paginate: true
header: "CS423 / CSC15003 — Software Testing · Seminar T06: API & Contract Testing"
footer: "Nhóm 11 — FIT@HCMUS · Nguyễn Hoàng Anh Tú - Nguyễn Quốc Kỳ - Hà Quốc Kiên"
style: |
  section {
    background-color: #ffffff;
    color: #111827;
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 24px;
    padding: 34px 52px 58px 52px;
  }
  h1 {
    color: #0f172a;
    font-size: 36px;
    margin-top: 0;
    margin-bottom: 14px;
    border-bottom: 3px solid #2563eb;
    padding-bottom: 6px;
  }
  h2 {
    color: #1e3a8a;
    font-size: 28px;
  }
  h3 {
    color: #1d4ed8;
    font-size: 22px;
    margin-top: 8px;
    margin-bottom: 6px;
  }
  table {
    font-size: 18px;
    width: 100%;
    border-collapse: collapse;
    margin-top: 8px;
  }
  th {
    background-color: #f1f5f9;
    color: #0f172a;
    border: 1px solid #cbd5e1;
    padding: 7px 10px;
    font-weight: bold;
    text-align: left;
  }
  td {
    border: 1px solid #cbd5e1;
    padding: 6px 10px;
    vertical-align: top;
    line-height: 1.32;
  }
  .compact-table {
    font-size: 16.5px;
    margin-top: 6px;
  }
  .compact-table th {
    padding: 6px 8px;
  }
  .compact-table td {
    padding: 5px 8px;
  }
  code {
    background-color: #f1f5f9;
    color: #0f172a;
    font-family: 'Consolas', monospace;
    font-size: 17.5px;
    padding: 1px 5px;
    border-radius: 4px;
    border: 1px solid #e2e8f0;
  }
  pre {
    background-color: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 6px;
    padding: 9px 12px;
    font-size: 15.5px;
    line-height: 1.3;
    margin: 6px 0;
    white-space: pre-wrap;
    word-break: break-word;
    max-width: 100%;
    box-sizing: border-box;
  }
  .highlight-box {
    background-color: #f8fafc;
    border-left: 5px solid #2563eb;
    padding: 9px 16px;
    margin: 10px 0 0 0;
    border-radius: 0 6px 6px 0;
    font-size: 19px;
    line-height: 1.35;
  }
  .video-bar {
    background-color: #eff6ff;
    border: 1px solid #bfdbfe;
    border-left: 5px solid #1d4ed8;
    padding: 6px 13px;
    margin-top: 8px;
    border-radius: 0 6px 6px 0;
    font-size: 16px;
    line-height: 1.3;
  }
  .grid-2 {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 18px;
  }
  .grid-3 {
    display: grid;
    grid-template-columns: 1fr 1fr 1fr;
    gap: 14px;
  }
  .grid-4 {
    display: grid;
    grid-template-columns: 1fr 1fr 1fr 1fr;
    gap: 12px;
  }
  .grid-2 > *, .grid-3 > *, .grid-4 > * {
    min-width: 0;
  }
  .card {
    background-color: #f8fafc;
    border: 1px solid #e2e8f0;
    border-top: 4px solid #2563eb;
    border-radius: 8px;
    padding: 11px 14px;
    font-size: 18.5px;
    line-height: 1.34;
  }
  .card h3 {
    margin-top: 0;
    margin-bottom: 6px;
    font-size: 20.5px;
    color: #1e3a8a;
  }
  .card ul, .card ol {
    margin: 0;
    padding-left: 18px;
  }
  .card li {
    margin-bottom: 5px;
    line-height: 1.32;
  }
  .center-img {
    display: block;
    margin-left: auto;
    margin-right: auto;
  }
  .ref-table {
    font-size: 18.5px;
    margin-top: 6px;
    width: 100%;
  }
  .ref-table th {
    padding: 7px 10px;
    background-color: #f1f5f9;
  }
  .ref-table td {
    padding: 6px 10px;
  }
  .card-blue {
    background-color: #f0f7ff;
    border: 1px solid #bfdbfe;
    border-top: 4px solid #2563eb;
    border-radius: 8px;
    padding: 11px 14px;
    font-size: 18.5px;
    line-height: 1.34;
  }
  .card-blue h3 {
    margin-top: 0;
    margin-bottom: 6px;
    font-size: 20.5px;
    color: #1d4ed8;
  }
  .card-blue ul, .card-red ul, .card-green ul {
    margin: 0;
    padding-left: 18px;
  }
  .card-blue li, .card-red li, .card-green li {
    margin-bottom: 5px;
    line-height: 1.32;
  }
  .card-red {
    background-color: #fef2f2;
    border: 1px solid #fecaca;
    border-top: 4px solid #dc2626;
    border-radius: 8px;
    padding: 11px 14px;
    font-size: 18.5px;
    line-height: 1.34;
  }
  .card-red h3 {
    margin-top: 0;
    margin-bottom: 6px;
    font-size: 20.5px;
    color: #b91c1c;
  }
  .card-green {
    background-color: #f0fdf4;
    border: 1px solid #bbf7d0;
    border-top: 4px solid #16a34a;
    border-radius: 8px;
    padding: 11px 14px;
    font-size: 18.5px;
    line-height: 1.34;
  }
  .card-green h3 {
    margin-top: 0;
    margin-bottom: 6px;
    font-size: 20.5px;
    color: #15803d;
  }
---

<!-- Slide 01: Title Slide -->
<!-- _paginate: false -->
<!-- _header: "" -->
<!-- _footer: "" -->

<br>

# T06 — API Testing & Contract Testing

**Môn học:** CS423 / CSC15003 — Kiểm thử Phần mềm (Software Testing)  
**Đơn vị:** Khoa Công nghệ Thông tin — Trường ĐH Khoa học Tự nhiên, ĐHQG-HCM

<div class="grid-2" style="margin-top: 14px;">
<div class="card-blue">

### Nhóm Thực Hiện: Nhóm 11
* **Nguyễn Hoàng Anh Tú** (`23120183`) — *Pact C1/C2, Newman CLI CI, Slides*
* **Nguyễn Quốc Kỳ** (`23120138`) — *Karate K1–K3, Pact C3, CI/CD, Lab*
* **Hà Quốc Kiên** (`23120056`) — *Postman P1/P2, AI Agent, Paper Research*

</div>
<div class="card">

### Thông Tin Đề Tài & Hệ Thống
* **Giảng viên hướng dẫn:** M.Sc Hồ Tuấn Thanh
* **Hệ thống mục tiêu (SUT):** EShop (`Node.js / Express 5 + SQLite`, React Web/Admin, React Native Mobile)
* **Kho mã nguồn:** `github.com/faker26052005-lgtm/SUT-EShop`

</div>
</div>

---

<!-- Slide 02: Seminar Map & Single Source of Truth -->

# Bản Đồ Seminar & Chỉ Mục Tài Liệu (Single Source of Truth)

<div style="display: grid; grid-template-columns: 0.92fr 1.08fr; gap: 18px;">
<div class="card">

### Lộ Trình 6 Khối Nội Dung
1. **Phần I — Lý thuyết nền tảng:** Test Pyramid, HTTP Anatomy, API Drift & CDCT
2. **Phần II — Khảo sát & Chọn công cụ:** 8 ứng viên, bổ trợ vs thay thế & Decision Tree
3. **Phần III — Thực hành 3 công cụ:** Postman/Newman (`42` bugs), Karate (`4P/2F`), Pact JS (Gate `5` pha)
4. **Phần IV — AI Agent Workflow:** Skill `api-test-design`, Run 01 (`17P/10F`)
5. **Phần V — Nghiên cứu Paper:** AutoRestTest (ICSE'25) & Schemathesis (ICSE'22)
6. **Phần VI — Video Demo, Quản trị & Tham khảo:** 9 Video Demo, Troubleshooting, Git Commits & AI Policy

</div>
<div>

### Chỉ Mục Tra Cứu Tài Liệu Gốc Trong Repo
<table class="compact-table">
  <thead>
    <tr>
      <th style="width: 36%;">Hạng mục chấm điểm</th>
      <th style="width: 64%;">Tên file / Thư mục trong Repo</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Báo cáo tổng hợp</b></td>
      <td><code>final-report.md</code> (<code>.html</code>, <code>.pdf</code>)</td>
    </tr>
    <tr>
      <td><b>Báo cáo Paper (2 bài)</b></td>
      <td><code>paper-final-report.md</code></td>
    </tr>
    <tr>
      <td><b>Danh mục 42 Bug Postman</b></td>
      <td><code>Postman_Test_Report.md</code></td>
    </tr>
    <tr>
      <td><b>Thư mục Test & AI Run 01</b></td>
      <td><code>postman/</code> · <code>karate/</code> · <code>pact/</code> · <code>ai-agent/</code></td>
    </tr>
    <tr>
      <td><b>CI/CD Workflows (3 pipelines)</b></td>
      <td><code>postman-ci.yml</code> · <code>karate-ci.yml</code> · <code>schemathesis-ci.yml</code></td>
    </tr>
    <tr>
      <td><b>9 Video Demo & 2 Bài Lab</b></td>
      <td><code>demo-links.md</code> · <code>lab-guide.md</code></td>
    </tr>
  </tbody>
</table>

</div>
</div>

---

<!-- Slide 03: Part I - API Testing Positioning & Fundamentals -->

# Phần I — Vị Trí & Bản Chất Của API Testing

<div class="grid-3" style="margin-top: 8px; gap: 16px;">
<div class="card">

### Vị Trí Kiến Trúc
* Nằm tại **Business Logic Layer** (giữa tầng dữ liệu DB và giao diện Web/Mobile).
* Kiểm thử trực tiếp giao tiếp chuẩn (`Method`, `Endpoint`, `Payload`, `Status`), độc lập hoàn toàn với UI.

</div>
<div class="card-blue">

### Ưu Thế Shift-Left
* **Kiểm thử sớm:** Bắt lỗi nghiệp vụ, dữ liệu và bảo mật ngay khi Backend hoàn tất endpoint.
* **Nhanh & Ổn định:** Thực thi nhanh hơn UI Test **10–50 lần**, không bị *flaky* khi đổi CSS hay bố cục.

</div>
<div class="card-red">

### Điểm Nghẽn E2E UI
* Dựng đồng thời Backend + Web + Mobile + DB đòi hỏi hạ tầng tốn kém, chạy hàng chục phút.
* Khó cô lập nguyên nhân gốc khi lỗi xảy ra trên dây chuyền nhiều service.

</div>
</div>

<div class="highlight-box" style="margin-top: 14px;">
<b>Vai trò cốt lõi:</b> API Testing chiếm tỷ trọng kiểm thử nghiệp vụ trọng tâm nhờ tốc độ cao, chi phí bảo trì thấp và khả năng cô lập lỗi chính xác ngay tại tầng xử lý.
</div>

<div class="video-bar" style="margin-top: 12px;">
<b>Video Lý Thuyết API (LT-API — Nguyễn Hoàng Anh Tú):</b> <a href="https://youtu.be/WkcS3OPkbOo">https://youtu.be/WkcS3OPkbOo</a> · <code>Thời lượng: 03:08</code>
</div>

---

<!-- Slide 04: Part I - HTTP Anatomy & 4 Testing Pillars -->

# Phần I — Giải Phẫu HTTP & 4 Trọng Tâm Kiểm Thử API

<div style="text-align: center; margin: 2px 0 8px 0;">
  <img src="images/http-request-response-anatomy.svg" height="250" class="center-img" style="display: block; margin: 0 auto; max-width: 100%; object-fit: contain;" alt="Giải phẫu HTTP Request và Response trong kiểm thử API" />
</div>

<div class="grid-4" style="margin-top: 8px;">
<div class="card-blue" style="padding: 9px 12px; font-size: 17px;">

### 1. Functional
Mã HTTP (`200`, `201`), tính tiền, trừ kho, tạo đơn hàng đúng đặc tả.

</div>
<div class="card-green" style="padding: 9px 12px; font-size: 17px;">

### 2. Schema
Kiểu dữ liệu (`integer`, `string`), cấu trúc mảng và trường `required`.

</div>
<div class="card" style="padding: 9px 12px; font-size: 17px;">

### 3. Negative & Edge
Payload rỗng, số âm, ID `9999`, chuỗi SQLi (`400` / `404` / `422`).

</div>
<div class="card-red" style="padding: 9px 12px; font-size: 17px;">

### 4. Security & Auth
Thiếu/sai JWT (`401`), leo quyền user gọi API admin (`403 Forbidden`).

</div>
</div>

---

<!-- Slide 05: Part I - API Drift & CDCT Principle -->

# Phần I — Vấn Nạn "API Drift" & Nguyên Lý CDCT

<div class="grid-2" style="margin-bottom: 6px; gap: 16px;">
<div class="card-red" style="padding: 9px 13px; font-size: 17px;">

### Bài Toán: "200 OK Nhưng Mobile Vẫn Crash!"
* Backend refactor đổi trường `price` $\rightarrow$ `unit_price`.
* Functional test của Backend vẫn **PASS 100%** (`200 OK`), nhưng Mobile App nhận `product.price === undefined` $\rightarrow$ **NaN / App Crash**.
* **Nguyên nhân:** Tài liệu Swagger/Postman tĩnh bị lỗi thời và không phản ánh *nhu cầu thực tế của từng Consumer*.

</div>
<div class="card-blue" style="padding: 9px 13px; font-size: 17px;">

### Cơ Chế Consumer-Driven Contract (CDCT)
* **Pha 1 (Consumer):** Client thật gọi `Pact Mock Server`, mô tả đúng trường cần dùng $\rightarrow$ Sinh `EShopMobile-EShopBackend.json`.
* **Pha 2 (Provider):** `Pact Verifier` phát lại (*replay*) request từ file hợp đồng vào Backend thật (`:3000`). Nếu thiếu trường/sai kiểu $\rightarrow$ **Chặn CI ngay**.

</div>
</div>

<div style="text-align: center; margin: 2px 0;">
  <img src="images/pact-cdct-flow.svg" height="165" class="center-img" style="display: block; margin: 0 auto; max-width: 96%; object-fit: contain;" alt="Luồng Consumer-Driven Contract Testing 2 Pha" />
</div>

<div class="video-bar" style="margin-top: 6px; padding: 6px 12px; font-size: 16.5px;">
<b>Video Lý Thuyết Contract Testing (LT-CT — Nguyễn Hoàng Anh Tú):</b> <a href="https://youtu.be/N8W0amspmJY">https://youtu.be/N8W0amspmJY</a> · <code>Mốc: 00:00–03:34</code>
</div>

---

<!-- Slide 06: Part I - Schema vs Contract Testing & 5 Breaking Changes -->

# Phần I — Schema Testing vs CDCT & 5 Dạng Breaking Change

<div style="display: grid; grid-template-columns: 1.05fr 0.95fr; gap: 18px; align-items: start;">
<div>

### Phân Biệt Schema Testing vs CDCT
<table class="compact-table">
  <thead>
    <tr>
      <th style="width: 24%;">Tiêu chí</th>
      <th style="width: 38%;">Schema (Postman + JSON)</th>
      <th style="width: 38%;">CDCT (Pact JS)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Chủ thể định nghĩa</b></td>
      <td>Tester viết schema tĩnh theo suy đoán</td>
      <td><b>Chính Consumer</b> ký từ nhu cầu dùng thật</td>
    </tr>
    <tr>
      <td><b>Phạm vi kiểm tra</b></td>
      <td>Toàn bộ body response khai báo</td>
      <td>Chỉ các trường Consumer thực sự đọc</td>
    </tr>
    <tr>
      <td><b>Biết client nào gãy?</b></td>
      <td>Không (chỉ báo sai schema chung)</td>
      <td><b>Có</b> (chỉ rõ Consumer & Version bị ảnh hưởng)</td>
    </tr>
    <tr>
      <td><b>Tự tiến hóa</b></td>
      <td>Phải sửa schema bằng tay</td>
      <td>Tự cập nhật khi Consumer chạy test</td>
    </tr>
    <tr>
      <td><b>Cổng phát hành</b></td>
      <td>Exit code CLI thông thường</td>
      <td>Deployment Gate / Broker <code>can-i-deploy</code></td>
    </tr>
  </tbody>
</table>

<div class="highlight-box" style="font-size: 17px;">
<b>Nguyên lý Postel & Safe Dead Code Removal:</b> Backend tự do thêm trường mới (Consumer không đọc sẽ bỏ qua); chỉ cần kiểm tra Pact để xóa trường cũ an toàn tuyệt đối.
</div>

</div>
<div class="card-red">

### 5 Dạng Breaking Change Phổ Biến
1. **Đổi tên trường (*Field Renaming*):** `price` $\rightarrow$ `unit_price`, `productId` $\rightarrow$ `product_id`.
2. **Xóa trường đang dùng (*Field Deletion*):** Gỡ bỏ trường `stock` hoặc `discount`.
3. **Đổi kiểu dữ liệu (*Type Inconsistency*):** `price: 28000000` (`number`) $\rightarrow$ `"28000000"` (`string`).
4. **Đổi cấu trúc bao bọc (*Wrapper Structure*):** Mảng trực tiếp `[...]` $\rightarrow$ `{ "data": [...], "total": 10 }`.
5. **Đổi ngữ nghĩa HTTP Status:** Không tìm thấy ID nhưng trả `200 OK` + `{}` thay vì `404 Not Found`.

</div>
</div>

---

<!-- Slide 07: Part II - SUT EShop Context & 5 Evaluation Criteria -->

# Phần II — Bối Cảnh SUT EShop & 5 Tiêu Chí Chọn Công Cụ

<div style="display: grid; grid-template-columns: 1.08fr 0.92fr; gap: 18px; align-items: start;">
<div>

### Kiến Trúc `1 Provider – 3 Consumers` của EShop
<table class="compact-table">
  <thead>
    <tr>
      <th style="width: 28%;">Thành phần</th>
      <th style="width: 26%;">Stack thực tế</th>
      <th style="width: 46%;">Vai trò & Rủi ro vòng đời</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>backend/</code></td>
      <td>Node.js + Express 5 + SQLite (<code>:3000</code>)</td>
      <td><b>Provider duy nhất</b>, thay đổi nhanh qua các sprint.</td>
    </tr>
    <tr>
      <td><code>frontend-web/</code></td>
      <td>React + Vite (<code>:5173</code>)</td>
      <td><b>Consumer 1:</b> Cập nhật tức thì trên Web/CDN.</td>
    </tr>
    <tr>
      <td><code>frontend-admin/</code></td>
      <td>React + Vite (<code>:5174</code>)</td>
      <td><b>Consumer 2:</b> Gọi nhóm API quản trị <code>/api/admin/*</code>.</td>
    </tr>
    <tr>
      <td><code>frontend-mobile/</code></td>
      <td>React Native + Expo</td>
      <td><b>Consumer 3 (Nhạy cảm nhất):</b> Kẹt bản cũ trên Store, dễ crash khi xảy ra <i>API Drift</i>.</td>
    </tr>
  </tbody>
</table>

<div class="highlight-box" style="font-size: 17px;">
<b>Hiện trạng đặc tả:</b> Khởi điểm chỉ có <code>specs/api_specification.md</code> (30 endpoint thiếu response schema và mã lỗi chi tiết).
</div>

</div>
<div class="card-blue">

### 5 Tiêu Chí Sàng Lọc Công Cụ (Rubric T06)
1. **Tương thích Stack `JS/Node.js`:** Hạn chế *technology lock-in* vào JVM/Spring nếu SUT không dùng Java.
2. **Phủ 2 trường phái cốt lõi:** Đủ cả **API Functional/E2E** và **Contract Testing** để kiểm chứng bổ trợ vs thay thế.
3. **Chi phí & Đường cong học tập:** Triển khai gọn trong 4–6 tuần đồ án, không dựng hạ tầng quá nặng.
4. **Sẵn sàng CI/CD & Git:** Chạy headless CLI, trả `exit code` rõ cho GitHub Actions và xuất báo cáo trực quan.
5. **Kết hợp AI-Augmented Testing:** Dễ nhận đầu vào `OpenAPI 3.0` để phục vụ quy trình *Human-in-the-Loop*.

</div>
</div>

---

<!-- Slide 08: Part II - Survey Group 1 (API Functional & E2E Tools) -->

# Phần II — Khảo Sát Nhóm 1: Kiểm Thử API Chức Năng & E2E

<table class="compact-table" style="font-size: 17.5px;">
  <thead>
    <tr>
      <th style="width: 21%;">Công cụ</th>
      <th style="width: 24%;">Mô hình & Ngôn ngữ</th>
      <th style="width: 35%;">Đặc điểm kỹ thuật chính</th>
      <th style="width: 20%;">Vị thế trong T06</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Postman &amp; Newman CLI</b></td>
      <td>GUI + JS Sandbox (<code>pm.*</code>, Chai.js, <code>ajv</code>); Newman trên Node.js</td>
      <td>Thăm dò trực quan nhanh, lưu <i>Saved Examples</i>, hỗ trợ Token Chaining, Data-driven CSV và <code>pm.sendRequest</code>.</td>
      <td><b>Ứng viên số 1</b> cho khảo sát &amp; bộ test nền tảng.</td>
    </tr>
    <tr>
      <td><b>Karate Framework</b></td>
      <td>Gherkin BDD DSL (<code>.feature</code>) chạy trên JVM (Maven + JUnit 5)</td>
      <td>Kiến trúc 2 tầng <b>bỏ 100% Java Glue Code &amp; POJO</b>; sẵn HTTP Client, Fuzzy Matchers (<code>#number</code>), HTML Wire Logs.</td>
      <td>Cạnh tranh trực tiếp với REST Assured cho vai trò code-based E2E.</td>
    </tr>
    <tr>
      <td><b>REST Assured</b></td>
      <td>Java Fluent API DSL + JUnit/TestNG (nhánh <code>5.5.x / 6.0.x</code>)</td>
      <td>Mạnh về OOP, <code>BaseTest</code> và debug IDE Java; nhưng bắt buộc viết POJO/Jackson, Step Definitions và nạp schema ngoài.</td>
      <td>Đối thủ trực tiếp trong cặp <i>"REST Assured vs Karate"</i>.</td>
    </tr>
    <tr>
      <td><b>Nhóm bổ trợ</b><br>(<code>Schemathesis</code>, <code>Portman</code>, <code>Bruno</code>)</td>
      <td>Property-based CLI (Python), OpenAPI-to-Postman (<code>npm</code>), Git-native <code>.bru</code></td>
      <td><i>Schemathesis</i> fuzzing từ OpenAPI tìm lỗi 500/schema; <i>Portman</i> bơm test vào Postman; <i>Bruno</i> thân thiện Git diff.</td>
      <td>Công cụ mở rộng (<i>Schemathesis</i> được nghiên cứu riêng ở Phần V Paper).</td>
    </tr>
  </tbody>
</table>

<div class="highlight-box">
<b>Trọng tâm so sánh cặp Karate vs REST Assured:</b> Trên dự án <b>100% JavaScript/Node.js</b> như EShop, Karate giúp đội ngũ QA viết kịch bản Gherkin sạch sẽ và đọc HTML Wire Log mà không phải gánh chi phí lập trình POJO Java như REST Assured.
</div>

---

<!-- Slide 09: Part II - Survey Group 2 (Contract Testing Tools) -->

# Phần II — Khảo Sát Nhóm 2: Công Cụ Contract Testing

<table class="compact-table" style="font-size: 17px;">
  <thead>
    <tr>
      <th style="width: 19%;">Công cụ</th>
      <th style="width: 18%;">Trường phái</th>
      <th style="width: 21%;">Source of Truth</th>
      <th style="width: 22%;">Hạ tầng &amp; Đa nền tảng</th>
      <th style="width: 20%;">Rào cản với EShop</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Pact (<code>pact-js</code>) + Pact Broker</b></td>
      <td><b>CDCT</b> (Consumer-Driven) &amp; BDCT</td>
      <td>File Pact JSON sinh từ code test phía Consumer</td>
      <td>Đa ngôn ngữ (JS/TS, Swift, Kotlin, Java, Go); Local <code>Verifier</code> hoặc <code>can-i-deploy</code></td>
      <td>Cần hiểu tư duy CDCT và viết <code>stateHandlers</code> phía Backend.</td>
    </tr>
    <tr>
      <td><b>Spring Cloud Contract</b></td>
      <td>Thiên về <b>Provider-Driven</b></td>
      <td>Groovy DSL / YAML tại repo Provider</td>
      <td><b>Khóa chặt hệ sinh thái JVM / Spring Boot</b> + WireMock JAR stubs</td>
      <td>Không tương thích Backend Node.js và React Native.</td>
    </tr>
    <tr>
      <td><b>Specmatic</b></td>
      <td><b>Contract-Driven</b> (Spec-First)</td>
      <td>Đặc tả <b>OpenAPI 3.0</b>, AsyncAPI, GraphQL</td>
      <td>CLI / Docker độc lập ngôn ngữ; kiểm tra tương thích giữa 2 bản spec</td>
      <td>Đòi hỏi OpenAPI chuẩn từ đầu; không rõ vai trò từng Consumer.</td>
    </tr>
    <tr>
      <td><b>Microcks</b></td>
      <td><b>Mock-First</b> &amp; Conformance</td>
      <td>OpenAPI, AsyncAPI, Postman Collections</td>
      <td>Nền tảng CNCF, hỗ trợ REST + Kafka kèm Web UI</td>
      <td>Docker Compose nặng (MongoDB + Keycloak) cho quy mô đồ án.</td>
    </tr>
    <tr>
      <td><b>Postman + JSON Schema</b></td>
      <td><b>Schema Conformance</b></td>
      <td>JSON Schema Draft-07 viết tay trong script</td>
      <td>Cực nhẹ (Postman Desktop + Newman CLI Node.js)</td>
      <td><b>Không phải CDCT thực thụ:</b> thiếu hợp đồng theo Consumer &amp; Broker.</td>
    </tr>
  </tbody>
</table>

<div class="highlight-box">
<b>Phân định quan trọng:</b> Postman kiểm tra JSON Schema vẫn hữu ích ở tầng API, nhưng <b>không thể thay thế CDCT</b> vì không gắn hợp đồng vào code gọi API thật của từng Consumer (<code>EShopMobile</code> vs <code>EShopWeb</code>).
</div>

---

<!-- Slide 10: Part II - Candidate Screening & 3-Layer Defense -->

# Phần II — Quyết Định Chọn / Loại & Kiến Trúc Phòng Vệ 3 Lớp

<table class="compact-table" style="font-size: 16px;">
  <thead>
    <tr>
      <th style="width: 24%;">Ứng viên</th>
      <th style="width: 17%; text-align: center;">Quyết định</th>
      <th style="width: 59%;">Lý do chốt trực tiếp trên bối cảnh SUT EShop</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Postman &amp; Newman</b></td>
      <td style="text-align: center;"><b style="color: #15803d;">Chọn (1)</b></td>
      <td>Khảo sát nhanh 30+1 endpoint còn thiếu schema, lưu <i>Saved Examples</i>, chạy <code>all_tests</code> &amp; CI thuần Node.js.</td>
    </tr>
    <tr>
      <td><b>Karate Framework</b></td>
      <td style="text-align: center;"><b style="color: #15803d;">Chọn (2)</b></td>
      <td>Vượt REST Assured nhờ loại 100% POJO Java, diễn đạt luồng stateful 7 bước và <code>match each</code> gọn trên Git.</td>
    </tr>
    <tr>
      <td><b>Pact JS (<code>pact-js</code>)</b></td>
      <td style="text-align: center;"><b style="color: #15803d;">Chọn (3)</b></td>
      <td>Khớp 100% stack JS/Node của <code>EShopBackend</code> &amp; <code>EShopMobile</code>; minh họa trọn vẹn Gate 3 pha chống API Drift.</td>
    </tr>
    <tr>
      <td><b>REST Assured / Spring Cloud / Specmatic / Microcks</b></td>
      <td style="text-align: center;"><b style="color: #b91c1c;">Loại</b></td>
      <td><i>REST Assured &amp; Spring Cloud:</i> vướng Java/JVM lock-in · <i>Specmatic:</i> cần OpenAPI sẵn từ đầu · <i>Microcks:</i> hạ tầng Docker quá nặng.</td>
    </tr>
    <tr>
      <td><b>Schemathesis / Portman / Bruno</b></td>
      <td style="text-align: center;"><b style="color: #1d4ed8;">Mở rộng</b></td>
      <td>Tách riêng <b>Schemathesis</b> vào nhánh nghiên cứu Paper khoa học (Phần V) để đối chứng với AutoRestTest.</td>
    </tr>
  </tbody>
</table>

<div class="grid-3" style="margin-top: 10px;">
<div class="card-blue">

### Lớp 1: Postman/Newman
Khảo sát 30+1 endpoint, phát hiện diện rộng `42` bug logic, dữ liệu &amp; bảo mật.

</div>
<div class="card-green">

### Lớp 2: Karate Framework
Chuẩn hóa luồng nghiệp vụ trọng tâm (K1–K3), E2E 7 bước &amp; Wire Logs CI.

</div>
<div class="card-red">

### Lớp 3: Pact JS (CDCT)
Đứng tại ranh giới `Mobile–Backend`, chặn Breaking Change trước phát hành.

</div>
</div>

---

<!-- Slide 11: Part II - When Contract Testing Complements vs Replaces API Testing -->

# Phần II — Khi Nào Contract Testing Bổ Trợ vs Thay Thế API Testing?

<table class="compact-table" style="font-size: 17px;">
  <thead>
    <tr>
      <th style="width: 24%;">Khía cạnh kiểm chứng</th>
      <th style="width: 29%;">API Testing (Postman / Karate)</th>
      <th style="width: 27%;">Contract Testing (Pact JS)</th>
      <th style="width: 20%;">Kết luận phối hợp</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Công thức &amp; Luật nghiệp vụ</b><br>(VD: tính giảm giá <code>B4</code>, giỏ hàng)</td>
      <td><b>Bắt buộc phải có</b> (kiểm tra tính đúng của xử lý nội bộ trên dữ liệu thật)</td>
      <td>Không kiểm tra (chỉ kiểm tra hình dạng &amp; kiểu dữ liệu giao tiếp)</td>
      <td><b>API Testing giữ vai chính</b> theo SRS</td>
    </tr>
    <tr>
      <td><b>Bảo mật &amp; Phân quyền</b><br>(VD: SQLi <code>B17</code>, RBAC <code>B5</code>, JWT <code>O3</code>)</td>
      <td><b>Bắt buộc phải có</b> (bắn payload độc hại &amp; token sai quyền vào SUT)</td>
      <td>Không bao phủ kiểm thử tấn công hay phân quyền diện rộng</td>
      <td><b>Postman/Karate</b> gánh Security Negative</td>
    </tr>
    <tr>
      <td><b>Luồng nhiều bước Stateful</b><br>(VD: K3 Register $\rightarrow$ Checkout)</td>
      <td><b>Sở trường của Karate</b> (truyền token động qua 7 bước nối tiếp)</td>
      <td>Mỗi interaction độc lập; giả lập điều kiện bằng <code>providerStates</code></td>
      <td><b>Karate</b> đảm bảo thông suốt luồng E2E</td>
    </tr>
    <tr>
      <td><b>Chống Breaking Change &amp; Tương thích đa Consumer</b></td>
      <td>Dễ <i>PASS giả</i> nếu check HTTP 200 hoặc quên cập nhật schema tay</td>
      <td><b>Bắt buộc phải có</b> (chỉ rõ chính xác Consumer nào, trường nào gãy)</td>
      <td><b>Pact thay thế phần E2E payload check</b></td>
    </tr>
    <tr>
      <td><b>Xóa trường cũ an toàn</b><br>(<i>Safe Dead Code Removal</i>)</td>
      <td>Không biết client cũ ngoài thực tế còn đọc trường nào hay không</td>
      <td><b>Giải quyết triệt để</b> qua tập hợp đồng các Consumer đã ký</td>
      <td><b>Pact</b> bảo chứng dọn mã an toàn</td>
    </tr>
  </tbody>
</table>

<div class="highlight-box">
<b>Nguyên tắc vàng của T06:</b> <b>Contract Testing (Pact JS) bổ trợ chiến lược cho API Testing truyền thống — KHÔNG thay thế hoàn toàn.</b> Kết hợp cả hai mới bảo vệ trọn vẹn từ <i>logic bên trong</i> tới <i>ranh giới giao tiếp</i>.
</div>

---

<!-- Slide 12: Part II - Tool Selection Decision Tree -->

# Phần II — Cây Quyết Định Lựa Chọn Công Cụ (Decision Tree)

<div style="text-align: center; margin-top: 2px;">
  <img src="images/01-tool-decision-tree.svg" height="495" class="center-img" style="display: block; margin: 0 auto; max-width: 100%; object-fit: contain;" alt="Cây quyết định lựa chọn công cụ Kiểm thử API và Contract" />
</div>

---

<!-- Slide 13: Postman & Newman Overview & 4 Testing Layers -->

# Phần III-1 — Postman & Newman: Tổng Quan & Kiểm Thử 4 Tầng

<div style="display: grid; grid-template-columns: 0.92fr 1.08fr; gap: 18px; align-items: start;">
<div class="card" style="font-size: 17.5px;">

### Vai Trò Trên EShop & 2 Collection Song Song
* **Postman (GUI + JS Sandbox):** Khảo sát nhanh <code>api_specification.md</code>, lưu <i>Saved Examples</i> và chạy Chai.js BDD + <code>ajv</code> Schema.
* **Newman CLI (Node.js):** Chạy headless trong CI/CD, trả <code>exit code</code> và xuất HTML Extra Dashboard.
* **Collection <code>v3.1</code>:** Đa request trực quan (<b>68</b> req, <b>130</b> assert) kèm mẫu JSON phản hồi thật.
* **Collection <code>all_tests</code> (<code>00 RUN ALL</code>):** Tự tạo tiền tố <code>ZZ-TEST-&lt;run&gt;</code> và tự <code>DELETE</code> dọn rác cuối phiên.

</div>
<div class="grid-2" style="gap: 10px;">
<div class="card" style="font-size: 17px;">

### Tầng 1 — HTTP Status
Mã <code>200</code>, <code>201</code>, <code>400</code>, <code>401</code>, <code>403</code>, <code>404</code>. Lưu ý: <code>200 OK</code> không bảo chứng dữ liệu đúng.

</div>
<div class="card-blue" style="font-size: 17px;">

### Tầng 2 — JSON Schema
Dùng <code>have.jsonSchema(schema)</code> ràng buộc <code>required</code> và kiểu dữ liệu (VD: <code>price</code> là <code>number</code>).

</div>
<div class="card-green" style="font-size: 17px;">

### Tầng 3 — Business Rules
Công thức giảm giá, ngưỡng tối thiểu <code>&gt;=</code>, máy trạng thái đơn hàng, giỏ hàng sau checkout.

</div>
<div class="card-red" style="font-size: 17px;">

### Tầng 4 — Security & Auth
Chống lộ <code>password</code>, chặn leo quyền RBAC, SQL Injection, giả mạo JWT (<code>O2–O4</code>).

</div>
</div>
</div>

<div class="highlight-box" style="margin-top: 10px; font-size: 17.5px;">
<b>Phát hiện cốt lõi:</b> Một API dễ dàng vượt qua Tầng 1 (<code>200 OK</code>) nhưng vẫn hỏng đồng thời ở cả 3 tầng còn lại — kiểm chứng 4 tầng theo SRS giúp chặn triệt để báo xanh giả.
</div>

---

<!-- Slide 14: Postman Architecture, Variables & Scripting Techniques -->

# Phần III-1 — Kiến Trúc Biến, Vòng Đời & Kỹ Thuật Nâng Cao

<div style="text-align: center; margin: 2px 0 6px 0;">
  <img src="images/postman-lifecycle-flow.svg" height="185" class="center-img" style="display: block; margin: 0 auto; max-width: 100%; object-fit: contain;" alt="Vòng đời thực thi Postman và Token Chaining" />
</div>

<div class="grid-2" style="gap: 16px;">
<div class="card" style="padding: 9px 13px; font-size: 16.5px;">

### 1. Token Chaining & Auth Inheritance
* Collection đặt <code>Bearer {{userToken}}</code>; Admin dùng <code>{{adminToken}}</code>; Negative dùng <code>No Auth</code>.
<pre style="font-size: 14px;">const body = pm.response.json();
if (body.token) {
  pm.collectionVariables.set("userToken", body.token);
}
pm.test("Không lộ password", () =&gt;
  pm.expect(body.user).to.not.have.property("password"));</pre>

</div>
<div class="card-blue" style="padding: 9px 13px; font-size: 16.5px;">

### 2. Data-Driven CSV & <code>pm.sendRequest</code>
* Nạp CSV qua <code>-d</code>: <code>login_data.csv</code> (<code>L01–L09</code>) &amp; <code>product_ids.csv</code> (<code>P01–P14</code>).
<pre style="font-size: 14px;">const ddCase = pm.variables.get("dd_case");
const exp = Number(pm.variables.get("dd_expected_status"));
pm.test(`[${ddCase}] Status ${exp}`, () =&gt;
  pm.response.to.have.status(exp));</pre>
* Trong <code>00 RUN ALL</code>, bọc <code>pm.sendRequest</code> thành <code>Promise</code> chạy 201 lệnh tuần tự.

</div>
</div>

---

<!-- Slide 15: Postman P1, P2 & Newman CI Design -->

# Phần III-1 — Thiết Kế P1, P2 & Tự Động Hóa Newman CI

<div class="grid-3" style="gap: 12px;">
<div class="card" style="padding: 9px 12px; font-size: 16.5px;">

### P1 — Core & Chained Token
* <b>38</b> request chính / <b>9</b> thư mục (30 endpoint spec + <code>POST /api/coupon-usage</code> ngoài spec + Mobile Checkout).
* Sinh <code>newUserEmail</code> động, nối chuỗi <code>userToken</code>, <code>adminToken</code>, <code>orderId</code>.

</div>
<div class="card-blue" style="padding: 9px 12px; font-size: 16.5px;">

### P2 — Schema, Errors & CSV
* <b>36</b> JSON Schema Checkpoints kiểm tra <code>required</code> và kiểu.
* Thư mục <code>Errors</code> (<b>28</b> req, <b>32</b> assert) + <b>23</b> lượt CSV biên &amp; SQLi (<code>L01–L09</code>, <code>P01–P14</code>).

</div>
<div class="card-green" style="padding: 9px 12px; font-size: 16.5px;">

### Newman CI — <code>00 RUN ALL</code> &amp; <code>postman-ci.yml</code>
* Matrix tách 2 job Ubuntu độc lập để cô lập SQLite &amp; RAM <code>userCarts</code>.
* <code>curl</code> healthcheck 30s, xuất <code>htmlextra</code>, bật/tắt gate qua <code>--suppress-exit-code</code>.

</div>
</div>

<pre style="font-size: 14.5px; margin-top: 8px; padding: 7px 12px;">newman run collections/eshop_api_postman_collection_v3.1.json --reporters cli,htmlextra \
  --reporter-htmlextra-export reports/main-collection.html --suppress-exit-code</pre>

<div class="video-bar" style="font-size: 16px; padding: 6px 12px; margin-top: 8px;">
<b>Video Demo Postman:</b><br>
• <b>Clip P1 (Setup &amp; Basic — Hà Quốc Kiên):</b> <a href="https://youtu.be/nF-Pn57n66I">https://youtu.be/nF-Pn57n66I</a> · <code>Thời lượng: 04:40</code><br>
• <b>Clip P2 (Runner &amp; CSV — Hà Quốc Kiên):</b> <a href="https://youtu.be/FHQq4D_FiXI">https://youtu.be/FHQq4D_FiXI</a> · <code>Thời lượng: 02:51</code>
</div>

---

<!-- Slide 16: Postman Experimental Results & 42 Bugs -->

# Phần III-1 — Kết Quả Thực Nghiệm & Tổng Hợp 42 Bugs (`B1–B42`)

<table class="compact-table" style="font-size: 16.5px;">
  <thead>
    <tr>
      <th style="width: 24%;">Collection</th>
      <th style="width: 22%;">Số Request</th>
      <th style="width: 12%; text-align: center;">Assertions</th>
      <th style="width: 10%; text-align: center;">Passed</th>
      <th style="width: 10%; text-align: center;">Failed</th>
      <th style="width: 22%;">Phát hiện chính</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Collection chính (<code>v3.1</code>)</b></td>
      <td><b>68</b> (38 chính + 28 Errors + 2 CSV)</td>
      <td style="text-align: center;"><b>130</b></td>
      <td style="text-align: center; color: #15803d;"><b>112</b></td>
      <td style="text-align: center; color: #b91c1c;"><b>18</b></td>
      <td><b>38/38</b> req chính trả <code>200 OK</code>; lộ <code>B1–B14</code>, <code>B28</code></td>
    </tr>
    <tr>
      <td><b>Bộ tổng hợp (<code>all_tests</code>)</b></td>
      <td><b>229</b> (1 + 201 <code>pm.sendRequest</code>)</td>
      <td style="text-align: center;"><b>131</b></td>
      <td style="text-align: center; color: #15803d;"><b>63</b></td>
      <td style="text-align: center; color: #b91c1c;"><b>68</b></td>
      <td>Quét trọn <b>42 bugs</b> + <code>O2–O4</code>; chạy 2 lần giữ nguyên <code>63/68</code></td>
    </tr>
  </tbody>
</table>

<table class="compact-table" style="font-size: 16px; margin-top: 8px;">
  <thead>
    <tr>
      <th style="width: 18%;">Mức độ (42 + 3)</th>
      <th style="width: 10%; text-align: center;">Số lượng</th>
      <th style="width: 72%;">Nhóm lỗi tiêu biểu ghi nhận trên SUT EShop (chi tiết tại <code>Postman_Test_Report.md</code>)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b style="color: #b91c1c;">Cao (High)</b></td>
      <td style="text-align: center;"><b>10</b></td>
      <td>Lộ password plaintext (<code>B1, B2</code>), giảm giá âm (<code>B4</code>), leo quyền Admin (<code>B5, B24, B15</code>), bỏ qua Auth (<code>B6, B8</code>), checkout rỗng (<code>B13</code>), SQLi (<code>B17</code>).</td>
    </tr>
    <tr>
      <td><b style="color: #b45309;">Trung bình (Med)</b></td>
      <td style="text-align: center;"><b>22</b></td>
      <td><code>price</code> dạng String (<code>B3</code> — khớp Karate K2), trùng email (<code>B9</code>), sai biên <code>&gt;=</code> coupon (<code>B14</code>), tin giá client (<code>B19</code>), sai trạng thái đơn (<code>B21, B22</code>), qua mặt giới hạn coupon (<code>B23</code>), admin tự xóa mình (<code>B33</code>).</td>
    </tr>
    <tr>
      <td><b style="color: #475569;">Thấp (Low)</b></td>
      <td style="text-align: center;"><b>10</b></td>
      <td>ID <code>9999</code> trả <code>200 {}</code> (<code>B7</code> — khớp Karate K2), sửa/xóa ID ảo báo thành công (<code>B12</code>), khóa tài khoản sai mốc (<code>B27</code>), lộ lỗi SQLite 500 (<code>B29</code>).</td>
    </tr>
    <tr>
      <td><b style="color: #1d4ed8;">Ghi nhận (<code>O2–O4</code>)</b></td>
      <td style="text-align: center;"><b>3</b></td>
      <td>JWT thiếu <code>exp</code> (<code>O2</code>), lộ khóa ký JWT cho phép giả mạo token admin (<code>O3</code>), thứ tự check <code>EXPIRED</code> vs <code>min_order_amount</code> (<code>O4</code>).</td>
    </tr>
  </tbody>
</table>

---

<!-- Slide 17: Postman 4 Highlight Bugs with server.js Evidence -->

# Phần III-1 — 4 Bug Tiêu Biểu (B1, B4, B5, B17)

<div class="grid-2" style="gap: 10px;">
<div class="card-red" style="padding: 7px 11px; font-size: 15.5px; line-height: 1.25;">

<h3 style="font-size: 18px; margin-bottom: 4px;">B1 — Lộ Mật Khẩu Plaintext (High)</h3>

* **API:** <code>POST /api/login</code> (trả <code>200 OK</code>) · Vi phạm <code>SEC-01</code>.
* **Sai lệch &amp; Mã gốc (<code>server.js#L41-L58</code>):** Truy vấn <code>SELECT * FROM users</code> rồi trả thẳng <code>user.password</code> (<code>"Test1234!"</code>).

</div>
<div class="card-red" style="padding: 7px 11px; font-size: 15.5px; line-height: 1.25;">

<h3 style="font-size: 18px; margin-bottom: 4px;">B4 — Tính Giảm Giá Phần Trăm Âm (High)</h3>

* **API:** <code>POST /api/apply-coupon</code> (<code>SAVE10</code>, đơn <code>1M</code> · <code>200 OK</code>).
* **Sai lệch &amp; Mã gốc (<code>server.js#L404-L412</code>):** Công thức <code>total_amount * (1 - discount_value)</code> quên chia <code>100</code> &#8594; giảm <code>-9M</code>, trả <code>10M</code>.

</div>
<div class="card-red" style="padding: 7px 11px; font-size: 15.5px; line-height: 1.25;">

<h3 style="font-size: 18px; margin-bottom: 4px;">B5 — Thiếu Kiểm Tra Vai Trò Admin (High)</h3>

* **API:** <code>GET /api/admin/users</code> với <code>userToken</code> (<code>200 OK</code> · <code>FR-12</code>).
* **Sai lệch &amp; Mã gốc (<code>server.js#L500-L508</code>):** Chỉ gắn <code>authenticateToken</code>, thiếu kiểm tra <code>req.user.role === 'admin'</code>.

</div>
<div class="card-red" style="padding: 7px 11px; font-size: 15.5px; line-height: 1.25;">

<h3 style="font-size: 18px; margin-bottom: 4px;">B17 — SQL Injection Tìm Kiếm (High)</h3>

* **API:** <code>GET /api/products?search=...</code> (<code>200</code> / <code>500</code> · <code>SEC-05</code>).
* **Sai lệch &amp; Mã gốc (<code>server.js#L150-L155</code>):** Nối chuỗi SQL <code>LIKE '%${searchQuery}%'</code> (<code>'</code> gây HTML <code>500 Database Error</code>).

</div>
</div>

<div class="highlight-box" style="font-size: 16px; margin-top: 8px; padding: 7px 14px;">
<b>Bằng chứng thực thi:</b> Báo cáo chi tiết tại <code>dashboard-report.html</code> và Artifacts CI <code>postman-report-main-collection</code>, <code>postman-report-all-tests-suite</code>.
</div>

---

<!-- Slide 18: Postman 3 Failure Modes (Rubric T06) -->

# Phần III-1 — 3 Bẫy Kỹ Thuật Thực Tế (Failure Modes)

<div class="grid-3" style="gap: 14px; margin-top: 4px;">
<div class="card-red" style="padding: 10px 13px; font-size: 16.5px;">

### Bẫy 1: Ảo Giác `HTTP 200 OK` (False Positive)
* **Cơ chế:** Chỉ dùng snippet mặc định `pm.response.to.have.status(200)`.
* **Trên EShop:** Toàn bộ **38/38** request chính trong `v3.1` đều trả `200 OK` — kể cả `B1` lộ password, `B3` price String, `B4` giảm `-9M` và `B5` leo quyền.
* **Phòng tránh:** Bắt buộc kiểm chứng 4 tầng kèm assertion phủ định (`not.have.property`).

</div>
<div class="card-red" style="padding: 10px 13px; font-size: 16.5px;">

### Bẫy 2: State Pollution & Che Khuất Lỗi
* **Cơ chế:** Postman không reset SQLite và RAM `userCarts` sau mỗi lần chạy.
* **Trên EShop:** Chạy lại `v3.1` không restart backend tăng từ **18 lên 22 đỏ giả**. Chạy chồng `v3.1` $\rightarrow$ `all_tests` tăng lên **69 đỏ** và hết lượt `SAVE10` khiến `Q01/Q02` **che mất hoàn toàn lỗi `B4`**!
* **Phòng tránh:** Restart server trước `v3.1`; tách matrix job trên `postman-ci.yml`; dùng tiền tố `ZZ-TEST-<run>`.

</div>
<div class="card-red" style="padding: 10px 13px; font-size: 16.5px;">

### Bẫy 3: Characterization Schema Trap & `pm.test.skip`
* **Cơ chế:** Sinh JSON Schema tự động từ response đang có bug (`"28000000"` thành `string`) gây Pass vĩnh viễn. Hoặc thiếu `crypto-js` làm `A22/A23` gọi `pm.test.skip()` mà CI vẫn xanh với `--suppress-exit-code`.
* **Phòng tránh:** Soạn schema từ `eshop.openapi.yaml`/SRS; kiểm tra cả mục `Skipped` và `Failed Tests` trong HTML Extra.

</div>
</div>

<div class="highlight-box" style="margin-top: 10px; font-size: 17.5px;">
<b>Nguyên tắc vàng:</b> Không chỉnh assertion theo hành vi lỗi của SUT chỉ để báo cáo xanh; luôn tách dữ liệu động và khởi động lại trạng thái sạch khi chạy collection tuần tự.
</div>

---

<!-- Slide 19: Postman Evaluation & Tool Handoff Boundaries -->

# Phần III-1 — Đánh Giá Postman/Newman & Ranh Giới Chuyển Giao

<div style="display: grid; grid-template-columns: 0.94fr 1.06fr; gap: 16px; align-items: start;">
<div>

<div class="card-green" style="padding: 9px 13px; font-size: 16.5px; margin-bottom: 10px;">

### Lợi Thế Cốt Lõi Trên EShop
* Khởi động ngưỡng 0: quét nhanh **30+1** endpoint và lưu *Saved Examples* cho Pact/AI.
* `pm.sendRequest` (`00 RUN ALL`) chạy kiểm thử sâu 42 bugs & tự ký JWT giả mạo.
* Node.js nhẹ, chạy CI chỉ cần `newman` + `htmlextra`, không cần cài JDK/Maven.

</div>
<div class="card" style="padding: 9px 13px; font-size: 16.5px;">

### Đánh Đổi & Hạn Chế
* Export JSON dài, chuỗi JS escape khó review Git diff khi nhiều người sửa chung.
* JSON Schema Draft-07 viết tay dài dòng hơn Fuzzy Matchers của Karate.
* Phụ thuộc thứ tự `collectionVariables`; không chạy đa luồng trong 1 tiến trình Newman.

</div>

</div>
<div>

### Bài Toán Postman Không Tối Ưu & Hướng Chuyển Giao
<table class="compact-table" style="font-size: 16px;">
  <thead>
    <tr>
      <th style="width: 30%;">Bài toán</th>
      <th style="width: 38%;">Vì sao Postman hạn chế</th>
      <th style="width: 32%;">Công cụ đảm nhận</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Contract Testing (CDCT)</b></td>
      <td>Không sinh hợp đồng từ code Consumer thật (<code>EShopMobile</code>) và không có Broker gate.</td>
      <td><b>Pact JS</b> (<code>C1–C3</code>)</td>
    </tr>
    <tr>
      <td><b>E2E BDD dễ diff Git</b></td>
      <td>Chuỗi 7 bước trong JS Sandbox khó đọc với BA/QA và khó merge conflict trên JSON.</td>
      <td><b>Karate Framework</b> (<code>K1–K3</code>)</td>
    </tr>
    <tr>
      <td><b>Chịu tải cao (Stress Test)</b></td>
      <td>Newman đơn luồng Node.js; không giả lập hàng nghìn VUs hay đo p95/p99 chuyên sâu.</td>
      <td><b>Apache JMeter / k6</b></td>
    </tr>
  </tbody>
</table>

</div>
</div>

---

<!-- Slide 20: Karate 2-Tier Architecture & Core Advantages -->

# Phần III-2 — Karate Framework: Triết Lý 2 Tầng Không Boilerplate

<div style="text-align: center; margin: 2px 0 8px 0;">
  <img src="images/karate-architecture-2tier-vs-3tier.svg" height="115" class="center-img" style="display: block; margin: 0 auto; max-width: 96%; object-fit: contain;" alt="So sánh kiến trúc 2 tầng của Karate và 3 tầng truyền thống" />
</div>

<div class="grid-2" style="gap: 16px; margin-bottom: 10px;">
<div class="card-blue" style="padding: 9px 13px; font-size: 16.5px;">

### Kiến Trúc 2 Tầng Của Karate
* Tệp <code>.feature</code> (<code>Given path</code>, <code>When method</code>, <code>Then status</code>, <code>And match</code>) chạy thẳng trên <b>Apache HttpClient</b> nội tại.
* <b>Loại bỏ 100%</b> Java Step Definitions và các lớp POJO/DTO ánh xạ JSON.

</div>
<div class="card" style="padding: 9px 13px; font-size: 16.5px;">

### BDD 3 Tầng Truyền Thống (Cucumber + REST Assured)
* Bắt buộc viết thêm lớp trung gian <b>Glue Code (Regex)</b> + lớp POJO/Jackson.
* Sửa một trường JSON phải cập nhật đồng thời 3 nơi: <code>.feature</code>, Step Java và POJO.

</div>
</div>

<div class="grid-3" style="gap: 12px;">
<div class="card-green" style="padding: 8px 12px; font-size: 16px;">

### Gherkin Là Mã Thực Thi
Tệp văn bản thuần dễ đọc cho QA, Dev, BA và cực kỳ sạch khi review Git diff.

</div>
<div class="card-green" style="padding: 8px 12px; font-size: 16px;">

### Native JSON &amp; GraalJS
Thao tác JSON/JSONPath nguyên thủy, nhúng JS hoặc gọi Java interop trực tiếp.

</div>
<div class="card-green" style="padding: 8px 12px; font-size: 16px;">

### Wire Logs &amp; JUnit 5
Maven Surefire tự xuất HTML Report kèm toàn bộ HTTP Request/Response tại bước lỗi.

</div>
</div>

---

<!-- Slide 21: Karate SUT Architecture & 3-Level Coverage -->

# Phần III-2 — Kiến Trúc Bao Phủ 3 Cấp Độ Trên EShop (`K1–K3`)

<div style="text-align: center; margin-top: 2px;">
  <img src="images/sut-architecture.svg" height="495" class="center-img" style="display: block; margin: 0 auto; max-width: 100%; object-fit: contain;" alt="Sơ đồ kiến trúc SUT EShop và chiến lược bao phủ 3 cấp độ K1, K2, K3" />
</div>

---

<!-- Slide 22: Karate Fuzzy Matchers, Reusability & Config -->

# Phần III-2 — Fuzzy Matchers, Tái Sử Dụng & `karate-config.js`

<div style="display: grid; grid-template-columns: 1.05fr 0.95fr; gap: 16px; align-items: start;">
<div>

### Hệ Thống Native Fuzzy Matchers
<table class="compact-table" style="font-size: 15.5px;">
  <thead>
    <tr>
      <th style="width: 28%;">Cú pháp</th>
      <th style="width: 34%;">Ý nghĩa kiểm chứng</th>
      <th style="width: 38%;">Áp dụng trên EShop</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>#number</code> / <code>#string</code></td>
      <td>Bắt buộc đúng kiểu số / chuỗi</td>
      <td><code>{ id: '#number', name: '#string' }</code></td>
    </tr>
    <tr>
      <td><code>#[]</code> &amp; <code>match each</code></td>
      <td>Mảng JSON &amp; duyệt mọi phần tử</td>
      <td><code>match each response contains {...}</code></td>
    </tr>
    <tr>
      <td><code>contains deep</code></td>
      <td>Khớp tập con đệ quy lồng nhau</td>
      <td><code>contains deep { productId: '#(id)' }</code></td>
    </tr>
    <tr>
      <td><code>#notpresent</code></td>
      <td>Cấm tuyệt đối trường xuất hiện</td>
      <td><code>{ password: '#notpresent' }</code></td>
    </tr>
    <tr>
      <td><code>#? _ &gt; 0</code></td>
      <td>Biểu thức điều kiện JS (tự thân <code>_</code>)</td>
      <td><code>{ price: '#? _ &gt; 0' }</code></td>
    </tr>
    <tr>
      <td><code>##type</code> (2 dấu <code>#</code>)</td>
      <td>Optional: cho phép thiếu hoặc <code>null</code></td>
      <td>Chỉ dùng cho trường không bắt buộc</td>
    </tr>
  </tbody>
</table>

</div>
<div>

<div class="card-blue" style="padding: 8px 12px; font-size: 16px; margin-bottom: 10px;">

### Tái Sử Dụng: <code>call</code> vs <code>callonce</code>
* Gắn nhãn <code>@ignore</code> cho helper (<code>helpers/</code>) để Runner không chạy lẻ; <code>callonce</code> cache kết quả đăng nhập cho cả file feature.
<pre style="font-size: 13.5px;">* def auth = callonce read('classpath:helpers/login.feature')
* def tmpU = call read('classpath:helpers/create-user.feature')</pre>

</div>
<div class="card" style="padding: 8px 12px; font-size: 16px;">

### Đa Môi Trường (<code>karate-config.js</code>)
* Đọc <code>karate.env</code> và ghi đè qua CLI <code>-DbaseUrl=...</code>, đặt timeout <code>5000ms</code> và nạp tự động qua <code>EshopTest.java</code> (cùng <code>generated/</code>).

</div>

</div>
</div>

---

<!-- Slide 23: Karate K1 Smoke & K2 Characterization vs Spec Test -->

# Phần III-2 — Kịch Bản `K1` (@smoke) & `K2` (Data-Driven Bắt Bug)

<div class="grid-2" style="gap: 14px; margin-bottom: 8px;">
<div class="card" style="padding: 8px 12px; font-size: 16px;">

### Characterization Test vs Specification Test
* **Characterization Test:** Ghi nhận hành vi hiện tại làm baseline (VD: chấp nhận `price: "28000000"`).
* **Specification Test (Nhóm áp dụng):** Áp đặt chuẩn OpenAPI/SRS (`price: '#number'`, `status 404`) — **không ép xanh báo cáo** khi SUT sai.

</div>
<div class="card-blue" style="padding: 8px 12px; font-size: 16px;">

### K1 (@smoke): <code>GET /api/products</code>
<pre style="font-size: 13.5px;">Given path 'api', 'products'
When method get
Then status 200
And match response == '#[]'
And match each response contains { id: '#number', price: '#number' }</pre>

</div>
</div>

### Ma Trận `K2` (`Scenario Outline` — `GET /api/products/&lt;productId&gt;`)
<table class="compact-table" style="font-size: 16px;">
  <thead>
    <tr>
      <th style="width: 11%;">Ca K2</th>
      <th style="width: 12%; text-align: center;">ID SP</th>
      <th style="width: 24%;">Kỳ vọng Đặc tả</th>
      <th style="width: 24%;">Hành vi Backend SUT</th>
      <th style="width: 12%; text-align: center;">Kết quả</th>
      <th style="width: 17%;">Ý nghĩa</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>K2-01</b></td>
      <td style="text-align: center;"><code>1</code></td>
      <td><code>200</code> &amp; <code>price: '#number'</code></td>
      <td><code>price: 30000000</code> (Number)</td>
      <td style="text-align: center; color: #15803d;"><b>PASSED</b></td>
      <td>Happy Path chuẩn spec</td>
    </tr>
    <tr>
      <td><b>K2-02</b></td>
      <td style="text-align: center;"><code>2</code></td>
      <td><code>200</code> &amp; <code>price: '#number'</code></td>
      <td><code>price: "28000000"</code> (String)</td>
      <td style="text-align: center; color: #b91c1c;"><b>FAILED</b></td>
      <td><b>Bắt Bug 1</b> (<code>B3</code>)</td>
    </tr>
    <tr>
      <td><b>K2-03</b></td>
      <td style="text-align: center;"><code>9999</code></td>
      <td><code>status 404</code> (Not Found)</td>
      <td><code>200 OK</code> + body <code>{}</code></td>
      <td style="text-align: center; color: #b91c1c;"><b>FAILED</b></td>
      <td><b>Bắt Bug 2</b> (<code>B7</code>)</td>
    </tr>
  </tbody>
</table>

---

<!-- Slide 24: Karate K3 Stateful Workflow & Data Isolation -->

# Phần III-2 — Kịch Bản `K3`: Stateful Workflow 7 Bước & Bảo Mật

<div style="text-align: center; margin: 2px 0 8px 0;">
  <img src="images/k3-stateful-workflow.svg" height="160" class="center-img" style="display: block; margin: 0 auto; max-width: 98%; object-fit: contain;" alt="Luồng K3 Stateful Shopping Workflow 7 bước và ca bảo mật 401" />
</div>

<div class="grid-2" style="gap: 16px;">
<div class="card-blue" style="padding: 9px 13px; font-size: 16.5px;">

### 1. Duy Trì Trạng Thái 7 Bước (`auth-cart-checkout.feature`)
* Chuỗi liên hoàn: <code>Register</code> &#8594; <code>Login</code> &#8594; <code>GET /products</code> &#8594; <code>POST /cart</code> &#8594; <code>GET /cart</code> (<code>contains deep</code>) &#8594; <code>POST /checkout</code> &#8594; <code>GET /my-orders</code> (<code>status == 'pending'</code>).
* Nội suy biến động qua <code>'#(var)'</code> và <code>Authorization: 'Bearer ' + authToken</code>.

</div>
<div class="card-green" style="padding: 9px 13px; font-size: 16.5px;">

### 2. Cô Lập Dữ Liệu &amp; Ca Âm Tính `401`
* Gọi <code>java.lang.System.currentTimeMillis()</code> sinh email <code>karate_k3_&lt;ts&gt;@eshop.com</code> để tránh <code>UNIQUE(email)</code> và khóa tài khoản 3 phút (<code>login_attempts &gt;= 3</code>).
* Ca <code>@security @negative</code>: gọi <code>GET /api/cart</code> không token &#8594; <code>401 Unauthorized</code>.

</div>
</div>

<div class="highlight-box" style="font-size: 16.5px; margin-top: 8px; padding: 7px 14px;">
<b>Lưu ý vận hành SQLite:</b> Vì backend EShop dùng cơ sở dữ liệu đơn tệp SQLite, <code>EshopTest.java</code> chạy tuần tự mặc định (thay vì đa luồng) để loại trừ triệt để lỗi tranh chấp khóa <code>SQLITE_BUSY</code>.
</div>

---

<!-- Slide 25: Karate Execution Results, server.js Evidence & CI -->

# Phần III-2 — Kết Quả Thực Nghiệm & CI (`karate-ci.yml`)

<div style="display: grid; grid-template-columns: 1.05fr 0.95fr; gap: 14px; align-items: stretch;">
<div class="card" style="padding: 8px 12px; font-size: 15.5px;">

<h3 style="font-size: 18.5px; margin-bottom: 4px;">Kết Quả <code>mvn clean test</code> (<code>karate-summary.html</code>)</h3>

* **Karate `1.4.1`:** **2 features, 6 scenarios (`4 Passed, 2 Failed`)**, `0%` flaky · **`0.86s` thread / `1.52s` elapsed** (~`145` dòng Gherkin).
<table class="compact-table" style="font-size: 14.5px; margin-top: 6px;">
  <thead>
    <tr>
      <th style="width: 34%;">Kịch bản</th>
      <th style="width: 26%;">Tags</th>
      <th style="width: 18%; text-align: center;">Thời gian</th>
      <th style="width: 22%; text-align: center;">Kết quả</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>products.feature</code> (K1)</td>
      <td><code>@k1 @smoke</code></td>
      <td style="text-align: center;">~180 ms</td>
      <td style="text-align: center; color: #15803d;"><b>PASSED</b></td>
    </tr>
    <tr>
      <td><code>products.feature</code> (K2)</td>
      <td><code>@k2 @data-driven</code></td>
      <td style="text-align: center;">~240 ms</td>
      <td style="text-align: center; color: #b91c1c;"><b>1P / 2F</b></td>
    </tr>
    <tr>
      <td><code>auth-cart-checkout</code> (K3)</td>
      <td><code>@k3 @e2e @security</code></td>
      <td style="text-align: center;">~435 ms</td>
      <td style="text-align: center; color: #15803d;"><b>2P / 0F</b></td>
    </tr>
  </tbody>
</table>

</div>
<div>

<div class="card-red" style="padding: 8px 12px; font-size: 15px; margin-bottom: 8px;">

<h3 style="font-size: 18px; margin-bottom: 4px;">Bằng Chứng Gốc Tại <code>server.js#L165-L171</code></h3>
<pre style="font-size: 13px; margin: 2px 0;">if (!row) return res.status(200).json({}); // B7
if (row.id % 2 === 0)
  row.price = row.price.toString();        // B3</pre>

</div>
<div class="card-blue" style="padding: 8px 12px; font-size: 15px;">

<h3 style="font-size: 18px; margin-bottom: 4px;">Pipeline CI (<code>karate-ci.yml</code>)</h3>

* **Dual-runtime:** Node.js 20 + Java 17 Temurin (cache <code>~/.m2</code>).
* **Healthcheck:** <code>curl</code> cổng <code>3000</code> (30s) tránh Race Condition.
* **Artifacts (<code>if: always()</code>):** <code>karate-test-reports</code> &amp; <code>backend.log</code>.

</div>

</div>
</div>

<div class="video-bar" style="font-size: 15px; margin-top: 8px; padding: 6px 12px;">
<b>Video Demo Karate (K1, K2, K3 — Kỳ):</b> <a href="https://youtu.be/0iHewjbZF3w">https://youtu.be/0iHewjbZF3w</a> · <code>Thời lượng: 27:11</code>
</div>

---

<!-- Slide 26: Karate 3 Real Failure Modes (Rubric T06) -->

# Phần III-2 — 3 Bẫy Kỹ Thuật Thực Tế (Failure Modes)

<div class="grid-3" style="gap: 14px; margin-top: 4px;">
<div class="card-red" style="padding: 10px 13px; font-size: 16px;">

### Bẫy 1: Lạm Dụng Optional Matcher `##`
* **Cơ chế:** `'#number'` bắt buộc có trường và đúng số; còn `'##number'` cho phép bằng `null` **hoặc biến mất hoàn toàn**.
* **Tình huống đánh lừa:** Viết `price: '##number'` $\rightarrow$ nếu Backend xóa `price` hoặc đổi thành `unit_price`, Karate vẫn **PASS 100%**!
* **Phòng tránh:** Mọi trường `required` trong OpenAPI chỉ dùng `#` đơn.

</div>
<div class="card-red" style="padding: 10px 13px; font-size: 16px;">

### Bẫy 2: Exact Array Match `== [...]` Gây Flaky
* **Cơ chế:** Toán tử `==` đòi hỏi trùng khớp tuyệt đối cả số lượng lẫn thứ tự phần tử.
* **Tình huống đánh lừa:** Khi dùng chung SQLite hoặc có ca ghi dữ liệu mới vào DB, bài test chạy sau dùng `match response == [...]` sẽ **FAIL giả (False Negative)** dù API đúng.
* **Phòng tránh:** Dùng `contains` / `contains deep` kết hợp `match each`.

</div>
<div class="card-red" style="padding: 10px 13px; font-size: 16px;">

### Bẫy 3: `assert ==` Tự Ép Kiểu JavaScript
* **Cơ chế:** Từ khóa `assert` chạy trên JS Engine với toán tử `==` lỏng (tự ép kiểu ngầm).
* **Tình huống trên Bug 1 (`id=2`):** Backend trả `"28000000"`. Viết `assert response.price == 28000000` sẽ trả `TRUE` (**PASS GIẢ**), bỏ lọt Bug 1!
* **Phòng tránh:** Luôn dùng **`match`** (`match response.price == '#number'`) kiểm tra chặt cả giá trị lẫn kiểu.

</div>
</div>

<div class="highlight-box" style="margin-top: 10px; font-size: 17px;">
<b>Tổng kết debug Karate:</b> Không có công cụ nào tự chống Pass giả; kiểm chứng 3 tầng (Status $\rightarrow$ Structure $\rightarrow$ Strict Match) kèm Wire Logs mới bảo vệ độ tin cậy kịch bản.
</div>

---

<!-- Slide 27: Karate Evaluation & Tool Handoff Boundaries -->

# Phần III-2 — Đánh Giá Karate & Ranh Giới Chuyển Giao Công Cụ

<div style="display: grid; grid-template-columns: 0.94fr 1.06fr; gap: 16px; align-items: start;">
<div>

<div class="card-green" style="padding: 9px 13px; font-size: 16px; margin-bottom: 10px;">

### Lợi Thế Cốt Lõi Trên EShop
* **Zero Boilerplate:** Chỉ ~**145** dòng Gherkin cho toàn bộ K1–K3; `11` dòng K2 đã bắt gọn 2 bug SUT.
* Fuzzy Matchers + HTML Wire Logs chỉ chính xác `$.price | not a number (STRING:STRING)`.
* Sẵn Auto-Discovery (`EshopTest.java`) để nạp trực tiếp các feature do AI Agent sinh (`generated/`).

</div>
<div class="card" style="padding: 9px 13px; font-size: 16px;">

### Đánh Đổi & Hạn Chế
* Yêu cầu **Dual-runtime CI** (cài thêm **JDK 17 + Maven** trên dự án JS/Node.js; JVM khởi động ~2–3s).
* Không đặt breakpoint dòng Gherkin bằng IDE Debugger Java chuẩn; phải đọc qua HTTP Wire Logs.
* Logic thuật toán phức tạp (như tự ký JWT) viết trong `.feature` kém trực quan hơn JS/Java thuần.

</div>

</div>
<div>

### Bài Toán Karate Không Tối Ưu & Hướng Chuyển Giao
<table class="compact-table" style="font-size: 16px;">
  <thead>
    <tr>
      <th style="width: 30%;">Bài toán</th>
      <th style="width: 38%;">Vì sao Karate hạn chế</th>
      <th style="width: 32%;">Công cụ đảm nhận</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Contract Testing (CDCT)</b></td>
      <td>Không sinh file Pact từ code <code>EShopMobile</code> và không có Broker/<code>can-i-deploy</code>.</td>
      <td><b>Pact JS</b> (<code>C1–C3</code>)</td>
    </tr>
    <tr>
      <td><b>Thăm dò Ad-hoc nhanh</b></td>
      <td>Cần khởi tạo Maven project; không có GUI thử từng request &amp; lưu Saved Examples như Postman.</td>
      <td><b>Postman GUI</b> (<code>P1–P2</code>)</td>
    </tr>
    <tr>
      <td><b>Chịu tải cao &amp; UI đa nền tảng</b></td>
      <td>Mỗi virtual user tốn ngữ cảnh GraalJS; không kiểm thử được UI React Native (<code>frontend-mobile</code>).</td>
      <td><b>JMeter / k6</b> (Tải) &amp; <b>Playwright / Appium</b> (UI)</td>
    </tr>
  </tbody>
</table>

</div>
</div>

---

<!-- Slide 28: Pact JS (CDCT) Essence & Testing Positioning -->

# Phần III-3 — Pact JS (CDCT): Bản Chất & Vị Trí Kiểm Thử

<div style="display: grid; grid-template-columns: 0.92fr 1.08fr; gap: 16px; align-items: start;">
<div class="card" style="padding: 9px 13px; font-size: 16.5px;">

### Kiến Trúc <code>@pact-foundation/pact</code> (<code>v13.2.0</code>)
* Hỗ trợ **Pact Spec v3.0.0**, bọc lõi **Pact Rust Core FFI** (<code>ffi 0.4.22</code>, <code>models 1.2.3</code>) thuần Node.js.
* **Giải quyết 3 bài toán trên EShop:**
  1. Chặn **"Ảo giác xanh" `200 OK`** khi đổi <code>price</code> $\rightarrow$ <code>unit_price</code> hoặc <code>'30.000.000 ₫'</code>.
  2. Thay thế kiểm thử E2E nặng nề khi kiểm tra tương thích payload.
  3. Xóa mã thừa an toàn (*Safe Dead Code Removal*).

</div>
<div>

### Định Vị Trong Chiến Lược Kiểm Thử
<table class="compact-table" style="font-size: 15px;">
  <thead>
    <tr>
      <th style="width: 24%;">Khía cạnh</th>
      <th style="width: 38%;">Pact JS (CDCT)</th>
      <th style="width: 38%;">Karate / Postman &amp; OpenAPI</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Ai định nghĩa?</b></td>
      <td><b>Consumer</b> (<code>EShopMobile</code>) ký từ code client thật.</td>
      <td>QA viết từ SRS hoặc Provider xuất OpenAPI.</td>
    </tr>
    <tr>
      <td><b>Độc lập chạy</b></td>
      <td><b>Có:</b> Consumer dùng Mock; Provider verify không cần Mobile.</td>
      <td>Bắt buộc Backend SUT thật (+ DB) đang chạy.</td>
    </tr>
    <tr>
      <td><b>Trọng tâm</b></td>
      <td>Tên trường, kiểu dữ liệu, header tối thiểu client cần.</td>
      <td>Công thức nghiệp vụ, E2E stateful, RBAC, SQLi.</td>
    </tr>
    <tr>
      <td><b>Thêm trường mới</b></td>
      <td><b>PASS an toàn</b> (bỏ qua trường chưa đăng ký theo Postel).</td>
      <td>Dễ fail nếu dùng exact match hoặc <code>additionalProperties: false</code>.</td>
    </tr>
  </tbody>
</table>

</div>
</div>

<div class="highlight-box" style="margin-top: 10px; font-size: 17px;">
<b>Vị trí Contract Layer:</b> Chạy ở tốc độ mili-giây (~1 giây như Unit Test) nhưng bảo vệ trực tiếp ranh giới tương thích <code>EShopMobile</code> – <code>EShopBackend</code>.
</div>

---

<!-- Slide 29: Pact C1 Consumer Contract Test & JSON Anatomy -->

# Phần III-3 — Kịch Bản `C1`: Consumer Test & Tệp Hợp Đồng JSON

<div class="grid-2" style="gap: 14px;">
<div class="card-blue" style="padding: 8px 12px; font-size: 15.5px;">

<h3 style="font-size: 18px; margin-bottom: 4px;"><code>product.consumer.test.js</code> (<code>PactV3</code> + <code>ProductClient</code>)</h3>

* Bắt buộc gọi qua <code>ProductClient</code> (<code>product-client.js</code>), không gọi <code>axios</code> thô rời rạc:
<pre style="font-size: 12.8px; line-height: 1.2;">provider
  .given('product with ID 1 exists')
  .uponReceiving('a request for product with ID 1')
  .withRequest({ method: 'GET', path: '/api/products/1' })
  .willRespondWith({
    status: 200,
    body: {
      id: integer(1), name: string('iPhone 15 Pro Max'),
      price: integer(30000000), category_id: integer(1)
    }
  });
return provider.executeTest(async (mock) =&gt; {
  const prod = await new ProductClient(mock.url).getProductById(1);
  expect(prod.price).to.be.a('number').and.equal(30000000);
});</pre>

</div>
<div class="card" style="padding: 8px 12px; font-size: 15.5px;">

<h3 style="font-size: 18px; margin-bottom: 4px;">Hợp Đồng <code>EShopMobile-EShopBackend.json</code></h3>

* Sinh bởi <code>npm run test:consumer</code> (<code>1 passing, 1 interaction</code>):
<pre style="font-size: 12.8px; line-height: 1.2;">{
  "consumer": { "name": "EShopMobile" },
  "provider": { "name": "EShopBackend" },
  "interactions": [{
    "providerStates": [{ "name": "product with ID 1 exists" }],
    "request": { "method": "GET", "path": "/api/products/1" },
    "response": { "status": 200, "body": { "price": 30000000, ... },
      "matchingRules": { "body": {
        "$.price": { "matchers": [{ "match": "integer" }] },
        "$.name":  { "matchers": [{ "match": "type" }] }
      }}}
  }]
}</pre>

</div>
</div>

<div class="video-bar">
<b>Video Demo Pact C1 (Setup &amp; Consumer Contract — Nguyễn Hoàng Anh Tú):</b> <a href="https://youtu.be/N8W0amspmJY">https://youtu.be/N8W0amspmJY</a> · <code>Mốc C1–C2: 03:37–09:00</code>
</div>

---

<!-- Slide 30: Pact C2 Provider Verification & Postel Safe Evolution -->

# Phần III-3 — Kịch Bản `C2`: Provider Verification & Nguyên Lý Postel

<div class="card-blue" style="padding: 8px 13px; font-size: 16px; margin-bottom: 8px;">

<h3 style="font-size: 18.5px; margin-bottom: 4px;">Quy Trình Đối Soát 3 Lớp Trên SUT Thật (<code>verify.js</code> — Cổng <code>:3000</code>)</h3>

* Chạy <code>npm run test:provider</code>: tự kiểm tra/khởi chạy <code>server.js</code>, kích hoạt <code>stateHandlers['product with ID 1 exists']</code>, replay <code>GET /api/products/1</code> và kiểm tra: <b>(1) Status <code>200</code></b> &#8594; <b>(2) <code>Content-Type</code></b> &#8594; <b>(3) Body &amp; <code>matchingRules</code></b>. Kết quả: <b><code>1 interaction, 0 failures</code> (PASS)</b>.

</div>

<div class="grid-2" style="gap: 14px;">
<div class="card-red" style="padding: 8px 12px; font-size: 15.5px;">

<h3 style="font-size: 18px; margin-bottom: 4px;">Nhóm Breaking Change (Chặn Ngay)</h3>

* Đổi tên hoặc xóa trường Consumer đang đọc (<code>price</code> &#8594; <code>unit_price</code>).
* Đổi kiểu dữ liệu bắt buộc (<code>integer</code> &#8594; <code>'30.000.000 ₫'</code>).
* Đổi HTTP status (<code>200</code> &#8594; <code>204 / 404</code>) hoặc thêm tham số bắt buộc.

</div>
<div class="card-green" style="padding: 8px 12px; font-size: 15.5px;">

<h3 style="font-size: 18px; margin-bottom: 4px;">Tiến Hóa An Toàn (Postel's Law)</h3>

* **Thêm trường mới:** Backend thêm <code>brand: "Apple"</code> chưa ký trong Pact &#8594; Verifier bỏ qua, vẫn <b>PASS</b>.
* **Safe Dead Code Removal:** Backend kiểm tra hợp đồng — trường nào không có Consumer đăng ký đều có thể xóa an toàn.

</div>
</div>

<div class="video-bar">
<b>Video Demo Pact C2 (Provider Verification trên SUT thật — Nguyễn Hoàng Anh Tú):</b> <a href="https://youtu.be/N8W0amspmJY">https://youtu.be/N8W0amspmJY</a> · <code>Mốc C1–C2: 03:37–09:00</code>
</div>

---

<!-- Slide 31: Pact C3 Deployment Gate & 2 Experimental Methods -->

# Phần III-3 — Kịch Bản `C3`: Deployment Gate & 2 Phương Pháp

<div style="text-align: center; margin: 2px 0 8px 0;">
  <img src="images/pact-deployment-gate.svg" height="145" class="center-img" style="display: block; margin: 0 auto; max-width: 96%; object-fit: contain;" alt="Quy trình Pact Deployment Gate trong CI/CD" />
</div>

<div class="grid-2" style="gap: 14px;">
<div class="card" style="padding: 8px 12px; font-size: 15.5px;">

<h3 style="font-size: 18px; margin-bottom: 4px;">Phương Pháp 1: Bằng Chứng SUT Thật (Cổng <code>:3000</code>)</h3>

* Chạy trực tiếp trên <code>server.js</code> + SQLite via <code>live-demo-c3.js</code> (<code>npm run test:c3:live</code>) hoặc lệnh tiêm lẻ:
  * <code>npm run demo:mutate:rename</code> (<code>price</code> &#8594; <code>unit_price</code>)
  * <code>npm run demo:mutate:type</code> (<code>price: '30.000.000 ₫'</code>)
  * <code>npm run demo:restore</code> (hoàn nguyên sạch mã nguồn).

</div>
<div class="card-blue" style="padding: 8px 12px; font-size: 15.5px;">

<h3 style="font-size: 18px; margin-bottom: 4px;">Phương Pháp 2: Điều Phối CI/CD (Cổng <code>:3005</code>)</h3>

* Bộ điều phối khép kín <code>pact-c3-runner.js</code> qua một lệnh duy nhất <code>npm run test:c3</code>.
* Chu trình <b>3 pha (5 kiểm chứng)</b> trong RAM: Baseline &#8594; Tiêm lỗi (Rename, Type, Non-breaking) &#8594; Rollback hoàn nguyên.
* Không đụng chạm SQLite thật, đạt <b>0% flaky</b> cho CI/CD.

</div>
</div>

<div class="highlight-box" style="font-size: 16px; margin-top: 8px; padding: 7px 14px;">
<b>Mở rộng chuẩn công nghiệp:</b> Khi tách nhiều repo, Consumer publish hợp đồng lên <b>Pact Broker / PactFlow</b>; trước khi deploy, CI chạy <code>pact-broker can-i-deploy</code> đối soát ma trận phiên bản (Dev &#8594; Staging &#8594; Production).
</div>

---

<!-- Slide 32: Pact C3 Runner Architecture (Port 3005) -->

# Phần III-3 — Kiến Trúc Bộ Điều Phối CI/CD (`pact-c3-runner.js`)

<div style="text-align: center; margin: 2px 0 6px 0;">
  <img src="images/pact-c3-runner-architecture.svg" height="335" class="center-img" style="display: block; margin: 0 auto; max-width: 96%; object-fit: contain;" alt="Kiến trúc bộ điều phối CI/CD Runner và Stub Provider cổng 3005" />
</div>

<div class="grid-2" style="gap: 14px; margin-top: 4px;">
<div class="card" style="padding: 8px 12px; font-size: 15.5px;">

<h3 style="font-size: 18px; margin-bottom: 3px;">Stub Provider Có Trạng Thái (Cổng <code>:3005</code>)</h3>
Điều khiển 4 chế độ động qua biến <code>currentMode</code> (<code>BASELINE</code>, <code>MUTATION_RENAME</code>, <code>MUTATION_TYPE</code>, <code>MUTATION_NON_BREAKING</code>), cô lập hoàn toàn khỏi SQLite thật.

</div>
<div class="card-blue" style="padding: 8px 12px; font-size: 15.5px;">

<h3 style="font-size: 18px; margin-bottom: 3px;">Kiểm Chứng Độ Nhạy Gate (Testing the Gate)</h3>
Bảo đảm Verification Gate bắt đúng lỗi phá vỡ hợp đồng (<code>Exit Code != 0</code>), cho qua thay đổi an toàn (Postel) và phục hồi sạch trong một lệnh <code>npm run test:c3</code>.

</div>
</div>

---

<!-- Slide 33: Pact C3 5-Phase Results Matrix & JSONPath Logs -->

# Phần III-3 — Ma Trận Kết Quả 5 Pha `C3` & Chẩn Đoán JSONPath

<table class="compact-table" style="font-size: 15px; margin-top: 4px;">
  <thead>
    <tr>
      <th style="width: 9%; text-align: center;">Pha</th>
      <th style="width: 31%;">Kịch bản kiểm chứng (<code>:3005</code> &amp; <code>:3000</code>)</th>
      <th style="width: 15%; text-align: center;">Kỳ vọng</th>
      <th style="width: 14%; text-align: center;">Thực tế</th>
      <th style="width: 31%;">Phán quyết &amp; Nguyên nhân</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td style="text-align: center;"><b>1</b></td>
      <td>Baseline Verification (<code>price: 30000000</code>)</td>
      <td style="text-align: center;"><code>PASS</code></td>
      <td style="text-align: center; color: #15803d;"><b>PASS</b></td>
      <td>ĐẠT — Hợp đồng toàn vẹn (<code>1 interaction, 0 failures</code>)</td>
    </tr>
    <tr>
      <td style="text-align: center;"><b>2A</b></td>
      <td>Rename <code>price</code> &#8594; <code>unit_price</code> (HTTP <code>200</code>)</td>
      <td style="text-align: center;"><code>BLOCK</code></td>
      <td style="text-align: center; color: #b91c1c;"><b>BLOCKED</b></td>
      <td>ĐẠT — Chặn đứng thiếu khóa <code>price</code></td>
    </tr>
    <tr>
      <td style="text-align: center;"><b>2B</b></td>
      <td>Type Integer &#8594; <code>'30.000.000 ₫'</code> (HTTP <code>200</code>)</td>
      <td style="text-align: center;"><code>BLOCK</code></td>
      <td style="text-align: center; color: #b91c1c;"><b>BLOCKED</b></td>
      <td>ĐẠT — Chặn đúng sai kiểu dữ liệu</td>
    </tr>
    <tr>
      <td style="text-align: center;"><b>2C</b></td>
      <td>Thêm trường mới <code>brand: "Apple"</code></td>
      <td style="text-align: center;"><code>PASS</code></td>
      <td style="text-align: center; color: #15803d;"><b>PASS</b></td>
      <td>ĐẠT — Tiến hóa an toàn theo nguyên lý Postel</td>
    </tr>
    <tr>
      <td style="text-align: center;"><b>3</b></td>
      <td>Rollback &amp; Re-verify (hoàn nguyên mã nguồn)</td>
      <td style="text-align: center;"><code>PASS</code></td>
      <td style="text-align: center; color: #15803d;"><b>PASS</b></td>
      <td>ĐẠT — Hệ thống phục hồi xanh sạch</td>
    </tr>
  </tbody>
</table>

<div class="card-red" style="padding: 7px 12px; font-size: 14.5px; margin-top: 8px;">

<h3 style="font-size: 17px; margin-bottom: 3px;">Chẩn Đoán JSONPath Tránh Bẫy "Đúng Kết Quả Nhưng Sai Lý Do"</h3>
<pre style="font-size: 12.8px; margin: 2px 0;">Pha 2A: $ -&gt; Actual map is missing the following keys: price       [ERROR] Verification unsuccessful
Pha 2B: $.price -&gt; Expected '30.000.000 ₫' (String) to be an integer number</pre>
Runner bắt buộc đối soát chuỗi lỗi (<code>missing keys: price</code> / <code>integer</code>), không chỉ dựa vào <code>exitCode != 0</code>.

</div>

<div class="video-bar">
<b>Video Demo Pact C3 (Breaking Change &amp; Runner — Nguyễn Quốc Kỳ):</b> <a href="https://youtu.be/Xf-Gqfu5QJw">https://youtu.be/Xf-Gqfu5QJw</a> · <code>Thời lượng: 26:43</code>
</div>

---

<!-- Slide 34: Pact JS 3 Real Failure Modes (Rubric T06) -->

# Phần III-3 — 3 Bẫy Kỹ Thuật Thực Tế (Failure Modes)

<div class="grid-3" style="gap: 14px; margin-top: 4px;">
<div class="card-red" style="padding: 10px 13px; font-size: 15.5px;">

### Bẫy 1: Pact Rust FFI Type Coercion Trap
* **Cơ chế:** Lõi Pact Rust (`0.4.22`) tự ép kiểu chuỗi **thuần chữ số** (như `"28000000"` ở ID 2 / Bug 1) sang `integer` và cho **PASS**!
* **Hậu quả:** Mobile JS cộng `"28000000" + 50000` bị nối chuỗi sai lệch.
* **Phòng tránh:** Kiểm tra `expect(price).to.be.a('number')`, dùng `'30.000.000 ₫'` test Gate và kết hợp `'#number'` của Karate.

</div>
<div class="card-red" style="padding: 10px 13px; font-size: 15.5px;">

### Bẫy 2: Hợp Đồng Thiếu Độ Phủ / Gọi HTTP Thô
* **Cơ chế:** Pact chỉ bảo vệ tương tác đã đăng ký; nếu Consumer test gọi `fetch` thô thay vì `ProductClient`, hợp đồng tách rời code thật.
* **Trên EShop:** C1 mới ký `GET /api/products/1` nên lỗi ở `id = 2` hoặc `/api/checkout` nằm ngoài vùng bảo vệ.
* **Phòng tránh:** Bắt buộc bọc qua `ProductClient`, mở rộng đủ interaction và tránh lạm dụng `like()`.

</div>
<div class="card-red" style="padding: 10px 13px; font-size: 15.5px;">

### Bẫy 3: "Đúng Kết Quả Sai Lý Do" &amp; Lệch State
* **Cơ chế:** Chỉ kiểm `exitCode != 0` dễ ngộ nhận lỗi kết nối (`EADDRINUSE`, server chưa bật) hoặc `stateHandlers` tạo dữ liệu giả lệch SQLite thật là bắt được Breaking Change.
* **Phòng tránh:** Kiểm tra đúng thông điệp JSONPath lỗi, dọn cổng (`npx kill-port 3005`), đồng bộ `stateHandlers` với `database.js`.

</div>
</div>

<div class="highlight-box" style="margin-top: 10px; font-size: 17px;">
<b>Bài học chuyên sâu:</b> Hiểu rõ giới hạn ép kiểu của Rust FFI và kiểm chứng đúng nguyên nhân lỗi là điều kiện để dùng Pact JS làm chốt chặn CI tin cậy.
</div>

---

<!-- Slide 35: Pact JS Evaluation & Tool Handoff Boundaries -->

# Phần III-3 — Đánh Giá Pact JS & Ranh Giới Chuyển Giao Công Cụ

<div style="display: grid; grid-template-columns: 0.94fr 1.06fr; gap: 16px; align-items: start;">
<div>

<div class="card-green" style="padding: 9px 13px; font-size: 16px; margin-bottom: 10px;">

### Lợi Thế Cốt Lõi Trên EShop
* Thuần Node.js, mã nguồn gọn (**57** dòng C1 + **31** dòng Client + **120** dòng C2), C3 cổng `3005` đạt **0% flaky**.
* Chặn chính xác Breaking Change dù HTTP trả `200 OK`; cho phép thêm trường (Postel) &amp; dọn *dead code* an toàn.

</div>
<div class="card" style="padding: 9px 13px; font-size: 16px;">

### Đánh Đổi & Hạn Chế
* Chỉ bảo vệ các tương tác mà Consumer đã viết hợp đồng (chưa phủ `id = 2`, Cart, Checkout).
* Tốn công duy trì `stateHandlers` khớp cấu trúc SQLite; mở rộng nhiều team cần Pact Broker / PactFlow.

</div>

</div>
<div>

### Bài Toán Pact JS Không Làm & Hướng Chuyển Giao
<table class="compact-table" style="font-size: 15.5px;">
  <thead>
    <tr>
      <th style="width: 30%;">Bài toán</th>
      <th style="width: 38%;">Vì sao Pact JS không đảm nhận</th>
      <th style="width: 32%;">Công cụ đảm nhận</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Logic tính toán &amp; Bảo mật</b></td>
      <td>Không phát hiện lỗi giảm giá âm (<code>B4</code>: vẫn là <code>integer</code>), leo quyền RBAC (<code>B5</code>) hay SQLi (<code>B17</code>).</td>
      <td><b>Postman &amp; Karate</b></td>
    </tr>
    <tr>
      <td><b>Luồng E2E Stateful 7 bước</b></td>
      <td>Mỗi interaction độc lập qua <code>providerStates</code>, không nối token động qua giỏ hàng $\rightarrow$ đơn hàng.</td>
      <td><b>Karate Framework</b> (<code>K3</code>)</td>
    </tr>
    <tr>
      <td><b>API công khai &amp; Chịu tải</b></td>
      <td>Không thể sửa code Consumer bên thứ 3; không dùng để đo Throughput / Latency tải lớn.</td>
      <td><b>Schemathesis</b> (OpenAPI) &amp; <b>JMeter / k6</b></td>
    </tr>
  </tbody>
</table>

</div>
</div>

---

<!-- Slide 36: Part III Summary - 8-Criteria Comparison Matrix -->

# Phần III Tổng Kết — Ma Trận So Sánh 8 Tiêu Chí 3 Công Cụ

<table class="compact-table" style="font-size: 14.8px; margin-top: 2px;">
  <thead>
    <tr>
      <th style="width: 19%;">Tiêu chí đánh giá</th>
      <th style="width: 27%;">Postman &amp; Newman CLI</th>
      <th style="width: 27%;">Karate Framework</th>
      <th style="width: 27%;">Pact JS (CDCT)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>1. Mục tiêu cốt lõi</b></td>
      <td>Khảo sát API, chức năng, schema &amp; bảo mật diện rộng</td>
      <td>Tự động hóa hồi quy, đặc tả &amp; luồng E2E stateful</td>
      <td>Kiểm thử hợp đồng giao tiếp độc lập Consumer–Provider</td>
    </tr>
    <tr>
      <td><b>2. Cú pháp / Format</b></td>
      <td>JavaScript (GUI + Script Sandbox)</td>
      <td>Gherkin BDD DSL (<code>.feature</code>)</td>
      <td>JavaScript / TypeScript (Mocha + Chai)</td>
    </tr>
    <tr>
      <td><b>3. Cơ chế Assertions</b></td>
      <td>Chai.js BDD (<code>pm.test</code>) + JSON Schema <code>ajv</code></td>
      <td>Native Fuzzy Matchers (<code>match each</code>, <code>#number</code>)</td>
      <td>Pact Matchers (<code>integer()</code>, <code>string()</code>, <code>like()</code>)</td>
    </tr>
    <tr>
      <td><b>4. Data-Driven / State</b></td>
      <td>File CSV/JSON qua Runner &amp; Newman (<code>-d</code>)</td>
      <td>Bảng <code>Examples</code> hoặc <code>read('*.csv')</code></td>
      <td>Khởi tạo tiền điều kiện qua <code>providerStates</code></td>
    </tr>
    <tr>
      <td><b>5. Bắt API Drift</b></td>
      <td>Kém (cần SUT online &amp; sửa schema tay)</td>
      <td>Khá nếu schema chặt, nhưng vẫn cần SUT thật</td>
      <td><b>Tuyệt vời</b> (bắt trực tiếp từ hợp đồng Consumer ký)</td>
    </tr>
    <tr>
      <td><b>6. Tích hợp CI/CD</b></td>
      <td><code>postman-ci.yml</code> (Newman + <code>htmlextra</code>)</td>
      <td><code>karate-ci.yml</code> (Maven + Healthcheck Polling)</td>
      <td>Exit Code Gate (<code>verify.js</code> / Broker <code>can-i-deploy</code>)</td>
    </tr>
    <tr>
      <td><b>7. Độ khó cài đặt</b></td>
      <td>Cực thấp (Desktop / npm <code>newman</code>)</td>
      <td>Trung bình (cần thêm JDK 17 + Maven)</td>
      <td>Trung bình–cao (cần tư duy CDCT &amp; <code>stateHandlers</code>)</td>
    </tr>
    <tr>
      <td><b>8. Tài nguyên</b></td>
      <td>Nhẹ khi chạy Newman, nặng khi mở GUI</td>
      <td>Nhẹ headless, tốn ~2–3s khởi động JVM</td>
      <td>Cực nhẹ (Mock Server &amp; lõi Rust FFI)</td>
    </tr>
  </tbody>
</table>

<div class="highlight-box" style="font-size: 16.5px; margin-top: 8px; padding: 7px 14px;">
<b>Hiệp đồng 3 lớp trên EShop:</b> Postman quét rộng tìm <code>42</code> bugs &#8594; Karate tự động hóa K1–K3 trên Git &#8594; Pact JS chặn Breaking Change tại ranh giới Mobile–Backend.
</div>

---

<!-- Slide 37: Part IV - From Zero-shot Prompting to Agentic Workflow -->

# Phần IV — Từ Prompting Đến Agentic Workflow (`api-test-design`)

<div class="grid-2" style="gap: 16px; margin-top: 6px;">
<div class="card-red" style="padding: 11px 15px; font-size: 17px;">

### Giới Hạn Của Zero-Shot Prompting Thuần Túy
* **Ảo giác nghiệp vụ (*Hallucination*):** AI tự bịa endpoint, đoán tên tham số và thông điệp lỗi không tồn tại.
* **Xanh giả (*False Positive*):** Nếu cho AI đọc mã nguồn Backend hiện tại (<code>server.js</code>), AI có xu hướng viết assertion **nắn theo bug đang có** để test luôn xanh!
* **Mất kiểm soát:** Không có bảng truy vết (*Traceability*), dễ bỏ sót kiểm tra đầu vào hoặc làm bẩn CSDL SQLite khi chạy lặp lại.

</div>
<div class="card-blue" style="padding: 11px 15px; font-size: 17px;">

### Giải Pháp: Agentic Workflow Với Skill Chuyên Biệt
* **Chuẩn hóa qua <code>SKILL.md</code> (<code>api-test-design</code>):** Ép Agent tuân thủ trình tự pha, nguyên tắc thiết kế Karate và kiểm tra chéo bằng script Python.
* **Kỳ vọng độc lập mã nguồn:** Agent chỉ được đọc <code>srs.md</code>, <code>openapi.yaml</code> và <code>sample-data.md</code> — **tuyệt đối cấm đọc code Backend**.
* **Human-in-the-Loop:** Con người kiểm soát mọi điểm chuyển pha quan trọng trước khi sinh mã và trước khi thực thi.

</div>
</div>

<div class="highlight-box" style="margin-top: 12px; font-size: 17.5px;">
<b>Mục tiêu cốt lõi:</b> Dùng AI tăng tốc phát hiện lỗi thật của SUT dựa trên đặc tả SRS/OpenAPI — không bao giờ hợp thức hóa sai lệch của mã nguồn hiện tại.
</div>

---

<!-- Slide 38: Part IV - api-test-design Skill Architecture & 2 Stop Gates -->

# Phần IV — Kiến Trúc Skill `api-test-design` & 2 Stop Gates

<div style="text-align: center; margin: 2px 0 8px 0;">
  <img src="images/ai-agent-workflow.svg" height="160" class="center-img" style="display: block; margin: 0 auto; max-width: 100%; object-fit: contain;" alt="Quy trình 3 pha và 2 điểm dừng kiểm soát của Skill api-test-design" />
</div>

<div class="grid-2" style="gap: 14px;">
<div class="card" style="padding: 8px 12px; font-size: 15.5px;">

<h3 style="font-size: 18px; margin-bottom: 4px;">Vai Trò Các Script Kiểm Soát Trong Skill</h3>

* **Pha 0 (<code>doctor.py</code>):** Kiểm tra Python 3.9+, Java 17, Karate JAR, Node.js và tính toàn vẹn thư mục <code>inputs/</code>.
* **Pha B (<code>check_coverage.py</code>):** Kiểm tra cú pháp Karate, quy ước nội suy <code>'#(var)'</code> và khớp 1–1 từng ID <code>@CPxx</code> trong matrix.
* **Pha C (<code>run_karate.py</code>):** Chạy test, xuất <code>summary.md</code> và phân loại gốc lỗi (<code>HT?</code> hệ thống, <code>KY?</code> kỳ vọng, <code>MT?</code> môi trường).

</div>
<div class="card-red" style="padding: 8px 12px; font-size: 15.5px;">

<h3 style="font-size: 18px; margin-bottom: 4px;">Quyền Kiểm Soát Của Kỹ Sư QA Tại 2 Gateways</h3>

* **Tại Stop Gate 1 (Duyệt <code>test-matrix.md</code>):** Agent chỉ được sinh code cho các ca đánh dấu <code>Y</code> (Duyệt) hoặc <code>S</code> (QA đã siết kỳ vọng); mọi ca <code>N</code> bị loại hoàn toàn.
* **Tại Stop Gate 2 (Trước thực thi):** Bắt buộc reset SUT về seed DB chuẩn và chờ lệnh <code>"Chạy"</code> từ con người mới kích hoạt <code>run_karate.py</code>.

</div>
</div>

---

<!-- Slide 39: AI Agent Run 01 Experiment & Test Engineering Techniques -->

# Phần IV — Thực Nghiệm Run 01 (`FR-09`) & Kỹ Thuật Sinh Test

<div style="display: grid; grid-template-columns: 0.96fr 1.04fr; gap: 14px; align-items: start;">
<div>

<h3 style="font-size: 18px; margin-bottom: 4px;">Thông Số Thực Nghiệm (<code>result.md</code> &amp; <code>run-01-fr09-coupon/</code>)</h3>
<table class="compact-table" style="font-size: 14.8px;">
  <tbody>
    <tr>
      <td style="width: 34%;"><b>Phạm vi (5 API)</b></td>
      <td><code>/api/apply-coupon</code>, <code>/api/coupon-usage</code>, <code>/api/coupons</code>, <code>/api/admin/coupons</code>, <code>DELETE .../admin/coupons/{id}</code></td>
    </tr>
    <tr>
      <td><b>Quy tắc bóc tách</b></td>
      <td><b>29 atomic rules</b> (<code>R01–R13d</code>) từ SRS FR-09, FR-12 &amp; OpenAPI</td>
    </tr>
    <tr>
      <td><b>Phê duyệt Matrix</b></td>
      <td><b>28 ca</b>: <b>20</b> <code>Y</code> · <b>7</b> <code>S</code> · <b>1</b> <code>N</code> (<code>CP16</code>) + <b>1</b> bổ sung (<code>CP28</code>)</td>
    </tr>
    <tr>
      <td><b>Kiểm tra tĩnh</b></td>
      <td><code>check_coverage.py</code>: <b>0 lỗi, 0 cảnh báo</b>; xong trong <b>&lt; 10 phút</b></td>
    </tr>
    <tr>
      <td><b>Bản đối chứng nền</b></td>
      <td><code>summary.md</code> (2 API đầu): <b>19 ca</b> (<code>13 Passed / 6 Failed</code>)</td>
    </tr>
  </tbody>
</table>

</div>
<div class="grid-2" style="gap: 10px;">
<div class="card-blue" style="padding: 8px 11px; font-size: 15px;">

<h3 style="font-size: 17px; margin-bottom: 3px;">1. Single Fault Isolation</h3>
Test <code>total_amount</code> âm (<code>CP12</code>): tự tạo mã tạm có <code>min_order_amount = -1.000.000</code> rồi dọn để không dính bẫy Pass giả do chưa đạt ngưỡng.

</div>
<div class="card-green" style="padding: 8px 11px; font-size: 15px;">

<h3 style="font-size: 17px; margin-bottom: 3px;">2. Cách Ly Tài Khoản Mẫu</h3>
Tuyệt đối không dùng <code>test@eshop.com</code> cho ca ghi lượt dùng; gọi <code>create-user.feature</code> sinh <code>tmp_user_&lt;ts&gt;</code>.

</div>
<div class="card" style="padding: 8px 11px; font-size: 15px;">

<h3 style="font-size: 17px; margin-bottom: 3px;">3. Chuẩn Nội Suy <code>'#(var)'</code></h3>
Toàn bộ biến trong JSON body bọc nghiêm ngặt: <code>{ code: '#(tmpCode)', user_id: '#(u.id)' }</code>.

</div>
<div class="card" style="padding: 8px 11px; font-size: 15px;">

<h3 style="font-size: 17px; margin-bottom: 3px;">4. Safe Cleanup Trước Assert</h3>
Lưu <code>delStatus = responseStatus</code>, chạy lệnh xóa dọn rác DB rồi mới kiểm tra assertion tránh kẹt rác.

</div>
</div>
</div>

---

<!-- Slide 40: AI Agent Run 01 Results & Comprehensive RBAC Gap -->

# Phần IV — Kết Quả Run 01 (`17 Xanh · 10 Đỏ`) & Lỗ Hổng RBAC

<div class="grid-2" style="gap: 16px; margin-top: 4px;">
<div>

<div class="card" style="padding: 9px 13px; font-size: 16px; margin-bottom: 10px;">

<h3 style="font-size: 18.5px; margin-bottom: 4px;">Thống Kê Thực Thi Trên SUT Thật (<code>result.md</code>)</h3>

* **Agent &amp; Runtime:** <code>Antigravity (Claude 3.7 Sonnet)</code> · <code>Karate 1.5.2</code>.
* **Tổng số ca thực thi:** <b>27 kịch bản</b> (bỏ qua <code>@slow</code>, loại <code>CP16</code>).
* **Kết quả:** <b style="color: #15803d;">17 Xanh (Passed)</b> · <b style="color: #b91c1c;">10 Đỏ (Failed)</b> trong <b>3.24 giây</b>.
* **Độ chính xác AI:** <b>10/10</b> ca đỏ là lỗi thật của SUT (<code>HT?</code>), <b>0 ca sai script (<code>0 KY?</code>)</b>.

</div>
<div class="card-blue" style="padding: 9px 13px; font-size: 16px;">

<h3 style="font-size: 18.5px; margin-bottom: 4px;">Hiện Tượng "HTTP 200 Che Giấu Lỗi"</h3>

* Tương tự Postman, <b>7/10</b> ca đỏ của Run 01 vẫn nhận phản hồi <b>HTTP <code>200 OK</code></b> từ Backend — chỉ kiểm status code sẽ bỏ lọt hoàn toàn.

</div>

</div>
<div class="card-red" style="padding: 10px 14px; font-size: 16px;">

<h3 style="font-size: 19px; margin-bottom: 6px;">Phát Hiện Nghiêm Trọng: Lỗ Hổng RBAC Toàn Diện</h3>

* Toàn bộ 3 endpoint quản trị Coupon đều thiếu middleware kiểm tra vai trò (<code>authorizeAdmin</code>), chỉ kiểm tra đăng nhập (<code>authenticateToken</code>):
  1. **<code>CP19</code> — Xem danh sách mã (<code>GET /api/coupons</code>):** Dùng <code>userToken</code> thường trả về <code>200 OK</code> thay vì <code>403</code>.
  2. **<code>CP22</code> — Tạo mã mới (<code>POST /api/admin/coupons</code>):** User thường tạo thành công coupon <code>id: 7</code> vào SQLite (<code>200 OK</code>).
  3. **<code>CP26</code> — Xóa mã giảm giá (<code>DELETE /api/admin/coupons/{id}</code>):** User thường xóa thành công coupon của hệ thống (<code>200 OK</code>).

</div>
</div>

---

<!-- Slide 41: 4 Representative Defects Exposed by AI Agent -->

# Phần IV — 4 Lỗi Tiêu Biểu Do AI Vạch Trần (`CP01, CP03, CP07, CP22`)

<div class="grid-2" style="gap: 10px;">
<div class="card-red" style="padding: 7px 11px; font-size: 15px; line-height: 1.24;">

<h3 style="font-size: 17.5px; margin-bottom: 3px;">CP01 — Tính Giảm Giá Phần Trăm Âm (High)</h3>

* **API:** <code>POST /api/apply-coupon</code> (<code>SAVE10</code>, đơn <code>500.000 ₫</code> · trả <code>200 OK</code>).
* **Sai lệch:** Trả <code>discount_amount: -4500000</code>, <code>final_amount: 5000000</code> (trùng lỗi <code>B4</code> Postman).

</div>
<div class="card-red" style="padding: 7px 11px; font-size: 15px; line-height: 1.24;">

<h3 style="font-size: 17.5px; margin-bottom: 3px;">CP03 — Sai Lệch Giá Trị Biên Off-by-One (Med)</h3>

* **API:** <code>POST /api/apply-coupon</code> (đơn đúng bằng ngưỡng <code>300.000 ₫</code> · trả <code>400</code>).
* **Sai lệch:** SRS C3 quy định <code>&gt;=</code>, nhưng Backend dùng <code>&gt;</code> khiến đơn <code>300k</code> bị từ chối.

</div>
<div class="card-red" style="padding: 7px 11px; font-size: 15px; line-height: 1.24;">

<h3 style="font-size: 17.5px; margin-bottom: 3px;">CP07 — Bỏ Qua Xác Thực SRS C4 (High)</h3>

* **API:** <code>POST /api/apply-coupon</code> (không gửi JWT · trả <code>200 OK</code> thay vì <code>401</code>).
* **Nguyên nhân:** Xung đột tài liệu — Backend làm theo OpenAPI (<code>security: []</code>), quên ràng buộc SRS C4.

</div>
<div class="card-red" style="padding: 7px 11px; font-size: 15px; line-height: 1.24;">

<h3 style="font-size: 17.5px; margin-bottom: 3px;">CP22 — Leo Quyền Tạo Coupon Admin (High)</h3>

* **API:** <code>POST /api/admin/coupons</code> với <code>userToken</code> thường · trả <code>200 OK</code>.
* **Sai lệch:** Vi phạm FR-12 (kỳ vọng <code>403 Forbidden</code>); server tạo thành công <code>id: 7</code> trong SQLite.

</div>
</div>

<div class="video-bar" style="font-size: 15.5px; margin-top: 8px; padding: 6px 13px;">
<b>Video Demo AI Agent Workflow (AI1 — Hà Quốc Kiên &amp; Nguyễn Quốc Kỳ):</b> <a href="https://youtu.be/5jzEt7bDcv4">https://youtu.be/5jzEt7bDcv4</a> · <code>Thời lượng: 14:55</code>
</div>

---

<!-- Slide 42: AI Failure Modes & Human-in-the-Loop Architect Role -->

# Phần IV — 3 Failure Modes Của AI & Vai Trò Test Architect

<div class="grid-2" style="gap: 16px; margin-top: 4px;">
<div class="card-red" style="padding: 10px 13px; font-size: 16px;">

### 3 Bẫy Kỹ Thuật Thực Tế Của AI Trong Testing
1. **Lúng túng khi tài liệu mâu thuẫn / thiếu:** Không thể tự quyết định giữa SRS C4 vs OpenAPI `security: []` (`CP07`) hay hành vi thiếu mô tả (`CP16` $\rightarrow$ QA phải loại `N`).
2. **Mù mờ ràng buộc nghiệp vụ ngầm & Race Condition:** Dễ bỏ sót quy tắc không ghi rõ trong YAML (VD: coupon 1 lượt/user, deadlock DB).
3. **Bẫy Assertion lỏng / Nắn theo code Backend:** Nếu thiếu Guardrails từ `SKILL.md` và Review Gate, AI dễ viết `#string`, `!= null` hoặc đọc `server.js` gây Pass giả.

</div>
<div class="card-green" style="padding: 10px 13px; font-size: 16px;">

### Định Vị Vai Trò: Human-in-the-Loop Là Bắt Buộc
* **Tăng tốc vượt trội:** Tiết kiệm **~70% thời gian** viết boilerplate, schema và tính toán giá trị biên.
* **Chuyển dịch vai trò Tester:** Kỹ sư QA không bị thay thế mà trở thành **Test Architect** — thiết kế bộ Skill Guardrails, thẩm định Matrix tại Gate 1 và đối soát gốc lỗi tại Pha C.
* **Cầu nối sang Phần V (Paper):** Từ Agentic Workflow thủ công có Review Gate, phần tiếp theo khảo sát 2 công cụ nghiên cứu tự động hóa sâu hơn (**AutoRestTest** &amp; **Schemathesis**).

</div>
</div>

---

<!-- Slide 43: Part V - Academic Paper Selection & OpenAPI Standardization -->

# Phần V — Lựa Chọn 2 Bài Báo Khoa Học & Chuẩn Hóa OpenAPI

<div style="display: grid; grid-template-columns: 1.04fr 0.96fr; gap: 16px; align-items: start;">
<div>

<div class="card" style="padding: 8px 12px; font-size: 15.5px; margin-bottom: 8px;">

<h3 style="font-size: 18px; margin-bottom: 4px;">4 Tiêu Chí Sàng Lọc Paper</h3>

1. **Học thuật:** Hội nghị **CORE B / Tier-1** (`2022–2026`).
2. **Tái lập:** Mã nguồn mở GitHub kèm benchmark công bố.
3. **Black-box Node.js:** Chạy qua HTTP/OpenAPI không cần JVM instrumentation.
4. **Bổ trợ:** Fuzzing tìm <code>500</code>/Crash vs Contract Gate CI/CD.

</div>
<table class="compact-table" style="font-size: 14.8px;">
  <thead>
    <tr>
      <th style="width: 24%;">Mảng</th>
      <th style="width: 44%;">Bài báo chốt (<code>paper-final-report.md</code>)</th>
      <th style="width: 32%;">Kênh &amp; Hạng</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>API Testing</b></td>
      <td><b>AutoRestTest</b> (Kim et al., Georgia Tech)</td>
      <td><b>ICSE 2025 Research</b> (CORE A*)</td>
    </tr>
    <tr>
      <td><b>Contract Testing</b></td>
      <td><b>Schemathesis</b> <code>v4.35.0</code> (Hatfield-Dodds &amp; Dygalo)</td>
      <td><b>ICSE-Companion 2022</b> (Tier-1)</td>
    </tr>
  </tbody>
</table>

</div>
<div class="card-blue" style="padding: 9px 13px; font-size: 15.5px;">

### Quy Trình 2 Bước &amp; Chuẩn Hóa `SUT-EShop`
* **Giai đoạn 0 — Đồng bộ OpenAPI 3.0.3 (<code>eshop.openapi.yaml</code>):** Chuyển từ bản rỗng ban đầu sang đặc tả chuẩn hóa gồm **<code>24</code> paths / <code>31</code> operations**, bổ sung <code>operationId</code> và OpenAPI <code>links:</code> cho CRUD &amp; đơn hàng.
* **Bước 1 — Tái lập Benchmark gốc (Docker cô lập):**
  * AutoRestTest: <code>features-service</code> (JDK 8, cổng <code>30100</code>).
  * Schemathesis: Swagger PetStore v3 (cổng <code>8080</code>).
* **Bước 2 — Thực nghiệm trên <code>SUT-EShop</code> (<code>:3000</code>):** Node.js <code>v20.18.0</code>, khởi tạo SQLite sạch từ <code>database.sqlite.baseline</code>, môi trường <code>uv 0.13.13</code>.

</div>
</div>

---

<!-- Slide 44: Paper 1 - AutoRestTest Architecture & Benchmark -->

# Phần V — Paper 1: AutoRestTest (ICSE 2025) & Benchmark

<div style="display: grid; grid-template-columns: 0.96fr 1.04fr; gap: 16px; align-items: start;">
<div class="card" style="padding: 9px 13px; font-size: 15.5px;">

### 3 Kỹ Thuật Cốt Lõi (<code>arXiv:2411.07098</code>)
1. **Đồ thị SPDG (*Semantic Property Dependency Graph*):** Dùng embedding suy diễn quan hệ *producer–consumer* giữa response và input giữa các API.
2. **MARL Q-Learning đa tác tử:** Trong <code>q_tables.json</code> gồm **7 bảng tác tử** phối hợp (<code>OPERATION</code>, <code>HEADER</code>, <code>PARAMETER</code>, <code>VALUE</code>, <code>BODY OBJECT</code>, <code>DATA SOURCE</code>, <code>DEPENDENCY</code>).
3. **LLM JSON Mode (<code>gemini-3.5-flash-lite</code>):** Sinh giá trị ngữ nghĩa thực tế vượt qua tầng từ chối <code>400 Bad Request</code>.

</div>
<div>

### Tái Lập Benchmark <code>features-service</code> (<code>300s</code>)
<table class="compact-table" style="font-size: 14.8px;">
  <thead>
    <tr>
      <th style="width: 48%;">Chỉ số đo được</th>
      <th style="width: 24%; text-align: right;">Kết quả</th>
      <th style="width: 28%;">Đối chiếu Paper</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Tổng số requests (~<code>304</code> req/s)</td>
      <td style="text-align: right;"><b><code>91,303</code></b></td>
      <td><code>parallelize = false</code></td>
    </tr>
    <tr>
      <td>Độ phủ Operation (<code>2xx</code>)</td>
      <td style="text-align: right; color: #15803d;"><b><code>18/18 (100%)</code></b></td>
      <td>Khớp hoàn toàn Paper</td>
    </tr>
    <tr>
      <td>Tỷ lệ lỗi <code>400 Bad Request</code></td>
      <td style="text-align: right;"><b><code>0.95%</code></b> (<code>870</code>)</td>
      <td>Khớp (LLM vượt validate)</td>
    </tr>
    <tr>
      <td>Tổ hợp gây <code>HTTP 500</code></td>
      <td style="text-align: right; color: #b91c1c;"><b><code>27,003</code></b></td>
      <td>Trên <code>14 / 18</code> operations</td>
    </tr>
    <tr>
      <td>Giá trị ngữ nghĩa LLM</td>
      <td style="text-align: right;"><code>productName</code></td>
      <td><i>"Wireless Mouse", "USB-C-Hub"</i></td>
    </tr>
  </tbody>
</table>

</div>
</div>

<div class="highlight-box" style="margin-top: 8px; font-size: 16px; padding: 7px 14px;">
<b>Lưu ý đơn vị đo:</b> Paper ICSE 2025 báo cáo <code>42</code> lỗi <code>500</code> duy nhất trên 12 dịch vụ (gom theo <i>stack trace</i>); còn CLI <code>report.json</code> đếm theo tổ hợp <code>(parameters, body)</code> (<code>27,003</code> tổ hợp).
</div>

---

<!-- Slide 45: Paper 1 - AutoRestTest on SUT-EShop (Default vs JWT) -->

# Phần V — AutoRestTest Trên `SUT-EShop`: Default vs JWT (`120s`)

<table class="compact-table" style="font-size: 15px; margin-top: 4px;">
  <thead>
    <tr>
      <th style="width: 28%;">Chỉ số thực nghiệm (<code>120s</code> / lượt)</th>
      <th style="width: 25%; text-align: right;">Lượt A — Mặc định (<code>eshop-default</code>)</th>
      <th style="width: 25%; text-align: right;">Lượt B — <code>[custom_headers]</code> JWT</th>
      <th style="width: 22%;">Nhận xét đối chứng</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Tổng số requests đã gửi</b></td>
      <td style="text-align: right;"><code>1,154</code> <i>(sập giữa chừng)</i></td>
      <td style="text-align: right; color: #15803d;"><b><code>37,032</code></b> <i>(auto-restart)</i></td>
      <td>Lưu lượng tăng gấp <b>32 lần</b></td>
    </tr>
    <tr>
      <td><b>Độ phủ Operation (<code>2xx</code>)</b></td>
      <td style="text-align: right; color: #b91c1c;"><code>9 / 31</code> (<b><code>29.03%</code></b>)</td>
      <td style="text-align: right; color: #15803d;"><b><code>31 / 31 (100.0%)</code></b></td>
      <td>Phủ trọn Cart, Checkout, Admin</td>
    </tr>
    <tr>
      <td><b>Tỷ lệ <code>200 OK</code> / <code>401 Unauthorized</code></b></td>
      <td style="text-align: right;"><code>18.28%</code> / <b style="color: #b91c1c;"><code>40.99%</code></b> (<code>473</code>)</td>
      <td style="text-align: right;"><b><code>50.00%</code></b> / <code>1.30%</code> (<code>481</code>)</td>
      <td>Gỡ bỏ hoàn toàn rào cản Auth</td>
    </tr>
    <tr>
      <td><b>Tổ hợp <code>HTTP 500</code> duy nhất</b></td>
      <td style="text-align: right;"><code>31</code> trên <code>7</code> ops</td>
      <td style="text-align: right; color: #b91c1c;"><b><code>493</code></b> trên <b><code>18</code></b> ops</td>
      <td>Thêm <code>11</code> API bảo vệ có lỗi 500</td>
    </tr>
    <tr>
      <td><b>Fatal DoS Crash (<code>node server.js</code>)</b></td>
      <td style="text-align: right;"><b><code>1</code> lần</b> (<code>id = 6</code>)</td>
      <td style="text-align: right;"><b><code>3</code> lần</b> (<code>112, 18, 160</code>)</td>
      <td>Tại <code>server.js#L168</code></td>
    </tr>
    <tr>
      <td><b>Chi phí Token LLM</b></td>
      <td style="text-align: right;"><code>86,129</code> (<code>71,510</code> in / <code>14,619</code> out)</td>
      <td style="text-align: right;"><code>0</code> <i>(cache SPDG/Q-table)</i></td>
      <td><code>0</code> lỗi query LLM</td>
    </tr>
  </tbody>
</table>

<div class="highlight-box" style="margin-top: 8px; font-size: 16.5px;">
<b>Phát hiện chính về xác thực:</b> AutoRestTest mặc định tắt Header Agent và chỉ hỗ trợ Basic Auth (bị kẹt <code>40.99%</code> mã <code>401</code>). Khi truyền Bearer JWT qua <code>[custom_headers]</code>, độ phủ vọt từ <code>29.03%</code> lên <b>100%</b>.
</div>

---

<!-- Slide 46: Paper 1 - SPDG Chains, Vietnamese Semantics, Crash & Limits -->

# Phần V — AutoRestTest: Chuỗi SPDG, Fatal Crash & Hạn Chế

<div class="grid-2" style="gap: 14px;">
<div class="card-green" style="padding: 9px 13px; font-size: 15.5px;">

### Chuỗi Phụ Thuộc SPDG &amp; Ngữ Nghĩa Tiếng Việt
* **Chuỗi tài khoản tự suy diễn:** <code>POST /api/register</code> &#8594; <code>POST /api/forgot-password</code> (<code>"tranthib@example.com"</code>) &#8594; <code>POST /api/reset-password</code> (trích xuất <code>resetToken: "8187"</code> &#8594; <code>200 OK</code>).
* **Chuỗi CRUD sản phẩm:** Dùng <code>id</code> từ <code>POST /products</code> truyền qua <code>GET/PUT/DELETE</code>.
* **Payload tiếng Việt từ LLM (<code>successful_bodies.json</code>):** Sinh chính xác ngữ cảnh EShop như <i>"Trần Thị B"</i>, <i>"Thắt lưng da nam"</i>, <i>"Áo sơ mi nam công sở"</i>.

</div>
<div class="card-red" style="padding: 9px 13px; font-size: 15.5px;">

### Fatal DoS Crash (<code>server.js#L168</code>) &amp; Lỗi <code>500</code>
* **Chuỗi đánh sập server:** <code>POST /api/products</code> (<code>price: null</code>, SQLite lưu <code>NULL</code>) &#8594; <code>GET /api/products/{id chẵn}</code> kích hoạt <code>TypeError: null.toString()</code> &#8594; **Chết hoàn toàn tiến trình <code>node server.js</code>**.
* **Lỗi <code>HTTP 500</code> thiếu check <code>req.body</code>:** Trên **15 endpoint** (<code>1,684</code> lần tại <code>reset-password</code>, <code>414</code> tại <code>apply-coupon</code>, <code>378</code> tại <code>adminUpdateOrderStatus</code>).

</div>
</div>

<div class="highlight-box" style="margin-top: 8px; font-size: 16px; padding: 7px 14px;">
<b>3 Hạn chế quan sát được:</b> (1) Pha khởi tạo Q-table đơn luồng + embedding (~376MB) mất <b>~7.5 phút</b>; (2) Bắt buộc truyền thủ công JWT qua <code>[custom_headers]</code>; (3) Số <code>493</code> tổ hợp <code>500</code> cần đối chiếu <code>backend-runB.log</code> để gom đúng lỗi gốc.
</div>

---

<!-- Slide 47: Paper 2 - Schemathesis v4.35.0 & PetStore v3 Benchmark -->

# Phần V — Paper 2: Schemathesis `v4.35.0` & PetStore v3 (`seed=42`)

<div style="display: grid; grid-template-columns: 0.98fr 1.02fr; gap: 16px; align-items: start;">
<div class="card-blue" style="padding: 9px 13px; font-size: 15.5px;">

### 3 Trụ Cột Phương Pháp (<code>arXiv:2112.10328</code>)
1. **Property-Based Fuzzing (Hypothesis):** Biên dịch OpenAPI (<code>enum</code>, <code>minimum</code>, <code>pattern</code>, nhiều <code>Content-Type</code>) thành bộ sinh dữ liệu ngữ nghĩa.
2. **Stateful <code>links</code> &amp; Shrinking:** Tự ghép chuỗi <code>POST &#8594; GET &#8594; PUT &#8594; DELETE</code> và thu nhỏ ca lỗi kèm lệnh <code>curl</code> / <code>st replay</code>.
3. **Contract Oracles đa tầng:** Kiểm tra đồng thời <code>ST101</code> (5xx), <code>ST103</code> (Status ngoài spec), <code>ST108/109</code> (JSON Schema/Headers), <code>ST201–204</code> và <code>ST401</code> (Auth).

</div>
<div>

### Tái Lập Swagger PetStore v3 (<code>19/19</code> Ops · <code>9.61s</code>)
<table class="compact-table" style="font-size: 14.5px;">
  <thead>
    <tr>
      <th style="width: 34%;">Pha / Nhóm Oracle</th>
      <th style="width: 22%; text-align: right;">Số lượng</th>
      <th style="width: 44%;">Ghi chú đối chiếu ICSE 2022</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Tổng độ phủ &amp; thời gian</b></td>
      <td style="text-align: right;"><b><code>892</code> cases</b></td>
      <td><code>19/19</code> ops (<code>100%</code>), nạp spec <code>0.17s</code>, 0 crash tool</td>
    </tr>
    <tr>
      <td><b>Tổng Unique Failures</b></td>
      <td style="text-align: right; color: #b91c1c;"><b><code>60</code></b></td>
      <td><code>ST103</code> (<b>17</b>), <code>ST108</code> (<b>9+1</b>), <code>ST202</code> (<b>9</b>), <code>ST401</code> (<b>8</b>)</td>
    </tr>
    <tr>
      <td><b>Lỗi <code>HTTP 500</code> (<code>ST101</code>)</b></td>
      <td style="text-align: right; color: #b91c1c;"><b><code>11</code></b></td>
      <td>VD: <code>PUT /pet</code> thiếu <code>id</code>, <code>DELETE /user/0</code></td>
    </tr>
    <tr>
      <td><b>Pha <code>Stateful</code> (<code>4.56s</code>)</b></td>
      <td style="text-align: right;"><code>153</code> scenarios</td>
      <td><code>123P / 30F</code>; phủ <code>20/56</code> links (<code>56 inferred</code>)</td>
    </tr>
    <tr>
      <td><b>Pha <code>Examples/Cov/Fuzz</code></b></td>
      <td style="text-align: right;"><code>5.02s</code> tổng</td>
      <td>Đáp ứng cả <code>JSON / XML / form-urlencoded</code></td>
    </tr>
  </tbody>
</table>

</div>
</div>

---

<!-- Slide 48: Paper 2 - Schemathesis on SUT-EShop (Ca 1-4) & CI Gate -->

# Phần V — Schemathesis Trên `SUT-EShop` (`Ca 1–Ca 4`) & CI Gate

<table class="compact-table" style="font-size: 15px; margin-top: 4px;">
  <thead>
    <tr>
      <th style="width: 23%;">Kịch bản (<code>Seed: 42</code>)</th>
      <th style="width: 24%;">Phạm vi &amp; Pha chạy</th>
      <th style="width: 19%;">Cases / Scenarios</th>
      <th style="width: 34%;">Kết quả &amp; Thời gian</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Ca 1 — Quét toàn API</b></td>
      <td><code>31/31</code> ops (Examples, Coverage, Fuzzing)</td>
      <td><code>692</code> cases</td>
      <td><b style="color: #b91c1c;"><code>75</code> unique failures</b> trong <b><code>12.96s</code></b> (<code>0</code> crash server)</td>
    </tr>
    <tr>
      <td><b>Ca 2 — Stateful (<code>links</code>)</b></td>
      <td><code>25</code> tested / <code>31</code> ops (<code>20/40</code> links)</td>
      <td><code>631</code> cases / <code>138</code> scenarios (<code>110P / 28F</code>)</td>
      <td><b style="color: #b91c1c;"><code>38</code> unique failures</b> trong <b><code>4.91s</code></b> (bắt <code>ST301</code>, <code>ST108</code>)</td>
    </tr>
    <tr>
      <td><b>Ca 3 — Breaking Change</b><br>(<code>price</code> &#8594; <code>unitPrice</code>)</td>
      <td><code>5/31</code> ops (<code>--include-tag Products</code>, cổng <code>3001</code>)</td>
      <td><code>118</code> cases</td>
      <td><b style="color: #b91c1c;"><code>11</code> unique failures</b> trong <b><code>1.22s</code></b>; bắt ngay <code>ST108</code> (<i>"price" is required</i>)</td>
    </tr>
    <tr>
      <td><b>Ca 4 — CI Gate &amp; Baseline</b></td>
      <td><code>5</code> ops (<code>--baseline</code> 11 entries) &amp; Gate <code>listProducts</code></td>
      <td><code>30</code> sạch vs <code>13</code> lỗi</td>
      <td>Baseline: sạch <code>ST108=0</code> vs lỗi <b><code>ST108=1</code></b> · Gate: sạch <b style="color: #15803d;"><code>exit 0</code> (<code>0.24s</code>)</b> vs lỗi <b style="color: #b91c1c;"><code>exit 1</code> (<code>0.21s</code>)</b></td>
    </tr>
  </tbody>
</table>

<div class="highlight-box" style="margin-top: 10px; font-size: 16.5px;">
<b>Tự động hóa trên GitHub Actions (<code>schemathesis-ci.yml</code>):</b> Chạy cổng PR nhanh dưới <code>1–15s</code> với <code>--baseline</code> (<code>schemathesis-baseline.json</code>) để kiểm soát nợ kỹ thuật cũ và chặn ngay mọi Breaking Change mới.
</div>

---

<!-- Slide 49: Paper 2 - Schemathesis Real Bugs Found on EShop & Limitations -->

# Phần V — 4 Lỗi Thực Tế Schemathesis Bắt Được & Giới Hạn

<div class="grid-2" style="gap: 10px;">
<div class="card-red" style="padding: 7px 11px; font-size: 15px; line-height: 1.24;">

<h3 style="font-size: 17.5px; margin-bottom: 3px;">1. Sai Kiểu Có Điều Kiện (<code>ST108</code> — Ca 1)</h3>

* <code>GET /api/products/4</code> trả <code>"price": "6000000"</code> (kiểu <code>string</code>) do <code>server.js#L168</code> ép kiểu ở ID chẵn thay vì <code>number</code>.

</div>
<div class="card-red" style="padding: 7px 11px; font-size: 15px; line-height: 1.24;">

<h3 style="font-size: 17.5px; margin-bottom: 3px;">2. Thiếu Middleware Xác Thực (<code>ST401</code> — Ca 1)</h3>

* <code>DELETE /api/products/5</code> không kèm JWT vẫn trả <code>200 OK</code> do <code>server.js#L197-L202</code> quên gắn <code>authenticateToken</code> (<code>4</code> endpoint bị thiếu).

</div>
<div class="card-red" style="padding: 7px 11px; font-size: 15px; line-height: 1.24;">

<h3 style="font-size: 17.5px; margin-bottom: 3px;">3. Use-After-Free Sau Xóa (<code>ST301 + ST108</code> — Ca 2)</h3>

* <code>DELETE /api/products/16</code> xong, bước tiếp gọi <code>GET /api/products/16</code> vẫn nhận <code>200 OK</code> kèm <code>{}</code> thay vì <code>404</code>.

</div>
<div class="card-red" style="padding: 7px 11px; font-size: 15px; line-height: 1.24;">

<h3 style="font-size: 17.5px; margin-bottom: 3px;">4. Lỗi Dây Chuyền Stateful (<code>ST201 &#8594; ST108</code> — Ca 2)</h3>

* <code>POST /api/checkout</code> nhận body rỗng <code>{}</code> (<code>200 OK</code>), tạo đơn hàng <code>total_amount: NULL</code> làm <code>GET /orders/my-orders</code> gãy schema.

</div>
</div>

<div class="highlight-box" style="margin-top: 8px; font-size: 16px; padding: 7px 14px;">
<b>2 Hạn chế quan sát được:</b> (1) Không phát hiện lỗi logic nghiệp vụ thuần túy (như giảm giá âm trong <code>apply-coupon</code> hoặc chuyển trạng thái đơn sai khi vẫn trả <code>200</code> đúng schema); (2) Fuzzing ghi dữ liệu làm lệch SQLite nếu không reset <code>database.sqlite.baseline</code>.
</div>

---

<!-- Slide 50: Comparison of 2 Papers & 3-Layer CI/CD Architecture -->

# Phần V — Đối Chứng 2 Paper & Kiến Trúc CI/CD 3 Lớp Đề Xuất

<table class="compact-table" style="font-size: 14.5px; margin-top: 2px;">
  <thead>
    <tr>
      <th style="width: 19%;">Tiêu chí đối chứng</th>
      <th style="width: 40%;">AutoRestTest (ICSE 2025 — API Fuzzing)</th>
      <th style="width: 41%;">Schemathesis <code>v4.35.0</code> (ICSE 2022 — Contract)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Mục tiêu &amp; Kỹ thuật</b></td>
      <td>SPDG + 7-table MARL + LLM tìm phụ thuộc &amp; crash <code>500</code></td>
      <td>Property-Based (Hypothesis) + Stateful links + Contract Oracles</td>
    </tr>
    <tr>
      <td><b>Cài đặt &amp; JWT Auth</b></td>
      <td>Phức tạp (embedding 376MB + LLM key); JWT phải truyền <code>[custom_headers]</code></td>
      <td>Cực dễ (<code>uv/pip</code> vài giây, miễn phí); hỗ trợ tự nhiên Bearer JWT &amp; <code>ST401</code></td>
    </tr>
    <tr>
      <td><b>Thời gian &amp; Chi phí</b></td>
      <td>~<code>7.5</code> phút tạo Q-table (<code>86,129</code> tokens) + <code>120s</code> fuzzing (cache dùng sau)</td>
      <td><b><code>12.96s</code></b> (stateless), <b><code>4.91s</code></b> (stateful), <b><code>0.21–0.24s</code></b> (PR Gate 1 op)</td>
    </tr>
    <tr>
      <td><b>Lỗi nổi bật trên EShop</b></td>
      <td><b>Fatal Crash <code>server.js#L168</code></b> (<code>null.toString()</code>) &amp; <code>493</code> tổ hợp <code>500</code> (<code>18</code> ops)</td>
      <td><code>75</code> stateless &amp; <code>38</code> stateful failures (<code>ST108</code>, <code>ST301</code>, <code>ST401</code>, Breaking <code>unitPrice</code>)</td>
    </tr>
  </tbody>
</table>

<div class="grid-3" style="margin-top: 8px; gap: 12px;">
<div class="card-blue" style="padding: 8px 11px; font-size: 15px;">

<h3 style="font-size: 17px; margin-bottom: 3px;">Lớp 1: PR Contract Gate</h3>
<b>Schemathesis + <code>schemathesis-ci.yml</code></b> (kèm <code>--baseline</code>): chặn mọi Breaking Change trên từng Pull Request trong <b>&lt; 15s</b>.

</div>
<div class="card-green" style="padding: 8px 11px; font-size: 15px;">

<h3 style="font-size: 17px; margin-bottom: 3px;">Lớp 2: Logic &amp; E2E / CDCT</h3>
<b>Karate / Postman / Pact JS / AI Skill:</b> kiểm chứng công thức tính tiền, phân quyền RBAC chi tiết &amp; hợp đồng Mobile.

</div>
<div class="card-red" style="padding: 8px 11px; font-size: 15px;">

<h3 style="font-size: 17px; margin-bottom: 3px;">Lớp 3: Nightly Crash Hunt</h3>
<b>AutoRestTest (<code>[custom_headers]</code>):</b> chạy định kỳ trên Staging với dữ liệu ngữ nghĩa LLM săn chuỗi <code>500</code> &amp; Fatal Crash.

</div>
</div>

---

<!-- Slide 51: Part VI - 9 Demo Videos & Timestamps -->

# Phần VI — Tổng Hợp 9 Video Thuyết Trình & Demo

<table class="compact-table" style="font-size: 13.6px; margin-top: 2px;">
  <thead>
    <tr>
      <th style="width: 9%; text-align: center; padding: 4px 6px;">Mã</th>
      <th style="width: 12%; padding: 4px 6px;">Công cụ</th>
      <th style="width: 32%; padding: 4px 6px;">Nội dung trọng tâm</th>
      <th style="width: 10%; text-align: center; padding: 4px 6px;">Phụ trách</th>
      <th style="width: 21%; padding: 4px 6px;">Link YouTube</th>
      <th style="width: 16%; padding: 4px 6px;">Mốc / Thời lượng</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td style="text-align: center; padding: 3.5px 6px;"><b>LT-API</b></td>
      <td style="padding: 3.5px 6px;">Lý thuyết</td>
      <td style="padding: 3.5px 6px;">Kiến trúc REST, 4 tầng kiểm thử &amp; Token chaining</td>
      <td style="text-align: center; padding: 3.5px 6px;">Tú</td>
      <td style="padding: 3.5px 6px;"><a href="https://youtu.be/WkcS3OPkbOo">youtu.be/WkcS3OPkbOo</a></td>
      <td style="padding: 3.5px 6px;"><code>03:08</code></td>
    </tr>
    <tr>
      <td style="text-align: center; padding: 3.5px 6px;"><b>LT-CT</b></td>
      <td style="padding: 3.5px 6px;">Lý thuyết</td>
      <td style="padding: 3.5px 6px;">Nguyên lý CDCT, bài toán 200 OK vẫn crash Client</td>
      <td style="text-align: center; padding: 3.5px 6px;">Tú</td>
      <td style="padding: 3.5px 6px;"><a href="https://youtu.be/N8W0amspmJY">youtu.be/N8W0amspmJY</a></td>
      <td style="padding: 3.5px 6px;"><code>00:00–03:34</code></td>
    </tr>
    <tr>
      <td style="text-align: center; padding: 3.5px 6px;"><b>P1</b></td>
      <td style="padding: 3.5px 6px;">Postman</td>
      <td style="padding: 3.5px 6px;">Cài đặt, cấu hình môi trường &amp; Request đầu tiên</td>
      <td style="text-align: center; padding: 3.5px 6px;">Kiên</td>
      <td style="padding: 3.5px 6px;"><a href="https://youtu.be/nF-Pn57n66I">youtu.be/nF-Pn57n66I</a></td>
      <td style="padding: 3.5px 6px;"><code>04:40</code></td>
    </tr>
    <tr>
      <td style="text-align: center; padding: 3.5px 6px;"><b>P2</b></td>
      <td style="padding: 3.5px 6px;">Postman</td>
      <td style="padding: 3.5px 6px;">Collection Runner, Data-driven CSV &amp; Checkpoints</td>
      <td style="text-align: center; padding: 3.5px 6px;">Kiên</td>
      <td style="padding: 3.5px 6px;"><a href="https://youtu.be/FHQq4D_FiXI">youtu.be/FHQq4D_FiXI</a></td>
      <td style="padding: 3.5px 6px;"><code>02:51</code></td>
    </tr>
    <tr>
      <td style="text-align: center; padding: 3.5px 6px;"><b>C1</b></td>
      <td style="padding: 3.5px 6px;">Pact JS</td>
      <td style="padding: 3.5px 6px;">Cấu trúc Consumer/Provider &amp; sinh Pact JSON</td>
      <td style="text-align: center; padding: 3.5px 6px;">Tú</td>
      <td style="padding: 3.5px 6px;"><a href="https://youtu.be/N8W0amspmJY">youtu.be/N8W0amspmJY</a></td>
      <td style="padding: 3.5px 6px;"><code>03:37–09:00 (C1–C2)</code></td>
    </tr>
    <tr>
      <td style="text-align: center; padding: 3.5px 6px;"><b>C2</b></td>
      <td style="padding: 3.5px 6px;">Pact JS</td>
      <td style="padding: 3.5px 6px;">Provider Verification thành công với SUT thật</td>
      <td style="text-align: center; padding: 3.5px 6px;">Tú</td>
      <td style="padding: 3.5px 6px;"><a href="https://youtu.be/N8W0amspmJY">youtu.be/N8W0amspmJY</a></td>
      <td style="padding: 3.5px 6px;"><code>03:37–09:00 (C1–C2)</code></td>
    </tr>
    <tr>
      <td style="text-align: center; padding: 3.5px 6px;"><b>C3</b></td>
      <td style="padding: 3.5px 6px;">Pact JS</td>
      <td style="padding: 3.5px 6px;">Tiêm lỗi Breaking Change &amp; chặn build tự động</td>
      <td style="text-align: center; padding: 3.5px 6px;">Kỳ</td>
      <td style="padding: 3.5px 6px;"><a href="https://youtu.be/Xf-Gqfu5QJw">youtu.be/Xf-Gqfu5QJw</a></td>
      <td style="padding: 3.5px 6px;"><code>26:43</code></td>
    </tr>
    <tr>
      <td style="text-align: center; padding: 3.5px 6px;"><b>K1–K3</b></td>
      <td style="padding: 3.5px 6px;">Karate</td>
      <td style="padding: 3.5px 6px;">Cài đặt, Data-driven bắt 2 bug &amp; E2E 7 bước</td>
      <td style="text-align: center; padding: 3.5px 6px;">Kỳ</td>
      <td style="padding: 3.5px 6px;"><a href="https://youtu.be/0iHewjbZF3w">youtu.be/0iHewjbZF3w</a></td>
      <td style="padding: 3.5px 6px;"><code>27:11</code></td>
    </tr>
    <tr>
      <td style="text-align: center; padding: 3.5px 6px;"><b>AI1</b></td>
      <td style="padding: 3.5px 6px;">AI Agent</td>
      <td style="padding: 3.5px 6px;">Skill <code>api-test-design</code> thiết kế &amp; chạy Karate test</td>
      <td style="text-align: center; padding: 3.5px 6px;">Kiên, Kỳ</td>
      <td style="padding: 3.5px 6px;"><a href="https://youtu.be/5jzEt7bDcv4">youtu.be/5jzEt7bDcv4</a></td>
      <td style="padding: 3.5px 6px;"><code>14:55</code></td>
    </tr>
  </tbody>
</table>

<div class="highlight-box" style="margin-top: 6px; padding: 6px 12px; font-size: 15px;">
<b>Nguồn đồng bộ:</b> Toàn bộ 9 video lý thuyết &amp; demo đã cập nhật đầy đủ liên kết YouTube và thời lượng/mốc thời gian thực tế, đối chiếu với <code>demo-links.md</code> và <code>demo-script.md</code>.
</div>

---

<!-- Slide 52: Part VI - Operational Troubleshooting Summary -->

# Phần VI — Phân Tích Sự Cố Vận Hành & Cách Khắc Phục

<div class="grid-3" style="gap: 14px; margin-top: 4px;">
<div class="card" style="padding: 9px 12px; font-size: 15px;">

### Postman &amp; Newman CLI
* **401 hàng loạt:** Token Global bị ghi đè/hết hạn &#8594; Dùng Pre-request Script tự gọi Login ở cấp Collection.
* **Sai cột CSV:** File CSV từ Excel dính ký tự ẩn **UTF-8 BOM** &#8594; Chuyển về UTF-8 không BOM.
* **Nhảy test đỏ (<code>18 &#8594; 22</code>):** Dữ liệu rác SQLite/RAM tồn dư &#8594; Restart server trước khi chạy <code>v3.1</code>; tách matrix job CI.
* **Lỗi CI <code>ENOENT</code> &amp; Gate:** Trỏ đúng <code>collections/</code> và điều khiển <code>--suppress-exit-code</code>.

</div>
<div class="card-blue" style="padding: 9px 12px; font-size: 15px;">

### Karate Framework
* **<code>Connection Refused :3000</code>:** Backend chưa mở kịp SQLite trước lệnh Maven &#8594; Dùng <code>curl</code> Healthcheck Polling 30s trong <code>karate-ci.yml</code>.
* **Lỗi 403 khóa 3 phút (K3):** EShop khóa khi <code>login_attempts &gt;= 3</code> &#8594; Sinh email động theo <code>currentTimeMillis()</code>.
* **<code>match each</code> fail ngẫu nhiên:** Bản ghi thiếu/null trường &#8594; Chỉ dùng <code>##</code> cho trường thực sự optional trong spec.

</div>
<div class="card-red" style="padding: 9px 12px; font-size: 15px;">

### Pact JS (CDCT)
* **Fail do dữ liệu động:** Timestamp/ID tự tăng đổi giữa các lần verify &#8594; Dùng <code>like()</code>, <code>iso8601DateTime()</code>.
* **Xung đột cổng (<code>EADDRINUSE</code>):** Tiến trình cổng <code>1234/3000/3005</code> chưa tắt &#8594; Chạy <code>npx kill-port</code> &amp; <code>demo:restore</code>.
* **Rust FFI Type Coercion:** Lõi Rust ép chuỗi số sang integer &#8594; Dùng <code>'30.000.000 ₫'</code> test Gate &amp; check <code>to.be.a('number')</code>.

</div>
</div>

---

<!-- Slide 53: Part VI - Project Governance, Git Contributions & AI Policy -->

# Phần VI — Quản Lý Dự Án, Đóng Góp Cá Nhân & AI Policy

<div class="card" style="padding: 7px 12px; font-size: 15px; margin-bottom: 8px;">
<b>Tiến độ 4 giai đoạn (Kanban &amp; Gantt):</b> <b>GĐ1 (W02–W03):</b> Khảo sát lý thuyết, dựng repo (100%) · <b>GĐ2 (W03–W05):</b> Triển khai Postman, Karate, Pact, AI (100%) · <b>GĐ3 (W06):</b> Hoàn thiện Báo cáo, Slides, Demo &amp; Paper (Hoàn thiện đồng bộ) · <b>GĐ4 (W07–W12):</b> Trình bày thử &amp; nộp cuối kỳ.
</div>

<table class="compact-table" style="font-size: 14.8px;">
  <thead>
    <tr>
      <th style="width: 23%;">Thành viên (MSSV)</th>
      <th style="width: 20%;">GitHub Account</th>
      <th style="width: 57%;">Đóng góp chính &amp; Minh chứng Commit</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Nguyễn Hoàng Anh Tú</b><br>(<code>23120183</code>)</td>
      <td><code>faker26052005-lgtm</code></td>
      <td>Trưởng nhóm · Pact JS (C1 Consumer, C2 Provider Verify), Newman CLI CI, Backend Request Logger, Slide Markdown &amp; Báo cáo kỹ thuật tuần.</td>
    </tr>
    <tr>
      <td><b>Nguyễn Quốc Kỳ</b><br>(<code>23120138</code>)</td>
      <td><code>quocky05</code></td>
      <td>Automation Engineer · Karate K1–K3, <code>karate-ci.yml</code> (<code>2fc00df</code>), Refactor K2 bắt bug SUT (<code>413f2ec</code>), Pact C3 Breaking Change &amp; <code>lab-guide.md</code>.</td>
    </tr>
    <tr>
      <td><b>Hà Quốc Kiên</b><br>(<code>23120056</code>)</td>
      <td><code>kienha5</code></td>
      <td>Research &amp; AI Engineer · Postman P1–P2 (<code>v3.1</code> &amp; <code>all_tests</code>, CSV), Thực nghiệm AI Agent Run 01, Nghiên cứu &amp; thực nghiệm 2 Paper khoa học.</td>
    </tr>
  </tbody>
</table>

<div class="highlight-box" style="margin-top: 8px; font-size: 15.5px; padding: 7px 14px;">
<b>Cam kết Liêm chính Học thuật — AI Use Category 5 (AI-Integrated Work):</b> Nhóm dùng ChatGPT, Claude, Gemini hỗ trợ tra cứu và sinh khung test/tài liệu; <b>100% mã nguồn, lệnh chạy và kết quả thực nghiệm đều do sinh viên trực tiếp thực thi, đối soát và chịu trách nhiệm</b>.
</div>

---

<!-- Slide 54: Part VI - Academic & Technical References -->

# Phần VI — Tài Liệu Tham Khảo Khoa Học & Kỹ Thuật

<div class="grid-2" style="gap: 16px; margin-top: 4px;">
<div class="card-blue" style="padding: 9px 13px; font-size: 15px;">

### Bài Báo Khoa Học (5 Nguồn)
1. M. Kim et al., <i>"AutoRestTest: A Multi-Agent Approach for REST API Testing with Semantic Graphs and LLM-Driven Inputs,"</i> <b>ICSE 2025 Research Track</b> (<code>arXiv:2411.07098</code>).
2. T. Stennett et al., <i>"AutoRestTest: A Tool for Automated REST API Testing Using LLMs and MARL,"</i> <b>ICSE-Companion 2025</b> (<code>arXiv:2501.08600</code>).
3. Z. Hatfield-Dodds &amp; D. Dygalo, <i>"Schemathesis: Deriving Semantics-Aware Fuzzers from Web API Schemas,"</i> <b>ICSE-Companion 2022</b> (<code>arXiv:2112.10328</code>).
4. A. Arcuri, <i>"RESTful API Automated Test Case Generation with EvoMaster,"</i> <b>ACM TOSEM</b>, vol. 28, no. 1, 2019.
5. V. Atlidakis et al., <i>"RESTler: Stateful REST API Fuzzing,"</i> <b>ICSE 2019</b>, pp. 748–758.

</div>
<div class="card" style="padding: 9px 13px; font-size: 15px;">

### Tài Liệu Kỹ Thuật &amp; Kho Mã Nguồn (6+ Nguồn)
1. Mark Winteringham, <i>API Testing in Action</i>, Manning Publications, 2022.
2. Pact Documentation — <i>Consumer-Driven Contracts</i> (<code>docs.pact.io</code>).
3. Karate Framework Official Guide (<code>github.com/karatelabs/karate</code>).
4. Postman Learning Center — <i>Newman CLI &amp; CI</i> (<code>learning.postman.com</code>).
5. Martin Fowler — <i>GivenWhenThen &amp; Consumer-Driven Contracts</i>.
6. FIT@HCMUS — <i>T06 API &amp; Contract Testing Master Guide</i>, 2026.
* **Kho mã nguồn &amp; báo cáo:** <code>github.com/faker26052005-lgtm/SUT-EShop</code> (<code>final-report.md</code>, <code>paper-final-report.md</code>).

</div>
</div>
