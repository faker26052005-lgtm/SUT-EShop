## 1. Phân tích chi tiết từng lần chạy

### 1.1 Load Test (100 VU)

* **Throughput:** Tổng đạt **95,07 req/s** (31.271 mẫu), chia đều cho 5 endpoint (~19,06 – 19,14 req/s mỗi endpoint).
* **Độ trễ:** Mean **3,62 ms**, trung vị (median) **3,0 ms**, p90 **10,0 ms**, p95 **12,0 ms**, p99 **30,0 ms**, max **182,0 ms**.
* Nhanh nhất là `04 POST /api/cart` (mean **2,23 ms**, median **1,0 ms**, p95 **6,0 ms**, max **77,0 ms**) — phù hợp với việc giỏ hàng lưu trên RAM.
* Chậm nhất là `05 POST /api/apply-coupon` (mean **4,57 ms**, p95 **13,0 ms**, max **182,0 ms**).


* **Tỷ lệ lỗi:** **0%** (0/31.271).
* **Điểm bão hòa / điểm gãy:** Không xuất hiện.
* **Điểm bất thường cần lưu ý:** Độ trễ trung bình ở Load (**3,62 ms**, p95 **12,0 ms**) lại cao gấp ~4 lần so với Stress 1 ở mức tải cao hơn gấp 9 lần (**0,90 ms**, p95 **2,0 ms**). *Suy đoán (không có trong dữ liệu):* Ở mức tải rất thấp (~95 req/s), CPU Windows có thể đang ở chế độ tiết kiệm điện (P-state/tần số thấp), hoặc V8 JIT compiler và page cache của SQLite chưa được làm nóng tối ưu bằng khi chạy tải cao.

### 1.2 Stress 1 (1.000 VU)

* **Throughput:** Tổng đạt **856,49 req/s** (359.318 mẫu; ~171,62 – 172,23 req/s mỗi endpoint).
* **Độ trễ:** Cực thấp và ổn định — Mean **0,90 ms**, median **1,0 ms**, p90 **2,0 ms**, p95 **2,0 ms**, p99 **3,0 ms**, max **30,0 ms**. `04 POST /api/cart` vẫn nhanh nhất (mean **0,52 ms**, p95 **1,0 ms**), `05 POST /api/apply-coupon` chậm nhất (mean **1,15 ms**, p99 **4,0 ms**).
* **Tỷ lệ lỗi:** **0%** (0/359.318).
* **Điểm bão hòa / điểm gãy:** Chưa chạm tới. Do think time là 0,5–1,0 s (trung bình 0,75 s), 1.000 VU chỉ tạo ra tải đỉnh lý thuyết ~1.333 req/s — vẫn thấp hơn rất nhiều so với trần xử lý thực tế của SUT.

### 1.3 Stress 2 (1.500 VU, think time 0–0,2 s)

* **Throughput:** Tăng tuyến tính từ **261,5 req/s** (giây 0, 35 VU) lên **3.097,6 req/s** (giây 60, 328 VU), sau đó **đi ngang (plateau)** quanh ngưỡng **3.285 – 3.570 req/s** từ giây 70 đến hết bài test (đỉnh **3.570,4 req/s** tại giây 140).
* **Độ trễ:**
* Mẫu khởi động tại giây `-10` có độ trễ **125 ms** (cold start).
* Giai đoạn 0–50 s (35 → 278 VU): avg **1,0 – 2,1 ms**, p95 **2 – 5 ms**.
* Giai đoạn 60–300 s (328 → 1.500 VU): khi throughput đã chạm trần, độ trễ tăng gần như tuyến tính theo số VU (đúng theo định luật Little). Tại đỉnh 1.500 VU (giây 300–400): avg **325,1 – 355,7 ms**, p95 **567 – 616 ms**, p99 **593 – 673 ms**, max **632 – 781 ms**.


