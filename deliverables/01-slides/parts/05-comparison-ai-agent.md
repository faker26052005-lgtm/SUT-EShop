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
    line-height: 1.3;
  }
  .compact-table {
    font-size: 15.5px;
    margin-top: 6px;
  }
  .compact-table th {
    padding: 5px 8px;
  }
  .compact-table td {
    padding: 4.5px 8px;
  }
  code {
    background-color: #f1f5f9;
    color: #0f172a;
    font-family: 'Consolas', monospace;
    font-size: 16.5px;
    padding: 1px 5px;
    border-radius: 4px;
    border: 1px solid #e2e8f0;
  }
  pre {
    background-color: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 6px;
    padding: 8px 11px;
    font-size: 14.5px;
    line-height: 1.24;
    margin: 5px 0;
    white-space: pre-wrap;
    word-break: break-word;
    max-width: 100%;
    box-sizing: border-box;
  }
  .highlight-box {
    background-color: #f8fafc;
    border-left: 5px solid #2563eb;
    padding: 8px 15px;
    margin: 8px 0 0 0;
    border-radius: 0 6px 6px 0;
    font-size: 17px;
    line-height: 1.32;
  }
  .video-bar {
    background-color: #eff6ff;
    border: 1px solid #bfdbfe;
    border-left: 5px solid #1d4ed8;
    padding: 6px 13px;
    margin-top: 8px;
    border-radius: 0 6px 6px 0;
    font-size: 15.5px;
    line-height: 1.3;
  }
  .grid-2 {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 16px;
  }
  .grid-3 {
    display: grid;
    grid-template-columns: 1fr 1fr 1fr;
    gap: 14px;
  }
  .grid-2 > *, .grid-3 > * {
    min-width: 0;
  }
  .card {
    background-color: #f8fafc;
    border: 1px solid #e2e8f0;
    border-top: 4px solid #2563eb;
    border-radius: 8px;
    padding: 10px 14px;
    font-size: 17px;
    line-height: 1.3;
  }
  .card h3 {
    margin-top: 0;
    margin-bottom: 6px;
    font-size: 19px;
    color: #1e3a8a;
  }
  .card ul, .card ol {
    margin: 0;
    padding-left: 18px;
  }
  .card li {
    margin-bottom: 4px;
    line-height: 1.28;
  }
  .center-img {
    display: block;
    margin-left: auto;
    margin-right: auto;
  }
  .card-blue {
    background-color: #f0f7ff;
    border: 1px solid #bfdbfe;
    border-top: 4px solid #2563eb;
    border-radius: 8px;
    padding: 10px 14px;
    font-size: 17px;
    line-height: 1.3;
  }
  .card-blue h3 {
    margin-top: 0;
    margin-bottom: 6px;
    font-size: 19px;
    color: #1d4ed8;
  }
  .card-blue ul, .card-red ul, .card-green ul {
    margin: 0;
    padding-left: 18px;
  }
  .card-blue li, .card-red li, .card-green li {
    margin-bottom: 4px;
    line-height: 1.28;
  }
  .card-red {
    background-color: #fef2f2;
    border: 1px solid #fecaca;
    border-top: 4px solid #dc2626;
    border-radius: 8px;
    padding: 10px 14px;
    font-size: 17px;
    line-height: 1.3;
  }
  .card-red h3 {
    margin-top: 0;
    margin-bottom: 6px;
    font-size: 19px;
    color: #b91c1c;
  }
  .card-green {
    background-color: #f0fdf4;
    border: 1px solid #bbf7d0;
    border-top: 4px solid #16a34a;
    border-radius: 8px;
    padding: 10px 14px;
    font-size: 17px;
    line-height: 1.3;
  }
  .card-green h3 {
    margin-top: 0;
    margin-bottom: 6px;
    font-size: 19px;
    color: #15803d;
  }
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
  <img src="../images/ai-agent-workflow.svg" height="160" class="center-img" style="display: block; margin: 0 auto; max-width: 100%; object-fit: contain;" alt="Quy trình 3 pha và 2 điểm dừng kiểm soát của Skill api-test-design" />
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
