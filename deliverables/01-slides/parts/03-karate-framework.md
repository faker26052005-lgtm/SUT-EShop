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
    font-size: 16px;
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
    font-size: 17px;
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
    line-height: 1.26;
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
    font-size: 17.5px;
    line-height: 1.34;
  }
  .video-bar {
    background-color: #eff6ff;
    border: 1px solid #bfdbfe;
    border-left: 5px solid #1d4ed8;
    padding: 7px 14px;
    margin-top: 8px;
    border-radius: 0 6px 6px 0;
    font-size: 16px;
    line-height: 1.32;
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
  .grid-2 > *, .grid-3 > * {
    min-width: 0;
  }
  .card {
    background-color: #f8fafc;
    border: 1px solid #e2e8f0;
    border-top: 4px solid #2563eb;
    border-radius: 8px;
    padding: 10px 14px;
    font-size: 17.5px;
    line-height: 1.3;
  }
  .card h3 {
    margin-top: 0;
    margin-bottom: 6px;
    font-size: 19.5px;
    color: #1e3a8a;
  }
  .card ul, .card ol {
    margin: 0;
    padding-left: 18px;
  }
  .card li {
    margin-bottom: 4px;
    line-height: 1.3;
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
    font-size: 17.5px;
    line-height: 1.3;
  }
  .card-blue h3 {
    margin-top: 0;
    margin-bottom: 6px;
    font-size: 19.5px;
    color: #1d4ed8;
  }
  .card-blue ul, .card-red ul, .card-green ul {
    margin: 0;
    padding-left: 18px;
  }
  .card-blue li, .card-red li, .card-green li {
    margin-bottom: 4px;
    line-height: 1.3;
  }
  .card-red {
    background-color: #fef2f2;
    border: 1px solid #fecaca;
    border-top: 4px solid #dc2626;
    border-radius: 8px;
    padding: 10px 14px;
    font-size: 17.5px;
    line-height: 1.3;
  }
  .card-red h3 {
    margin-top: 0;
    margin-bottom: 6px;
    font-size: 19.5px;
    color: #b91c1c;
  }
  .card-green {
    background-color: #f0fdf4;
    border: 1px solid #bbf7d0;
    border-top: 4px solid #16a34a;
    border-radius: 8px;
    padding: 10px 14px;
    font-size: 17.5px;
    line-height: 1.3;
  }
  .card-green h3 {
    margin-top: 0;
    margin-bottom: 6px;
    font-size: 19.5px;
    color: #15803d;
  }
---

<!-- Slide 20: Karate 2-Tier Architecture & Core Advantages -->

# Phần III-2 — Karate Framework: Triết Lý 2 Tầng Không Boilerplate

<div style="text-align: center; margin: 2px 0 8px 0;">
  <img src="../images/karate-architecture-2tier-vs-3tier.svg" height="115" class="center-img" style="display: block; margin: 0 auto; max-width: 96%; object-fit: contain;" alt="So sánh kiến trúc 2 tầng của Karate và 3 tầng truyền thống" />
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
  <img src="../images/sut-architecture.svg" height="495" class="center-img" style="display: block; margin: 0 auto; max-width: 100%; object-fit: contain;" alt="Sơ đồ kiến trúc SUT EShop và chiến lược bao phủ 3 cấp độ K1, K2, K3" />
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
  <img src="../images/k3-stateful-workflow.svg" height="160" class="center-img" style="display: block; margin: 0 auto; max-width: 98%; object-fit: contain;" alt="Luồng K3 Stateful Shopping Workflow 7 bước và ca bảo mật 401" />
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
