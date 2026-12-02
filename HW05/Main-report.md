# HW05 - Performance Testing: Báo cáo chính

| Mục | Nội dung |
| :-- | :-- |
| Sinh viên | HÀ QUỐC KIÊN, MSSinh viên **23120056**, lớp 23-3 |
| Môn học | CS423 / CSC13003 - Kiểm thử Phần mềm (FIT@HCMUS) |
| Bài tập | HW05 - AI-assisted Performance Testing |
| SUT | EShop (Node.js / Express / SQLite) tại `http://localhost:3000`, repo `ttbhanh/eshop-sut` |
| Công cụ test | Apache JMeter 5.6.3 (chế độ non-GUI), PowerShell, DxDiag |
| Công cụ AI | Claude Sonnet 5.5 (lập kế hoạch, sinh plan và script, rà soát); Google Gemini 3.5 Pro (phân tích log, Task 2) |
| Repo GitHub | https://github.com/faker26052005-lgtm/SUT-EShop/tree/KIEN-HW05 |

**Mục lục**: 1 Môi trường và phần cứng · 2 Thiết kế kiểm thử · 3 Kết quả từng kịch bản · 4 Ngưỡng Endurance · 5 Bug và vấn đề hiệu năng · 6 Task 2 · 7 Task 3 · 8 Agent Skill · 9 Hạn chế · 10 Danh mục bằng chứng

---

## 1. Môi trường và phần cứng

JMeter và SUT chạy **chung một máy**, nên mọi số đo gồm cả tranh chấp tài nguyên giữa hai tiến trình (xem mục 9).

| Hạng mục | Giá trị (nguồn: `DxDiag.txt`) |
| :-- | :-- |
| Tên máy (hostname) | **LAPTOP-E7L1T57G** (trùng các bài tập trước) |
| Hệ điều hành | Windows 11 Home Single Language 64-bit (Build 26200) |
| Mẫu máy | 83JE |
| CPU | 13th Gen Intel Core i7-13650HX, 20 luồng logic, ~2,6 GHz |
| RAM | 16.384 MB (khả dụng cho OS: 16.092 MB) |
| GPU | Intel UHD Graphics; NVIDIA GeForce RTX 5050 Laptop GPU |
| Java | OpenJDK 17 (Microsoft build) |
| JMeter | 5.6.3, `$env:HEAP="-Xms1g -Xmx4g"` khi chạy nhiều nghìn VU |
| Node.js | 25 |

Lưu ý khi đọc CPU: Task Manager chuẩn hóa theo tổng 20 luồng logic, nên **một nhân CPU đầy chỉ hiện ~5%**. Node.js xử lý JavaScript trên một luồng, vì vậy mức ~5% của tiến trình Node trong báo cáo này là dấu hiệu chạm trần một nhân, không phải "CPU còn rảnh".

---

## 2. Thiết kế kiểm thử (Task 1)

### 2.1. Quy trình dùng AI (từng bước, không phải một prompt chung)

| Bước | Việc | Công cụ |
| :-: | :-- | :-- |
| 1 | Đọc đề, đặc tả API, SRS; chọn workflow | Claude |
| 2 | Dựng một plan JMeter tham số hóa (`${__P(...)}`) dùng chung cho Load/Stress/Spike | Claude |
| 3 | Smoke test 1-30 VU, kiểm tra `.jtl` từng request | Sinh viên chạy, Claude đọc |
| 4 | Chọn tham số tải (VU, ramp-up, think time) từ số đo smoke và Load | Claude đề xuất, Sinh viên chạy |
| 5 | Chạy Load, Stress (2 lần), Spike, Endurance; Sinh viên gửi số liệu từng lần | Sinh viên |
| 6 | Viết script tóm tắt `.jtl` và giám sát tài nguyên | Claude |
| 7 | Phân tích log và đặt ngưỡng (Task 2) | Gemini |
| 8 | Rà soát, tạo bug file, báo cáo | Claude, Sinh viên |


### 2.2. Workflow đầu-cuối và độ phủ ba nhóm endpoint

Cả ba plan dùng **cùng một workflow** lặp lại mỗi vòng:

`01 POST /api/login` → `02 GET /api/users/me` → `03 GET /api/orders/my-orders` → `04 POST /api/cart` → `05 POST /api/apply-coupon`

