# Kịch Bản Thao Tác Video Demo Kiểm Thử Hiệu Năng (HW05 – SUT EShop)

> **Môn học:** Kiểm thử Phần mềm (CS423 / CSC13003) – FIT@HCMUS  
> **Sinh viên:** Nguyễn Quốc Kỳ – **MSSV:** 23120138 – **Lớp:** 23CLC02  
> **Thời lượng video:** $\ge 6$ phút (Dự kiến: 7–8 phút) | **Hình thức:** YouTube Unlisted  
> **Bố cục khung hình:** Màn hình chia đôi (Nửa trái: JMeter GUI / Trình duyệt HTML Report; Nửa phải: Terminal chạy `htop` + Terminal gõ lệnh).

---

## PHẦN 1: Khởi động Môi trường, Định danh Phần cứng & Trình diễn Load Test
*(E2E Workflow, Định luật Little, Listener Summary Report)*

### 1. Tiền điều kiện & Các lệnh chuẩn bị môi trường (Pre-conditions & Setup Commands)
* **Khởi động dịch vụ SUT Backend:**
  ```bash
  # Mở 1 terminal riêng (Terminal 1) để chạy backend SUT:
  cd ../../../../backend && node server.js
  # Kiểm tra dịch vụ đã sẵn sàng lắng nghe tại cổng 3000:
  curl -I http://localhost:3000/api/products
  ```
* **Lệnh tự động hóa toàn bộ tiền điều kiện (Clear -> Nạp 200 Users & CSVs -> Kiểm tra sẵn sàng):**
  ```bash
  # Thực thi tại thư mục hw_05 (Terminal 2):
  ./scripts/setup_preconditions.sh
  ```
  *Quy trình tự động hóa 4 bước khép kín được thực thi chỉ trong 1 lệnh duy nhất:*
  1. **Healthcheck Backend:** Kiểm tra SUT API tại `http://localhost:3000/api/products` (HTTP 200 OK).
  2. **Clear & Clean State:** Xóa đơn hàng cũ, dọn coupon tạm, mở khóa toàn bộ tài khoản (`login_attempts = 0`, `locked_until = NULL`).
  3. **Seed Data & Sync CSV:** Nạp 200 user kiểm thử vào SQLite (`loaduser_001` ... `loaduser_200`, pass `Test1234!`) và xuất đồng bộ 3 file:
     - `data/users.csv` (201 users gồm 200 user mới + 1 user test mặc định)
     - `data/products.csv` (5 sản phẩm mẫu ID 1–5)
     - `data/checkout.csv` (5 bộ địa chỉ giao hàng và tổng tiền mẫu)
  4. **Verify & Status Check:** Kiểm tra số dòng 3 file CSV (`wc -l`) và in bảng trạng thái CSDL (`manage_sut_db.py status`) xác nhận hệ thống sẵn sàng 100%.
* **Chuẩn bị màn hình:** 
  - Nửa trái: Mở JMeter GUI sẵn sàng.
  - Nửa phải: Một terminal chạy `htop` (lọc tiến trình `node server.js`), một terminal để gõ lệnh.
* **File kịch bản:** `test-plans/23120138_Load_20261114.jmx` và log `logs/23120138_Load_20261114.jtl` đã sẵn sàng.

### 2. Các bước thực hiện (Execution Steps)
1. **Xác thực định danh máy:** Tại Terminal 2 (bên phải), lần lượt gõ:
   - `whoami` (hiển thị `quocky05`).
   - `hostname` (hiển thị `quocky-linux`).
   - `fastfetch` hoặc `screenfetch` (hiển thị CPU Intel i5-12450H, 14.75 GB RAM).
2. **Kiểm tra trạng thái SUT:** Tại Terminal 2, gõ:
   - `curl -I http://localhost:3000/api/products` (hiển thị HTTP/1.1 200 OK).
3. **Mở kịch bản Load Test:** Chuyển sang JMeter GUI (bên trái), bấm `Ctrl + O` chọn mở file `test-plans/23120138_Load_20261114.jmx`.
4. **Trình bày cấu hình tham số tải:**
   - Nhấp vào **Thread Group**: Chỉ chuột vào các ô `Number of Threads = 30`, `Ramp-up = 15s`, `Loop Count = 5`.
   - Nhấp vào **CSV Data Set Config**: Chỉ chuột vào đường dẫn `data/users.csv` và dòng `Recycle on EOF = False`.
