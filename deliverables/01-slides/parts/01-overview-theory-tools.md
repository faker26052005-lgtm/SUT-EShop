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
  <img src="../images/http-request-response-anatomy.svg" height="250" class="center-img" style="display: block; margin: 0 auto; max-width: 100%; object-fit: contain;" alt="Giải phẫu HTTP Request và Response trong kiểm thử API" />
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
  <img src="../images/pact-cdct-flow.svg" height="165" class="center-img" style="display: block; margin: 0 auto; max-width: 96%; object-fit: contain;" alt="Luồng Consumer-Driven Contract Testing 2 Pha" />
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
  <img src="../images/01-tool-decision-tree.svg" height="495" class="center-img" style="display: block; margin: 0 auto; max-width: 100%; object-fit: contain;" alt="Cây quyết định lựa chọn công cụ Kiểm thử API và Contract" />
</div>