| Nhóm theo đề | Endpoint trong workflow | Lý do chọn |
| :-- | :-- | :-- |
| Auth-heavy | `01 POST /api/login`, kèm trích `token` và `user_id` | Mỗi vòng đăng nhập lại: mỗi request sau mang Bearer token; có truy vấn `SELECT` và cập nhật `login_attempts` |
| Read-heavy | `02 GET /api/users/me`, `03 GET /api/orders/my-orders` | Hai request đọc dữ liệu cá nhân từ SQLite, cần xác thực |
| Transactional | `04 POST /api/cart` (thay đổi trạng thái giỏ hàng), `05 POST /api/apply-coupon` (nghiệp vụ có tính tiền, 2 truy vấn) | Request ghi hoặc tính toán nghiệp vụ |


### 2.3. Dữ liệu điều khiển bằng CSV (data-driven)

| File | Nội dung | Dùng ở |
| :-- | :-- | :-- |
| `data/users.csv` | 100 tài khoản `perf001@eshop.com`... `perf100@eshop.com`, mật khẩu hợp lệ | `01 POST /api/login` |
| `data/products.csv` | Mã sản phẩm | `04 POST /api/cart` |
| `data/coupons.csv` | Mã giảm giá | `05 POST /api/apply-coupon` |

**Khóa tài khoản (3 lần sai)**: kịch bản chỉ đăng nhập bằng mật khẩu **đúng**, nên không bao giờ chạm cơ chế khóa. Dữ liệu được dựng lại giữa các lần chạy bằng cách **khởi động lại SUT** (`initDatabase()` xóa bảng và seed lại mỗi lần nạp), sau đó seed lại 100 tài khoản qua API. Quy trình reset: (1) dừng SUT; (2) chạy lại `node server.js`; (3) seed tài khoản; (4) smoke 1 VU; (5) chạy kịch bản

### 2.4. Ba loại báo cáo (listener) khác nhau

| Plan | Listener | 
| :-- | :-- |
| `23120056_Load_20261122.jmx` | Aggregate Report |
| `23120056_Stress_20261122.jmx` | Summary Report |
| `23120056_Spike_20261122.jmx` | View Results Tree (chỉ ghi lỗi) |

Ngoài ra, mọi lần chạy đều tạo `.jtl` thô và báo cáo HTML (`-e -o`).

### 2.5. Rà soát và sửa plan do AI sinh (human review)

