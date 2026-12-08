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
    font-size: 17.5px;
    line-height: 1.34;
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
  <img src="../images/pact-deployment-gate.svg" height="145" class="center-img" style="display: block; margin: 0 auto; max-width: 96%; object-fit: contain;" alt="Quy trình Pact Deployment Gate trong CI/CD" />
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
  <img src="../images/pact-c3-runner-architecture.svg" height="335" class="center-img" style="display: block; margin: 0 auto; max-width: 96%; object-fit: contain;" alt="Kiến trúc bộ điều phối CI/CD Runner và Stub Provider cổng 3005" />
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
