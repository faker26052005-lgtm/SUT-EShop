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
    font-size: 16px;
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