| # | Điểm AI sai, bỏ sót hoặc cần xử lý | Vì sao | Cách sửa |
| :-: | :-- | :-- | :-- |
| 1 | **Tham số tải quá nhẹ**: 30 VU, think time 1-3 s chỉ tạo ~14 req/s (smoke: 4.666 mẫu), tức ~1% công suất server | AI không biết công suất của SUT trước khi đo; chọn tham số theo "thói quen" | Chạy Load 100 VU, Stress 1.000 VU rồi 1.500 VU với think time 0-0,2 s; chọn bằng số đo |
| 2 | **API luôn trả HTTP 200 kể cả lỗi** (theo đặc tả và quan sát) nên assertion mã trạng thái là vô nghĩa | Đặc điểm của endpoint | Thêm assertion nội dung: token tồn tại, email khớp tài khoản đăng nhập, body là mảng JSON, `message = "Added to cart"`, `success = true` |
| 3 | **Không nên assert số tiền ở `apply-coupon`** | API tính sai (API-BUG-01); assert số tiền sẽ đỏ vì bug logic, không phải hiệu năng | Chỉ assert `success = true`; ghi bug riêng |
| 4 | **Khóa tài khoản** | Đặc điểm của endpoint login (3 lần sai thì khóa) | Dùng mật khẩu đúng; reset bằng khởi động lại SUT (mục 2.3) |
| 5 | **Xử lý khi login lỗi**: nếu request sau vẫn chạy với token rỗng sẽ làm nhiễu số liệu | Đặc điểm của workflow phụ thuộc token | Reset `token`, `user_id` mỗi vòng; bọc các request sau trong `If Controller` (chỉ chạy khi có token) |
| 6 | **Spike cần hai nhóm tải** (nền và đột biến) để đo cả lúc tăng đột ngột lẫn hồi phục | Thiết kế kịch bản | Hai thread group: nền 50 VU và Burst 1.500 VU, tham số `${__P(spike_*)}` |
| 7 | **Đoán nguyên nhân khi dữ liệu chưa đủ**; script tóm tắt bỏ sót lỗi nhiều dòng (báo 0 lỗi trong khi có 2.924) | Hạn chế của mô hình, thiếu môi trường thật | Sinh viên đếm độc lập bằng `Select-String ',false,'`; viết lại script (xem Audit, hàng #2 và #7) |

**[Sinh viên bổ sung những lỗi của plan mà bạn tự phát hiện, nếu có]**. Chịu trách nhiệm cuối cùng về plan thuộc về tôi: các tham số trong bảng 2.6 là các giá trị đã chạy thật.

### 2.6. Các lần chạy

| Lần | Plan | Cấu hình | Thời gian | Mục đích |
| :-- | :-- | :-- | :-- | :-- |
| Smoke | Load | 30 VU, think 1-3 s | ~5 phút | Kiểm tra từng request; 4.666 mẫu, 14,2 req/s, 0 lỗi |
| **Load** | `..._Load_...` | 100 VU, ~330 s  | ~5,5 phút | Tải bình thường |
| **Stress 1** | `..._Stress_...` | 1.000 VU, ramp-up 300 s, think 0,5-1,0 s | ~7 phút | Chưa đạt bão hòa (tải lý thuyết ~1.333 req/s) |
| **Stress 2** | `..._Stress_...` | 1.500 VU, ramp-up 300 s, think 0-0,2 s | 420 s | Tìm điểm bão hòa |
| **Spike** | `..._Spike_...` | 50 VU nền + 1.500 VU đột biến (trễ 120 s, ramp 5 s, giữ ~65 s) | ~330 s | Tải đột biến và hồi phục |
| **Endurance** | Stress plan, 600 VU  | ramp-up ~2 phút (đạt 600 VU ở giây 120) | 14 phút | Ngưỡng ổn định |



---

## 3. Kết quả từng kịch bản

Mọi số liệu dưới đây lấy từ `statistics.json` (báo cáo HTML) hoặc từ file timeline tính từ `.jtl`. `pct1ResTime`, `pct2ResTime`, `pct3ResTime` trong `statistics.json` là **p90, p95, p99**.

### 3.1. Load (100 VU)

| Chỉ số | Giá trị |
| :-- | :-- |
| Số mẫu | 31.271 |
| Lỗi | 0 |
| Throughput | 95,07 req/s (khoảng 19,1 req/s mỗi endpoint) |
| Mean / p90 / p95 / p99 / max | 3,62 / 10 / 12 / 30 / 182 ms |

| Endpoint | Mean (ms) | p95 (ms) |
| :-- | :-: | :-: |
| 01 login | 3,89 | 11 |
| 02 users/me | 3,65 | 10 |
| 03 my-orders | 3,78 | 11 |
| 04 cart | 2,23 | 6 |
| 05 apply-coupon | 4,57 | 13 |

Nhận xét: hệ thống rất rảnh ở mức tải này (độ trễ vài ms). `cart` nhanh nhất vì không truy vấn cơ sở dữ liệu; `apply-coupon` chậm nhất vì có hai truy vấn nối tiếp.

### 3.2. Stress

**Stress 1 (1.000 VU, think 0,5-1,0 s)**: 359.318 mẫu, 0 lỗi, 856,49 req/s, mean 0,90 ms, p95 2 ms, p99 3 ms, max 30 ms. Mean mỗi endpoint: login 0,99; users/me 0,94; my-orders 0,92; cart 0,52; apply-coupon 1,15 ms. Throughput bị giới hạn bởi think time (1.000 VU với think trung bình 0,75 s cho tải lý thuyết ~1.333 req/s), chưa chạm trần của server, nên chạy lại với think time thấp.

**Stress 2 (1.500 VU, think 0-0,2 s, ramp-up 300 s)** (timeline theo bucket 10 s):

| Giây | VU | Throughput (req/s) | Mean (ms) | p95 (ms) | p99 (ms) | Lỗi |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 35 | 261,5 | 1,1 | 2 | 3 | 0 |
| 50 | 278 | 2.674,6 | 2,1 | 5 | 8 | 0 |
| 60 | 328 | 3.097,6 | 4,9 | 13 | 21 | 0 |
| 70 | 378 | 3.286,7 | 14,2 | 31 | 41 | 0 |
| 150 | 778 | 3.400,6 | 127,4 | 224 | 242 | 0 |
| 260 | 1.329 | 3.423,9 | 285,9 | 503 | 529 | 0 |
| 300-410 | 1.500 | ~3.285-3.520 | 325-356 | 567-616 | 593-673 | 0 |

Phân biệt ba mốc (không gộp):

| Mốc | Định nghĩa | Giá trị đo được |
| :-- | :-- | :-- |
| **Điểm bão hòa** | Throughput đi ngang | **~380 VU, ~3.300-3.400 req/s** (giây 70) |
| **Vượt SLA** (chọn p95 > 200 ms) | p95 vượt ngưỡng | **~750-780 VU** (giây 140-150: 183 rồi 224 ms) |
| **Điểm gãy** | Xuất hiện lỗi | **Không có**: 0 lỗi tới 1.500 VU |

Kiểm tra bằng định luật Little ở 1.500 VU: `1.500 / 3.400 ≈ 0,44 s` mỗi vòng ≈ độ trễ 0,34 s + think trung bình 0,1 s. Kết quả khớp, nghĩa là sau điểm bão hòa, thêm VU chỉ làm tăng hàng đợi, không tăng throughput.

**Tài nguyên (Stress 2)**, ba mốc chụp bằng Task Manager:

| Mốc | Node (CPU / RAM) | OpenJDK (CPU / RAM) | Toàn máy (CPU / RAM) |
| :-- | :-- | :-- | :-- |
| 1 | 2,4% / 147,8 MB | 0,8% / 579,6 MB | 5% / 50% |
| 2 | 5,6% / 161,9 MB | 2,9% / 1.030,6 MB | 10% / 53% |
| 3 | 5,8% / 218,1 MB | 2,9% / 1.246,7 MB | 12% / 54% |

Node dùng ~5-6% CPU tổng, tương đương **một nhân đầy** trên máy 20 luồng logic: đây là nút cổ chai; còn ~88% CPU toàn máy nhàn rỗi. JMeter chỉ dùng ~3% CPU.

### 3.3. Spike (50 VU nền + 1.500 VU đột biến)

| Giai đoạn | Giây | Throughput (req/s) | Mean (ms) | p95 (ms) | Lỗi |
| :-- | :-: | :-: | :-: | :-: | :-: |
| Nền | 10-110 | 478,6-504,4 | 0,7-0,9 | 2 | 0 |
| Đột biến (ramp 5 s) | 120 | 3.303,2 | 229,3 | 562 | 0 |
| Giữ đỉnh (1.550 VU) | 125-175 | 3.303-3.519 | 339-365 | 588-629 | **0** |
| Cuối đợt đỉnh | 180-184 | 3.290,2 | 334,8 | 781 (p99 1.221, max 1.597) | **2.924** |
| Hồi phục | 185-325 | 476,6-502,4 | 0,7-1,0 | 2 | 0 |

Tổng toàn bài: 348.232 mẫu, **2.924 lỗi (0,84%)**, toàn bộ lỗi nằm trong bucket giây 180-185 và thuộc nhóm đột biến; phân bố theo giây: 70 / 698 / 1.457 / 699. Trong bucket đó tỷ lệ lỗi là 17,8%. Nhóm nền 50 VU không lỗi, và hệ thống **hồi phục dưới 10 s** (bucket giây 185 đã về 493 req/s, mean 1,0 ms).

Nguyên nhân (mức chắc chắn ghi rõ):
- **Có bằng chứng**: lỗi không gắn với mức tải, vì tải 1.550 VU đã được giữ ~55 s trước đó với 0 lỗi. Lỗi xuất hiện đúng 60 s sau khi nhóm đột biến mở kết nối (giây 120-124). Cột `Connect > 0` cho thấy ở giây 180-185 có thêm 1.194 kết nối mới thành công (ngoài số bị từ chối), và `jmeter.properties` có `#httpclient4.time_to_live=60000` (mặc định 60 s).
- **Giả thuyết, chưa chứng minh**: việc nhiều kết nối hết hạn đồng loạt tạo một đợt kết nối mới trong lúc server đang bão hòa, và hàng đợi nhận kết nối bị đầy dẫn tới `Connection refused`. Tôi không có số đo hàng đợi TCP hay Event Loop để xác nhận.
- Loại trừ: lỗi cạn cổng tạm thời của Windows thường báo `BindException`, không phải `Connection refused`.
- Giả thuyết "JMeter ngắt request đang chạy" của tôi không được dữ liệu ủng hộ.

Tài nguyên: Node RAM 143,9 → 199,8 MB (số ghi tay), CPU đỉnh ~6,2% rồi về ~1,8% khi chỉ còn nhóm nền.

### 3.4. Endurance (600 VU, ~14 phút)

| Chỉ số | Giá trị |
| :-- | :-- |
| Số mẫu / lỗi | 2.690.956 / **0** |
| Tổng thể (cả ramp-up) | 3.204,6 req/s; mean 73,1 ms; p90 126; p95 134; p99 144; max 2.473 ms |
| Giữ tải ổn định (giây 120-810, loại bucket bị Firefox) | **3.395 req/s** (dao động 3.276-3.590); p95 trung bình 134 ms (118-146) |
| Mean mỗi endpoint | cart 30,3; my-orders 71,14; login 71,53; users/me 71,52; apply-coupon 121,09 ms |

Nhiễu môi trường: bucket giây 270 có throughput tụt còn 2.032 req/s, p95 vọt lên 974 ms và max 2.473 ms vì tôi mở Firefox trong lúc chạy (không lỗi, server không đổi). Bucket này bị loại khi tính số ổn định; max 2.473 ms của cả bài là do nhiễu này, không phải server.

---

## 4. Ngưỡng Endurance trên phần cứng của tôi (số cụ thể)

| Chỉ số | Giá trị | Nguồn |
| :-- | :-- | :-- |
| **RPS ổn định tối đa** | **~3.395 req/s** (giữ 14 phút, 0 lỗi) | `endurance_run1_timeline.cSinh viên` |
| Độ trễ ở mức đó | p95 ≈ 134 ms, p99 ≈ 144 ms (toàn bài) | `statistics.json` |
| Số VU để đạt trần | ~380 VU (từ Stress 2); Endurance dùng 600 VU | Stress 2, Endurance |
| **RAM Node: trần quan sát** | **264,3 MB** (từ 152 MB đầu, ~184 MB sau ramp-up) | `endurance_resources.cSinh viên` |
| Xu hướng RAM Node | tăng ~4,5 MB/phút (hồi quy giây 126-831), rồi **về 131,4 MB** sau khi dừng tải | cùng file |
| CPU Node | ~5,3% (một nhân đầy) | cùng file |
| RAM OpenJDK (JMeter) | ~925 MB ổn định, đỉnh 994,5 MB | cùng file |
| RAM toàn máy | ~50% | cùng file |

Kết luận: trên máy này, SUT chịu được **~3.400 req/s** liên tục 14 phút với p95 ~134 ms và 0 lỗi; thêm VU chỉ làm tăng độ trễ. RAM Node tăng chậm nhưng tụt xuống 131 MB khi dừng tải, nên **không kết luận rò rỉ** (working set không phải heap).

---

## 5. Bug và vấn đề hiệu năng

| ID | Loại | Mức độ | Tóm tắt | Bằng chứng |
| :-- | :-- | :-: | :-- | :-- |
| API-BUG-01 | Chức năng | High | `POST /api/apply-coupon`: mã giảm giá phần trăm trả `discount_amount` âm, `final_amount` lớn hơn tổng ban đầu (`server.js` dòng 405-407, 425-427) | `scripts/repro_B4_apply_coupon.ps1` |
| API-BUG-02 | Chức năng | Low | `POST /api/cart`: thêm cùng một sản phẩm tạo dòng mới thay vì tăng số lượng (`server.js` dòng 296-301) | `scripts/repro_B25_cart_duplicates.ps1` |
| PERF-BUG-01 | Hiệu năng | Medium | Dưới tải đột biến 1.550 VU, 2.924 lỗi `Connection refused` (0,84% toàn bài) | Spike `.jtl`, mục 3.3 |
| PERF-BUG-02 | Hiệu năng | Low | Throughput bão hòa ở ~3.400 req/s từ ~380 VU do Node dùng đầy một nhân CPU; backend in log mỗi request ra console (`server.js` dòng 14-18) | Stress 2, Endurance |
Tổng cộng **2 bug chức năng và 2 vấn đề hiệu năng**. Chi tiết trong `bugs/*.md`. Rò rỉ bộ nhớ không được báo cáo vì RAM về 131 MB sau khi dừng.

---

## 6. Task 2: AI phân tích và rà soát

### 6.1. Cách thực hiện

Dùng **Gemini 3.5 Pro (trả phí)** trong cuộc trò chuyện tạm thời, tắt tìm kiếm web và bộ nhớ. Prompt chứa bối cảnh, cấu hình 4 lần chạy và số liệu rút từ `.jtl` (file thô quá lớn để dán). Sau đó hỏi tiếp về tối ưu cơ sở dữ liệu, kèm `server.js` và `database.js`

### 6.2. AI đọc đúng

Khoảng 40 con số được đối chiếu với `.jtl` và `statistics.json`, **không có số nào sai**, kể cả việc đọc đúng `pct1/2/3ResTime` là p90/p95/p99 (Load 95,07 req/s, 31.271 mẫu; Stress 2 bão hòa ở giây 60-70; Spike 2.924 lỗi).

### 6.3. Chỗ AI hiểu sai (kèm giá trị đúng từ log thô)

| # | AI nói | Giá trị đúng từ log thô | Vì sao sai |
| :-: | :-- | :-- | :-- |
| M1 | Lỗi Spike do GC làm Event Loop khựng, độ chắc chắn 65-70% | Lỗi rải trong 4 s, đúng 60 s sau khi kết nối đột biến được mở; `time_to_live` mặc định 60 s; 1.194 kết nối mới thành công ở giây 180-185 | Dữ liệu không có số đo GC; không biết hành vi mặc định của JMeter |
| M2 | Đợt lỗi là "điểm gãy" | 1.550 VU giữ ~55 s với 0 lỗi trước đó; Stress 1.500 VU 0 lỗi | Lỗi gắn với thời điểm, không gắn với mức tải |
| M3 | 5,8% CPU = Event Loop bão hòa 100% | CPU tiến trình là tổng mọi luồng | Chưa có `eventLoopUtilization()` |
| M4 | Ngưỡng throughput ≥ 2.500 req/s | Load 100 VU: **95,07 req/s**; Stress 1: **856,49 req/s**, đều 0 lỗi | Nhầm mô hình tải đóng (think time) với năng lực |
| M5 | p95 ≤ 50 ms ở ≤ 350 VU | 350 VU phụ thuộc think time (350 đến ~3.300 req/s) | Ngưỡng nên gắn với tốc độ request, không gắn với VU |
| M6 | RAM Node ≤ 250 MB; RAM "không giải phóng" | Endurance đạt **264,3 MB** với p95 134 ms và 0 lỗi; về **131,4 MB** sau khi dừng | Suy diễn vượt dữ liệu |
| M7 | `console.log` ra terminal Windows là đồng bộ | Tài liệu Node: TTY là **bất đồng bộ trên Windows** | Sai cơ chế |
| M8 | Tách máy "loại bỏ hoàn toàn nhiễu" | JMeter ~3% CPU; 88% CPU máy nhàn rỗi | Nói quá |
| M9 | Cluster là khả thi | `database.js` dòng 15-20 `DROP TABLE` mỗi lần nạp module; giỏ hàng `userCarts` trong bộ nhớ (`server.js` dòng 20) | Không thấy mã nguồn khi phân tích |
| M10 | Một số sai lệch nhỏ | Plateau tới giây 410, tỷ lệ lỗi 1,33% (đợt) / 0,84% (toàn bài), bucket 120 s đang ramp-up | Làm tròn, chọn cửa sổ |

### 6.4. Phân loại đề xuất tối ưu: khả thi hay "ảo" (hallucinated)

| Đề xuất | Phân loại | Căn cứ |
| :-- | :-- | :-- |
| Tắt hoặc chuyển log bất đồng bộ | **Khả thi** (cơ chế "đồng bộ" sai; "+20-50%" không căn cứ) | Middleware log ở `server.js` dòng 14-18 |
| Cluster / PM2 | **Khả thi có điều kiện** | Cần tách khởi tạo DB và đưa giỏ hàng ra ngoài tiến trình |
| Giỏ hàng sang Redis | **Khả thi, lý do sai** | Lý do đúng: chặn chạy nhiều tiến trình và không giới hạn kích thước |
| WAL, prepared statement | **Khả thi, lợi ích chưa rõ** | Workload gần như chỉ đọc |
| Tăng `backlog`, Keep-Alive | **Khả thi, chưa kiểm chứng** | Nguyên nhân thật là TTL 60 s |
| Tách máy JMeter và SUT | **Khả thi, tác dụng nhỏ** | M8 |
| Warm-up, thêm metric nội bộ | **Khả thi, nên làm** | Là cách kiểm chứng M1, M3 |
| Index trên DB | **Khả thi, tác dụng nhỏ** | Bảng `orders` rỗng; `my-orders` (không index) 71,14 ms ≈ `users/me` (khóa chính) 71,52 ms |
| Connection pool | **Ảo với kiến trúc này** | SQLite là cơ sở dữ liệu nhúng, không có kết nối mạng để gộp |
| Bỏ `UPDATE` vô điều kiện ở `login` | **Khả thi, nên thử đầu tiên** (nhưng "giảm độ trễ login" sai: login 71,53 ≈ users/me 71,52 ms vì `UPDATE` không được `await`) | `server.js` login |
| Bỏ `.verbose()` | **Khả thi, chưa kiểm chứng**; giải thích sai (CPU, RAM) | Chi phí thật chưa đo |
| Cache bảng `coupons` | **Khả thi, hợp lý** | `apply-coupon` 2 truy vấn (121 ms) so với 1 truy vấn (~71 ms) |

Không có đề xuất nào hoàn toàn bịa, nhưng ít nhất 6 chi tiết đi kèm là sai hoặc không có căn cứ.

### 6.5. Ngưỡng hiệu năng sau rà soát 

| Chỉ số | Ngưỡng |
| :-- | :-- |
| Năng lực | tham chiếu ≥ 3.300 req/s (Endurance ~3.395 req/s); không dùng làm SLA ở mọi mức tải |
| p95 | ≤ 200 ms tới ~600 VU (~3.400 req/s) |
| Lỗi khi giữ tải | 0% (cảnh báo nếu > 0,1%) |
| Lỗi khi spike | 0 lỗi trong lúc giữ đỉnh; hồi phục dưới 10 s |
| RAM Node | theo xu hướng: không quá ~6 MB/phút khi tải duy trì và về trong 20% mức đầu sau khi dừng |

### 6.6. Kết luận về Gemini

Gemini **đọc số liệu và mã rất chính xác**, và có kiến thức nền tốt (bác bỏ connection pool đúng lý do). Điểm yếu là **giải thích nguyên nhân và định lượng hiệu quả**: đưa ra cơ chế nghe hợp lý (GC, Event Loop khựng) mà dữ liệu không hỗ trợ, bỏ sót mặc định của công cụ đo, đưa ra mức cải thiện không có số đo, không đối chiếu suy luận với số đo ngay trong prompt (`login` không chậm hơn `users/me`), và lặp lại lỗi cũ ở lượt hai. Quy tắc rút ra: dùng AI để **tạo giả thuyết**, dùng log thô để **quyết định**.

---

## 7. Task 3: Mô hình Continuous Performance Testing (G9.6)

Toàn văn: `docs/task3_continuous_performance_testing.md`; lưu đồ: `docs/flowchart_continuous_perf.png` (mã nguồn Mermaid `.mmd`). Đây là **đề xuất thiết kế, chưa cài đặt**.

**Quyết định "có chạy hay không"**: chạy khi commit hoặc PR chạm backend, schema DB, `package.json` hoặc kịch bản perf (bộ lọc `paths` của GitHub Actions); bỏ qua khi chỉ đổi tài liệu hoặc giao diện, và ghi lại quyết định bỏ qua.

**Ba tầng chạy**

| Tầng | Khi nào | Nội dung | Thời gian |
| :-: | :-- | :-- | :-- |
| 1 | Mỗi PR liên quan | Smoke perf 20 VU, 60 s | ~2 phút |
| 2 | Merge vào `main` hoặc hằng đêm | Load 5 phút, Spike; so với baseline | ~12 phút |
| 3 | Hằng tuần | Stress và Endurance 14 phút; hiệu chỉnh ngưỡng | ~25 phút |

**Quy tắc phát hiện hồi quy p95**: hồi quy khi p95 của một endpoint vượt `baseline × 1,2` **và** chênh tuyệt đối > 10 ms; vi phạm thì **chạy lại một lần** trước khi báo. Căn cứ từ dữ liệu HW05:
- Độ phân giải JMeter 1 ms: ở Load 100 VU p95 toàn hệ thống chỉ 12 ms, thay đổi 20% ở mức 2 ms (0,4 ms) là nhiễu.
- Nhiễu tự nhiên ở tải ổn định: Endurance p95 dao động 118-146 ms quanh 134 ms (~±10%), nên ngưỡng 20% nằm trên mức nhiễu.
- Nhiễu môi trường: mở Firefox làm throughput giảm ~40% và p95 lên 974 ms trong một bucket, nên cần runner riêng và quy tắc chạy lại.
- Baseline là **trung vị của N lần chạy gần nhất** trên `main` (ví dụ N = 10).

Các cổng khác: tỷ lệ lỗi > 0,5% hoặc assertion hỏng thì fail ngay; throughput ổn định giảm > 10% thì cảnh báo; loại 30 s đầu khỏi số liệu.

**Phần "Disrupt"**: AI đọc diff và bảng p95 trước/sau để **gợi ý nguyên nhân** trong comment PR. AI chỉ gợi ý, không quyết định pass/fail, vì trong bài này AI từng đọc sai (mục 6); cổng pass/fail dùng quy tắc xác định.

**Đánh đổi**

| Khía cạnh | Lợi ích | Chi phí hoặc rủi ro | Cách giảm |
| :-- | :-- | :-- | :-- |
| Chi phí | Bắt hồi quy sớm | Tầng 2, 3 tốn phút CI, cần runner riêng | Chỉ chạy khi có thay đổi liên quan; PR chỉ chạy tầng 1 |
| Báo động giả | Ngưỡng kép và chạy lại giảm báo động | Quá chặt thì CI luôn đỏ; quá lỏng thì bỏ sót | Hiệu chỉnh bằng dữ liệu tầng 3; theo dõi tỷ lệ flaky |
| Bỏ sót | Tầng 1 nhanh | Smoke 20 VU không thấy lỗi chỉ xuất hiện ở tải cao (như `Connection refused` ở 1.550 VU) | Giữ Spike, Stress ở tầng 2, 3 |
| Độ tin cậy số liệu | Baseline trung vị chống lệch | Đổi runner làm baseline mất ý nghĩa | Ghi cấu hình runner cùng baseline |
| Công sức duy trì | Dùng lại plan tham số hóa | Dữ liệu seed và kịch bản phải theo API | Một bộ plan dùng chung |

Giới hạn: các ngưỡng 1,2 lần, 10 ms, N = 10 chưa kiểm chứng trên CI thật; môi trường HW05 (một máy, JMeter chung với server) chỉ dùng để chọn bậc độ lớn

---

## 8. Agent Skill

Skill `jmeter-perf-workflow` (thư mục `skill/jmeter-perf-workflow/`, bản nén `.zip`) đóng gói quy trình của HW05 để dùng lại cho nhóm endpoint khác:

| Thành phần | Nội dung |
| :-- | :-- |
| `SKILL.md` | Khi nào dùng, đầu vào cần hỏi, 8 bước (đọc spec → dữ liệu → plan tham số hóa → smoke → chạy non-GUI → tóm tắt log → giải thích có bằng chứng → báo cáo), cách chọn tham số Load/Stress/Spike/Endurance, cách đọc số liệu |
| `scripts/analyze_jtl.py` | Tóm tắt `.jtl` bằng module `cSinh viên` (đọc đúng dòng lỗi nhiều dòng): timeline, endpoint, lỗi theo loại và theo giây, ước lượng điểm bão hòa |
| `scripts/summarize_jtl.ps1` | Bản PowerShell |
| `scripts/monitor_resources.ps1` | Ghi CPU/RAM của Node, java và toàn máy mỗi 10 s |
| `reference/plan_checklist.md` | Danh sách kiểm tra khi dựng plan |
| `reference/lessons_learned.md` | 12 bài học từ HW05 (tham số nhẹ, script bỏ sót lỗi, TTL 60 s, nhầm `pct1/2/3`...) |


---

## 9. Hạn chế của phép đo

- **JMeter và SUT chung một máy**: tranh chấp CPU và RAM; số đo là của cấu hình này, không phải của SUT khi triển khai thật.
- **Một lần chạy mỗi kịch bản**: không có độ lặp lại thống kê (Load, Spike, Stress 2); Endurance chỉ một lần.
- **Mô hình tải đóng**: throughput do VU và think time quyết định; không so được trực tiếp với tải thực.
- **Nhiễu**: một lần Firefox làm sai lệch một bucket của Endurance (đã loại khi tính số ổn định).
- **Nguyên nhân lỗi Spike** là giả thuyết có bằng chứng gián tiếp; chưa có số đo hàng đợi TCP hay Event Loop.
- **RAM** là working set, không phải heap; không đủ để kết luận rò rỉ.
- **Độ phủ workflow**: không có tìm kiếm sản phẩm và checkout (mục 2.2).
- **Spike**: chỉ chạy một lần; đợt lỗi đúng 60 s sau khi tạo kết nối nên có thể thay đổi nếu đổi TTL hoặc ramp-up.
- Một số ngưỡng ở mục 6.5 và 7 là đề xuất chưa kiểm chứng ở môi trường khác.