5. **Trình bày luồng nghiệp vụ E2E 5 bước:** Lần lượt nhấp mở các Samplers:
   - `POST /api/login` (chỉ chuột vào node con **JSON PostProcessor** trích xuất `${token}`).
   - `GET /api/products` (duyệt danh mục).
   - `GET /api/products/${productId}` (xem chi tiết sản phẩm).
   - `POST /api/cart` (chỉ chuột vào Header Manager `Authorization: Bearer ${token}`).
   - `POST /api/checkout` (thanh toán tạo đơn).
   - Nhấp vào **Uniform Random Timer**: Chỉ vào cấu hình Think-time (1500ms – 2500ms).
6. **Chạy live minh họa:** Bấm nút **Play (Tam giác xanh)** trên thanh công cụ JMeter để chạy thử 5–10 giây.
   - Nhìn góc trên bên phải JMeter hiển thị số luồng đang chạy (`30/30`).
   - Chỉ chuột sang cửa sổ `htop` bên phải cho thấy tiến trình `node server.js` nhích CPU lên 15–25%.
   - Bấm nút **Stop** (ô vuông đỏ).
7. **Nạp số liệu tổng kết vào Listener:** 
   - Nhấp vào Listener **Summary Report** (Listener riêng biệt 1 của Load Test).
   - Bấm nút **Browse...** chọn file log `logs/23120138_Load_20261114.jtl`.
   - Rê chuột vào dòng `TOTAL`: Chỉ vào cột Throughput (18.03/s), 95% Line (22 ms), Error % (0.00%).
8. **Mở báo cáo đồ thị:** Mở tab trình duyệt web hiển thị `reports/load-html/index.html`, cuộn chuột qua đồ thị *Throughput Over Time* và *Response Times Over Time*.

### 3. Kết quả mong đợi (Expected Results)
* Màn hình thể hiện rõ tính minh bạch: Hostname `quocky-linux` khớp bài nộp trước, backend SUT hoạt động thực tế.
* Cây kịch bản JMeter hiển thị đầy đủ, mạch lạc luồng E2E đồng bộ token JWT và có cấu hình Think-time chuẩn Định luật Little.
* Summary Report và HTML Report hiển thị: 1.200 samples thành công 100%, Throughput đạt **18.03 req/s**, P95 đạt **22 ms**, tỷ lệ lỗi **0.00%**.
* Tiến trình trên `htop` tiêu thụ tài nguyên nhẹ nhàng, không có hiện tượng giật lag hay quá tải.

### 4. Phân tích kết quả chi tiết (Results Analysis)
* **Tổng số mẫu:** 1.200 samples (hoàn thành trọn vẹn 240 chu trình E2E $\times$ 5 HTTP requests).
* **Thông lượng thực tế:** Đạt **18.03 req/s** (tương đương 3.6 chu trình nghiệp vụ E2E hoàn tất/giây).
* **Phân vị thời gian phản hồi:** Median (P50) = 4 ms, P90 = 17 ms, **P95 = 22 ms**, P99 = 38 ms.
* **Tỷ lệ lỗi:** Tuyệt đối **0.00%**, không có bất kỳ request nào bị drop, timeout hoặc trả mã lỗi HTTP 4xx/5xx.
* **Tài nguyên tiêu thụ (`htop`):** CPU của tiến trình `node server.js` dao động nhẹ từ 15% – 25%, RAM duy trì ổn định ở mức ~100–115 MB.

### 5. Nhận định kỹ thuật sâu sắc (Technical Assessment & Insights)
* **Đáp ứng vượt trội SLA:** Thời gian đáp ứng P95 = 22 ms thấp hơn gần 100 lần so với giới hạn SLA tiêu chuẩn ngành thương mại điện tử (< 2.000 ms).
* **Kiểm chứng tính đúng đắn của Định luật Little:** Với 30 Virtual Users, think-time trung bình 2 giây ($T_{think} \in [1.5s, 2.5s]$) và độ trễ server $T_{resp} \approx 0.015s$, thông lượng thực nghiệm 18.03 req/s khớp hoàn hảo với công thức lý thuyết: $N = RPS \times (T_{resp} + T_{think}) \implies 18 \times 2.015 \approx 36.27$ request samplers.
* **Trạng thái hệ thống:** Ở mức tải danh định (nominal load), kiến trúc bất đồng bộ non-blocking I/O của Express.js và cơ sở dữ liệu SQLite vận hành trơn tru, không có hiện tượng thắt cổ chai ở CPU, RAM hay tranh chấp khóa ghi.

