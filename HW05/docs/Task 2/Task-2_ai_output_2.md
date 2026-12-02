Dựa trên mã nguồn `database.js` và `server.js` đối chiếu với kết quả benchmark trước đó, có thể thấy rõ lý do vì sao `05 POST /api/apply-coupon` (mean **4,57 ms** ở Load; **1,15 ms** ở Stress 1) và `01 POST /api/login` (mean **3,89 ms** ở Load; **0,99 ms** ở Stress 1) luôn chậm hơn các API khác: cả hai đều đang thực hiện **2 truy vấn SQLite tuần tự** (trong đó `login` có 1 lệnh ghi `UPDATE` không cần thiết) và thiếu index trên các cột lọc dữ liệu.

Dưới đây là 6 tối ưu hóa liên quan đến cơ sở dữ liệu, kèm vị trí áp dụng, hiệu quả kỳ vọng và rủi ro:

---

### 1. Thêm Index cho các cột truy vấn thường xuyên

* **Áp dụng ở đâu:** Trong `initDatabase()` của `database.js`, ngay sau khi tạo bảng:


```sql
CREATE UNIQUE INDEX idx_users_email ON users(email);
CREATE INDEX idx_orders_user_id_desc ON orders(user_id, id DESC);
CREATE INDEX idx_coupon_usage_lookup ON coupon_usage(coupon_id, user_id);

```


*Lưu ý:* `users.id` (dùng ở `/api/users/me`) đã là `PRIMARY KEY`, và `coupons.code` (dùng ở `/api/apply-coupon`) đã có `UNIQUE` nên SQLite tự tạo index sẵn; không cần thêm index cho 2 cột này.


* **Hiệu quả kỳ vọng:**
* Với dữ liệu test hiện tại (100 user, bảng `orders` và `coupon_usage` gần như rỗng hoặc rất ít dòng), **hiệu quả tức thì sẽ rất nhỏ** (giảm vài phần trăm độ trễ trên `login`, `my-orders`, `apply-coupon`) vì SQLite quét toàn bảng vài trăm dòng trên RAM rất nhanh.
* Tuy nhiên, khi dữ liệu tăng lên hàng chục nghìn user/đơn hàng, index sẽ giúp độ trễ của 3 API này giữ nguyên mức **~1–2 ms** thay vì tăng tuyến tính $O(N)$ theo kích thước bảng.


* **Rủi ro:** Tăng nhẹ dung lượng file `.sqlite` và làm chậm một chút các thao tác ghi (`INSERT`/`UPDATE`/`DELETE`). Ngoài ra, thêm `UNIQUE INDEX` trên `users(email)` sẽ khiến API `/api/register` trả lỗi nếu có email trùng (trước đây bảng `users` không ràng buộc `UNIQUE` cho `email`).



---

### 2. Loại bỏ lệnh `UPDATE` thừa trong `POST /api/login`

* **Áp dụng ở đâu:** Trong route `POST /api/login` của `server.js`. Hiện tại, mỗi lần đăng nhập thành công đều chạy vô điều kiện `UPDATE users SET login_attempts = 0, locked_until = NULL WHERE id = ?`. Sửa lại thành chỉ ghi khi cần thiết:


```javascript
if (user.login_attempts > 0 || user.locked_until !== null) {
  db.run("UPDATE users SET login_attempts = 0, locked_until = NULL WHERE id = ?", [user.id]);
}

```


* **Hiệu quả kỳ vọng:** **Rất cao** trên bài test hiện tại. Trong toàn bộ 5 API của workflow JMeter, lệnh `UPDATE` này là **tác vụ ghi DB duy nhất** (~680 lần ghi/giây ở Stress 2 và Spike). Bỏ lệnh ghi thừa này biến toàn bộ benchmark thành 100% read-only trên DB, loại bỏ hoàn toàn khóa ghi (write lock) và đĩa I/O (fsync), giúp giảm trực tiếp độ trễ `01 POST /api/login` xuống ngang `02 GET /api/users/me` và giảm tải Event Loop/libuv.
* **Rủi ro:** Hầu như không có rủi ro nghiệp vụ vì nếu `login_attempts` đã là `0` và `locked_until` đã là `NULL` thì giá trị không đổi.

---

### 3. Bật chế độ WAL và tinh chỉnh `PRAGMA` cho SQLite

* **Áp dụng ở đâu:** Trong callback kết nối của `database.js` (ngay sau `new sqlite3.Database(...)`):


```javascript
db.exec(`
  PRAGMA journal_mode = WAL;
  PRAGMA synchronous = NORMAL;
  PRAGMA busy_timeout = 5000;
  PRAGMA cache_size = -64000; -- ~64 MB page cache
`);

```


* **Hiệu quả kỳ vọng:**
* Chế độ mặc định (`DELETE`) khóa toàn bộ file DB khi có lệnh ghi (như `UPDATE` ở `/api/login` hay `INSERT` ở `/api/checkout`), buộc các truy vấn đọc phải chờ. Bật `WAL` + `synchronous = NORMAL` cho phép **đọc và ghi đồng thời**, giảm mạnh I/O đĩa khi có tải ghi cao.
* Trên Stress 2/Spike, nếu vẫn giữ lệnh ghi hoặc mở rộng thêm API `checkout`, WAL giúp tránh tình trạng nghẽn hàng đợi DB và triệt tiêu lỗi `SQLITE_BUSY` khi chạy nhiều tiến trình (Cluster).


