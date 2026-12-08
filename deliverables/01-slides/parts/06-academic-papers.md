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