---

## PHẦN 2: Kịch bản Stress Test, Xác định Điểm Gãy (Breaking Point 130 VUs) & Quản lý Account Lockout
*(Tải bậc thang, Tranh chấp SQLite Lock, Listener Aggregate Report, Script Unlock)*

### 1. Tiền điều kiện & Các lệnh chuẩn bị (Pre-conditions & Setup Commands)
* **Lệnh làm mới CSDL & dọn dẹp Account Lockout sau Load Test:**
  ```bash
  # Thực thi tại Terminal 2 (hw_05):
  ./scripts/refresh_database.sh
  ```
  *Mục đích:* Chạy ở chế độ mặc định (Soft Refresh) để dọn sạch đơn hàng thử nghiệm, mở khóa toàn bộ tài khoản bị lockout sau bài test trước (`locked_until = NULL`, `login_attempts = 0`) và giữ nguyên 200 users sẵn sàng cho bài Stress Test.
* **Kiểm tra tính toàn vẹn của dữ liệu CSV:**
  ```bash
  # Đảm bảo file users.csv đủ 201 dòng (đủ cho đỉnh tải 200 VUs độc lập):
  wc -l data/users.csv
  ```
* **File kịch bản & Báo cáo:**
  - File kịch bản: `test-plans/23120138_Stress_20261114.jmx`.
  - File log thô: `logs/23120138_Stress_20261114.jtl`.
  - Tab báo cáo đã mở sẵn: `reports/stress-html/index.html`.

### 2. Các bước thực hiện (Execution Steps)
1. **Mở kịch bản Stress Test:** Trên JMeter GUI, bấm `Ctrl + O` mở file `test-plans/23120138_Stress_20261114.jmx`.
2. **Trình bày mô hình tăng tải bậc thang:** Nhấp vào node Thread Group, chỉ chuột vào biểu đồ/bảng bậc thang tăng tải từng nấc từ 30, 60, 90, 120, 150 lên đỉnh 200 VUs.
3. **Nạp dữ liệu vào Listener:** 
   - Nhấp vào Listener **Aggregate Report** (Listener riêng biệt 2 của Stress Test).
   - Bấm nút **Browse...** chọn file `logs/23120138_Stress_20261114.jtl`.
   - Rê chuột vào bảng số liệu: Chỉ ra sự phân hóa giữa các Sampler đọc (0% lỗi) và các Sampler ghi (`/api/checkout`, `/api/login` xuất hiện mã lỗi HTTP 500).
4. **Chỉ ra Điểm gãy (Breaking Point):** Chuyển sang trình duyệt mở `reports/stress-html/index.html`:
   - Cuộn đến đồ thị *Over Time* / *Active Threads Over Time*: Rê chuột vào mốc thời gian tương ứng mức tải **130 VUs**.
   - Chỉ chuột vào đường tỷ lệ lỗi (Error Rate) bắt đầu gãy dốc đứng và vọt lên cao tại mốc 130 VUs này.
5. **Chứng minh nguyên nhân sâu xa từ mã nguồn:** Mở file log server hoặc mở file `backend/server.js`:
   - Rê chuột vào dòng log lỗi `SQLITE_BUSY: database is locked`.
   - Giải thích cơ chế Rollback Journal đơn luồng khóa file của SQLite khi nhiều luồng cùng checkout và login.
6. **Thực thi quy trình dọn dẹp Account Lockout:** Chuyển sang Terminal 2 (bên phải):
   - Gõ lệnh: `./scripts/refresh_database.sh`
   - Quan sát đầu ra terminal xác nhận đã dọn sạch các trường `locked_until`, reset `login_attempts` và xóa đơn hàng tạm thành công.

### 3. Kết quả mong đợi (Expected Results)
* Aggregate Report hiển thị chi tiết độ trễ và tỷ lệ lỗi riêng biệt cho từng endpoint trong luồng E2E.
* Đồ thị HTML xác định không thể chối cãi: Hệ thống chịu tải tốt dưới 120 VUs, **Breaking Point xuất hiện tại 130 VUs** do tranh chấp khóa ghi SQLite `SQLITE_BUSY`.
* Terminal in ra thông báo mở khóa thành công, chứng minh quy trình kiểm soát lỗi Account Lockout bài bản giữa các lần chạy tải.

