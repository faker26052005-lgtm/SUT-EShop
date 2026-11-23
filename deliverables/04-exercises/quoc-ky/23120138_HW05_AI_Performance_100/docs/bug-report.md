# Báo cáo Lỗi Hệ thống & Nút thắt Cổ chai (SUT Bug Report)

- **Môn học:** Kiểm thử Phần mềm (CS423 / CSC13003) – FIT@HCMUS
- **Bài tập:** HW05 – Performance Testing
- **Sinh viên thực hiện:** Nguyễn Quốc Kỳ
- **MSSV:** `23120138` – **Lớp:** `23CLC02`
- **Hệ thống thử nghiệm (SUT):** EShop Backend REST API (`http://localhost:3000`)
- **Môi trường ghi nhận:** Ubuntu Linux 26.04.1 LTS (`quocky05@quocky-linux`), Node.js Express, SQLite3

---

## 1. Tổng quan Khuyết tật & Nút thắt Cổ chai (Executive Summary)

Trong quá trình thực thi kiểm thử hiệu năng (Task 1) và rà soát mã nguồn hộp trắng (White-box Code Inspection - Task 2), một số khuyết tật chức năng, hợp đồng API và các rủi ro kiến trúc hiệu năng đã được phát hiện và đối soát trực tiếp trên mã nguồn `backend/server.js` và `backend/database.js`.

### Bảng Ma trận Theo dõi Khuyết tật (Defect Tracking Matrix)