* **Tỷ lệ lỗi:** **0%** trong suốt 420 giây.
* **Điểm bão hòa (Saturation point):** Rơi vào khoảng **giây 60–70**, tương ứng **328 – 378 VU** (throughput ~**3.100 – 3.287 req/s**). Tại giây 60, avg tăng vọt từ 2,1 ms lên **4,9 ms** (p95 **13 ms**); sang giây 70, avg nhảy lên **14,2 ms** (p95 **31 ms**) và từ đó throughput không thể tăng thêm nữa.
* **Điểm gãy (Breaking point):** Không có điểm gãy về mặt lỗi (0 lỗi). Nếu xét theo độ trễ, p95 vượt mốc 500 ms tại **giây 260** (~**1.329 VU**, p95 = **503 ms**).
* **Nút cổ chai tài nguyên:** CPU của tiến trình Node.js tăng từ **2,4% → 5,6% → 5,8%** trên tổng 20 luồng logic. Vì 1 luồng logic chiếm $1/20 = 5\%$, con số **5,8%** chứng tỏ **Event Loop đơn luồng của Node.js đã bão hòa 100%** (phần dư ~0,8% là các luồng phụ của libuv/GC). Toàn máy chỉ dùng **12% CPU** và **54% RAM**.

### 1.4 Spike Test (50 VU nền + 1.500 VU đột biến)

* **Giai đoạn nền trước đột biến (giây 10–110, 50 VU):** Rất ổn định, throughput **478,6 – 504,4 req/s**, avg **0,7 – 0,9 ms**, p95 **2 ms**, p99 **2 – 3 ms**, 0 lỗi.
* **Giai đoạn đột biến (giây 120–175, 1.550 VU):** Throughput lập tức chạm đúng trần **3.303,2 – 3.519,4 req/s** như Stress 2. Độ trễ nhảy vọt lên avg **338,9 – 365,1 ms**, p95 **588 – 629 ms**, p99 **614 – 706 ms**, max **910 ms** (ở giây 120 lúc đang ramp-up). Đáng chú ý: **0 lỗi** trong suốt gần 60 giây chịu đỉnh.
* **Điểm gãy (Breaking point):** Xuất hiện đột ngột tại **giây 180–185** (chính xác là giây **182–185**), ngay thời điểm nhóm đột biến kết thúc: **2.924 lỗi**, đẩy p95 lên **781 ms**, p99 lên **1.221 ms**, max lên **1.597 ms**.
* **Phục hồi (giây 185–325, 50 VU):** Phục hồi tức thì về mức nền (**476,6 – 502,4 req/s**, avg **0,7 – 1,0 ms**, p95 **2 ms**, 0 lỗi). CPU Node.js giảm từ **6,2%** về **1,8%**, nhưng RAM giữ nguyên ở **199,8 MB** (so với **143,9 MB** ban đầu) và không giải phóng.

---

## 2. Giải thích lỗi của Spike Test

**Dữ liệu thực tế cho thấy 3 manh mối quan trọng:**

1. Toàn bộ **2.924 lỗi** đều là `HttpHostConnectException: Connection refused: getsockopt` tới `localhost:3000`.
2. Lỗi chỉ xảy ra trong 4 giây cuối của đợt đột biến: giây 182 (**70**), 183 (**698**), 184 (**1.457**), 185 (**699**), trùng khớp với cú nhảy vọt về độ trễ tại giây 180 (p99 lên **1.221 ms**, max **1.597 ms**).
3. **100% lỗi thuộc nhóm "Spike - burst"**, trong khi nhóm nền 50 VU vẫn chạy bình thường với 0 lỗi và hệ thống phục hồi ngay ở giây 185 — chứng tỏ **Node.js không bị crash**.

**Nguyên nhân khả dĩ nhất (*Suy đoán dựa trên dữ liệu*):**