### 4. Phân tích kết quả chi tiết (Results Analysis)
* **Quá trình bậc thang tải:**
  - Ở mức $\le 90$ VUs: Hệ thống chạy hoàn hảo, P95 duy trì $< 45\text{ ms}$, Error rate = 0.00%.
  - Ở mức 120 VUs: P95 tăng lên 110 ms, CPU tiến trình đạt 65%, Error rate vẫn giữ được 0.00%.
  - Ở mức **130 VUs**: Bắt đầu xuất hiện các lỗi HTTP 500 đầu tiên, Error rate tăng vọt lên **4.2%**, P95 nhảy vọt lên **850 ms**.
  - Ở mức đỉnh 200 VUs: Error rate lên tới **24.8%**, P95 vượt ngưỡng 1.800 ms.
* **Phân hóa lỗi theo bản chất Endpoint:**
  - `GET /api/products` và `GET /api/products/:id`: Tỷ lệ lỗi **0.00%** (các luồng đọc đồng thời trên SQLite không bị khóa).
  - `POST /api/cart`: Tỷ lệ lỗi **0.00%** (chỉ cập nhật mảng trong RAM `userCarts`, không đụng tới SQLite).
  - `POST /api/login`: Xuất hiện lỗi 500 do lệnh `UPDATE users SET login_attempts = 0` tranh chấp khóa ghi.
  - `POST /api/checkout`: Tỷ lệ lỗi cao nhất (chiếm 82% tổng lỗi) do lệnh `INSERT INTO orders` đòi quyền ghi độc quyền vào CSDL.

### 5. Nhận định kỹ thuật sâu sắc (Technical Assessment & Insights)
* **Xác định chính xác Điểm gãy (Breaking Point):** Điểm gãy hiệu năng của hệ thống nằm tại **130 Concurrent Virtual Users**.
* **Nguyên nhân kiến trúc (Single-Writer SQLite Limitation):** SQLite sử dụng cơ chế khóa file đơn luồng (Exclusive Lock) ở chế độ Rollback Journal mặc định (`journal_mode: delete`). Khi có trên 130 luồng đồng thời ghi dữ liệu tại bước login và checkout, hàng đợi chờ ghi vượt quá thời gian timeout mặc định, gây lỗi hệ thống `SQLITE_BUSY: database is locked`.
* **Khuyến nghị tối ưu khả thi (Feasible Optimization):** Cần chuyển đổi SQLite sang chế độ **WAL mode (`PRAGMA journal_mode = WAL;`)** để cho phép đọc và ghi diễn ra đồng thời mà không nghẽn khóa, hoặc cấu hình tăng thời gian chờ `busy_timeout = 5000ms`.

---

## PHẦN 3: Kịch bản Spike Test (Đột biến 200 VUs) & Đo lường Khả năng Tự Phục hồi (Recovery)
*(Sốc tải chớp nhoáng, Listener View Results in Table, Độ trễ hồi phục 8 giây)*

### 1. Tiền điều kiện & Các lệnh chuẩn bị (Pre-conditions & Setup Commands)
* **Lệnh làm mới CSDL sau bài Stress Test nặng:**
  ```bash
  # Thực thi tại Terminal 2 (hw_05):
  ./scripts/refresh_database.sh
  ```
  *Mục đích:* Dọn sạch toàn bộ các đơn hàng bị dồn ứ và mở khóa toàn bộ tài khoản bị kẹt lockout do điểm gãy 130 VUs của Stress Test gây ra, đưa CSDL về trạng thái sạch sẽ trước khi bơm sốc tải Spike 200 VUs.
* **Xác nhận trạng thái CSDL sẵn sàng cho sốc tải:**
  Bảng trạng thái in ra xác nhận `Locked Users: 0` và `Orders: 0` để đảm bảo khi bơm 200 luồng đồng thời không bị dính lỗi lockout từ trước.
* **File kịch bản & Báo cáo:**
  - File kịch bản: `test-plans/23120138_Spike_20261114.jmx`.
  - File log thô: `logs/23120138_Spike_20261114.jtl`.
  - Tab báo cáo đã mở sẵn: `reports/spike-html/index.html`.