* **Rủi ro:**
* `synchronous = NORMAL` trong WAL vẫn an toàn khi ứng dụng crash, nhưng có rủi ro rất nhỏ mất vài giao dịch cuối cùng nếu **mất điện đột ngột / crash hệ điều hành**.
* File WAL (`database.sqlite-wal`) có thể phình to nếu có truy vấn đọc chạy quá lâu chặn tiến trình checkpoint.



---

### 4. Bỏ `.verbose()` của thư viện `sqlite3`

* **Áp dụng ở đâu:** Dòng 1 của `database.js`: đổi `require('sqlite3').verbose()` thành `require('sqlite3')`.


* **Hiệu quả kỳ vọng:** Chế độ `.verbose()` ép `node-sqlite3` tạo và lưu long stack trace cho **mọi truy vấn SQL** — tốn CPU trên chính Event Loop đơn luồng (vốn đang bão hòa ở **5,8% – 6,2% CPU** trong Stress 2 và Spike) và tăng áp lực lên V8 Garbage Collector (góp phần làm RAM tăng từ **143,9 MB → 218,1 MB**). Tắt `.verbose()` giúp giải phóng một phần CPU Event Loop và giảm GC pause.
* **Rủi ro:** Khi có lỗi SQL trong lúc chạy, stack trace sẽ ngắn hơn (chỉ báo ở lớp driver chứ không truy ngược đầy đủ về dòng gọi trong Express), hơi bất tiện hơn khi debug.

---

### 5. Đánh giá về Connection Pool (và phương án thay thế bằng `better-sqlite3`)

* **Đánh giá Connection Pool cho SQLite:** **Không nên tự xây dựng connection pool truyền thống** cho SQLite. Khác với PostgreSQL/MySQL (mô hình client-server qua mạng), SQLite là DB nhúng đọc/ghi trực tiếp file cục bộ và chỉ cho phép **1 kết nối ghi tại một thời điểm**. Tạo nhiều kết nối `sqlite3.Database` trên cùng một tiến trình Node.js không tăng tốc độ ghi mà còn dễ gây tranh chấp khóa (`SQLITE_BUSY`).
* **Áp dụng thay thế hiệu quả hơn:**
* **Ngắn hạn (giữ SQLite):** Chuyển từ `sqlite3` (bất đồng bộ qua libuv threadpool mặc định chỉ có 4 luồng, tốn chi phí chuyển ngữ cảnh C++/JS) sang `better-sqlite3` (đồng bộ trực tiếp trên C++ kèm cache prepared statement) trong `database.js` và `server.js`.


* **Dài hạn (khi cần scale-out):** Chuyển sang PostgreSQL/MySQL và dùng connection pool thực thụ (ví dụ `pg.Pool` với `max: 20–50`).


* **Hiệu quả kỳ vọng:** Với các truy vấn cực ngắn (< 1 ms) như của EShop, `better-sqlite3` thường nhanh hơn `node-sqlite3` nhiều lần do bỏ qua hoàn toàn hàng đợi libuv threadpool, giảm độ trễ p95 ở tải cao.
* **Rủi ro:** Vì `better-sqlite3` chạy đồng bộ, nếu có truy vấn nặng (như `GET /api/admin/orders` JOIN toàn bộ bảng hoặc `LIKE '%...%'` ở `/api/products`) thì sẽ chặn trực tiếp Event Loop. Đồng thời phải viết lại toàn bộ code callback `db.get/all/run` trong `server.js`.



---

### 6. Cache in-memory cho bảng `coupons` (và `products`/`categories`)

* **Áp dụng ở đâu:** Trong `server.js` tại `POST /api/apply-coupon` (và xóa/cập nhật cache tại `POST/DELETE /api/admin/coupons`). Bảng `coupons` chỉ có 4 dòng dữ liệu tĩnh nhưng đang bị truy vấn DB mỗi lần gọi `/api/apply-coupon`.


* **Hiệu quả kỳ vọng:** Giảm một nửa số truy vấn DB của `05 POST /api/apply-coupon` (từ 2 truy vấn xuống còn 1 truy vấn kiểm tra `coupon_usage`), kéo độ trễ của endpoint chậm nhất này (**4,57 ms** ở Load; **1,15 ms** ở Stress 1) xuống tiệm cận các API khác.
* **Rủi ro:** Dữ liệu cache bị cũ (stale data) nếu có tiến trình khác sửa trực tiếp DB mà không đi qua API admin, hoặc khi chạy nhiều tiến trình Node.js (Cluster) mà không đồng bộ cache qua Redis.

---

> **Lưu ý thêm ngoài hiệu năng:** Trong `server.js`, endpoint `GET /api/products?search=...` đang nối chuỗi SQL trực tiếp (`WHERE name LIKE '%${searchQuery}%'`) gây lỗ hổng **SQL Injection**, cần đổi sang parameterized query (`LIKE ?`). Ngoài ra, `initDatabase()` trong `database.js` đang `DROP TABLE` mỗi lần khởi động lại server — cần tách riêng script seed để tránh mất dữ liệu khi restart.