* **Tràn hàng đợi kết nối TCP (TCP listen backlog overflow) kết hợp với hiện tượng đóng băng tạm thời (stall) của Event Loop khi 1.500 luồng đồng loạt đóng/ngắt kết nối.**
* *Cơ chế:* Tại giây 180–185, khi nhóm đột biến hết thời gian chạy (~60 s kể từ giây 120), hàng loạt socket bị đóng/tạo mới hoặc V8 kích hoạt chu kỳ Garbage Collection (GC) lớn để dọn bộ nhớ sau 60 giây tải đỉnh (bằng chứng là độ trễ max vọt lên **1.597 ms**). Khi Event Loop của Node.js bị khựng lại ~1 giây, nó không kịp gọi `accept()` các kết nối mới. Hàng đợi lắng nghe mặc định của Node.js (`backlog = 511`) nhanh chóng bị đầy; lúc này hệ điều hành Windows lập tức trả về gói TCP `RST` cho các kết nối mới, khiến JMeter ghi nhận lỗi `Connection refused`.
* *Tại sao nhóm nền 50 VU không bị lỗi?* *Suy đoán:* Nhóm 50 VU đang tái sử dụng các kết nối HTTP Keep-Alive đã thiết lập sẵn nên không cần bắt tay TCP mới (hoặc xác suất dính lỗi rất thấp do chỉ chiếm ~3% lưu lượng).

**Mức độ chắc chắn:** **Trung bình – Khá (~65–70%)**.

* *Lý do chưa thể chắc chắn 100%:* Dữ liệu hiện có thiếu log của Node.js (GC pause, Event Loop lag), thiếu thông số TCP của Windows (`netstat`, số lượng kết nối `TIME_WAIT`/backlog drop) và chưa rõ cấu hình HTTP Keep-Alive / hành vi dừng thread của JMeter. (Lưu ý: ít khả năng do cạn kiệt ephemeral port của Windows vì lỗi đó thường báo `BindException: Address already in use`, không phải `Connection refused`).

---

## 3. Đề xuất ngưỡng hiệu năng (SLA / Thresholds)

Các ngưỡng dưới đây được thiết kế cho cấu hình hiện tại (1 tiến trình Node.js + SQLite) nhằm đảm bảo hệ thống hoạt động trong vùng tuyến tính, có khoảng dự phòng (headroom) an toàn trước điểm bão hòa:

| Chỉ số | Ngưỡng đề xuất | Cơ sở từ dữ liệu |
| --- | --- | --- |
| **Throughput tối thiểu** | **≥ 2.500 req/s** | Điểm bão hòa thực tế là ~3.300 – 3.500 req/s (Stress 2 & Spike). Đặt ngưỡng ở ~70–75% công suất đỉnh để giữ 25–30% headroom cho các đợt biến động nhỏ. |
| **Độ trễ p95 (tải bình thường)** | **≤ 50 ms** (ở mức ≤ 350 VU) | Tại Stress 2, ở 278 VU p95 là **5 ms**, 328 VU là **13 ms**, 378 VU là **31 ms**. Ngưỡng 50 ms phản ánh đúng ranh giới trước khi hàng đợi bắt đầu tích tụ mạnh. |
| **Độ trễ p95 (tải đỉnh / stress)** | **≤ 500 ms** | Tại Stress 2, p95 vượt 500 ms ở giây 260 (~1.329 VU, p95 = **503 ms**). Vượt mức này trải nghiệm người dùng bắt đầu chậm rõ rệt. |
| **Tỷ lệ lỗi (Error Rate)** | **0%** (Load/Stress)<br>

<br>**≤ 0,1%** (Spike) | Hệ thống đạt **0%** lỗi ở cả Load, Stress 1 và Stress 2. Trong Spike cực đoan, 2.924 lỗi (~1,5% tổng mẫu đợt spike) là quá cao và cần hạ xuống ≤ 0,1%. |
| **CPU Node.js** | **≤ 4,0%** (trên tổng 20 luồng) | 1 luồng logic = 5%. Giữ CPU Node.js ≤ 4% (tương đương ≤ 80% của 1 core) để tránh bão hòa Event Loop như ở Stress 2 (**5,8%**) và Spike (**6,2%**). |
| **RAM Node.js** | **≤ 250 MB** và phải ổn định sau tải | Đỉnh Stress 2 là **218,1 MB**, Spike là **199,8 MB**. Ngưỡng 250 MB kèm điều kiện không tăng tuyến tính theo thời gian giúp phát hiện sớm rò rỉ bộ nhớ từ giỏ hàng in-memory. |

---

## 4. Đề xuất 6+ tối ưu hóa cho SUT và quy trình kiểm thử