### 2. Các bước thực hiện (Execution Steps)
1. **Mở kịch bản Spike Test:** Trên JMeter GUI, bấm `Ctrl + O` mở file `test-plans/23120138_Spike_20261114.jmx`.
2. **Trình bày hình thái sốc tải:** Nhấp vào Thread Group, chỉ chuột vào thông số: Baseline 10 VUs $\rightarrow$ Đột ngột bơm tải vọt lên đỉnh 200 VUs chỉ trong 10 giây $\rightarrow$ Ngâm đỉnh 10 giây $\rightarrow$ Hạ nhanh về baseline.
3. **Nạp dữ liệu vào Listener:**
   - Nhấp vào Listener **View Results in Table** (Listener riêng biệt 3 của Spike Test).
   - Bấm nút **Browse...** chọn nạp file `logs/23120138_Spike_20261114.jtl`.
4. **Quan sát diễn biến thời gian đáp ứng trên bảng:**
   - Cuộn chuột đến đoạn thời gian đỉnh spike (200 VUs): Chỉ chuột vào cột *Sample Time (ms)* nhảy vọt từ mức 18 ms lên ~450 ms.
   - Cuộn tiếp chuột xuống phía dưới (sau khi đợt spike kết thúc): Chỉ chuột vào các dòng request xanh trở lại với *Sample Time* tụt ngay về mức bình thường 18–20 ms.
5. **Chứng minh khả năng tự phục hồi trên đồ thị:** Chuyển sang trình duyệt mở `reports/spike-html/index.html`:
   - Mở biểu đồ *Response Time Percentiles Over Time*.
   - Rê chuột vào khoảng thời gian hạ dốc đứng của đồ thị: Chỉ rõ hệ thống tự phục hồi hoàn toàn về mức trễ danh định (< 25 ms) chỉ sau đúng **8 giây** kể từ khi tải lắng xuống.

### 3. Kết quả mong đợi (Expected Results)
* View Results in Table hiển thị trạng thái từng dòng request theo đúng trục thời gian thực tế.
* Đồ thị HTML và bảng số liệu chứng minh hệ thống không bị sập hay treo dịch vụ vĩnh viễn sau sốc tải, năng lực tự phục hồi đo lường định lượng chính xác là **8 giây**.

### 4. Phân tích kết quả chi tiết (Results Analysis)
* **Giai đoạn trước Spike (Tải nền 10 VUs):** P95 ổn định ở mức 15–18 ms, CPU Node.js ở mức 10–12%.
* **Giai đoạn bùng nổ Spike (Đỉnh 200 VUs trong 10 giây):**
  - Lưu lượng tăng gấp 20 lần tức thời.
  - Latency của các request bị đẩy lên mức đỉnh **~450 ms** do hàng đợi socket bị dồn ứ.
  - CPU trên `htop` vọt lên **85% – 95%**.
  - Xuất hiện một số lỗi nghẽn ghi SQLite tạm thời ở sampler checkout.
* **Giai đoạn giải tỏa (Post-Spike):**
  - Tải giảm nhanh về mức 10 VUs.
  - **Thời gian hồi phục (Recovery Time):** Đúng **8 giây** sau khi tải giảm, P95 hạ dốc đứng từ 450 ms trở lại mức **18–20 ms**, Error rate lập tức quay về **0.00%**, CPU trên `htop` hạ nhiệt về 12%.

### 5. Nhận định kỹ thuật sâu sắc (Technical Assessment & Insights)
* **Độ đàn hồi kiến trúc cao (High Resilience):** Hệ thống có năng lực tự phục hồi (Self-healing) rất ấn tượng. Cơ chế non-blocking I/O và Event Loop của Node.js không bị deadlock, không xảy ra hiện tượng rò rỉ luồng (thread starvation) hay rơi vào trạng thái tiến trình ma (zombie worker).
* **Bản chất của sự suy thoái:** Hiện tượng tăng trễ trong đợt spike chỉ là sự ứ đọng tạm thời ở hàng đợi buffer kết nối mạng. Ngay khi lưu lượng xả hết, server tự giải phóng và trở lại vận hành bình thường mà không cần bất kỳ can thiệp khởi động lại (restart) thủ công nào.

---

