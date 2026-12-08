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
    font-size: 15px;
    line-height: 1.28;
    margin: 5px 0;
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
    font-size: 18.5px;
    line-height: 1.35;
  }
  .video-bar {
    background-color: #eff6ff;
    border: 1px solid #bfdbfe;
    border-left: 5px solid #1d4ed8;
    padding: 7px 14px;
    margin-top: 8px;
    border-radius: 0 6px 6px 0;
    font-size: 16.5px;
    line-height: 1.35;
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
    font-size: 18px;
    line-height: 1.32;
  }
  .card h3 {
    margin-top: 0;
    margin-bottom: 6px;
    font-size: 20px;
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
    font-size: 18px;
    line-height: 1.32;
  }
  .card-blue h3 {
    margin-top: 0;
    margin-bottom: 6px;
    font-size: 20px;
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
    font-size: 18px;
    line-height: 1.32;
  }
  .card-red h3 {
    margin-top: 0;
    margin-bottom: 6px;
    font-size: 20px;
    color: #b91c1c;
  }
  .card-green {
    background-color: #f0fdf4;
    border: 1px solid #bbf7d0;
    border-top: 4px solid #16a34a;
    border-radius: 8px;
    padding: 10px 14px;
    font-size: 18px;
    line-height: 1.32;
  }
  .card-green h3 {
    margin-top: 0;
    margin-bottom: 6px;
    font-size: 20px;
    color: #15803d;
  }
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
  <img src="../images/postman-lifecycle-flow.svg" height="185" class="center-img" style="display: block; margin: 0 auto; max-width: 100%; object-fit: contain;" alt="Vòng đời thực thi Postman và Token Chaining" />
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