| # | Tối ưu hóa | Nút cổ chai giải quyết trong dữ liệu | Hiệu quả kỳ vọng |
| --- | --- | --- | --- |
| **1** | **Tắt hoặc chuyển sang logging bất đồng bộ (Pino / buffer log)** (SUT) | Node.js bão hòa 100% 1 core (**5,8% CPU**) ở ~3.400 req/s trong khi đang in 1 dòng `console.log` mỗi request (~3.400 dòng/giây). `console.log` ra terminal Windows là tác vụ đồng bộ, chặn trực tiếp Event Loop. | Giảm mạnh tải CPU trên Event Loop; kỳ vọng tăng throughput trần thêm **20–50%** và giảm độ trễ p95 ở tải cao. |
| **2** | **Chạy Node.js đa tiến trình (Cluster / PM2)** (SUT) | Node.js bị nghẽn đơn luồng ở **5,8% CPU** trong khi toàn máy mới dùng **12% CPU** (19 luồng logic khác đang nhàn rỗi). | Tận dụng đa nhân CPU, nhân nhiều lần điểm bão hòa (từ ~3.400 req/s lên >10.000 req/s cho các API đọc/in-memory, cho đến khi gặp nút cổ chai tiếp theo là SQLite). |
| **3** | **Chuyển giỏ hàng từ In-Memory sang Redis (hoặc thêm TTL/LRU cache)** (SUT) | RAM Node.js tăng từ **143,9 MB → 199,8 MB** trong Spike và **không giảm** sau khi tải về 50 VU (Stress 2 lên **218,1 MB**). Lưu in-memory vừa gây nguy cơ OOM/GC pause (góp phần gây stall giây 180), vừa ngăn cản chạy Cluster. | Ổn định mức tiêu thụ RAM, giảm thời gian dừng V8 GC, và cho phép mở rộng ngang (scale-out) nhiều tiến trình Node.js. |
| **4** | **Bật SQLite WAL mode (`PRAGMA journal_mode=WAL`) & Prepared Statements** (SUT) | `05 POST /api/apply-coupon` và `01 POST /api/login` luôn chậm hơn `04 POST /api/cart` (ví dụ Load: 4,57 ms vs 2,23 ms). *Suy đoán:* Khi bật Cluster, SQLite mặc định sẽ bị nghẽn khóa ghi (database locked). | Cho phép đọc/ghi đồng thời tốt hơn, giảm độ trễ các endpoint truy vấn DB và ngăn lỗi `SQLITE_BUSY` khi scale. |
| **5** | **Tăng `backlog` của HTTP Server (ví dụ 2048–4096) & tinh chỉnh Keep-Alive** (SUT) | Lỗi **2.924 `Connection refused**` tại giây 182–185 của Spike khi hàng đợi kết nối mặc định (511) bị quá tải trong lúc Event Loop khựng lại. | Tăng sức chịu đựng của hàng đợi kết nối TCP khi có đột biến, giảm thiểu hoặc triệt tiêu lỗi `Connection refused` trong Spike. |
| **6** | **Tách máy chạy JMeter và SUT sang hai máy riêng biệt** (Quy trình test) | JMeter đang chạy chung máy Windows, chiếm **2,9% CPU**, **1,25 GB RAM** và dùng chung loopback TCP stack (`localhost:3000`) với SUT. | Loại bỏ hoàn toàn nhiễu tài nguyên và giới hạn TCP loopback của Windows, cho ra kết quả đo chính xác hơn với môi trường thực tế. |
| **7** | **Thêm giai đoạn Warm-up và thu thập metric nội bộ (V8 GC, Event Loop Lag, TCP stats)** (Quy trình test) | Mẫu đầu tiên ở Stress 2 (**125 ms**) và Spike (**112 ms**) bị nhiễu cold start; đồng thời thiếu log hệ thống nên phải suy đoán nguyên nhân lỗi Spike và nghịch lý Load chậm hơn Stress 1. | Làm sạch dữ liệu đo lường và cung cấp bằng chứng định lượng để khoanh vùng chính xác nút cổ chai (GC vs. OS TCP vs. DB). |