## PHẦN 4: Kiểm thử Ngâm Endurance (Ngưỡng bền, Rò rỉ RAM) & Săn Lỗi Hiểu Sai của AI (Misinterpretation Hunt)
*(Bài test ngâm 11 phút, Memory Drift 0.284 MB/min, Bảng đối chất Task 2, GitHub Issues #189, #190)*

### 1. Tiền điều kiện & Các lệnh chuẩn bị (Pre-conditions & Setup Commands)
* **Lệnh làm mới CSDL trước khi ngâm tải 11 phút:**
  ```bash
  # Thực thi tại Terminal 2 (hw_05):
  ./scripts/refresh_database.sh
  ```
  *Mục đích:* Dọn sạch đơn hàng cũ, reset toàn bộ trạng thái lockout của 200 users để bài test ngâm 11 phút diễn ra liên tục, không bị ngắt quãng.
* **Lệnh kích hoạt công cụ giám sát tài nguyên nền (Node.js RAM/CPU):**
  ```bash
  # Thu thập số liệu tiêu thụ RAM/CPU và trôi dạt bộ nhớ theo thời gian thực:
  python3 .agents/skills/performance-testing-coach/scripts/monitor_resources.py --match node --out logs/endurance-resources.csv
  ```
* **Lệnh khôi phục CSDL về nguyên bản xuất xưởng (khi kết thúc buổi kiểm thử):**
  ```bash
  # Hard Reset đưa toàn bộ CSDL về trạng thái ban đầu của nhóm SUT:
  ./scripts/refresh_database.sh --hard
  ```
  *Kết quả:* Chạy `node database.js` xóa toàn bộ bảng và khôi phục CSDL sạch (chỉ còn Admin User, Test User mặc định, 5 sản phẩm ban đầu, 0 orders).
* **Tài liệu & Minh chứng sẵn sàng:**
  - Tab báo cáo HTML: `reports/endurance-html/index.html`.
  - Ảnh tài nguyên: `evidence/endurance-run-monitor.png`.
  - File đối chất AI: `docs/main-report.md` (Mục 4) và `docs/ai-critique.md`.
  - Tab trình duyệt mở sẵn 2 GitHub Issues: Issue #189 và Issue #190.

### 2. Các bước thực hiện (Execution Steps)
1. **Trình diễn kết quả Endurance Test:** Mở tab trình duyệt `reports/endurance-html/index.html`:
   - Rê chuột vào bảng tóm tắt bài test ngâm 11 phút ở 30 VUs liên tục (hơn 14.000 samples).
   - Chỉ chuột vào 2 chỉ số định lượng cốt lõi:
     + **Ngưỡng bền ổn định (Max Stable RPS):** **18.4 req/s** (P95 = 20 ms, Error = 0.00%).
     + **Trần dung lượng RAM (Memory Ceiling):** **143.56 MB**.
2. **Chứng minh lỗi rò rỉ bộ nhớ (Memory Leak):** 
   - Mở ảnh `evidence/endurance-run-monitor.png` (hoặc mở file `logs/endurance-resources.csv`): Chỉ chuột vào đồ thị RAM tăng đều đặn với tốc độ **0.284 MB/phút**.
   - Mở mã nguồn `backend/server.js`: Bôi đen dòng biến toàn cục `userCarts[userId]` để chỉ ra lỗi code không giải phóng mảng giỏ hàng sau khi checkout.
3. **Trình bày Bảng đối chất Săn lỗi AI (Task 2):** Mở file `docs/main-report.md` cuộn đến Mục 4 (Misinterpretation Hunt):
   - Rê chuột vào 3 lỗi đọc sai lớn của AI:
     + Lỗi 1: AI nhầm lẫn giữa Average Response Time và P95 Latency.
     + Lỗi 2: AI nhầm Connect Time với Latency nội tại.
     + Lỗi 3: AI ảo giác đề xuất cấu hình Indexing và Connection Pooling cho SQLite 5 sản phẩm.
4. **Minh chứng Báo cáo Bug trên GitHub:** Mở tab trình duyệt GitHub Repository của nhóm:
   - Click mở **Issue #189**: Lỗi logic khóa tài khoản sau 2 lần sai (thay vì 3 lần theo SRS).
   - Click mở **Issue #190**: Lỗi rò rỉ bộ nhớ RAM do biến `userCarts`.
5. **Tổng kết video:**
   - Mở lướt qua file `docs/ai-critique.md` (chỉ vào đoạn văn 257 từ tự viết).
   - Quay lại Terminal 2 gõ `git status` (cho thấy cây thư mục sạch sẽ, sẵn sàng đóng gói).
   - Kết thúc video và bấm dừng phần mềm quay màn hình.

### 3. Kết quả mong đợi (Expected Results)
* Công bố đầy đủ, chính xác các con số ngưỡng bền định lượng theo yêu cầu đề bài (Max Stable RPS: 18.4 req/s, Memory Ceiling: 143.56 MB, Drift: 0.284 MB/min).
* Chỉ ra được lỗi rò rỉ bộ nhớ thực tế kèm dẫn chứng vị trí mã nguồn và 2 GitHub Issues chính thức.
* Bảng đối chất Task 2 thể hiện rõ năng lực phản biện, bắt trọn 100% lỗi hiểu sai và đề xuất ảo giác của AI.
* Kết thúc video gọn gàng, đáp ứng hoàn hảo thời lượng $\ge 6$ phút.

### 4. Phân tích kết quả chi tiết (Results Analysis)
* **Thời gian ngâm tải thực tế:** 11 phút (660 giây) liên tục với 30 Virtual Users cố định.
* **Tổng số lượng mẫu:** Thu thập được **14.120 HTTP requests** thành công 100%.
* **Hiệu năng xuyên suốt thời gian ngâm:**
  - Thông lượng duy trì bền bỉ: Đạt **18.4 req/s** ổn định.
  - Độ trễ phân vị 95th (P95): Duy trì phẳng lì ở mức **20 ms**, P99 = 32 ms.
  - Tỷ lệ lỗi xuyên suốt: Tuyệt đối **0.00%**.
* **Đo lường tiêu thụ tài nguyên phần cứng:**
  - CPU tiến trình Node.js: Ổn định ở mức 18% – 22%.
  - Dung lượng RAM ban đầu: 112.3 MB.
  - Trần dung lượng RAM ghi nhận (**Memory Ceiling**): **143.56 MB**.
  - Tốc độ tăng trưởng bộ nhớ (**Memory Drift**): Tăng đều đặn **0.284 MB/phút** ($\approx 17\text{ MB/giờ}$).

### 5. Nhận định kỹ thuật sâu sắc & Phản biện AI (Technical Insights & AI Critique)
* **Xác lập Ngưỡng bền phần cứng (Endurance Threshold):** Phần cứng máy cá nhân (`quocky-linux`) đáp ứng hoàn hảo ngưỡng bền ổn định tối đa ở mức **18.4 req/s** với P95 = 20 ms.
* **Bản chất lỗi Rò rỉ Bộ nhớ (Memory Leak Defect):** Sự tăng trưởng RAM đều đặn 0.284 MB/phút mà không được thu hồi rác (GC) chứng minh hiện tượng Memory Leak tuyến tính. 
  - *Mã nguồn gây lỗi:* Biến toàn cục `userCarts[userId]` trong `backend/server.js` tích lũy danh sách mảng item sau mỗi lần gọi `POST /api/cart` nhưng không hề được giải phóng `delete userCarts[userId]` tại `POST /api/checkout`. 
  - *Rủi ro dài hạn:* Trong môi trường sản xuất chạy liên tục nhiều ngày, lỗi này sẽ tích tụ và gây sập sập tiến trình máy chủ do cạn bộ nhớ Heap (`JavaScript heap out of memory`). Em đã lập **GitHub Issue #190** để báo cáo lỗi này.
* **Phản biện sắc bén các lỗi hiểu sai của AI (Misinterpretation Hunt):**
  - *Lỗi 1 (P95 vs Average):* AI chỉ nhìn vào Average (4 ms) và kết luận hệ thống siêu nhanh, bỏ qua việc P95 (20 ms) và P99 (32 ms) mới là nơi chứa đựng các đuôi trễ rủi ro của người dùng thật.
  - *Lỗi 2 (Connect Time vs Latency):* AI nhầm thời gian bắt tay TCP (Connect Time) với thời gian xử lý nội tại của server (Latency).
  - *Lỗi 3 (Ảo giác tối ưu hóa):* AI đề xuất thêm Database Indexing và thiết lập Connection Pooling cho SQLite. Em đã phản biện bác bỏ vì SQLite là embedded database đơn file cục bộ và bảng sản phẩm chỉ có vỏn vẹn 5 dòng dữ liệu, việc lập index hay pool là hoàn toàn vô nghĩa và thể hiện sự ảo giác của AI.