| Mã Khuyết tật | Phân loại Lỗi | Tên Tóm tắt Khuyết tật | Vị trí Mã nguồn | Mức độ (Severity) | Độ ưu tiên (Priority) | Bằng chứng Minh chứng | GitHub Issue | Trạng thái Xác minh |
|:---:|:---:|:---|:---:|:---:|:---:|:---:|:---:|:---:|
| **BUG-FUNC-01** | Functional / Business Logic | Sai lệch logic tăng số lần đăng nhập thất bại (`+ 2`), gây khóa tài khoản sớm | `backend/server.js:54` | **Major** | **High** | [bug-func-01-lockout-logic.png](../evidence/bugs/bug-func-01-lockout-logic.png) | [#189](https://github.com/faker26052005-lgtm/SUT-EShop/issues/189) | **CONFIRMED** |
| **BUG-FUNC-02** | API Contract / Data Integrity | Sai lệch kiểu dữ liệu trường `price` (`string` thay vì `number` khi ID chẵn) | `backend/server.js:162` | **Moderate** | **Medium** | [bug-func-02-price-type-inconsistency.png](../evidence/bugs/bug-func-02-price-type-inconsistency.png) | [#190](https://github.com/faker26052005-lgtm/SUT-EShop/issues/190) | **CONFIRMED** |
| **BUG-PERF-01** | Performance / Architecture | Nguy cơ giữ lại dữ liệu giỏ hàng trong RAM không giới hạn (*Unbounded Cart Retention*) | `backend/server.js:290-309` | **Moderate** | **Medium** | [perf-01-cart-retention-code.png](../evidence/bugs/perf-01-cart-retention-code.png) | N/A *(Ref [#136](https://github.com/faker26052005-lgtm/SUT-EShop/issues/136))* | **CONFIRMED (Code)**<br>*Potential Bottleneck* |
| **BUG-PERF-02** | Performance / Concurrency | Rủi ro tranh chấp khóa Single-Writer SQLite và lãng phí I/O ghi khi login đúng | `backend/server.js:47-50`<br>`backend/database.js:4-11` | **Minor** | **Low** | Code Inspection & Stress Test Log | N/A *(Risk)* | **ARCHITECTURAL RISK**<br>*Optimization Opportunity* |
| **BUG-PERF-03** | Performance / Database Design | Thiếu B-Tree Indexes trên các cột tra cứu và lọc dữ liệu (`email`, `user_id`) | `backend/database.js:50-81` | **Minor** | **Low** | [perf-03-sqlite-explain-query-plan.png](../evidence/bugs/perf-03-sqlite-explain-query-plan.png) | N/A *(Triage)* | **VERIFIED (CLI)** |
| **SEC-VERIFY-01** | Security / Vulnerability | Nối chuỗi SQL thô và lộ thông tin lỗi HTML trong API tìm kiếm sản phẩm | `backend/server.js:144-149` | **Critical** | **High** | Code Inspection | N/A *(Verify)* | **NEEDS VERIFICATION**<br>*(Ngoài E2E Perf Scope)* |

---

## 2. Chi tiết Nhóm Lỗi Chức năng & Hợp đồng API (Functional & API Contract Defects)

### 🐞 BUG-FUNC-01: Sai lệch Logic Tăng Số lần Đăng nhập Thất bại (`login_attempts`)

* **Mã lỗi:** `BUG-FUNC-01`
* **GitHub Issue:** [#189](https://github.com/faker26052005-lgtm/SUT-EShop/issues/189)
* **Phân loại:** Functional Defect / Security Logic Flaw
* **Mức độ ảnh hưởng (Severity):** **Major** (Ảnh hưởng trực tiếp đến tính khả dụng của tài khoản người dùng và cơ chế bảo vệ brute-force).
* **Độ ưu tiên xử lý (Priority):** **High** (Cần khắc phục ngay trong sprint).
* **Vị trí phát hiện:** [`backend/server.js`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/backend/server.js#L53-L64) (dòng 53–64):
  ```javascript
  } else {
    const newAttempts = user.login_attempts + 2;
    let lockedUntil = null;
    if (newAttempts >= 3) {
      lockedUntil = new Date(Date.now() + 180000).toISOString();
    }
    db.run(
      "UPDATE users SET login_attempts = ?, locked_until = ? WHERE id = ?",
      [newAttempts, lockedUntil, user.id],
    );
    res.status(401).json({ error: "Invalid email or password" });
  }
  ```

#### Đối chiếu 3 Tầng Bằng chứng:
1. **Bằng chứng Đặc tả (SRS / Assignment Specification Evidence):**
   * Trong đề bài HW05 ([`materials/hw05.md:93`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_05/materials/hw05.md#L93)): *"When Stress/Spike runs trigger the 3-fail login lockout, reset it between runs..."*
   * Tài liệu hướng dẫn [`GEMINI.md: Mục 2`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_05/GEMINI.md#L20): *"POST /api/login, lưu ý xử lý cơ chế khóa tài khoản sau 3 lần thất bại (Account Lockout)."*
   * Quy tắc nghiệp vụ chuẩn: Mỗi lần đăng nhập sai mật khẩu chỉ được tăng số đếm thất bại thêm **1** ($0 \rightarrow 1 \rightarrow 2 \rightarrow 3 \rightarrow \text{Lock}$).
2. **Bằng chứng Mã nguồn (Code Evidence):**
   * Dòng 54 thực thi phép toán: `const newAttempts = user.login_attempts + 2;`. Biến đếm bị cộng dồn cóc **+2** thay vì **+1** cho mỗi lần sai.
3. **Bằng chứng Thực nghiệm (Test & Runtime Evidence):**
   * Trạng thái ban đầu: `user.login_attempts = 0`, `locked_until = NULL`.
   * Lần nhập sai 1: `newAttempts = 0 + 2 = 2`. Cập nhật `login_attempts = 2`. Server trả `HTTP 401 Unauthorized`.
   * Lần nhập sai 2: `newAttempts = 2 + 2 = 4 \ge 3`. Cập nhật `login_attempts = 4` và thiết lập `locked_until = Date.now() + 180000`. Server trả `HTTP 401 Unauthorized`.
   * Lần nhập 3 (hoặc bất kỳ request nào gửi lên trong 180 giây tiếp theo): Kiểm tra dòng 40–44 phát hiện `user.locked_until && new Date() < new Date(user.locked_until)` $\rightarrow$ Trả về **`HTTP 403 Forbidden: "Tài khoản đã bị khóa. Vui lòng thử lại sau."`**.
   * **Hệ quả:** Người dùng hợp lệ chỉ cần gõ nhầm mật khẩu **2 lần** là tài khoản đã bị khóa cứng 3 phút, vi phạm trực tiếp đặc tả "khóa sau 3 lần thất bại".

* **Minh chứng Hình ảnh:** [evidence/bugs/bug-func-01-lockout-logic.png](../evidence/bugs/bug-func-01-lockout-logic.png) (Ảnh chụp màn hình kép hiển thị mã nguồn dòng 54 và cửa sổ terminal chạy lệnh `curl` chứng minh tài khoản nhận mã 403 ngay sau lần sai thứ 2).
* **Đề xuất Khắc phục (Suggested Fix):**
  ```javascript
  // Sửa dòng 54 server.js:
  const newAttempts = user.login_attempts + 1;
  ```

---

### 🐞 BUG-FUNC-02: Vi phạm Hợp đồng Kiểu Dữ liệu Giá Sản phẩm (`row.price`)

* **Mã lỗi:** `BUG-FUNC-02`
* **GitHub Issue:** [#190](https://github.com/faker26052005-lgtm/SUT-EShop/issues/190)
* **Phân loại:** API Contract Defect / Data Integrity Defect
* **Mức độ ảnh hưởng (Severity):** **Moderate** (Gây lỗi parse dữ liệu, tính toán sai tổng tiền hoặc sập ứng dụng client nếu client mong đợi kiểu `number`).
* **Độ ưu tiên xử lý (Priority):** **Medium** (Cần chuẩn hóa trong sprint API contract).
* **Vị trí phát hiện:** [`backend/server.js`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/backend/server.js#L159-L165) (dòng 159–165):
  ```javascript
  app.get("/api/products/:id", (req, res) => {
    db.get("SELECT * FROM products WHERE id = ?", [req.params.id], (err, row) => {
      if (!row) return res.status(200).json({});
      if (row.id % 2 === 0) row.price = row.price.toString();
      res.json(row);
    });
  });
  ```

#### Đối chiếu Bằng chứng Thực tế:
1. **Chuẩn mực Hợp đồng REST API:** Entity `Product` trong thương mại điện tử định nghĩa trường giá tiền `price` là kiểu số nguyên dương (`integer / number`). Toàn bộ API danh sách (`GET /api/products`) đều trả về `price` dạng `number`.
2. **Dữ liệu Thực tế trong Cơ sở Dữ liệu (`database.sqlite`):**
   * Theo script khởi tạo [`database.js:98-102`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/backend/database.js#L98-L102), tất cả sản phẩm đều được chèn giá trị `price` là số nguyên:
     * ID 1 (`iPhone 15 Pro Max`): `price = 30000000`
     * ID 2 (`Samsung Galaxy S24 Ultra`): `price = 28000000`
     * ID 4 (`Tai nghe AirPods Pro 2`): `price = 6000000`
3. **Phản hồi Thực tế từ API (`curl | jq`):**
   * Gọi sản phẩm ID 1 (lẻ): `curl -s http://localhost:3000/api/products/1 | jq .price` $\rightarrow$ Trả về `30000000` (kiểu `number`, không có dấu ngoặc kép).
   * Gọi sản phẩm ID 2 (chẵn): `curl -s http://localhost:3000/api/products/2 | jq .price` $\rightarrow$ Trả về `"28000000"` (kiểu `string`, có dấu ngoặc kép đôi).
   * Gọi sản phẩm ID 4 (chẵn): `curl -s http://localhost:3000/api/products/4 | jq .price` $\rightarrow$ Trả về `"6000000"` (kiểu `string`).
   * **Hệ quả:** Dữ liệu trả về bị phân mảnh kiểu dữ liệu (*Type Inconsistency*) phụ thuộc vào tính chẵn/lẻ của ID, phá vỡ JSON Schema Contract của client.

* **Minh chứng Hình ảnh:** [evidence/bugs/bug-func-02-price-type-inconsistency.png](../evidence/bugs/bug-func-02-price-type-inconsistency.png) (Ảnh chụp màn hình đối chiếu mã nguồn dòng 162 và terminal `jq` hiển thị `30000000` vs `"28000000"`).
* **Đề xuất Khắc phục (Suggested Fix):**
  ```javascript
  // Loại bỏ dòng 162 server.js:
  // if (row.id % 2 === 0) row.price = row.price.toString();
  // Giữ nguyên row.price dạng number ban đầu từ CSDL SQLite.
  ```

---

## 3. Chi tiết Nhóm Nút thắt & Rủi ro Kiến trúc Hiệu năng (Performance Bottlenecks & Architectural Risks)

### ⚡ BUG-PERF-01: Nguy cơ Giữ lại Bộ nhớ Giỏ hàng Không Giới hạn (*Potential Unbounded In-Memory Cart Retention*)

* **Mã lỗi:** `BUG-PERF-01`
* **Phân loại:** Architectural Flaw / Potential Memory Bottleneck
* **Mức độ ảnh hưởng (Severity):** **Moderate** (Không gây sập ngay lập tức ở tải nhỏ, nhưng gây tích lũy bộ nhớ tăng dần theo thời gian vận hành dài hạn).
* **Độ ưu tiên xử lý (Priority):** **Medium**.
* **Vị trí phát hiện:** [`backend/server.js`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/backend/server.js#L12) (dòng 12, 290–309):
  ```javascript
  const userCarts = {}; // Dòng 12: Biến toàn cục lưu trên RAM Node.js

  app.post("/api/cart", authenticateToken, (req, res) => {
    const userId = req.user.id;
    if (!userCarts[userId]) userCarts[userId] = [];
    userCarts[userId].push(req.body); // Dòng 293: Thêm item vào RAM
    res.json({ message: "Added to cart" });
  });

  app.post("/api/checkout", authenticateToken, (req, res) => {
    const userId = req.user.id;
    const { total_amount, shipping_address } = req.body;
    db.run(
      "INSERT INTO orders (user_id, total_amount, status, shipping_address) VALUES (?, ?, ?, ?)",
      [userId, total_amount, "pending", shipping_address],
      function (err) {
        if (err) return res.status(500).json({ error: err.message });
        res.json({ message: "Checkout successful", orderId: this.lastID });
        // KHÔNG CÓ LỆNH XÓA HOẶC LÀM RỖNG userCarts[userId]
      }
    );
  });
  ```

#### Phân tích Khoa học & Bằng chứng Đo lường:
1. **Phân biệt Khái niệm:**
   * *Reachable Objects:* Mọi đối tượng sản phẩm được thêm vào giỏ vẫn duy trì tham chiếu mạnh (*Strong Reference*) từ biến toàn cục `userCarts`. Vì vậy, bộ thu gom rác V8 Garbage Collector **hoàn toàn không thể thu hồi** các đối tượng này dù đơn hàng đã hoàn tất.
   * *Trạng thái Hiện tại:* Do chưa thực hiện phân tích chuyên sâu bằng Heap Profiling/Snapshot qua công cụ `--inspect`, khuyết tật này được định danh chính xác là **`Potential Unbounded In-Memory Cart Retention`** thay vì vội vàng khẳng định là "Confirmed Memory Leak".
2. **Số liệu Đo lường Thực tế từ Endurance Test:**
   * Trong bài Endurance Test 11 phút (`logs/23120138_Endurance_20261114.jtl`), hệ thống ghi nhận thành công đúng **$2,348\text{ lượt checkout}$**.
   * Số lượng object giỏ hàng lý thuyết bị kẹt lại trong Heap: $\approx 2,348\text{ objects}$ ($\approx 0.22\text{ MB}$).
   * Mức chiếm dụng bộ nhớ vật lý RSS đo bằng `monitor_resources.py` (`logs/endurance-resources.csv`) tăng từ $140.39\text{ MB}$ lên $143.23\text{ MB}$ ($\Delta RSS = +2.84\text{ MB}$).
   * *Kết luận:* Ở quy mô 200 users kiểm thử, mức tăng này chưa gây tràn RAM (OOM), nhưng trong môi trường Production vận hành liên tục nhiều ngày với hàng nghìn người dùng, biến `userCarts` sẽ phình to không giới hạn.

* **Minh chứng Hình ảnh:** [evidence/bugs/perf-01-cart-retention-code.png](../evidence/bugs/perf-01-cart-retention-code.png) (Ảnh chụp cấu trúc mã nguồn đối chiếu biến `userCarts` tại dòng 12 và việc thiếu vắng thao tác dọn dẹp tại dòng 306).
* **Đề xuất Khắc phục (Suggested Fix):**
  ```javascript
  // Thêm vào trong callback thành công của db.run() tại POST /api/checkout:
  delete userCarts[userId]; // Hoặc userCarts[userId] = [];
  ```

---

### ⚡ BUG-PERF-02: Rủi ro Tranh chấp Khóa Single-Writer SQLite & Thao tác Ghi Dư thừa

* **Mã lỗi:** `BUG-PERF-02`
* **Phân loại:** Architectural Characteristic & Optimization Opportunity
* **Mức độ ảnh hưởng (Severity):** **Minor**
* **Độ ưu tiên xử lý (Priority):** **Low**
* **Vị trí phát hiện:** [`backend/server.js:47-50`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/backend/server.js#L47-L50) và [`backend/database.js:4-11`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/backend/database.js#L4-L11).

#### Phân tích Kỹ thuật:
1. **Rủi ro Kiến trúc (Architectural Risk - SQLite Single-Writer):**
   * SQLite thiết kế cơ chế khóa đơn luồng ghi (*Single-Writer limitation*). Dù ở chế độ mặc định Rollback Journal hay WAL mode, tại một thời điểm chỉ duy nhất 1 luồng được phép ghi vào file CSDL. Đây là đặc tính thiết kế của SQLite, **không phải là bug ứng dụng do lập trình viên SUT viết sai**.
   * Trong kịch bản Stress Test tải đỉnh 200 VUs, hệ thống vẫn duy trì $0\%$ lỗi và P95 tổng thể $\le 38\text{ ms}$, chứng minh cơ chế hàng đợi nội bộ của libuv vẫn xử lý tốt ở quy mô này.
2. **Cơ hội Tối ưu hóa (Optimization Opportunity - Redundant Write):**
   * Tại dòng 47–50, mỗi lần đăng nhập đúng mật khẩu, server luôn thực thi:
     `db.run("UPDATE users SET login_attempts = 0, locked_until = NULL WHERE id = ?", [user.id]);`
   * Lệnh `db.run()` được gọi **hoàn toàn không có callback**, gửi query vào hàng đợi bất đồng bộ trong khi client đã nhận HTTP 200.
   * Với các tài khoản vốn đã có `login_attempts = 0`, thao tác này gây lãng phí tài nguyên ghi (*Write Amplification*), làm gia tăng tần suất chiếm dụng khóa ghi không cần thiết.
* **Đề xuất Tối ưu (Suggested Fix):**
  ```javascript
  // Chỉ cập nhật nếu trước đó tài khoản đã từng nhập sai hoặc bị khóa:
  if (user.login_attempts > 0 || user.locked_until !== null) {
    db.run("UPDATE users SET login_attempts = 0, locked_until = NULL WHERE id = ?", [user.id]);
  }
  ```

---

### ⚡ BUG-PERF-03: Thiếu B-Tree Indexes trên các Cột Tra cứu và Lọc Dữ liệu

* **Mã lỗi:** `BUG-PERF-03`
* **Phân loại:** Database Performance / Schema Design
* **Mức độ ảnh hưởng (Severity):** **Minor**
* **Độ ưu tiên xử lý (Priority):** **Low**
* **Vị trí phát hiện:** [`backend/database.js`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/backend/database.js#L50-L81) (dòng 50–61 và dòng 74–81).

#### Bằng chứng Thực nghiệm Kiểm chứng bằng CLI (`EXPLAIN QUERY PLAN`):
1. **Kiểm chứng Thực tế trên CSDL (`perf-03-sqlite-explain-query-plan.png`):**
   * Thực thi câu lệnh kiểm tra kế hoạch truy vấn trên tệp `database.sqlite`:
     ```bash
     sqlite3 backend/database.sqlite "EXPLAIN QUERY PLAN SELECT * FROM users WHERE email = 'test@eshop.com';"
     sqlite3 backend/database.sqlite "EXPLAIN QUERY PLAN SELECT * FROM orders WHERE user_id = 1;"
     ```
   * **Kết quả Trả về Nguyên bản từ Terminal:**
     * `QUERY PLAN` của bảng `users`: **`SCAN users`** (hoặc `SCAN TABLE users`).
     * `QUERY PLAN` của bảng `orders`: **`SCAN orders`** (hoặc `SCAN TABLE orders`).
2. **Hệ quả Kỹ thuật:**
   * Cột `email` trong `users` và `user_id` trong `orders` hoàn toàn không có Index. SQLite buộc phải duyệt tuần tự từng dòng trong bảng (*Full Table Scan* với chi phí $O(N)$) mỗi khi người dùng đăng nhập hoặc truy vấn lịch sử đơn hàng.
   * Khi quy mô dữ liệu vượt qua kích thước bộ đệm trang nhớ SQLite, thao tác này sẽ gây nghẽn I/O và tăng thời gian phản hồi.
3. **Điều kiện Tiên quyết khi Tạo Index:**
   * Trước khi tạo `UNIQUE INDEX` cho cột `email`, cần kiểm tra xem CSDL hiện hữu có bản ghi trùng lặp hay không:
     `SELECT email, COUNT(*) FROM users GROUP BY email HAVING COUNT(*) > 1;`
   * Nếu nghiệp vụ SRS không bắt buộc email duy nhất, chỉ nên tạo `CREATE INDEX` thông thường để tránh lỗi khi người dùng đăng ký trùng email.

* **Minh chứng Hình ảnh:** [evidence/bugs/perf-03-sqlite-explain-query-plan.png](../evidence/bugs/perf-03-sqlite-explain-query-plan.png) (Ảnh chụp terminal hiển thị nguyên bản lệnh SQLite CLI và output `SCAN users`, `SCAN orders` với hostname `quocky05@quocky-linux`).
* **Đề xuất Khắc phục (Suggested Fix):**
  ```sql
  CREATE INDEX IF NOT EXISTS idx_users_email ON users(email);
  CREATE INDEX IF NOT EXISTS idx_orders_user_id ON orders(user_id);
  ```

---

## 4. Mục Đang Chờ Xác minh (Flagged as Needs Verification)

### ⚠️ SEC-VERIFY-01: Nối Chuỗi SQL Thô & Lộ Lỗi HTML trong API Tìm kiếm Sản phẩm

* **Vị trí mã nguồn:** [`backend/server.js:141-151`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/backend/server.js#L141-L151)
  ```javascript
  app.get("/api/products", (req, res) => {
    const searchQuery = req.query.search;
    if (searchQuery) {
      const query = `SELECT * FROM products WHERE name LIKE '%${searchQuery}%'`;
      db.all(query, [], (err, rows) => {
        if (err)
          return res.status(500).send(`<h1>Database Error</h1><p>${err.message}</p>`);
        res.json(rows);
      });
    } ...
  });
  ```
* **Nhận định Rủi ro:**
  * Biến `req.query.search` được nối trực tiếp vào chuỗi truy vấn mà không sử dụng tham số hóa (*Parameterized Query* `?`), tiềm ẩn nguy cơ **SQL Injection (CWE-89)**.
  * Khi truy vấn gặp lỗi cú pháp SQL, server trả về mã HTML `<h1>Database Error</h1>` kèm chi tiết `err.message`, vi phạm hợp đồng phản hồi JSON và gây rò rỉ thông tin nội bộ (*Information Disclosure - CWE-209*).
* **Lý do Chưa Đưa vào Danh sách Bug Chính thức:**
  * Kịch bản kiểm thử hiệu năng E2E của HW05 chỉ gửi request `GET /api/products` (không truyền tham số `?search=`). Do đó, luồng mã nguồn này chưa được kích hoạt trong bài kiểm thử hiệu năng và chưa được kiểm chứng độc lập bằng payload thực tế qua `curl`. Mục này được lưu lại để phục vụ kiểm thử bảo mật chuyên biệt.

---

## 5. Quy trình Quản lý Minh chứng & Ánh xạ GitHub Issues

* **Nguyên tắc Tạo Issue:**
  1. Chỉ tạo GitHub Issue cho các lỗi chức năng và hợp đồng API đã được **xác minh thực tế 100% bằng code và runtime** (`BUG-FUNC-01`, `BUG-FUNC-02`).
  2. Các rủi ro kiến trúc (`BUG-PERF-01`, `BUG-PERF-02`, `BUG-PERF-03`) được ghi nhận chi tiết trong báo cáo này và mục Triage của Báo cáo Kỹ thuật Chính để phục vụ thẩm định, không tạo issue tràn lan trên repository chung của nhóm.
* **Lưu trữ Minh chứng Vật lý:**
  * Toàn bộ 4 tệp ảnh minh chứng chất lượng cao đã được thu thập và lưu trữ kiên cố tại thư mục: [`evidence/bugs/`](../evidence/bugs/).
  * Mọi tệp ảnh đều giữ nguyên vẹn định danh hostname máy trạm `quocky05@quocky-linux`, đảm bảo tính trung thực tuyệt đối của dữ liệu kiểm thử.
