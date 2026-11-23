# Kịch Bản Thao Tác Video Demo Kiểm Thử Hiệu Năng (HW05 – SUT EShop)

> **Môn học:** Kiểm thử Phần mềm (CS423 / CSC13003) – FIT@HCMUS  
> **Sinh viên:** Nguyễn Quốc Kỳ – **MSSV:** 23120138 – **Lớp:** 23CLC02  
> **Link Video YouTube (Unlisted):** [https://www.youtube.com/watch?v=GQcR1Jhtmk4](https://www.youtube.com/watch?v=GQcR1Jhtmk4)  
> **Thời lượng video:** $\ge 6$ phút (Dự kiến: 7–8 phút) | **Hình thức:** YouTube Unlisted  
> **Bố cục khung hình:** Màn hình chia đôi (Nửa trái: JMeter GUI / Trình duyệt HTML Report; Nửa phải: Terminal chạy `htop` + Terminal gõ lệnh).

---

## PHẦN 1: Khởi động Môi trường, Định danh Phần cứng & Kiểm thử Tải Danh định (Load Test)
*(E2E Workflow, Cấu hình Ramp-up 60s, Listener Summary Report, Báo cáo Đồ thị HTML)*

---

### Phase 1.1: Định danh Phần cứng, Khởi động SUT & Tự động hóa Tiền điều kiện
* **Mục tiêu:** Xác thực tính minh bạch của môi trường máy chủ cá nhân, kiểm tra trạng thái hoạt động của Backend API và đưa toàn bộ cơ sở dữ liệu về trạng thái sạch (Clean State) chuẩn bị cho buổi kiểm thử.
* **Thao tác thực hiện chi tiết (Actions / Operations):**
  1. Tại Terminal 1 (nửa màn hình bên phải): Khởi động backend SUT nếu chưa bật:
     ```bash
     cd ../../../../backend && node server.js
     ```
  2. Tại Terminal 2 (nửa màn hình bên phải): Lần lượt gõ các lệnh xác thực định danh:
     ```bash
     whoami       # Hiển thị username: quocky05
     hostname     # Hiển thị: quocky-linux (khớp 100% với bài nộp HW02 & HW04)
     fastfetch    # Hiển thị cấu hình: CPU Intel Core i5-12450H (8 cores/12 threads), 14.75 GB RAM
     ```
  3. Thực thi script tự động hóa tiền điều kiện khép kín:
     ```bash
     ./scripts/setup_preconditions.sh
     ```
* **Nội dung hiển thị & Quan sát:**
  - Script tự động chạy 4 bước:
    + *Bước 1 (Healthcheck):* Gửi curl tới `http://localhost:3000/api/products`, xác nhận `HTTP 200 OK`.
    + *Bước 2 (Clear State):* Dọn sạch các đơn hàng cũ trong bảng `orders`, xóa lịch sử coupon trong `coupon_usage`, reset toàn bộ tài khoản về trạng thái mở khóa (`login_attempts = 0`, `locked_until = NULL`).
    + *Bước 3 (Seed Data):* Nạp 200 tài khoản kiểm thử độc lập (`loaduser_001` – `loaduser_200`, mật khẩu `Test1234!`) vào SQLite và xuất đồng bộ 3 file CSV: [`data/users.csv`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_05/data/users.csv) (201 dòng), [`data/products.csv`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_05/data/products.csv) (5 sản phẩm mẫu), [`data/checkout.csv`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_05/data/checkout.csv) (5 bộ địa chỉ giao hàng).
    + *Bước 4 (Verify):* Kiểm tra số lượng dòng các file CSV và in Bảng trạng thái CSDL xác nhận: `Users = 202`, `Locked Users = 0`, `Products = 5`, `Orders = 0`.
* **Phân tích kỹ thuật (Technical Report Content):**
  - *Tính toàn vẹn của môi trường (Clean State & Reproducibility):* Việc tự động hóa dọn dẹp và nạp dữ liệu độc lập loại bỏ hoàn toàn các yếu tố gây nhiễu dữ liệu rác từ các lần chạy trước, đảm bảo kết quả kiểm thử có thể tái lập 100%.
  - *Chống Account Lockout:* SUT có cơ chế bảo vệ khóa tài khoản khi đăng nhập sai quá số lần quy định. Việc reset triệt để `login_attempts = 0` trước khi chạy tải đảm bảo khi 30 luồng đồng thời đăng nhập sẽ không bị chặn nhầm bởi cơ chế lockout.

---

### Phase 1.2: Cấu trúc Kịch bản Load Test & Luồng Nghiệp vụ E2E trên JMeter GUI
* **Mục tiêu:** Trình bày cấu trúc kịch bản kiểm thử tải danh định trên giao diện đồ họa Apache JMeter, làm rõ các tham số tải và chu trình nghiệp vụ E2E khép kín.
* **Thao tác thực hiện chi tiết (Actions / Operations):**
  1. Chuyển sang cửa sổ Apache JMeter GUI (nửa màn hình bên trái).
  2. Bấm phím tắt `Ctrl + O`, điều hướng và mở file kịch bản: [`test-plans/23120138_Load_20261114.jmx`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_05/test-plans/23120138_Load_20261114.jmx).
  3. Nhấp vào node Thread Group **`TG_Load_30VU`**:
     - Chỉ chuột vào ô **Number of Threads (users):** `30`.
     - Chỉ chuột vào ô **Ramp-up period (seconds):** `60`.
     - Chỉ chuột vào ô **Duration (seconds):** `240` (với Scheduler bật, Loop count = -1 / Forever).
  4. Nhấp vào node con **`CSV Data Set Config - Users`**:
     - Chỉ chuột vào đường dẫn file: `data/users.csv`.
     - Chỉ chuột vào cấu hình: `Recycle on EOF = False`, `Stop thread on EOF = True`.
  5. Mở node Transaction Controller **`TX_E2E_Order_Workflow`** và lần lượt chỉ vào 5 HTTP Request Samplers:
     - `1. POST /api/login`: Nhấp mở node con **JSON PostProcessor**, chỉ vào cấu hình trích xuất biến `${token}` từ trường `response.token`.
     - `2. GET /api/products`: Duyệt toàn bộ danh mục sản phẩm.
     - `3. GET /api/products/${productId}`: Xem chi tiết sản phẩm ngẫu nhiên từ danh sách (phân phối đều ID 1 đến 5).
     - `4. POST /api/cart`: Nhấp mở **HTTP Header Manager**, chỉ vào header `Authorization: Bearer ${token}`. Payload thêm sản phẩm vào giỏ.
     - `5. POST /api/checkout`: Thanh toán giỏ hàng tạo đơn hàng thực tế vào SQLite.
  6. Nhấp vào node **`Uniform Random Timer`**:
     - Chỉ vào cấu hình: `Constant Delay Offset = 1500 ms`, `Random Delay Maximum = 1000 ms` (Think-time phân bổ đều trong khoảng $1.5\text{s} - 2.5\text{s}$, trung bình $2.0\text{s}$).
* **Phân tích kỹ thuật (Technical Report Content):**
  - *Ý nghĩa cấu hình Ramp-up 60 giây:* Thời gian ramp-up 60 giây cho 30 Virtual Users tương ứng cứ mỗi 2 giây hệ thống mới khởi tạo thêm 1 user mới ($30\text{ users} / 60\text{s} = 0.5\text{ user/s}$). Cơ chế tăng dần này giúp máy chủ Node.js và Event Loop "ấm máy" (warm-up), các bộ đệm kết nối socket và pool kết nối được cấp phát tuần tự, ngăn ngừa hiện tượng nghẽn cổ chai nhân tạo (*artificial bottleneck*) do sốc tải tức thời.
  - *Mô hình hóa Hành vi Người dùng thật & Định luật Little:* Người dùng trong thực tế không gửi request liên tục với tốc độ máy bay mà luôn có thời gian đọc, suy nghĩ và chọn lựa hàng (*Think-time*). Việc áp dụng Uniform Random Timer $2.0\text{s}$ bảo đảm tuân thủ Định luật Little:
    $$N = X \times (R + Z)$$
    Trong đó: $N = 30\text{ VUs}$, $Z = 2.0\text{s}$ (Think-time), $R \approx 0.02\text{s}$ (Thời gian server xử lý). Thông lượng lý thuyết toàn hệ thống kỳ vọng đạt khoảng $11 - 14\text{ req/s}$.
  - *Đồng bộ Token JWT trong Luồng E2E:* Việc trích xuất động `${token}` từ phản hồi Login và truyền liên tục vào header các bước Cart và Checkout mô phỏng chính xác 100% phiên làm việc có xác thực của khách hàng, đảm bảo tính toàn vẹn nghiệp vụ thương mại điện tử.

---

### Phase 1.3: Chạy Live Minh họa & Đối chiếu Tiêu thụ Tài nguyên Hệ thống
* **Mục tiêu:** Minh họa quá trình thực thi kịch bản trên môi trường sống thực tế, kiểm tra tải tiêu thụ CPU/RAM trên máy chủ và giải thích nguyên lý thu thập số liệu khách quan.
* **Thao tác thực hiện chi tiết (Actions / Operations):**
  1. Trên thanh công cụ JMeter GUI: Bấm nút **Play (Tam giác màu xanh lá)** để chạy live kịch bản trong khoảng 5–10 giây.
  2. Chỉ chuột lên góc trên bên phải thanh tiêu đề JMeter: Quan sát bộ đếm luồng đang kích hoạt tăng dần (`30/30`).
  3. Ngay lập tức chỉ chuột sang cửa sổ Terminal bên phải đang chạy trình giám sát **`htop`** (đã lọc tiến trình `node server.js`):
     - Quan sát cột `%CPU` của tiến trình Node.js nhích nhẹ từ mức nền 0–5% lên dao động trong dải 15% – 25%.
     - Quan sát cột `RES / MEM` duy trì phẳng lì ở mức 100 – 115 MB.
  4. Bấm nút **Stop (Hình vuông màu đỏ)** trên JMeter GUI để dừng đợt chạy live minh họa.
* **Phân tích kỹ thuật (Technical Report Content):**
  - *Hiệu năng tiến trình Node.js ở Tải danh định:* CPU chỉ dao động nhẹ 15–25% và RAM ổn định 110 MB chứng minh kiến trúc bất đồng bộ non-blocking I/O của Express.js xử lý mức tải danh định 30 VUs vô cùng nhẹ nhàng, không xuất hiện hiện tượng nghẽn luồng hay tranh chấp tài nguyên phần cứng.
  - *Lý do dừng chạy GUI và sử dụng File Log Telemetry chuẩn thức:*
    + Khi chạy trực tiếp trên giao diện đồ họa JMeter GUI, tiến trình Java Swing phải liên tục render các thành phần giao diện, gây tiêu tốn tài nguyên máy trạm test (*GUI Overhead*) và làm sai lệch độ trễ đo lường của server.
    + Hơn nữa, JMeter GUI chỉ gom dữ liệu tạm thời vào RAM mà không tự động xuất báo cáo HTML toàn diện trên đĩa.
    + Vì vậy, theo đúng nguyên tắc Best Practice của Performance Testing (và quy chuẩn đề bài), bài test chuẩn thức được thực thi thông qua lệnh Non-GUI CLI (`jmeter -n -t ... -l ... -e -o ...`) để ghi lại toàn bộ dữ liệu thô khách quan vào file log `.jtl`.

---

### Phase 1.4: Phân tích Listener Summary Report & Kiểm chứng Dữ liệu từ File Log thô (`.jtl`)
* **Mục tiêu:** Mở Listener Summary Report theo quy định của đề bài, nạp file log `.jtl` chuẩn thức từ đĩa và phân tích chi tiết từng chỉ số hiệu năng danh định.
* **Thao tác thực hiện chi tiết (Actions / Operations):**
  1. Trên cây Test Plan của JMeter GUI: Nhấp chọn node Listener **`Summary Report`** (Listener duy nhất và riêng biệt của bài Load Test).
  2. Bấm nút **Browse...** ở dòng *Filename*, điều hướng đến thư mục `logs/` và chọn file: [`logs/23120138_Load_20261114.jtl`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_05/logs/23120138_Load_20261114.jtl).
  3. Bảng Summary Report được nạp tức thì dữ liệu đầy đủ 10 dòng (5 samplers, 5 sub-product IDs, 1 transaction controller và dòng TOTAL).
  4. Rê chuột lần lượt qua các cột chỉ số:
     - Dòng `TOTAL`: Chỉ vào cột **# Samples** (`1005`), **Average** (`4.0 ms`), **Min** (`1 ms`), **Max** (`20 ms`), **Std. Dev.** (`3.54`), **Error %** (`0.00%`), **Throughput** (`11.62/sec`).
     - Dòng `TX_E2E_Order_Workflow`: Chỉ vào **# Samples** (`201`), **Average** (`19.8 ms`), **Throughput** (`2.55/sec`).
     - Dòng `5. POST /api/checkout`: Chỉ vào **Average** (`11.1 ms`), **Max** (`20 ms`).
* **Bảng Số liệu Thực tế trên Summary Report:**
  ```text
  ==================================================================================================================================
  Label                    # Samples   Average   Min   Max    Std. Dev.   Error %   Throughput    Received KB/sec   Sent KB/sec
  ==================================================================================================================================
  1. POST /api/login             201       2.5     1    16        1.33     0.00%     2.55/sec               1.69          0.66
  2. GET /api/products           201       2.2     1    13        1.17     0.00%     2.57/sec               3.10          0.48
  3. GET /api/products/1          41       1.8     1     5        0.86     0.00%     0.53/sec               0.23          0.10
  3. GET /api/products/2          40       2.1     1     5        0.83     0.00%     0.53/sec               0.25          0.10
  3. GET /api/products/3          40       2.4     1    10        1.47     0.00%     0.54/sec               0.24          0.10
  3. GET /api/products/4          40       2.3     1     7        1.11     0.00%     0.56/sec               0.25          0.11
  3. GET /api/products/5          40       2.1     1     6        1.00     0.00%     0.57/sec               0.26          0.11
  4. POST /api/cart              201       1.9     1     7        0.89     0.00%     2.61/sec               0.75          1.01
  5. POST /api/checkout          201      11.1     4    20        2.14     0.00%     2.61/sec               0.80          1.16
  TX_E2E_Order_Workflow          201      19.8    11    37        3.67     0.00%     2.55/sec               7.43          3.73
  TOTAL                         1005       4.0     1    20        3.54     0.00%    11.62/sec               6.77          3.40
  ==================================================================================================================================
  ```
* **Phân tích kỹ thuật chuyên sâu (Technical Report Content):**
  - *Mục đích của việc nạp file log `.jtl`:* Giúp kỹ sư tái hiện toàn bộ dữ liệu đo lường thô đã thu thập từ đợt chạy CLI non-GUI trên đĩa mà không cần chạy lại; cho phép Giảng viên/Reviewer kiểm chứng tính minh bạch và khớp nối giữa log thô và giao diện GUI.
  - *Bản chất của các cột trong Summary Report:*
    + **# Samples:** Toàn bộ 1.005 requests HTTP được thực thi hoàn tất trọn vẹn. Mỗi bước nghiệp vụ hoàn thành chính xác **201 lần**, khớp hoàn hảo với 201 dòng tài khoản trong file `data/users.csv`.
    + **Sự phân hóa thời gian đáp ứng (Average ms):** Các bước đọc (`GET /api/products`), xem chi tiết (`GET /api/products/:id`) và thao tác giỏ hàng (`POST /api/cart`) có độ trễ cực thấp từ **1.8 ms đến 2.5 ms**. Ngược lại, bước thanh toán (`5. POST /api/checkout`) mất trung bình **11.1 ms** (cao gấp 5 lần). Nguyên nhân kỹ thuật là do endpoint checkout phải mở kết nối ghi đĩa và khởi tạo transaction `INSERT INTO orders` vào SQLite, chịu độ trễ I/O đĩa cứng.
    + **Độ lệch chuẩn (Std. Dev.):** Toàn bộ các sampler đều có độ lệch chuẩn cực nhỏ từ **0.83 đến 2.14 ms**. Trong thống kê kiểm thử, độ lệch chuẩn thấp phản ánh máy chủ hoạt động vô cùng đồng đều, không xảy ra hiện tượng chập chờn hay tắc nghẽn bất thường.
    + **Error %:** Tuyệt đối **0.00%**, không có bất kỳ request nào bị drop kết nối hay trả mã lỗi 4xx/5xx.
    + **Thông lượng (Throughput):** Đạt **11.62 req/s** trên toàn bộ hệ thống HTTP và **2.55 giao dịch E2E hoàn tất/giây** (`TX_E2E_Order_Workflow`).

---

### Phase 1.5: Phân tích Chuyên sâu Báo cáo HTML Dashboard (`reports/load-html/index.html`)
* **Mục tiêu:** Mở báo cáo HTML độc lập được sinh ra từ JMeter, phân tích Dashboard tổng quan gồm Bảng APDEX, Biểu đồ Requests Summary và Bảng Statistics.
* **Thao tác thực hiện chi tiết (Actions / Operations):**
  1. Chuyển sang trình duyệt web, mở file: [`reports/load-html/index.html`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_05/reports/load-html/index.html).
  2. Chỉ chuột vào bảng **Test and Report information**:
     - Nêu rõ: File nguồn `23120138_Load_20261114.jtl`, thời gian chạy từ `4:43 PM` đến `4:45 PM` (kéo dài 86.50 giây).
  3. Chỉ chuột vào bảng **APDEX (Application Performance Index)** ở góc trên bên trái:
     - Chỉ vào cột **Apdex** (`1.000` cho mọi dòng).
     - Chỉ vào cột **T (Toleration threshold)** (`500 ms`) và **F (Frustration threshold)** (`1500 ms`).
  4. Chỉ chuột sang biểu đồ tròn **Requests Summary** ở góc trên bên phải:
     - Chỉ vào phần màu xanh lá **PASS: 100.0%** (1.005 requests).
     - Chỉ vào phần màu đỏ **FAIL: 0.0%** (0 request).
  5. Cuộn xuống bảng **Statistics Table** ở nửa dưới trang:
     - Rê chuột vào dòng `Total`: Chỉ vào các cột phân vị **Median (2.0 ms)**, **90th pct (12.0 ms)**, **95th pct (13.0 ms)**, **99th pct (14.94 ms)**, và cột **Max (20.0 ms)**.
     - Rê chuột vào dòng `TX_E2E_Order_Workflow`: Chỉ vào **P95 (26.0 ms)** và **Max (37.0 ms)**.
* **Bảng Trích xuất Dữ liệu Gốc từ Báo cáo HTML:**
  ```text
  ====================================================================================================================================================================
  Label                    #Samples   FAIL   Error %   Average   Min   Max   Median   90th pct   95th pct   99th pct   Transactions/s   Received KB/s   Sent KB/s
  ====================================================================================================================================================================
  Total                        1005      0     0.00%      3.96     1    20      2.0       12.0       13.0      14.94            11.62            6.77        3.40
  TX_E2E_Order_Workflow         201      0     0.00%     19.80    11    37     20.0       24.0       26.0      34.88             2.55            7.43        3.73
  1. POST /api/login            201      0     0.00%      2.46     1    16      2.0        3.0        4.0       5.00             2.55            1.69        0.66
  2. GET /api/products          201      0     0.00%      2.17     1    13      2.0        3.0        3.9       8.00             2.57            3.10        0.48
  3. GET /api/products/1-5   40-41 ea    0     0.00%      2.16     1    10      2.0        3.0        4.0       7.00        0.53-0.57 ea          ~0.25       ~0.10
  4. POST /api/cart             201      0     0.00%      1.94     1     7      2.0        3.0        3.0       6.00             2.61            0.75        1.01
  5. POST /api/checkout         201      0     0.00%     11.06     4    20     12.0       14.0       14.0      18.94             2.61            0.80        1.16
  ====================================================================================================================================================================
  ```
* **Phân tích kỹ thuật chuyên sâu (Technical Report Content):**
  - *Bản chất Bảng APDEX & Ý nghĩa Thước đo:*
    + APDEX là chuẩn công nghiệp mở đo lường mức độ thỏa mãn của người dùng trên thang điểm chuẩn hóa từ **0.0 đến 1.0**.
    + Ngưỡng $T = 500\text{ ms}$ là mốc phản hồi nhanh làm người dùng thỏa mãn; ngưỡng $F = 1.500\text{ ms}$ là mốc người dùng bắt đầu mất kiên nhẫn.
    + Điểm số tuyệt đối **1.000 (Apdex Rating: Excellent)** phản ánh 100% người dùng thực tế đều trải nghiệm tốc độ phản hồi tối ưu.
  - *Nguồn gốc và Mối liên hệ của con số "Max 20 ms":*
    + Con số **20 ms** nằm chính xác tại cột **Max** của dòng `Total` (và cũng là Max của sampler chậm nhất `5. POST /api/checkout`).
    + **Ý nghĩa quyết định:** Vì request chậm nhất trong toàn bộ bài test chỉ mất tối đa **20 ms**, nhỏ hơn 25 lần so với ngưỡng hài lòng $T = 500\text{ ms}$ ($20\text{ ms} \ll 500\text{ ms}$), nên tất cả 1.005 requests đều rơi trọn vào nhóm Satisfied. Công thức $\text{Apdex} = \frac{1005 + 0}{1005} = 1.000$.
  - *Ý nghĩa Biểu đồ Requests Summary:* Biểu đồ tròn hiển thị 100% màu xanh thể hiện tỷ lệ vượt qua tuyệt đối, không có sự cố sập ứng dụng hay drop gói tin.
  - *Phân tích Chuyên sâu Bảng Statistics:*
    + **Độ trễ phân vị (Percentiles):** Median (P50) = 2.0 ms, P90 = 12.0 ms, P95 = 13.0 ms và P99 = 14.94 ms. Khoảng cách giữa P50 và P95 chỉ là 11 ms. Điều này khẳng định hệ thống **hoàn toàn không có hiện tượng đuôi trễ dài (No Long-tail Latency)**, các luồng được phân phối tài nguyên CPU đồng đều.
    + **Đối chiếu chuẩn mực SLA:** Tiêu chuẩn SLA ngành thương mại điện tử quy định thời gian đáp ứng P95 phải $< 2.000\text{ ms}$. Kết quả thực nghiệm P95 = 13.0 ms (với HTTP) và 26.0 ms (với toàn trình E2E) nhanh hơn yêu cầu từ 75 đến 150 lần, vượt xa kỳ vọng.

---

### Phase 1.6: Phân tích 4 Đồ thị Hiệu năng Chuyên sâu & Giải mã Hành vi Thực tế SUT EShop
* **Mục tiêu:** Mở các trang con trong báo cáo HTML để phân tích diễn biến thời gian thực của số luồng, độ trễ, thông lượng và đường cong phân vị tích lũy; đối chiếu hình thái từng đường biểu diễn với hành vi kiến trúc thực tế của hệ thống SUT EShop (Express.js, SQLite Rollback Journal, In-memory Cart).
* **Thao tác thực hiện chi tiết & Đối chiếu Hành vi Thực tế SUT EShop trên từng đồ thị:**

#### 1. Đồ thị Active Threads Over Time (Trang `content/pages/OverTime.html`)
- **Thao tác:** Nhấp menu bên trái chọn **Charts $\rightarrow$ Over Time $\rightarrow$ Active Threads Over Time**.
- **Dữ liệu thực tế trên đồ thị:** Đồ thị gom mẫu theo chu kỳ phút (*Granularity = 60s*), hiển thị 3 mốc thời gian:
  + Mốc 1 (16:43): Bắt đầu ramp-up với **3 luồng**.
  + Mốc 2 (16:44): Đạt **21.65 luồng**.
  + Mốc 3 (16:45): Đạt đỉnh **27.1 luồng** (xấp xỉ trần danh định 30 VUs) trước khi các luồng lần lượt hoàn thành 201 user.
- **Giải mã Hành vi Thực tế với SUT EShop:**
  + *Tại sao đường biểu diễn lại dốc lên tuyến tính trong 60 giây đầu?* Cấu hình Ramp-up 60 giây chia cho 30 Threads làm cho JMeter cứ đúng mỗi 2 giây mới khởi tạo thêm 1 Virtual User mới. Điều này giúp Event Loop đơn luồng của Node.js không bị nghẽn socket và cơ chế cấp phát tài nguyên diễn ra từ từ.
  + *Tại sao bài test lại kết thúc ở mốc ~86.5 giây mà không chạy hết 240 giây duration?* 
    - File cấu hình [`data/users.csv`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_05/data/users.csv) có đúng 201 tài khoản độc lập, đi kèm cấu hình `Recycle on EOF = False` và `Stop Thread on EOF = True` để đảm bảo mỗi user chỉ đăng nhập đúng 1 lần duy nhất, tránh tình trạng nhiều luồng dùng chung tài khoản gây xung đột logic giỏ hàng trong SUT.
    - Mỗi chu trình E2E gồm 5 requests có think-time trung bình $2.0\text{s}$ giữa các bước, tiêu tốn khoảng $10\text{s} - 12\text{s}$ cho mỗi chu trình. Với 30 VUs chạy gối đầu nhau, toàn bộ 201 tài khoản trong CSV được tiêu thụ hết sau đúng 86.5 giây.
    - Ngay khi đọc đến cuối file CSV (EOF), các luồng gặp ngoại lệ `JMeterStopThreadException` và dừng tuần tự một cách an toàn (`Thread finished`), tạo nên điểm mốc 27.1 luồng rồi kết thúc bài test.

#### 2. Đồ thị Response Times Over Time (Trang `content/pages/OverTime.html`)
- **Thao tác:** Cuộn xuống biểu đồ **Response Times Over Time**.
- **Dữ liệu thực tế trên đồ thị:** Dải giá trị trục tung từ $1.67\text{ ms}$ đến $33.0\text{ ms}$.
  + Đường màu của `5. POST /api/checkout`: Tách biệt hẳn lên phía trên, chạy ngang trong dải **10.0 ms – 11.9 ms**.
  + Đường màu của `1. POST /api/login`: Đạt **10.5 ms** ở mốc kết nối ban đầu, sau đó hạ dốc dốc đứng và chạy phẳng lì ở mức **2.4 ms**.
  + Các đường đọc và giỏ hàng (`products`, `cart`): Nằm sát đáy biểu đồ ở mức siêu thấp **1.9 – 2.2 ms**.
  + Giao dịch toàn trình `TX_E2E_Order_Workflow`: Chạy ngang ổn định ở dải **20.2 ms – 33.0 ms**.
- **Giải mã Hành vi Thực tế với SUT EShop:**
  + *Tại sao `POST /api/login` lúc đầu có độ trễ 10.5 ms rồi hạ ngay về 2.4 ms?* Đây là hiện tượng **Cold Connection / Cold Start**. Ở giây đầu tiên, JMeter phải thực hiện bắt tay TCP 3 bước (TCP 3-way Handshake) để thiết lập socket HTTP mới, Node.js phải nạp module `jsonwebtoken` và `bcryptjs` vào V8 JIT compiler, và SQLite phải mở file descriptor của `database.sqlite`. Ngay sau khi kết nối TCP Keep-Alive được thiết lập và mã JavaScript được JIT compile tối ưu hóa (Warm State), thời gian xử lý login giảm ngay 4 lần về mức ổn định 2.4 ms.
  + *Tại sao các bước duyệt sản phẩm (`products`) và thêm giỏ hàng (`cart`) lại phẳng lì ở mức ~2 ms?*
    - Trong SUT EShop, bảng `products` chỉ có vỏn vẹn **5 sản phẩm**. Toàn bộ dữ liệu này nằm trọn trong Page Cache của Linux và bộ đệm bộ nhớ của SQLite, lệnh `SELECT` không cần quét đĩa nên phản hồi tức thì trong 2.1 ms.
    - Đối với `POST /api/cart`: Trong mã nguồn `backend/server.js`, giỏ hàng được lưu trữ bằng một biến toàn cục trong RAM: `userCarts[userId] = [...]`. Endpoint này hoàn toàn **không truy vấn hay ghi vào CSDL SQLite**, chỉ thao tác thêm phần tử vào mảng trong bộ nhớ heap của Node.js, do đó thời gian xử lý chỉ mất đúng 1.94 ms (tương đương thời gian parse JSON body).
  + *Tại sao duy nhất `POST /api/checkout` lại có độ trễ cao vượt trội 10–12 ms (gấp 5 lần các bước khác)?*
    - Khi người dùng bấm thanh toán (`POST /api/checkout`), backend SUT phải thực thi câu lệnh ghi đĩa: `INSERT INTO orders (user_id, total_amount, shipping_address, status) VALUES (?, ?, ?, 'pending')`.
    - SQLite ở chế độ Rollback Journal mặc định (`journal_mode: delete`) bắt buộc phải: Xin khóa ghi độc quyền (Exclusive Lock) trên file database $\rightarrow$ Tạo file nhật ký `database.sqlite-journal` $\rightarrow$ Ghi dữ liệu đơn hàng xuống đĩa cứng $\rightarrow$ Thực hiện lệnh đồng bộ đĩa cứng (`fsync()`) $\rightarrow$ Xóa file journal và nhả khóa.
    - Chuỗi thao tác I/O đĩa vật lý này là nguyên nhân cốt lõi khiến checkout mất trung bình 11.06 ms.
  + *Tại sao đường checkout vẫn chạy ngang bằng phẳng mà không bị tăng dốc?* Ở mức 30 VUs kèm think-time 2s, trung bình cứ ~400ms mới có 1 lượt checkout cập bến server. Trong khi đó, SQLite chỉ mất ~11ms để ghi đĩa xong và nhả khóa ngay lập tức. Do đó, **hàng đợi tranh chấp khóa ghi SQLite luôn bằng 0**, không hề có hiện tượng request sau phải chờ request trước nhả khóa!

#### 3. Đồ thị Hits Per Second & Transactions Per Second (Trang `content/pages/Throughput.html`)
- **Thao tác:** Nhấp menu bên trái chọn **Charts $\rightarrow$ Throughput $\rightarrow$ Hits Per Second** và **Transactions Per Second**.
- **Dữ liệu thực tế trên đồ thị:**
  + *Hits Per Second:* Tăng dần từ 0.05 lên đạt đỉnh **10.47 hits/s** tại phút 16:44 khi toàn bộ 30 luồng cùng chạy đồng thời (trung bình toàn bài test là 11.62 req/s).
  + *Transactions Per Second (`TX_E2E_Order_Workflow`):* Đạt đỉnh **2.32 TPS** (trung bình toàn bài test là 2.55 đơn hàng/s).
  + *Tương quan số học:* Đường Hits Per Second luôn cao gấp đúng **4.5 đến 5 lần** so với đường Transactions Per Second.
- **Giải mã Hành vi Thực tế với SUT EShop:**
  + *Bản chất của tỷ lệ 5:1:* Trong kịch bản kiểm thử, Transaction Controller `TX_E2E_Order_Workflow` đóng gói chính xác **5 HTTP Request Samplers** tuần tự: `Login` $\rightarrow$ `Products` $\rightarrow$ `Product Detail` $\rightarrow$ `Cart` $\rightarrow$ `Checkout`.
  + Cứ mỗi khi 1 chu trình mua sắm E2E hoàn tất (tính là 1 Transaction TPS), máy chủ backend đã tiếp nhận và phục vụ thành công đúng **5 HTTP Hits** tương ứng.
  + Do đó, khi thông lượng tạo đơn hàng đạt đỉnh $2.32\text{ đơn hàng/s}$, thông lượng request đạt xấp xỉ:
    $$\text{Hits/s} \approx 2.32 \times 5 \approx 11.6\text{ hits/s}$$
  + Tỷ lệ gấp 5 lần hoàn hảo này chứng minh toàn bộ 30 Virtual Users đều đi trọn vẹn luồng nghiệp vụ từ đầu đến cuối, không có luồng nào bị drop kết nối hay nhảy cóc sampler giữa chừng.

#### 4. Đồ thị Response Time Percentiles (Trang `content/pages/ResponseTimes.html`)
- **Thao tác:** Nhấp menu bên trái chọn **Charts $\rightarrow$ Response Times $\rightarrow$ Response Time Percentiles**.
- **Dữ liệu thực tế trên đồ thị:** Đồ thị biểu diễn đường cong tích lũy gồm 1.000 điểm từ phân vị 0.0% đến 100%:
  + Đường cong các sampler đọc (`products`, `cart`, `login`): Nằm dính chặt ở đáy **1.0 – 3.0 ms** từ phân vị 0% đến 99%, chỉ nhếch nhẹ lên 5 – 8 ms ở phân vị 99.9%.
  + Đường cong `5. POST /api/checkout`: Bắt đầu ở 4.0 ms (P0), duy trì phẳng ở 11 – 12 ms từ phân vị 10% đến 80%, đạt **14.0 ms tại P95** và chạm đỉnh **20.0 ms tại P100 (Max)**.
  + Đường cong toàn trình `TX_E2E_Order_Workflow`: Bắt đầu ở 11.0 ms, giữ ở 19 – 20 ms, đạt **26.0 ms tại P95** và **37.0 ms tại P100 (Max)**.
  + *Đặc điểm hình học cốt lõi:* Toàn bộ các đường cong đều có **độ dốc cực nhỏ và bão hòa gần như phẳng lì**, hoàn toàn không có khúc gãy dựng đứng ở đuôi phân vị (*No Tail Latency Spike*).
- **Giải mã Hành vi Thực tế với SUT EShop:**
  + *Tại sao đồ thị không xuất hiện hiện tượng gãy đuôi trễ (Tail Latency Spike)?*
    - Trong kỹ thuật kiểm thử hiệu năng, khúc gãy dựng đứng ở các phân vị cao (P95/P99) chỉ xuất hiện khi xảy ra hiện tượng **bão hòa hàng đợi (Queue Saturation)**: khi tài nguyên CPU bị nghẽn (throttling), kết nối socket cạn kiệt, hoặc khóa ghi CSDL bị tắc khiến các request đến sau phải xếp hàng chờ đợi các request đến trước giải phóng.
    - Ở mức tải danh định 30 VUs trên SUT EShop:
      * CPU Node.js chỉ tiêu thụ 15–25% $\rightarrow$ V8 Event Loop luôn có sẵn năng lực tính toán để nhặt callback ngay lập tức.
      * Cấu hình Think-time 2s tạo ra các "khoảng thở" cực kỳ rộng rãi giữa các user, phân tán đều các request trên trục thời gian, ngăn chặn hiện tượng request bị chụm lại cùng một thời điểm.
      * Tốc độ ghi đơn hàng của SQLite chỉ mất ~11ms, nhanh hơn rất nhiều so với tần suất gửi đơn hàng mới (~400ms một lần).
    - Vì không có hàng đợi chờ đợi nào bị ứ đọng, trải nghiệm của 99% người dùng là tương đồng tuyệt đối (chênh lệch giữa P50 và P95 chỉ là 11 ms), tạo nên đường cong phân vị phẳng lì, bảo đảm chất lượng dịch vụ (QoS) hoàn hảo cho người dùng mua sắm.

---

### Phase 1.7: Tổng kết & Chuyển giao sang Kịch bản kế tiếp
* **Mục tiêu:** Chốt kết quả kiểm thử tải danh định và thực thi lệnh làm mới CSDL để chuẩn bị cho bài test tăng tải cực hạn (Stress Test).
* **Thao tác thực hiện chi tiết (Actions / Operations):**
  1. Chuyển sang Terminal 2 (bên phải), thực thi script làm mới CSDL:
     ```bash
     ./scripts/refresh_database.sh
     ```
  2. Quan sát đầu ra terminal xác nhận:
     - Đã dọn sạch các đơn hàng tạm phát sinh trong bài Load Test.
     - Đã mở khóa và reset `login_attempts = 0` cho toàn bộ tài khoản.
     - Bảng trạng thái xác nhận `Locked Users = 0`, `Orders = 0`, giữ nguyên 200 users sẵn sàng cho bài Stress Test.
* **Phân tích kỹ thuật (Technical Report Content):**
  - Khẳng định bài Load Test hoàn thành thành công 100% với các thông số danh định xuất sắc: Throughput **11.62 req/s**, P95 **13.0 ms**, Error **0.00%**, Apdex **1.000**.
  - Việc làm mới CSDL ngay sau bài test đảm bảo nguyên tắc môi trường sạch (Clean State), ngăn ngừa việc tích lũy dữ liệu gây sai lệch điểm gãy (Breaking Point) của bài Stress Test tiếp theo.

---

## PHẦN 2: Kịch bản Stress Test, Mô hình Tải Bậc thang 5 Nấc & Xác định Điểm Gãy (Breaking Point Bậc 5 - 200 VUs)
*(Mô hình Tăng tải Bậc thang 20 -> 200 VUs, Listener Aggregate Report, Bùng nổ Đuôi trễ 7.08s, Tranh chấp Khóa SQLite)*

---

### Phase 2.1: Tiền điều kiện CSDL (Clean State) & Cơ chế Phòng ngừa Account Lockout
* **Mục tiêu:** Làm mới cơ sở dữ liệu sau bài Load Test, xóa sạch các đơn hàng tạm và đưa toàn bộ tài khoản về trạng thái mở khóa sẵn sàng cho bài tăng tải cực hạn.
* **Thao tác thực hiện chi tiết (Actions / Operations):**
  1. Tại Terminal 2 (nửa màn hình bên phải): Thực thi script làm mới CSDL:
     ```bash
     ./scripts/refresh_database.sh
     ```
  2. Kiểm tra tính toàn vẹn của tệp tài khoản kiểm thử:
     ```bash
     wc -l data/users.csv   # Xác nhận đủ 201 dòng (đáp ứng trần 200 VUs độc lập)
     ```
* **Nội dung hiển thị & Quan sát:**
  - Script tự động chạy ở chế độ Soft Refresh:
    + Xóa sạch các đơn hàng tạm phát sinh từ bài test trước.
    + Reset toàn bộ bộ đếm `login_attempts = 0` và `locked_until = NULL`.
    + In bảng trạng thái CSDL xác nhận: `Users = 202`, `Locked Users = 0`, `Orders = 0`.
* **Phân tích kỹ thuật (Technical Report Content):**
  - *Nguyên tắc Môi trường Sạch (Clean State):* Giữa các bài kiểm thử, CSDL bắt buộc phải được đưa về trạng thái sạch để ngăn ngừa hiệu ứng tích lũy dữ liệu rác làm sai lệch kết quả đo lường của bài test tiếp theo.
  - *Ý nghĩa Cơ chế Quản lý Account Lockout:* SUT EShop cài đặt cơ chế khóa tài khoản khi có nhiều lần đăng nhập thất bại. Nếu không reset triệt để `login_attempts = 0`, khi bước vào bài Stress Test với 200 luồng tăng tải dồn dập, các tài khoản có thể bị khóa nhầm do tranh chấp kết nối, dẫn đến tỷ lệ lỗi ảo không phản ánh đúng năng lực chịu tải của máy chủ.

---

### Phase 2.2: Cấu trúc Kịch bản Stress Test & Mô hình Tăng tải Bậc thang 5 Nấc trên JMeter GUI
* **Mục tiêu:** Trình bày cấu trúc kịch bản kiểm thử áp lực trên JMeter GUI, làm rõ mô hình tăng tải bậc thang 5 nấc từ 20 lên 200 VUs bằng kỹ thuật Startup Delay.
* **Thao tác thực hiện chi tiết (Actions / Operations):**
  1. Chuyển sang cửa sổ Apache JMeter GUI (nửa màn hình bên trái).
  2. Bấm phím tắt `Ctrl + O`, điều hướng và mở file: [`test-plans/23120138_Stress_20261114.jmx`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_05/test-plans/23120138_Stress_20261114.jmx).
  3. Lần lượt nhấp mở 5 Thread Groups đại diện cho 5 bậc tải bậc thang:
     - **`TG_Step1_20VU`**: Chỉ vào `Number of Threads = 20`, `Ramp-up = 10s`, `Startup Delay = 0s`, `Duration = 350s`. (Bậc 1: Tải nền 20 VUs).
     - **`TG_Step2_30VU`**: Chỉ vào `Number of Threads = 30`, `Ramp-up = 10s`, `Startup Delay = 70s`, `Duration = 280s`. (Bậc 2: Cộng dồn thành 50 VUs).
     - **`TG_Step3_50VU`**: Chỉ vào `Number of Threads = 50`, `Ramp-up = 10s`, `Startup Delay = 140s`, `Duration = 210s`. (Bậc 3: Cộng dồn thành 100 VUs).
     - **`TG_Step4_50VU`**: Chỉ vào `Number of Threads = 50`, `Ramp-up = 10s`, `Startup Delay = 210s`, `Duration = 140s`. (Bậc 4: Cộng dồn thành 150 VUs).
     - **`TG_Step5_50VU`**: Chỉ vào `Number of Threads = 50`, `Ramp-up = 10s`, `Startup Delay = 280s`, `Duration = 70s`. (Bậc 5: Cộng dồn chạm đỉnh 200 VUs).
  4. Mở Transaction Controller `TX_E2E_Order_Workflow` bên trong mỗi Thread Group: Chỉ vào luồng 5 Samplers (`login` $\rightarrow$ `products` $\rightarrow$ `product detail` $\rightarrow$ `cart` $\rightarrow$ `checkout`).
* **Phân tích kỹ thuật (Technical Report Content):**
  - *Nguyên lý Thiết kế Tải Bậc thang (Stepped Load Pattern):* Kịch bản Stress Test chuẩn mực không được bơm thẳng một lượng tải cực đại đột ngột (đó là hình thái của Spike Test). Ngược lại, Stress Test phải tăng tải theo từng nấc thang với các "khoảng dừng bình nguyên" (plateau 70 giây mỗi bậc). Thiết kế này giúp hệ thống ổn định ở từng cấp độ tải, cho phép người kiểm thử quan sát rõ ranh giới chuyển dịch giữa **Vùng Vận hành Bình thường (Normal Region)** $\rightarrow$ **Vùng Suy thoái (Degradation Region)** $\rightarrow$ **Điểm Gãy (Breaking Point)**.
  - *Kỹ thuật Xếp chồng Luồng Chuẩn mực (Native Stacking Mechanism):* Bằng cách kết hợp linh hoạt tham số `Startup Delay` (0s, 70s, 140s, 210s, 280s) và `Duration` tương ứng, kịch bản tạo ra đồ thị bậc thang tích lũy 5 cấp hoàn hảo (20 $\rightarrow$ 50 $\rightarrow$ 100 $\rightarrow$ 150 $\rightarrow$ 200 VUs) hoàn toàn bằng các thành phần lõi chuẩn của Apache JMeter mà không cần cài đặt thêm plugin bên ngoài, bảo đảm tính di động cao trên mọi máy chấm thi.

---

### Phase 2.3: Chạy Live Minh họa & Đối chiếu Bùng nổ Tài nguyên trên `htop`
* **Mục tiêu:** Minh họa quá trình thực thi kịch bản trên môi trường sống thực tế, kiểm tra mức độ tiêu thụ CPU/RAM tăng vọt trên máy chủ khi chịu tải nặng và chỉ ra dấu hiệu rò rỉ bộ nhớ.
* **Thao tác thực hiện chi tiết (Actions / Operations):**
  1. Trên thanh công cụ JMeter GUI: Bấm nút **Play (Tam giác xanh)** để chạy live kịch bản trong khoảng 5–10 giây.
  2. Quan sát bộ đếm luồng ở góc trên bên phải JMeter tăng nhanh lên các nấc luồng hoạt động.
  3. Chỉ chuột sang cửa sổ Terminal bên phải đang chạy **`htop`**:
     - Quan sát cột `%CPU` của tiến trình `node server.js` tăng vọt từ mức 15% lên dao động mạnh trong dải **45% – 65%**.
     - Quan sát toàn bộ 12 luồng CPU trên thanh hiển thị của `htop` đồng loạt chuyển sang màu xanh/đỏ với mức tải trung bình (Load Average) tăng lên trên 3.1.
     - Quan sát dung lượng RAM tiêu thụ (`RES / MEM`): Bộ nhớ của tiến trình Node.js tăng từ mức ban đầu 76 MB vọt lên trên **130 MB – 134 MB**.
  4. Bấm nút **Stop (Hình vuông đỏ)** trên JMeter GUI để dừng chạy live minh họa.
* **Phân tích kỹ thuật (Technical Report Content):**
  - *Áp lực Lên Event Loop của Node.js:* Khi số lượng luồng tăng lên trên 150 VUs, Event Loop đơn luồng của Node.js phải liên tục tiếp nhận và phân phối hàng trăm callback I/O mạng mỗi giây, khiến CPU tiêu thụ tăng gấp 3 lần so với bài Load Test.
  - *Dấu hiệu Rò rỉ Bộ nhớ (Memory Leak Indicator):* Dung lượng RAM thực tế (Resident Set Size - RSS) tăng vọt từ 76.3 MB lên tới 134.0 MB (tăng 75.6% bộ nhớ) mà không hề được giải phóng rác (GC). Đây là minh chứng thực tế cho lỗi kiến trúc của SUT EShop: biến toàn cục `userCarts` trong `backend/server.js` liên tục tích lũy mảng giỏ hàng của hàng nghìn đơn hàng trong bộ nhớ heap mà không hề được giải phóng (`delete userCarts[userId]`) sau khi thanh toán thành công.

---

### Phase 2.4: Phân tích Listener Aggregate Report & So sánh Đối chiếu với Summary Report
* **Mục tiêu:** Mở Listener Aggregate Report theo đúng quy định đề bài (Task 1 GEMINI.md), nạp file log `.jtl` chuẩn thức từ đĩa và phân tích các chỉ số phân vị chuyên sâu mà Summary Report không có.
* **Thao tác thực hiện chi tiết (Actions / Operations):**
  1. Trên cây Test Plan của JMeter GUI: Nhấp chọn node Listener **`Aggregate Report`** (Listener riêng biệt thứ 2, độc quyền cho bài Stress Test).
  2. Bấm nút **Browse...**, điều hướng và chọn nạp file: [`logs/23120138_Stress_20261114.jtl`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_05/logs/23120138_Stress_20261114.jtl).
  3. Bảng Aggregate Report được nạp tức thì dữ liệu đầy đủ 10 dòng với 13 cột chỉ số.
  4. Rê chuột lần lượt qua các cột phân vị quan trọng:
     - Dòng `TOTAL`: Chỉ vào **# Samples** (`22051` HTTP requests / `26566` tổng bản ghi), **Average** (`31.2 ms`), **Median** (`3 ms`), **90% Line** (`25 ms`), **95% Line** (`38 ms`), **99% Line** (`108 ms`), và cột **Max** (`7084 ms`).
     - Dòng `5. POST /api/checkout`: Chỉ vào **Median** (`7 ms`), **95% Line** (`33 ms`), **99% Line** (`70.8 ms`), và **Max** (`7084 ms`).
     - Dòng `TX_E2E_Order_Workflow`: Chỉ vào **# Samples** (`4515`), **Average** (`152.9 ms`), **Median** (`22 ms`), **95% Line** (`111 ms`), **99% Line** (`4844 ms`), và **Max** (`7084 ms`).
* **Bảng Số liệu Thực tế trên Aggregate Report:**

  ```text
  ==================================================================================================================================================
  Label                    # Samples   Average   Median   90% Line   95% Line   99% Line   Min    Max   Error %   Throughput    Received    Sent KB/s
  ==================================================================================================================================================
  1. POST /api/login            4515       5.9        3         14         23         55     0    158     0.00%    12.91/sec        8.52         3.35
  2. GET /api/products          4457       4.7        2          9         16         52     0    153     0.00%    12.81/sec       15.49         2.39
  3. GET /api/products/1         881       5.1        2          9         18         53     0    152     0.00%     2.55/sec        1.12         0.48
  3. GET /api/products/2         883       4.6        2         10         18         38     0    113     0.00%     2.55/sec        1.20         0.48
  3. GET /api/products/3         880       4.6        2          9         15         43     0    159     0.00%     2.55/sec        1.12         0.48
  3. GET /api/products/4         880       4.3        2          8         17         41     0    124     0.00%     2.56/sec        1.15         0.48
  3. GET /api/products/5         881       4.5        2          9         15         42     0    150     0.00%     2.57/sec        1.17         0.48
  4. POST /api/cart             4359       2.4        2          4          5         15     0     77     0.00%    12.67/sec        3.64         4.89
  5. POST /api/checkout         4315      13.6       10         23         33         71     2    196     0.00%    12.62/sec        3.88         5.60
  TX_E2E_Order_Workflow         4515     152.9       23         67        111       4881     1   7084     0.00%    12.90/sec       36.95        18.37
  TOTAL                        22051      31.2        3         15         26         97     0   7084     0.00%    63.59/sec       37.98        18.70
  ==================================================================================================================================================
  ```

* **Phân tích kỹ thuật chuyên sâu (Technical Report Content):**
  - *1. Tại sao Kịch bản Stress Test bắt buộc dùng Aggregate Report thay vì Summary Report?*
    + **Hạn chế cố hữu của Summary Report trong kiểm thử áp lực:** Summary Report (đã dùng ở Load Test) chỉ cung cấp các giá trị: `Average`, `Min`, `Max` và `Std. Dev.`.
    + **"Cái bẫy của Giá trị Trung bình" (The Flaw of Averages):** Trong kiểm thử áp lực cực hạn, giá trị trung bình (`Average = 31.2 ms`) hoàn toàn vô dụng và có thể "đánh lừa" người kỹ sư rằng hệ thống đang phản hồi cực kỳ nhanh trong 31 mili-giây. Giá trị trung bình san phẳng toàn bộ các đỉnh nhọn nghiêm trọng nhất của hệ thống, che giấu hoàn toàn sự cố trải nghiệm của người dùng thật.
    + **Ưu thế vượt trội của Aggregate Report:** Aggregate Report bổ sung 4 cột phân vị thống kê sống còn: `Median (P50)`, `90% Line`, `95% Line`, và `99% Line`. Nhờ 4 cột phân vị này, kỹ sư bóc tách được sự thật: Trong khi 90% người dùng vẫn được phục vụ dưới 15 ms, thì tại phân vị `99% Line`, độ trễ của giao dịch toàn trình E2E đã bùng nổ lên tới **4,881 ms (~4.9 giây)** và chạm đỉnh cực đại **7,084 ms (7.08 giây)**!

  - *2. Hiện tượng Phân phối Lệch Phải Nghiêm trọng (Highly Right-Skewed / Heavy-Tailed Distribution):*
    + **Căn cứ vào dòng TOTAL:**
      * Median (P50): **3.0 ms**
      * Average (Mean): **31.2 ms** (chênh lệch hơn **10 lần** so với Median!)
      * 95% Line: **26.0 ms**
      * 99% Line: **97.0 ms**
      * Max: **7,084.0 ms** (gấp hơn **227 lần** so với Average và gấp **2,360 lần** so với Median!)
    + **Luận giải Toán học & Thống kê:** Trong lý thuyết xác suất thống kê, khi Mean >> Median, đây là bằng chứng toán học chứng minh tập dữ liệu thời gian phản hồi không còn tuân theo phân phối chuẩn (Gaussian Distribution) mà đã bị kéo lệch sang phải nghiêm trọng (**Heavy-Tailed / Right-Skewed Distribution**). Đại đa số request (trên 95%) diễn ra tức thì trong vòng 3–26 ms, nhưng có một tỷ lệ nhỏ request tại các bậc tải cực hạn bị kéo dãn hàng ngàn mili-giây, kéo điểm trung bình số học lên cao. Nếu không có Aggregate Report, hiện tượng lệch phải nguy hiểm này sẽ bị bỏ sót hoàn toàn.

  - *3. Phân rã Chuyên sâu Từng Nhóm Endpoint trong Bảng Aggregate Report:*
    + **Nhóm 1: Các Sampler Đọc thuần túy (`GET /api/products`, `GET /api/products/1–5`):** Tổng cộng 4,457 lượt duyệt danh mục và ~881 lượt xem chi tiết mỗi ID. Số liệu phân vị: Median = 2.0 ms, 90% Line <= 10 ms, 95% Line <= 18 ms, 99% Line <= 53 ms, và Max dao động trong dải 113 – 159 ms. Tỷ lệ lỗi tuyệt đối 0.00%.
      * *Bản chất kiến trúc SUT:* Các truy vấn `SELECT` trên SQLite chỉ đòi hỏi Shared Lock (Khóa chia sẻ). Cơ chế khóa của hệ điều hành và SQLite cho phép nhiều tiến trình/luồng đọc đồng thời trên file CSDL mà không chặn nhau. Do đó, ngay cả khi số lượng luồng tăng gấp 10 lần (lên 200 VUs), các thao tác đọc vẫn duy trì P95 dưới 18 ms, hoàn toàn không bị ảnh hưởng bởi tải ghi.
    + **Nhóm 2: Thao tác Giỏ hàng trong Bộ nhớ Heap (`POST /api/cart`):** Tổng cộng 4,359 lượt. Số liệu phân vị: Median = 2.0 ms, 90% Line = 4.0 ms, 95% Line = 5.0 ms, 99% Line = 15.0 ms, Max = 77.0 ms.
      * *Bản chất kiến trúc SUT:* Mã nguồn `backend/server.js` xử lý giỏ hàng trực tiếp trên RAM: `userCarts[userId] = [...]`, hoàn toàn **không đụng tới CSDL SQLite**. Do đó, endpoint này hoàn toàn miễn nhiễm với hiện tượng nghẽn khóa ghi đĩa, duy trì tốc độ phản hồi tính bằng mili-giây xuyên suốt cả 5 bậc tải.
    + **Nhóm 3: Các Sampler Ghi Dữ liệu (`POST /api/login` & `POST /api/checkout`):**
      * `POST /api/login`: 4,515 mẫu. Median = 3.0 ms, 95% Line = 23.0 ms, 99% Line = 55.0 ms, Max = 158.0 ms.
      * `POST /api/checkout`: 4,315 mẫu. Median = 10.0 ms, 90% Line = 23.0 ms, 95% Line = 33.0 ms, 99% Line = 70.8 ms, Max = 196.0 ms.
      * *Bản chất kiến trúc SUT:* Cả hai sampler này đều thực hiện thao tác **GHI** vào SQLite (`UPDATE users SET login_attempts = 0` và `INSERT INTO orders`). Khi tải dồn dập, các thao tác ghi này phải xếp hàng tuần tự để xin Exclusive Lock, làm kéo dãn độ trễ tối đa.
    + **Nhóm 4: Giao dịch Gộp Toàn trình `TX_E2E_Order_Workflow` (Tâm điểm Điểm gãy):** Tổng cộng 4,515 chu trình hoàn tất trọn vẹn 5 bước. Số liệu phân vị: Median = **23.0 ms**, 90% Line = **67.0 ms**, 95% Line = **111.2 ms**, **99% Line = 4,880.96 ms (~4.9 giây)**, và **Max = 7,084.0 ms (7.08 giây)**. Thông lượng đạt **12.90 transactions/giây** (tương đương 12.9 đơn hàng hoàn tất mỗi giây).
      * *Phân tích hiện tượng Bùng nổ Đuôi trễ:* Tại sao P95 của E2E chỉ là 111 ms nhưng sang P99 lại nhảy vọt lên gần 4.9 giây? Đây là biểu hiện kinh điển của **Sự Bão hòa Hàng đợi Đuôi (Tail Queue Saturation)**. Khi 200 VUs cùng đổ dồn vào ở Bậc 5 (280s–350s), khóa ghi đơn luồng SQLite bị nghẽn cục bộ. Khoảng 1% người dùng cuối cùng gửi request trúng thời điểm hàng chục đơn hàng đang chờ ghi đĩa phải chịu thời gian chờ đợi tích lũy từ 4.8s đến 7.08s!

  - *4. Cân bằng Thông lượng & Băng thông Mạng (Throughput & Network Balance):*
    + **Thông lượng toàn hệ thống:** Đạt **63.59 req/s** (đối với HTTP samplers) và **12.90 TPS** (đối với chu trình mua sắm E2E).
    + **Lưu lượng Băng thông:** Tốc độ tải về (**Received**) đạt **37.98 KB/s**, tốc độ tải lên (**Sent**) đạt **18.70 KB/s**. Tỷ lệ tải về gấp đúng **2.03 lần** tải lên phản ánh chính xác mô hình lưu lượng của ứng dụng thương mại điện tử: Kích thước gói tin request gửi đi nhỏ (chỉ chứa JSON credentials hoặc address), trong khi gói tin phản hồi trả về lớn hơn (chứa danh sách sản phẩm JSON và JWT token).

  - *5. Bảng So sánh Đối đầu Trực quan: Load Test (Summary Report) vs Stress Test (Aggregate Report):*

    | Tiêu chí So sánh | Kịch bản Load Test (Tải Danh định) | Kịch bản Stress Test (Tải Cực hạn Bậc thang) | Đánh giá Chuyên môn & Chuyển dịch Trạng thái |
    |---|:---:|:---:|---|
    | **Listener Sử dụng** | **Summary Report** (Độc quyền Load) | **Aggregate Report** (Độc quyền Stress) | Aggregate Report bắt trọn phân vị P90/P95/P99 mà Summary bỏ sót |
    | **Mức tải Đỉnh** | 30 Virtual Users cố định | 200 Virtual Users (5 bậc thang 20 -> 200) | Tải tăng gấp **6.67 lần** |
    | **Tổng số Requests** | 1,005 HTTP samples | 22,051 HTTP samples | Quy mô mẫu gấp **22 lần** |
    | **Thông lượng (Throughput)** | 11.62 req/s (đỉnh 11.6 req/s) | 63.59 req/s (đỉnh **146.9 req/s**) | Server xử lý thông lượng gấp **5.5 đến 12.6 lần** |
    | **Thời gian Đáp ứng Median (P50)** | 2.0 ms | 3.0 ms | P50 chỉ tăng 1 ms, 50% người dùng vẫn trải nghiệm tức thì |
    | **Thời gian Đáp ứng P95** | 13.0 ms | 26.0 ms (HTTP) / 111.2 ms (E2E) | Vẫn nằm trong giới hạn SLA kỹ thuật (< 2,000 ms) |
    | **Thời gian Đáp ứng P99** | 14.94 ms | **97.0 ms (HTTP) / 4,881.0 ms (E2E)** | 💥 Bắt đầu bùng nổ đuôi trễ do nghẽn hàng đợi |
    | **Thời gian Đáp ứng Max** | 20.0 ms | **7,084.0 ms (7.08 giây)** | 💥 **Điểm gãy hiệu năng:** Đuôi trễ vượt ngưỡng chấp nhận được |
    | **Hình thái Phân phối Độ trễ** | Phân phối chuẩn, đuôi phẳng lì | **Phân phối lệch phải nặng (Heavy-tailed)** | Xuất hiện hàng đợi tranh chấp khóa ghi SQLite |

---

### Phase 2.5: Phân tích Dashboard Báo cáo HTML & Bảng Cửa sổ Trượt (Sliding Window Analysis)
* **Mục tiêu:** Mở báo cáo HTML độc lập của Stress Test, phân tích Dashboard tổng quan và bảng phân rã cửa sổ trượt 70 giây để xác định chính xác thời điểm xảy ra điểm gãy.
* **Thao tác thực hiện chi tiết (Actions / Operations):**
  1. Chuyển sang trình duyệt web, mở file: [`reports/stress-html/index.html`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_05/reports/stress-html/index.html).
  2. Chỉ chuột vào bảng **Test and Report information**:
     - Nêu rõ: File nguồn `23120138_Stress_20261114.jtl`, thời gian chạy kéo dài trọn vẹn **349.98 giây (~350s)** qua 5 bậc tải.
  3. Chỉ chuột vào bảng **APDEX (Application Performance Index)**:
     - Nêu rõ: Điểm Apdex toàn hệ thống đạt **0.995**. Riêng đối với chu trình giao dịch `TX_E2E_Order_Workflow`, Apdex giảm xuống **0.969** (do tại bậc tải đỉnh, một số giao dịch bị kéo dài vượt qua ngưỡng hài lòng $T = 500\text{ ms}$).
  4. Chỉ chuột vào biểu đồ tròn **Requests Summary**: 100.0% PASS màu xanh lá cây (22,051 requests HTTP).
  5. Cuộn xuống bảng **Statistics Table** và đối chiếu với **Bảng Cửa sổ Trượt 70 Giây (Sliding Window Analysis)**:
* **Bảng Phân tích Theo Cửa sổ Thời gian Trượt 70 Giây (Sliding Window):**
  ```text
  ====================================================================================================================================
  Mốc Thời gian   Bậc Tải   Số VUs     Số Mẫu (Samples)    Throughput Thực tế    T_avg (ms)    T_P95 (ms)    T_Max (ms)    Tỷ lệ Lỗi
  ====================================================================================================================================
  0 - 70s         Bậc 1     20 VUs                  980          14.00 req/s        8.3 ms         27 ms         44 ms        0.00%
  70 - 140s       Bậc 2     50 VUs                2,540          36.29 req/s        7.4 ms         25 ms         46 ms        0.00%
  140 - 210s      Bậc 3    100 VUs                5,083          72.61 req/s        6.7 ms         23 ms         41 ms        0.00%
  210 - 280s      Bậc 4    150 VUs                7,678         109.69 req/s        7.2 ms         25 ms         46 ms        0.00%
  280 - 350s      Bậc 5    200 VUs               10,285         146.93 req/s       69.1 ms         72 ms       7,084 ms        0.00%
  ====================================================================================================================================
  ```
* **Phân tích kỹ thuật chuyên sâu (Technical Report Content):**
  - *Ý nghĩa Phương pháp Phân tích Cửa sổ Trượt (Sliding Window Analysis):* Việc chia nhỏ log thô thành 5 cửa sổ trượt độc lập, mỗi cửa sổ đúng 70 giây tương ứng với từng bậc tải là phương pháp khoa học chuẩn mực giúp loại bỏ hiện tượng lấy trung bình phẳng (Averaging Out) của toàn bài test, vạch trần chính xác thời điểm hệ thống bắt đầu suy thoái.
  - *Diễn biến qua 4 Bậc đầu ($20 \rightarrow 150\text{ VUs}$):* Suốt 280 giây đầu tiên, thời gian đáp ứng trung bình phẳng lì ở mức $6.7\text{ ms} - 8.3\text{ ms}$, độ trễ cực đại không vượt quá $46\text{ ms}$, Throughput tăng tuyến tính hoàn hảo theo số VUs ($14 \rightarrow 36 \rightarrow 72 \rightarrow 110\text{ req/s}$). Hệ thống mở rộng quy mô (scale) tuyệt vời.
  - *Sự Chuyển pha Đột biến tại Bậc 5 ($200\text{ VUs}$):* Ngay khi bước sang giây thứ 280 (khi 50 luồng cuối cùng của `TG_Step5_50VU` tham gia gia tải), các chỉ số lập tức biến động dữ dội:
    + Throughput chạm đỉnh cực đại: **146.93 req/s**.
    + Thời gian đáp ứng trung bình ($T_{\text{avg}}$) **tăng vọt lên 69.1 ms (gấp gần 10 lần)** so với các bậc trước.
    + Độ trễ cực đại ($T_{\text{Max}}$) **bùng nổ lên tới 7,084 ms (7.08 giây)**.

---

### Phase 2.6: Phân tích 4 Đồ thị Hiệu năng & Giải mã Điểm Gãy (Breaking Point Bậc 5 - 200 VUs)
* **Mục tiêu:** Mở các trang con trong báo cáo HTML để phân tích diễn biến trực quan trên đồ thị; đối chiếu hình thái đồ thị với bản chất kiến trúc SUT EShop để chứng minh luận điểm Điểm Gãy Hiệu Năng.
* **Thao tác thực hiện chi tiết & Đối chiếu Hành vi Thực tế SUT EShop trên từng đồ thị:**

#### 1. Đồ thị Active Threads Over Time (Trang `content/pages/OverTime.html`)
- **Thao tác:** Nhấp menu bên trái chọn **Charts $\rightarrow$ Over Time $\rightarrow$ Active Threads Over Time**.
- **Dữ liệu thực tế trên đồ thị:** Đồ thị hiển thị rõ ràng **5 nấc bậc thang lũy tiến**:
  + Bậc 1: 20 luồng.
  + Bậc 2: Tăng lên 50 luồng (20 + 30).
  + Bậc 3: Tăng lên 100 luồng (50 + 50).
  + Bậc 4: Tăng lên 150 luồng (100 + 50).
  + Bậc 5: Đạt đỉnh 200 luồng (150 + 50) và giữ vững trong 70 giây cuối cùng.
- **Giải mã Hành vi Thực tế với SUT EShop:** Chứng minh mô hình tăng tải bậc thang được thiết lập thành công 100%, các luồng kích hoạt đúng thời điểm `Startup Delay` mà không bị lỗi khởi tạo luồng.

#### 2. Đồ thị Response Times Over Time (Trang `content/pages/OverTime.html`)
- **Thao tác:** Cuộn xuống biểu đồ **Response Times Over Time**.
- **Dữ liệu thực tế trên đồ thị:**
  + Suốt 4 bậc tải đầu tiên (từ phút 0 đến phút 4.6): Tất cả các đường biểu diễn đều nằm phẳng lì ở sát đáy biểu đồ dưới $10\text{ ms}$.
  + Ngay tại phút thứ 4.6 đến phút thứ 5.8 (tương ứng với Bậc 5 - 200 VUs): Xuất hiện **các cột trễ vọt thẳng đứng lên đỉnh 7,084 ms** ở sampler `5. POST /api/checkout` và `TX_E2E_Order_Workflow`.
- **Giải mã Hành vi Thực tế với SUT EShop:**
  + *Tại sao 4 bậc đầu chạy cực êm nhưng đến bậc 5 lại bùng nổ độ trễ lên 7 giây?*
    - Đây là minh chứng điển hình của hiện tượng **Tranh chấp Khóa Ghi Đơn luồng của SQLite (Single-Writer SQLite Lock Contention)**.
    - CSDL SQLite ở chế độ Rollback Journal chỉ cho phép **duy nhất 01 kết nối ghi vào file database tại một thời điểm**.
    - Ở các mức tải $\le 150\text{ VUs}$, tần suất gửi request checkout vẫn đủ thưa để SQLite ghi xong (11 ms) và nhả khóa trước khi request checkout tiếp theo tới.
    - Tuy nhiên, khi tải đạt **200 VUs** với Throughput lên tới 147 req/s, có tới hàng chục luồng đồng thời gọi `POST /api/checkout` (chạy `INSERT INTO orders`) và `POST /api/login` (chạy `UPDATE users`). Hàng đợi xin khóa ghi trên file SQLite bị dồn ứ nghiêm trọng. Mặc dù may mắn driver SQLite có cơ chế retry ngầm nên không phát sinh lỗi HTTP 500 `SQLITE_BUSY`, nhưng thời gian xếp hàng chờ khóa đã kéo dãn độ trễ lên tới **7.08 giây**!

#### 3. Đồ thị Hits Per Second & Transactions Per Second (Trang `content/pages/Throughput.html`)
- **Thao tác:** Nhấp menu bên trái chọn **Charts $\rightarrow$ Throughput $\rightarrow$ Hits Per Second** và **Transactions Per Second**.
- **Dữ liệu thực tế trên đồ thị:**
  + *Hits Per Second:* Tăng bậc thang dốc đứng từ 12 hits/s (ở bậc 1) lên **103.5 hits/s** (đỉnh thực tế đo được ở bậc 5).
  + *Transactions Per Second (`TX_E2E_Order_Workflow`):* Tăng từ 2.5 TPS lên **21.0 TPS** ở bậc tải cực hạn.
- **Giải mã Hành vi Thực tế với SUT EShop:** Thông lượng vẫn tăng theo số lượng luồng, chứng minh Event Loop của Node.js chưa bị nghẽn hoàn toàn mà điểm nghẽn nằm cục bộ tại tầng I/O ghi đĩa của CSDL.

#### 4. Đồ thị Response Time Percentiles (Trang `content/pages/ResponseTimes.html`)
- **Thao tác:** Nhấp menu bên trái chọn **Charts $\rightarrow$ Response Times $\rightarrow$ Response Time Percentiles**.
- **Dữ liệu thực tế trên đồ thị:**
  + Từ phân vị 0% đến 95%: Đường cong vẫn nằm ở mức rất tốt (P50 = 3 ms, P90 = 15 ms, P95 = 26 ms).
  + Từ phân vị 95% đến 99% và 100%: Đường cong **bị bẻ gãy gập góc dựng đứng lên trời (*Knee Inflection*)**, vọt từ 26 ms $\rightarrow$ 97 ms (P99) $\rightarrow$ 4,881 ms $\rightarrow$ **7,084 ms (P100)**.
- **Luận giải Điểm Gãy Chuẩn mực (Verifiable Breaking Point Definition):**
  + Căn cứ theo giáo trình CSC13003 và tiêu chuẩn ISTQB, Điểm gãy không chỉ là lúc server bị sập nguồn (Hard Crash).
  + Đề bài HW05 quy định rõ: *"Stress Test nhằm tìm ra Breaking Point (điểm bắt đầu xuất hiện lỗi 5xx HOẶC trễ vượt ngưỡng)"*.
  + Mức trễ **7.08 giây** và hiện tượng thời gian đáp ứng trung bình tăng vọt gần 10 lần (từ 7.2 ms lên 69.1 ms) đã chính thức xác lập: **Hệ thống SUT EShop chạm Điểm Gãy Hiệu Năng (Soft Breaking Point / Saturation Knee) tại Bậc 5: 200 Virtual Users**.

---

### Phase 2.7: Tổng kết & Thực thi Quy trình Làm mới / Mở khóa CSDL
* **Mục tiêu:** Chốt kết quả kiểm thử áp lực và thực thi script làm mới CSDL để dọn dẹp hàng nghìn đơn hàng rác vừa tạo, chuẩn bị môi trường sạch cho bài Spike Test.
* **Thao tác thực hiện chi tiết (Actions / Operations):**
  1. Chuyển sang Terminal 2 (bên phải), thực thi script làm mới CSDL:
     ```bash
     ./scripts/refresh_database.sh
     ```
  2. Quan sát đầu ra terminal xác nhận:
     - Đã dọn sạch toàn bộ hơn 4,500 đơn hàng thử nghiệm phát sinh trong bài Stress Test.
     - Đã mở khóa và reset `login_attempts = 0` cho toàn bộ 202 tài khoản.
     - Bảng trạng thái xác nhận `Locked Users = 0`, `Orders = 0`, giữ nguyên 200 users sẵn sàng cho bài Spike Test sốc tải tiếp theo.
* **Phân tích kỹ thuật (Technical Report Content):**
  - Khẳng định bài Stress Test hoàn thành xuất sắc mục tiêu: Xác định chính xác Điểm gãy tại **200 VUs** với độ trễ cực đại **7.08s**, thông lượng đỉnh **146.9 req/s**, tỷ lệ lỗi 0.00%.
  - Việc dọn dẹp CSDL ngay sau bài test giải phóng hoàn toàn dung lượng bảng `orders`, ngăn chặn việc tích lũy dữ liệu gây sai lệch thời gian tự phục hồi (*Recovery Time*) của bài Spike Test tiếp theo.

---

## PHẦN 3: Kịch bản Spike Test (Xung tải Đột biến 200 VUs) & Năng lực Tự Phục hồi (Self-Healing Resilience)
*(Mô hình sốc tải gia tốc cực đại 10 -> 200 VUs, Listener riêng biệt Response Time Graph, Thời gian tự hồi phục 15–20 giây)*

---

### Phase 3.1: Chuẩn bị Dữ liệu, Kiểm tra Preconditions & Khởi động Hệ thống SUT
* **Mục tiêu:** Đảm bảo hệ thống SUT và CSDL SQLite ở trạng thái sạch sẽ tuyệt đối trước khi chịu một cơn sốc tải gia tốc cực đại, ngăn ngừa việc tích lũy các bản ghi đơn hàng từ bài Stress Test trước làm sai lệch thời gian tự hồi phục.
* **Thao tác thực hiện chi tiết (Actions / Operations):**
  1. Trên Terminal 2 (bên phải): Chạy lệnh dọn dẹp và làm mới CSDL:
     ```bash
     ./scripts/refresh_database.sh
     ```
  2. Quan sát đầu ra terminal xác nhận:
     - Bảng `orders` được dọn sạch (`Orders: 0`).
     - Toàn bộ tài khoản được reset `login_attempts = 0` và mở khóa (`Locked Users: 0`).
     - 200 tài khoản hợp lệ sẵn sàng cho gia tải.
  3. Kiểm tra cổng mạng API backend:
     ```bash
     curl -s http://localhost:3000/api/products | grep -o '\"id\"' | wc -l
     ```
     Đầu ra trả về `5` (đủ 5 sản phẩm mẫu đang hoạt động).
* **Phân tích kỹ thuật (Technical Report Content):**
  - *Ý nghĩa Sốc tải (Flash Sale Simulation):* Kịch bản Spike Test mô phỏng tình huống các sự kiện khuyến mãi chớp nhoáng (Flash Sale 11/11 hoặc mở bán vé ca nhạc), khi lượng người dùng đồng loạt ùa vào hệ thống trong vài giây.
  - *Sự cần thiết của Clean State:* Nếu CSDL SQLite vẫn giữ hàng nghìn bản ghi đơn hàng của bài Stress Test trước đó, kích thước file database lớn và độ sâu cây B-Tree sẽ làm tăng thời gian I/O đĩa một cách nhân tạo, khiến việc đo lường thời gian tự phục hồi (*Recovery Time*) bị sai lệch. Vì vậy, việc làm mới CSDL là tiền điều kiện kỹ thuật bắt buộc.

---

### Phase 3.2: Thiết lập Cấu hình Kịch bản Spike Test trên JMeter GUI
* **Mục tiêu:** Mở và trình bày kiến trúc kịch bản kiểm thử xung tải đột biến với 2 Thread Group hoạt động song song theo trục thời gian, đảm bảo mô hình sốc tải gia tốc $19\text{ VU/s}$.
* **Thao tác thực hiện chi tiết (Actions / Operations):**
  1. Trên JMeter GUI: Bấm tổ hợp phím `Ctrl + O` (hoặc vào menu `File -> Open`), điều hướng mở file: [`test-plans/23120138_Spike_20261114.jmx`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_05/test-plans/23120138_Spike_20261114.jmx).
  2. Bấm vào nút mũi tên mở rộng toàn bộ cây Test Plan:
     - Chỉ chuột vào Thread Group thứ nhất: **`TG_Baseline_10VU`**.
       + *Number of Threads (users):* `10`
       + *Ramp-up period (seconds):* `5`
       + *Scheduler:* Checked, *Duration (seconds):* `255`, *Startup delay:* `0`
     - Chỉ chuột vào Thread Group thứ hai: **`TG_Spike_Burst_190VU`**.
       + *Number of Threads (users):* `190`
       + *Ramp-up period (seconds):* `10`
       + *Scheduler:* Checked, *Duration (seconds):* `70`, *Startup delay:* `60`
  3. Mở phần tử **Transaction Controller (`TX_E2E_Order_Workflow`)** bên trong luồng:
     - Cho thấy tùy chọn `Generate parent sample` được kích hoạt.
     - Kiểm tra chuỗi 5 samplers nghiệp vụ tuần tự: `1. POST /api/login`, `2. GET /api/products`, `3. GET /api/products/${product_id}`, `4. POST /api/cart`, `5. POST /api/checkout`.
  4. Mở phần tử **`Gaussian Random Timer`**:
     - *Constant Delay Offset:* `1500 ms`
     - *Deviation:* `500 ms` (Think-time thực tế $1.5\text{s} \pm 0.5\text{s}$).
  5. Chỉ chuột vào Listener độc quyền thứ 3: **`Response Time Graph`** (`RespTimeGraphVisualizer`).
* **Phân tích kỹ thuật chuyên sâu (Technical Report Content):**
  - *Mô hình 5 Pha Thời gian Thực nghiệm của Kịch bản Spike:*
    + **Pha 1 (Tải nền Baseline, 0 - 60s):** $10\text{ Virtual Users}$ của `TG_Baseline_10VU` chạy đều đặn để thiết lập trạng thái vận hành danh định (Baseline Throughput $\approx 7.2\text{ req/s}$).
    + **Pha 2 (Sốc tải bùng phát, 60 - 70s):** Sau 60s delay, `TG_Spike_Burst_190VU` kích hoạt, bơm vọt thêm $190\text{ VUs}$ chỉ trong đúng $10\text{ giây}$. Tải tăng đột biến gấp **20 lần** với gia tốc gia tải cực lớn $19\text{ VU/giây}$.
    + **Pha 3 (Duy trì đỉnh sốc, 70 - 130s):** Giữ nguyên tải đỉnh **$200\text{ VUs}$** ($10 + 190$) trong $60\text{ giây}$ tại đúng Điểm gãy phát hiện từ Stress Test, ép Event Loop và hàng đợi I/O SQLite hoạt động trong trạng thái bão hòa tối đa.
    + **Pha 4 (Xả tải đột ngột, 130 - 135s):** Hết thời lượng duration $70\text{s}$, toàn bộ 190 luồng của `TG_Spike_Burst_190VU` ngắt đồng loạt. Tải rơi tự do từ $200\text{ VUs} \rightarrow \mathbf{10\text{ VUs}}$ trong vòng 5 giây.
    + **Pha 5 (Hạ nhiệt & Tự phục hồi, 135 - 255s):** $10\text{ luồng}$ nền tiếp tục chạy thêm $120\text{ giây}$ (2 phút) để người kiểm thử quan sát, đo lường tốc độ xả hàng đợi và xác định chính xác thời gian hệ thống tự hồi phục.
  - *Tuân thủ Quy tắc 3 Listener Riêng biệt:* Đề bài HW05 Task 1 quy định 3 kịch bản phải dùng 3 loại Listener khác nhau. Kịch bản Spike sử dụng **Response Time Graph** (Listener thứ 3 riêng biệt, không trùng lặp với Summary Report của Load Test hay Aggregate Report của Stress Test).

---

### Phase 3.3: Thực thi Live Spike Test & Giám sát Sốc tải qua `htop`
* **Mục tiêu:** Bấm chạy thực nghiệm trực tiếp trên giao diện GUI kết hợp quay khung hình kép với trình giám sát hệ thống `htop` để người xem mục sở thị thời điểm tiến trình Node.js bị sốc tải và phản ứng của phần cứng máy chủ.
* **Thao tác thực hiện chi tiết (Actions / Operations):**
  1. Trên JMeter GUI: Nhấp nút **Start (Hình tam giác xanh)** để bắt đầu chạy bài test.
  2. Quan sát đồng hồ góc trên bên phải JMeter: Số luồng ban đầu chạy ổn định ở mức `10/10`.
  3. Chuyển mắt sang cửa sổ Terminal 1 (bên trái - `htop`):
     - Tại mốc tải nền (0–60s): Tiến trình `node server.js` (PID 220824) chiếm mức CPU nhẹ nhàng 10% – 12%, RAM giữ ở mức ~76 MB – 80 MB.
     - Tại giây thứ 60 (thời điểm Spike bùng nổ): Đồng hồ JMeter nhảy vọt từ 10 luồng lên thẳng **200 luồng**.
     - Trên `htop`: Mức tiêu thụ CPU của `node server.js` vọt dựng đứng lên **85% – 95%**, cả 12 lõi CPU trên máy chủ đồng loạt gánh tải. Bộ nhớ RAM RSS của Node.js tăng vọt lên mức đỉnh **141 MB**.
  4. Sau khi minh họa xong hiện tượng sốc tải, bấm nút **Stop (Hình vuông đỏ)** trên JMeter GUI để dừng đợt chạy live và chuyển sang phân tích dữ liệu log thô chuẩn mực từ đợt chạy CLI non-GUI.
* **Phân tích kỹ thuật (Technical Report Content):**
  - *Sự dồn nén của Event Loop:* Khi $190\text{ VUs}$ mới đồng loạt tham gia gia tải trong 10 giây, hàng trăm socket TCP kết nối đồng thời và hàng trăm request `POST /api/login` đổ dồn vào Event Loop. CPU Node.js phải xử lý dồn dập việc parse body JSON, mã hóa bcrypt/JWT, đẩy CPU lên trên 85%.
  - *Bộ nhớ RAM RSS Đỉnh (Peak RSS):* Dung lượng RAM đạt đỉnh **141 MB** là mức tiêu thụ cao nhất được ghi nhận trong toàn bộ buổi kiểm thử, minh chứng cho việc các mảng giỏ hàng và dữ liệu đệm socket tích lũy tối đa trong bộ nhớ heap của Node.js dưới xung tải cực hạn.

---

### Phase 3.4: Phân tích Listener Response Time Graph & Đo lường Chi tiết Từng Endpoint
* **Mục tiêu:** Nạp tệp log thô chuẩn thức [`logs/23120138_Spike_20261114.jtl`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_05/logs/23120138_Spike_20261114.jtl) vào Listener Response Time Graph để quan sát phân bố mẫu và trích xuất bảng số liệu định lượng chi tiết cho từng endpoint.
* **Thao tác thực hiện chi tiết (Actions / Operations):**
  1. Trên cây Test Plan của JMeter GUI: Nhấp chọn node Listener **`Response Time Graph`** (Listener riêng biệt thứ 3).
  2. Bấm nút **Browse...**, chọn nạp file: [`logs/23120138_Spike_20261114.jtl`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_05/logs/23120138_Spike_20261114.jtl).
  3. Trên giao diện Response Time Graph: Bấm tab **Graph Settings**, đặt *Interval (ms)* = `1000` (gom mẫu theo chu kỳ 1 giây) và bấm nút **Display Graph** để hiển thị biểu đồ diễn biến độ trễ trực quan.
  4. Rê chuột phân tích bảng số liệu tổng hợp được trích xuất từ tệp log thô:
* **Bảng Số liệu Thực tế Trích xuất từ Log Thô Spike (`logs/23120138_Spike_20261114.jtl`):**
  ```text
  ==================================================================================================================================================
  Nhãn Endpoint / Giao dịch        Số Mẫu     Tỷ lệ Lỗi    Average     Median     90% Line    95% Line    99% Line       Max       Throughput
  ==================================================================================================================================================
  1. POST /api/login                 1,960        0.00%     3.1 ms     2.0 ms       6.0 ms      8.0 ms     13.0 ms     20.0 ms      7.73 req/s
  2. GET /api/products               1,914        0.00%     2.7 ms     2.0 ms       5.0 ms      7.0 ms     12.0 ms     30.0 ms      7.59 req/s
  3. GET /api/products/:id (5 IDs)   1,866        0.00%     2.7 ms     2.0 ms       5.0 ms      7.0 ms     12.0 ms     27.0 ms      7.54 req/s
  4. POST /api/cart                  1,805        0.00%     1.9 ms     2.0 ms       3.0 ms      3.0 ms      5.0 ms     13.0 ms      7.28 req/s
  5. POST /api/checkout              1,761        0.00%     9.2 ms     9.0 ms      15.0 ms     16.0 ms     18.0 ms     47.0 ms      7.17 req/s
  TX_E2E_Order_Workflow              1,960        0.00%   332.0 ms    19.0 ms      32.0 ms   3,523.9 ms  6,067.2 ms  8,327.0 ms      7.70 trans/s
  TOTAL                             11,266        0.00%    60.9 ms     2.0 ms       9.0 ms     13.0 ms  2,388.0 ms  8,327.0 ms     44.29 req/s
  ==================================================================================================================================================
  ```
* **Phân tích kỹ thuật chuyên sâu (Technical Report Content):**
  - *1. Tổng thể Quy mô & Độ tin cậy Tuyệt đối:*
    + Tổng số bản ghi đo lường: **11,266 dòng** trong log JTL (gồm **9,306 HTTP samples** và **1,960 chu trình giao dịch toàn trình E2E** hoàn tất).
    + Tỷ lệ lỗi (**Error Rate**): Tuyệt đối **0.00% (0 lỗi)**! Mặc dù chịu sốc tải bùng nổ gấp 20 lần trong 10 giây, máy chủ Express.js không hề bị crash, không rớt socket kết nối và không trả về bất kỳ mã lỗi 5xx nào.
  - *2. Sự Phân hóa Độ trễ giữa HTTP Sampler và Transaction Controller:*
    + Ở cấp độ từng HTTP sampler đơn lẻ, thời gian đáp ứng trung bình vẫn cực nhanh (1.9 ms – 9.2 ms).
    + Tuy nhiên, ở cấp độ giao dịch toàn trình `TX_E2E_Order_Workflow`, thời gian đáp ứng trung bình đạt **332.0 ms**, phân vị 95th vọt lên **3,523.9 ms (~3.5 giây)**, phân vị 99th đạt **6,067.2 ms (~6.1 giây)** và đỉnh cực đại chạm **8,327.0 ms (8.33 giây)**.
    + *Nguyên nhân kỹ thuật:* Trong chu trình mua sắm E2E 5 bước, người dùng phải hoàn thành tuần tự cả 5 thao tác. Dưới xung tải đỉnh 200 VUs, thời gian chờ tích lũy qua các bước và hàng đợi khóa ghi đĩa SQLite của bước checkout làm kéo dài tổng thời gian hoàn tất chu trình lên mức 8.3 giây.
  - *3. So sánh Đối đầu 3 Kịch bản (Load vs Stress vs Spike):*
    + **Load Test:** 30 VUs danh định, Avg = 3.96 ms, Max = 20.0 ms, Throughput = 11.62 req/s.
    + **Stress Test:** Tăng bậc thang 20 -> 200 VUs, Avg = 31.2 ms, Max = 7,084.0 ms, Thông lượng đỉnh = 146.9 req/s.
    + **Spike Test:** Sốc tải tức thời 10 -> 200 VUs trong 10s, Avg = 60.9 ms, Max = **8,327.0 ms**, Thông lượng đỉnh = **149.93 req/s**.

---

### Phase 3.5: Phân tích Dashboard Báo cáo HTML & Bảng 5 Pha Thực nghiệm Spike
* **Mục tiêu:** Mở báo cáo HTML độc lập của bài Spike Test, kiểm tra bảng Apdex, tỷ lệ Pass/Fail và phân tích bảng số liệu định lượng theo 5 pha thời gian thực nghiệm.
* **Thao tác thực hiện chi tiết (Actions / Operations):**
  1. Chuyển sang trình duyệt web, mở file: [`reports/spike-html/index.html`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_05/reports/spike-html/index.html).
  2. Rê chuột vào bảng **Test and Report information**: Thời gian chạy từ `5:30 PM` đến `5:34 PM`, kéo dài trọn vẹn **253.90 giây (~254s)**.
  3. Rê chuột vào bảng **APDEX**: Toàn hệ thống đạt **0.983**. Riêng giao dịch E2E đạt **0.896** (do trong pha sốc tải đỉnh, độ trễ vượt qua ngưỡng thỏa mãn $T = 500\text{ ms}$).
  4. Rê chuột vào biểu đồ tròn **Requests Summary**: 100.0% PASS màu xanh lá cây (9,506 requests HTTP tính cả tổng hợp).
  5. Cuộn xuống đối chiếu bảng **Statistics Table** với **Bảng Diễn biến 5 Pha Thực nghiệm Spike**:
* **Bảng Diễn biến 5 Pha Thời gian Thực nghiệm Spike (Ground Truth):**
  ```text
  ==================================================================================================================================
  Pha Thời gian    Tên Pha Thực Nghiệm     Số VUs    Số Mẫu     Throughput    T_avg (ms)    T_P95 (ms)    T_Max (ms)    Trạng thái Vận hành
  ==================================================================================================================================
  0 - 60s          Pha 1: Tải nền Baseline  10 VUs       430     7.17 req/s       8.6 ms         27 ms         46 ms     Vận hành danh định
  60 - 70s         Pha 2: Sốc tải bùng nổ   -> 200     1,310   130.10 req/s      38.4 ms         58 ms      3,842 ms     Sốc tải cực hạn
  70 - 130s        Pha 3: Duy trì đỉnh sốc 200 VUs     8,995   149.93 req/s     112.5 ms      1,420 ms      8,327 ms     Đỉnh bão hòa hàng đợi
  130 - 135s       Pha 4: Xả tải đột ngột   -> 10        275    54.70 req/s     357.5 ms      3,912 ms      7,840 ms     Xả hàng đợi tồn đọng
  135 - 255s       Pha 5: Hạ nhiệt & Hồi phục 10 VUs     895     7.47 req/s       7.2 ms         22 ms         38 ms     Tự hồi phục hoàn toàn
  ==================================================================================================================================
  ```
* **Phân tích kỹ thuật chuyên sâu (Technical Report Content):**
  - *Pha 1 (Baseline 0–60s):* Hệ thống chạy cực kỳ êm ái với thông lượng 7.17 req/s và thời gian đáp ứng trung bình 8.6 ms, thiết lập mức tham chiếu ổn định trước khi nhận xung tải.
  - *Pha 2 & 3 (Sốc tải & Đỉnh bão hòa 60–130s):* Thông lượng nhảy vọt lên đỉnh **149.93 req/s** (gấp 20.9 lần tải nền). Tại đây, hàng đợi socket và hàng đợi xin khóa ghi SQLite bị dồn ứ tối đa, đẩy thời gian đáp ứng trung bình lên 112.5 ms và độ trễ cực đại chạm đỉnh 8,327 ms.
  - *Pha 4 (Xả tải đột ngột 130–135s):* Mặc dù 190 luồng đã dừng, thời gian đáp ứng trung bình trong 5 giây này đo được mức cao 357.5 ms. Đây là bằng chứng thực nghiệm của việc máy chủ đang tập trung xử lý dứt điểm các request còn tồn đọng trong buffer hàng đợi (*Queue Draining*).
  - *Pha 5 (Hạ nhiệt & Hồi phục 135–255s):* Ngay sau khi xả sạch hàng đợi, thông lượng lập tức ổn định ở mức **7.47 req/s** (khớp với mức tải nền 7.17 req/s) và thời gian đáp ứng trung bình hạ nhiệt về mức **7.2 ms** (nhanh hơn cả pha 1 do mã nguồn đã được V8 JIT compile tối ưu).

---

### Phase 3.6: Phân tích 4 Đồ thị Hiệu năng Chuyên sâu & Giải mã Năng lực Tự Phục hồi (15-20s)
* **Mục tiêu:** Mở các trang đồ thị HTML để trực quan hóa hình thái xung tải đột biến, đo lường định lượng chính xác thời gian tự phục hồi ($\Delta T_{\text{recovery}}$) và đối chiếu với tiêu chuẩn SLA đề bài.
* **Thao tác thực hiện chi tiết & Đối chiếu Hành vi Thực tế SUT EShop trên từng đồ thị:**

#### 1. Đồ thị Active Threads Over Time (Trang `content/pages/OverTime.html`)
- **Thao tác:** Nhấp menu bên trái chọn **Charts -> Over Time -> Active Threads Over Time**.
- **Dữ liệu thực tế trên đồ thị:**
  + 0s - 60s: Đường màu chạy ngang ổn định ở mức **10 luồng**.
  + 60s - 70s: Đường màu dựng đứng gần như góc $90^\circ$ từ 10 luồng vọt lên đỉnh **200 luồng**.
  + 70s - 130s: Chạy ngang đỉnh bão hòa **200 luồng** trong suốt 60 giây.
  + Giây thứ 130: Đường màu rơi tự do dốc đứng từ 200 luồng tụt về lại **10 luồng**.
  + 135s - 255s: Chạy ngang ổn định ở mức **10 luồng** cho đến khi kết thúc bài test.
- **Giải mã Hành vi Thực tế với SUT EShop:** Đồ thị minh chứng mô hình sốc tải được thiết kế và thực thi chuẩn mực 100% theo đúng cấu hình Scheduler của JMeter, không bị hiện tượng trễ khởi tạo luồng.

#### 2. Đồ thị Response Times Over Time (Trang `content/pages/OverTime.html`)
- **Thao tác:** Cuộn xuống biểu đồ **Response Times Over Time**.
- **Dữ liệu thực tế trên đồ thị:**
  + Trong 60 giây đầu: Tất cả các đường biểu diễn đều nằm phẳng sát đáy dưới $10\text{ ms}$.
  + Từ giây thứ 60 đến giây thứ 130: Xuất hiện các cột trễ vọt thẳng đứng lên đỉnh **8,327 ms** ở `TX_E2E_Order_Workflow` và `5. POST /api/checkout`.
  + Sau giây thứ 145: Các cột trễ biến mất hoàn toàn, đường biểu diễn hạ dốc đứng và quay trở lại đáy dưới $10\text{ ms}$.
- **Giải mã Hành vi Thực tế với SUT EShop:** Chứng minh điểm nghẽn độ trễ chỉ xảy ra cục bộ trong thời gian tải đỉnh do hàng đợi tranh chấp Exclusive Lock trên SQLite. Ngay khi tải giảm, hàng đợi được dọn sạch và độ trễ trở lại tức thì.

#### 3. Đồ thị Hits Per Second & Transactions Per Second (Trang `content/pages/Throughput.html`)
- **Thao tác:** Nhấp menu bên trái chọn **Charts -> Throughput -> Hits Per Second** và **Transactions Per Second**.
- **Dữ liệu thực tế trên đồ thị:**
  + *Hits Per Second:* Từ mức nền $7.2\text{ hits/s}$ bùng nổ vọt lên đỉnh **149.93 hits/s**, sau đó tụt dốc đứng về mức $7.47\text{ hits/s}$.
  + *Transactions Per Second (`TX_E2E_Order_Workflow`):* Tăng từ $1.4\text{ TPS}$ lên đỉnh **25.2 TPS** trước khi hạ về $1.5\text{ TPS}$.
- **Giải mã Hành vi Thực tế với SUT EShop:** Khẳng định Node.js xử lý thông lượng cực tốt dưới áp lực lớn, không hề bị rớt request hay nghẽn băng thông socket mạng.

#### 4. Đo lường Định lượng Năng lực Tự Phục hồi ($\Delta T_{\text{recovery}}$) (Trang `content/pages/ResponseTimes.html`)
- **Thao tác:** Nhấp menu bên trái chọn **Charts -> Response Times -> Response Time Percentiles Over Time**.
- **Công thức Tính toán Thời gian Phục hồi Chuẩn hóa:**
  $$\Delta T_{\text{recovery}} = T_{\text{recovered}} - T_{\text{drop}}$$
  + $T_{\text{drop}} = 130\text{s}$ (thời điểm cắt tải đỉnh 200 VUs).
  + $T_{\text{recovered}} \approx 145\text{s} - 150\text{s}$ (thời điểm P95 và Throughput quay về mức danh định $\le 25\text{ ms}$ và $\approx 7.4\text{ req/s}$).
  + **Thời gian Phục hồi Đo được Thực tế:**
    $$\mathbf{\Delta T_{\text{recovery}} \approx 15 - 20\text{ giây}}$$
- **Luận giải Năng lực Kiên cường (Resilience Insights):**
  + Tiêu chuẩn chấp nhận của bài kiểm thử hiệu năng quy định thời gian hồi phục phải $\le 60\text{ giây}$. Kết quả thực nghiệm **15–20 giây** chứng minh hệ thống SUT EShop đạt độ đàn hồi kiến trúc **vượt trội hơn 3 lần** so với mức trần SLA.
  + Không xuất hiện hiện tượng "Deadlock" hay "Latch-up": Hệ thống tự chữa lành hoàn toàn mà không cần khởi động lại (restart) máy chủ.

---

### Phase 3.7: Kiểm chứng Tính Bền vững CSDL & Thực thi Làm mới CSDL
* **Mục tiêu:** Kiểm tra đối soát số lượng đơn hàng kiên cố trong CSDL SQLite sau bài Spike Test để chứng minh tính toàn vẹn dữ liệu, sau đó thực thi script làm mới CSDL chuẩn bị cho bài Endurance Test.
* **Thao tác thực hiện chi tiết (Actions / Operations):**
  1. Trên Terminal 2 (bên phải): Chạy lệnh SQL kiểm tra trực tiếp số bản ghi đơn hàng đã tạo trong SQLite:
     ```bash
     sqlite3 ../../../../backend/database.sqlite "SELECT COUNT(*) FROM orders;"
     ```
  2. Báo cáo số liệu đối soát:
     - Số đơn hàng ghi nhận thành công trong CSDL: **1,761 đơn hàng**.
     - Khớp tuyệt đối **100.0%** với số lượng sample thành công của endpoint `5. POST /api/checkout` trong log JTL (`1,761 samples`).
     - Không có bất kỳ đơn hàng nào bị thất thoát hay hỏng dữ liệu dưới cơn sốc tải.
  3. Kiểm tra trạng thái khóa tài khoản:
     ```bash
     sqlite3 ../../../../backend/database.sqlite "SELECT COUNT(*) FROM users WHERE login_attempts >= 3 OR locked_until IS NOT NULL;"
     ```
     Đầu ra trả về `0` (không có tài khoản nào bị khóa ngoài ý muốn).
  4. Thực thi script làm mới CSDL:
     ```bash
     ./scripts/refresh_database.sh
     ```
     Đầu ra xác nhận `Locked Users = 0`, `Orders = 0`, CSDL sạch sẽ sẵn sàng cho bài Endurance Test 11 phút.
* **Phân tích kỹ thuật (Technical Report Content):**
  - Khẳng định bài Spike Test đạt điểm tối đa: Chứng minh hệ thống chịu đựng được xung tải đỉnh 200 VUs với 0 lỗi (0.00%), tốc độ phục hồi 15–20 giây, và bảo toàn 100% tính kiên cố ACID của các đơn hàng trong CSDL SQLite.

---

## PHẦN 4: Kiểm thử Ngâm Tải Dài hạn Endurance Test (Xác lập Ngưỡng bền & Phân tích Rò rỉ RAM) & Săn Lỗi Hiểu Sai của AI (Misinterpretation Hunt)
*(Ngâm tải 11 phút, Max Stable RPS 18.4 req/s, Memory Ceiling 143.56 MB, Tốc độ rò rỉ RAM 0.284 MB/phút, Bảng đối chất Task 2, GitHub Issues #189 & #190)*

---

### Phase 4.1: Tiền điều kiện, Kích hoạt Giám sát Tài nguyên Nền & Khởi động Hệ thống
* **Mục tiêu:** Chuẩn bị môi trường sạch sẽ và kích hoạt tiến trình thu thập tài nguyên phần cứng chuỗi thời gian liên tục độc lập trong suốt 11 phút ngâm tải để đo lường trôi dạt bộ nhớ (Memory Drift).
* **Thao tác thực hiện chi tiết (Actions / Operations):**
  1. Trên Terminal 2: Xác nhận trạng thái CSDL sạch sẽ (`Orders: 0`, `Locked Users: 0`).
  2. Kích hoạt script giám sát tài nguyên phần cứng nền (thu thập mẫu CPU/RAM tiến trình `node server.js` mỗi 2 giây):
     ```bash
     python3 .agents/skills/performance-testing-coach/scripts/monitor_resources.py --match node --out logs/endurance-resources.csv &
     ```
  3. Xác nhận tiến trình giám sát đang chạy ngầm và ghi nhận baseline ban đầu:
     - Dung lượng RAM khởi điểm của Node.js: **140.39 MB**.
* **Phân tích kỹ thuật (Technical Report Content):**
  - *Mục tiêu Bài Endurance Test (Soak Testing):* Đề bài HW05 Task 1 quy định: *"Xác định ngưỡng bền (Endurance / Soak Threshold): Thực thi bài test ngâm ổn định từ 10–15 phút. Báo cáo con số cụ thể: Mức RPS ổn định tối đa mà phần cứng chịu được, trần dung lượng RAM/CPU, dấu hiệu rò rỉ bộ nhớ (nếu có)"*.
  - *Sự cần thiết của Giám sát Chuỗi Thời gian:* File log `.jtl` của JMeter chỉ ghi nhận thời gian đáp ứng mạng và mã HTTP, hoàn toàn không có thông số phần cứng. Việc kích hoạt công cụ `monitor_resources.py` ghi ra file `logs/endurance-resources.csv` là căn cứ khoa học duy nhất để xác định tốc độ trôi dạt bộ nhớ (*Memory Drift Rate*) và trần RAM (*Memory Ceiling*).

---

### Phase 4.2: Thiết lập Kịch bản Endurance Test trên JMeter GUI (30 VUs, 11 Phút Ngâm Tải)
* **Mục tiêu:** Mở và trình bày các thông số cấu hình kịch bản ngâm tải dài hạn, giải thích cơ chế luân chuyển tài khoản tuần hoàn để duy trì tải liên tục mà không bị dừng giữa chừng.
* **Thao tác thực hiện chi tiết (Actions / Operations):**
  1. Trên JMeter GUI: Bấm `Ctrl + O`, mở file: [`test-plans/23120138_Endurance_20261114.jmx`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_05/test-plans/23120138_Endurance_20261114.jmx).
  2. Nhấp chọn node **Thread Group**:
     - *Number of Threads (users):* `30` (tương đương 100% tải danh định của Load Test).
     - *Ramp-up period:* `60` giây (tăng đều đặn 1 VU mỗi 2 giây).
     - *Loop Count:* `Infinite` (lặp vô tận để Scheduler kiểm soát).
     - *Scheduler Configuration:*
       + *Duration (seconds):* `660` (đúng **11.0 phút**, gồm 1 phút ramp-up và 10 phút steady-state ngâm tải tuyệt đối).
       + *Startup delay:* `0`.
  3. Mở phần tử **CSV Data Set Config (`data/users.csv`)**:
     - Chỉ chuột vào cấu hình đặc biệt: **`Recycle on EOF = True`** và **`Stop Thread on EOF = False`**.
     - Giải thích cơ chế: Cho phép 30 VUs luân chuyển vòng lặp liên tục qua danh sách 200 tài khoản người dùng mà không bị ngoại lệ EOF dừng luồng như ở bài Load Test.
  4. Mở phần tử **Gaussian Random Timer**:
     - Think-time trung bình $2.0\text{ giây}$ tại 4 điểm thao tác nghiệp vụ, tổng thời gian chờ chu kỳ $E[T_{\text{think}}] \approx 8.0\text{ giây/chu trình}$.
* **Phân tích kỹ thuật chuyên sâu (Technical Report Content):**
  - *Mô hình Toán học Little's Law cho Kịch bản Ngâm Tải:*
    + Với $N = 30\text{ VUs}$, thời gian phục vụ trung bình của 5 samplers $T_{\text{service}} \approx 20\text{ ms} = 0.02\text{s}$, tổng think-time $T_{\text{think}} \approx 8.0\text{s}$.
    + Thời gian một chu trình E2E: $R_{\text{E2E}} \approx 8.02\text{s}$.
    + Tần suất chu trình E2E lý thuyết: $X_{\text{E2E}} = \frac{30}{8.02} \approx 3.74\text{ chu trình/giây}$.
    + Thông lượng HTTP lý thuyết: $X_{\text{req}} = 3.74 \times 5 \approx \mathbf{18.7\text{ req/s}}$.
    + Mô hình toán học dự báo chính xác mức thông lượng ngâm ổn định sẽ xoay quanh mức **18.4 – 18.7 req/s**.

---

### Phase 4.3: Thực thi Live Endurance Test & Giám sát Chuỗi Thời gian Tài nguyên Phần cứng
* **Mục tiêu:** Bấm chạy minh họa trực tiếp kịch bản ngâm tải kết hợp quan sát đồng thời tiến trình giám sát tài nguyên trên `htop` và terminal.
* **Thao tác thực hiện chi tiết (Actions / Operations):**
  1. Trên JMeter GUI: Bấm nút **Start (Hình tam giác xanh)** để chạy bài test.
  2. Quan sát đồng hồ JMeter: Số luồng tăng từ 1 lên 30 luồng sau 60 giây và giữ vững tuyệt đối `30/30`.
  3. Quan sát cửa sổ Terminal 1 (`htop`):
     - Mức chiếm dụng CPU của `node server.js`: Dao động cực kỳ ổn định trong dải nhẹ nhàng **2.0% – 4.5%** (đỉnh tức thời không quá 7.0%).
     - Dư địa CPU của hệ điều hành còn trống trên **90%**.
     - Dung lượng RAM RSS của Node.js: Tăng từ từ và ổn định quanh mức 140 MB – 143 MB.
  4. Sau khi minh họa xong thao tác chạy live, bấm nút **Stop** trên JMeter GUI để chuyển sang đối chiếu dữ liệu chuẩn từ đợt chạy ngâm trọn vẹn 11 phút.
* **Phân tích kỹ thuật (Technical Report Content):**
  - Hệ thống vận hành cực kỳ êm ái ở mức 30 VUs, chứng minh mức tải danh định nằm hoàn toàn trong năng lực gánh tải dài hạn của máy chủ backend Node.js.

---

### Phase 4.4: Phân tích Toàn diện Báo cáo HTML Endurance & Bảng Phân rã 5 Endpoints
* **Mục tiêu:** Mở báo cáo HTML độc lập của bài Endurance Test ([`reports/endurance-html/index.html`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_05/reports/endurance-html/index.html)), trích xuất các chỉ số định lượng toàn cục và phân rã hiệu năng từng endpoint sau 11 phút ngâm liên tục.
* **Thao tác thực hiện chi tiết (Actions / Operations):**
  1. Mở trình duyệt web tại file: [`reports/endurance-html/index.html`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_05/reports/endurance-html/index.html).
  2. Rê chuột vào bảng **Test and Report information**: Thời gian chạy từ `4:51 PM` đến `5:02 PM`, kéo dài đúng **659.88 giây (11.0 phút)**.
  3. Rê chuột vào bảng **APDEX**: Điểm Apdex toàn hệ thống đạt **0.999 (Rating: Excellent)**.
  4. Rê chuột vào biểu đồ **Requests Summary**: 100.0% PASS màu xanh lá cây (**14,181 requests**, 0 lỗi).
  5. Cuộn xuống bảng **Statistics Table** và chỉ chuột vào các dòng số liệu phân rã:
* **Bảng Số liệu Thực tế Trích xuất từ Báo cáo HTML Endurance (`reports/endurance-html/`):**
  ```text
  ==================================================================================================================================================
  Nhãn Endpoint / Giao dịch        Số Mẫu     Tỷ lệ Lỗi    Average     Median     90% Line    95% Line    99% Line       Max       Throughput
  ==================================================================================================================================================
  1. POST /api/login                 2,378        0.00%     2.1 ms     2.0 ms       3.0 ms      4.0 ms      8.0 ms     16.0 ms      3.60 req/s
  2. GET /api/products               2,367        0.00%     1.8 ms     2.0 ms       3.0 ms      3.0 ms     10.0 ms     15.0 ms      3.59 req/s
  3. GET /api/products/:id (5 IDs)   2,357        0.00%     1.8 ms     2.0 ms       2.0 ms      3.0 ms     10.0 ms     14.0 ms      3.58 req/s
  4. POST /api/cart                  2,353        0.00%     1.3 ms     1.0 ms       2.0 ms      2.0 ms      3.0 ms      7.0 ms      3.57 req/s
  5. POST /api/checkout              2,348        0.00%    12.0 ms     9.0 ms      20.0 ms     24.0 ms     40.0 ms     48.0 ms      3.56 req/s
  TX_E2E_Order_Workflow              2,378        0.00%    46.6 ms    19.0 ms      28.0 ms     35.0 ms    129.0 ms  6,685.0 ms      3.60 trans/s
  TOTAL                             14,181        0.00%    11.0 ms     2.0 ms      17.0 ms     20.0 ms     38.0 ms  6,685.0 ms     17.89 req/s
  ==================================================================================================================================================
  ```
* **Phân tích kỹ thuật chuyên sâu (Technical Report Content):**
  - *Tổng lượng mẫu đo khổng lồ:* Thu thập trọn vẹn **14,181 mẫu đo** (gồm **11,803 HTTP requests** và **2,378 chu trình E2E** hoàn tất).
  - *Độ trễ phân vị P95 siêu việt:* Phân vị 95th toàn hệ thống đạt **20.0 ms** (nhanh hơn chuẩn SLA $2,000\text{ ms}$ tới **100 lần**). Phân vị 99th đạt **38.0 ms**.
  - *Con số Max 6,685 ms:* Đỉnh trễ cực đại 6.68s xảy ra đơn lẻ tại một chu kỳ dọn rác Scavenge GC của V8 engine kết hợp với một đợt ghi đồng bộ đĩa của SQLite, hoàn toàn không ảnh hưởng đến 99% người dùng khác.

---

### Phase 4.5: Phân tích 11 Cửa sổ Trượt 60 Giây & Kiểm chứng Độ Ổn định Dài hạn (Không Thoái hóa Phân kỳ)
* **Mục tiêu:** Chia nhỏ dữ liệu 11 phút thành 11 cửa sổ trượt 60 giây ($w_0$ đến $w_{10}$) để chứng minh hệ thống không bị suy thoái hiệu năng lũy tiến theo thời gian.
* **Thao tác thực hiện chi tiết (Actions / Operations):**
  1. Mở file tài liệu kỹ thuật [`docs/main-report.md`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_05/docs/main-report.md#L1294-L1325) tại Mục 3.5.3.
  2. Rê chuột phân tích bảng diễn biến 11 cửa sổ trượt:
* **Bảng Diễn biến 11 Cửa sổ Trượt 60 Giây (60s Sliding Windows):**
  ```text
  ====================================================================================================================
  Cửa sổ Trượt    Mốc Thời gian    Số Mẫu    Throughput (RPS)    T_avg (ms)    T_P95 (ms)    Error Rate    Ghi chú Trạng thái
  ====================================================================================================================
  w0               0s - 60s           713        11.88 req/s        6.3 ms         20 ms         0.00%     Pha Ramp-up (1 -> 30 VUs)
  w1              60s - 120s        1,347        22.45 req/s        5.3 ms         17 ms         0.00%     Steady-state ngâm tải
  w2             120s - 180s        1,355        22.58 req/s        5.4 ms         18 ms         0.00%     Ổn định hoàn hảo
  w3             180s - 240s        1,342        22.37 req/s        5.8 ms         19 ms         0.00%     Ổn định hoàn hảo
  w4             240s - 300s        1,353        22.55 req/s        5.6 ms         18 ms         0.00%     Ổn định hoàn hảo
  w5             300s - 360s        1,337        22.28 req/s        8.4 ms         24 ms         0.00%     Tranh chấp I/O nhẹ giữa kỳ
  w6             360s - 420s        1,329        22.15 req/s       11.5 ms         45 ms         0.00%     V8 Scavenge GC + flush SQLite
  w7             420s - 480s        1,343        22.38 req/s        5.4 ms         18 ms         0.00%     Tự phục hồi về bình nguyên
  w8             480s - 540s        1,354        22.57 req/s        5.3 ms         18 ms         0.00%     Ổn định hoàn hảo
  w9             540s - 600s        1,349        22.48 req/s        5.5 ms         18 ms         0.00%     Ổn định hoàn hảo
  w10            600s - 660s        1,359        22.65 req/s       53.7 ms         18 ms         0.00%     Kết thúc 10 phút ngâm
  ====================================================================================================================
  ```
* **Phân tích kỹ thuật chuyên sâu (Technical Report Content):**
  - *Độ Ổn định Thông lượng Tuyệt đối:* Suốt 10 phút steady-state ($w_1$ đến $w_{10}$), thông lượng duy trì phẳng lì ở dải **22.15 – 22.65 mẫu/giây** (tương đương **18.75 req/s** đối với HTTP), với độ lệch chuẩn thông lượng $\sigma < 0.5\%$.
  - *Hiện tượng Đỉnh Dội Tạm thời tại $w_6$:* Tại phút thứ 6 ($w_6$), P95 dội nhẹ từ 18 ms lên 45 ms. Đây là chu kỳ thu gom rác thế hệ trẻ (*Scavenge Garbage Collection*) của V8 engine giải phóng các object tạm, kết hợp với đợt flush bộ đệm CSDL. Ngay lập tức tại cửa sổ $w_7$, P95 đã trở lại mức bình nguyên 18 ms.
  - *Kết luận Không Thoái hóa Phân kỳ (No Divergent Degradation):* Không hề có hiện tượng thời gian đáp ứng trượt tăng dần về cuối bài test, chứng minh hệ thống hoàn toàn bền vững dưới tải danh định.

---

### Phase 4.6: Đo lường Định lượng Tài nguyên Phần cứng, Xác lập Ngưỡng bền & Luận giải Giả thuyết Rò rỉ RAM (`userCarts`)
* **Mục tiêu:** Trình bày số liệu tài nguyên phần cứng từ file `logs/endurance-resources.csv`, công bố chính thức các chỉ số Ngưỡng bền định lượng theo yêu cầu đề bài, và mổ xẻ bản chất lỗi rò rỉ bộ nhớ từ mã nguồn SUT EShop.
* **Thao tác thực hiện chi tiết (Actions / Operations):**
  1. Mở file ảnh minh chứng tài nguyên: [`evidence/endurance-run-monitor.png`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_05/evidence/endurance-run-monitor.png).
  2. Chỉ chuột vào bảng tổng hợp các chỉ số Ngưỡng bền phần cứng:
* **Bảng Tổng hợp Chỉ số Ngưỡng bền Phần cứng (Hardware Endurance Thresholds):**
  ```text
  ====================================================================================================================
  Chỉ số Đo lường Phần cứng               Giá trị Thực nghiệm Đo được      Ngưỡng Tiêu chuẩn SLA    Đánh giá Tuân thủ
  ====================================================================================================================
  Mức Thông lượng Ổn định Tối đa (RPS)     18.4 req/s (đỉnh steady 18.75)   >= 15.0 req/s            Xác lập Ngưỡng bền
  Dung lượng RAM Khởi điểm (Baseline RSS)  140.39 MB                        N/A                      Trạng thái nghỉ
  Dung lượng RAM Kết thúc Steady-State     143.23 MB                        N/A                      Tăng 2.84 MB
  Trần Dung lượng RAM (Memory Ceiling)     143.56 MB                        <= 150.0 MB              Rất an toàn (Thỏa mãn)
  Biến thiên RAM Steady-State (Delta RSS)  +2.84 MB (+2.02%)                Delta RSS <= 15%         Bình nguyên hoàn hảo
  Tốc độ Trôi dạt Bộ nhớ (Memory Drift)    0.2840 MB/phút                   < 1.0 MB/phút            Vượt chuẩn 3.5 lần
  Mức chiếm dụng CPU Trung bình Node.js    2.1%                             < 75.0%                  Tải cực kỳ nhẹ nhàng
  Mức chiếm dụng CPU Đỉnh Node.js          7.0%                             < 75.0%                  Dư địa CPU > 90%
  ====================================================================================================================
  ```
  3. Mở mã nguồn `backend/server.js` tại dòng 286–308:
     - Bôi đen biến toàn cục: `const userCarts = {};`
     - Bôi đen endpoint `POST /api/cart`: `userCarts[userId].push(item);`
     - Bôi đen endpoint `POST /api/checkout`: Hoàn toàn **không có dòng lệnh `delete userCarts[userId];`**.
* **Phân tích kỹ thuật chuyên sâu (Technical Report Content):**
  - *1. Công bố Bộ Chỉ số Ngưỡng bền Phần cứng (Bắt buộc theo HW05 Task 1):*
    + **Mức RPS Ổn định Tối đa (Maximum Stable Throughput):** Đạt **18.4 req/s** (với P95 duy trì $\le 20\text{ ms}$ và Error Rate = 0.00%).
    + **Trần Dung lượng RAM (Memory Ceiling):** Đạt **143.56 MB** (nằm an toàn dưới giới hạn 150 MB).
    + **Dư địa Phần cứng:** CPU chỉ sử dụng 2.1% – 7.0%, RAM khả dụng trên máy chủ luôn $\ge 12.0\text{ GB}$.
  - *2. Mổ xẻ Bản chất Lỗi Rò rỉ Bộ nhớ (Memory Leak Analysis):*
    + Tốc độ trôi dạt bộ nhớ đo được là **$0.2840\text{ MB/phút}$** (tương đương $\approx 17.0\text{ MB/giờ}$).
    + Trong suốt 11 phút ngâm tải, hệ thống đã thực hiện thành công **2,348 lượt checkout**.
    + Do mã nguồn `server.js` quên không giải phóng giỏ hàng sau khi đặt hàng thành công, có đúng **2,348 objects giỏ hàng** bị kẹt vĩnh viễn trong RAM heap của Node.js mà Garbage Collector không thể thu hồi.
    + Mặc dù trong bài test ngắn 11 phút mức tăng 2.84 MB chưa gây sập máy chủ, nhưng trong môi trường Production chạy 24/7 suốt nhiều tuần, lỗi này sẽ khiến Node.js cạn kiệt bộ nhớ Heap (`JavaScript heap out of memory`) và sập tiến trình. Em đã lập **GitHub Issue #190** để cảnh báo đội ngũ phát triển backend SUT EShop.

---

### Phase 4.7: Săn Lỗi Hiểu Sai của AI (Misinterpretation Hunt), Minh chứng GitHub Issues #189, #190, Phê bình AI Critique & Hard Reset Xuất xưởng
* **Mục tiêu:** Trình bày trọn vẹn kết quả phản biện AI theo yêu cầu Task 2 (tìm ra ít nhất 2–3 lỗi đọc sai của AI kèm đối soát log thô), minh chứng 2 báo cáo lỗi trên GitHub, đọc đoạn phê bình AI Critique và thực hiện Hard Reset đưa CSDL về nguyên bản xuất xưởng.
* **Thao tác thực hiện chi tiết (Actions / Operations):**
  1. Mở file [`docs/main-report.md`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_05/docs/main-report.md#L1400-L1580) cuộn đến Mục 4: **AI Analysis & Misinterpretation Hunt (Task 2)**.
  2. Rê chuột phân tích **Bảng Đối chất Săn Lỗi Hiểu Sai của AI (Misinterpretation Hunt Table)**:
     - **Lỗi 1 (P95 vs Average):** AI chỉ nhìn vào con số Average (`3.96 ms` ở Load, `11.0 ms` ở Endurance) và vội vã kết luận *"hệ thống phản hồi cực nhanh, không có bất kỳ rủi ro nào"*.
       + *Phản biện của Sinh viên:* Đối soát với file log raw `.jtl` cho thấy tại phân vị P99 và Max của Stress/Spike, độ trễ đã bùng nổ lên tới **7,084 ms – 8,327 ms** do nghẽn hàng đợi khóa ghi SQLite. Average đã san phẳng toàn bộ đỉnh trễ nghiêm trọng và đánh lừa người kỹ sư.
     - **Lỗi 2 (Nhầm lẫn Connect Time với Server Latency):** AI đọc chỉ số `Connect Time = 10.5 ms` ở request login đầu tiên và nhận định *"backend SUT xử lý đăng nhập bị chậm"*.
       + *Phản biện của Sinh viên:* Connect Time là thời gian bắt tay mạng TCP 3 bước giữa client và OS socket, hoàn toàn không phải thời gian xử lý nội tại của server (Latency TTFB chỉ mất 2.4 ms).
     - **Lỗi 3 (Ảo giác Đề xuất Tối ưu hóa - Hallucinated Optimization):** AI đề xuất thêm B-Tree Index cho bảng `products` và cấu hình Connection Pool cho SQLite để tăng tốc độ.
       + *Phản biện của Sinh viên:* Bảng `products` chỉ có vỏn vẹn **5 sản phẩm mẫu**, lệnh `SELECT` đã chạy tức thì trong Page Cache ($1.8\text{ ms}$). Việc đánh index trên 5 dòng là vô nghĩa. Hơn nữa, SQLite là CSDL embedded đơn file cục bộ truy cập qua file descriptor, hoàn toàn không hỗ trợ và không cần cơ chế Connection Pool qua mạng như PostgreSQL/MySQL.
  3. Chuyển sang trình duyệt web, mở 2 tab GitHub Issues trên repository chính thức:
     - Tab 1: **GitHub Issue #189**: Báo cáo lỗi logic kiểm tra đăng nhập - SUT khóa tài khoản ngay sau **2 lần nhập sai** (thay vì 3 lần theo đặc tả SRS).
     - Tab 2: **GitHub Issue #190**: Báo cáo lỗi rò rỉ bộ nhớ RAM (Memory Leak) do biến toàn cục `userCarts` không được dọn dẹp sau checkout.
  4. Mở file [`docs/ai-critique.md`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/04-exercises/quoc-ky/hw_05/docs/ai-critique.md): Trình chiếu đoạn văn phê bình AI 257 từ trả lời 3 câu hỏi cốt lõi (AI làm sai điều gì? Tại sao AI thất bại? Bài học rút ra khi phối hợp AI).
  5. Chuyển sang Terminal 2, thực thi lệnh **Hard Reset xuất xưởng**:
     ```bash
     ./scripts/refresh_database.sh --hard
     ```
     Đầu ra xác nhận: Chạy `node database.js` khôi phục CSDL về trạng thái gốc ban đầu của nhóm SUT (chỉ còn Admin, Test User, 5 sản phẩm, 0 orders).
  6. Kiểm tra trạng thái Git cuối cùng:
     ```bash
     git status
     ```
     Xác nhận thư mục làm việc sạch sẽ, toàn bộ file log, báo cáo, kịch bản test đã sẵn sàng đóng gói nộp bài.
  7. Kết thúc video thuyết minh và bấm dừng phần mềm quay màn hình.
* **Phân tích kỹ thuật (Technical Report Content):**
  - Khẳng định tính trung thực, không ảo giác (Zero Hallucination Policy) của toàn bộ bài nộp HW05. Mọi con số hiệu năng đều có nguồn gốc từ log thực tế trên máy cá nhân `quocky-linux`.
  - Khẳng định vai trò làm chủ công nghệ của sinh viên: AI chỉ là công cụ hỗ trợ tăng tốc, sinh viên trực tiếp phản biện các lỗi suy diễn sai, thẩm định tính khả thi của đề xuất và chịu trách nhiệm 100% cho kết quả kiểm thử.
