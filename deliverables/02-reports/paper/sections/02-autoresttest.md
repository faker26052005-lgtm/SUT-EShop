## 2. Nghiên cứu & Thực nghiệm Paper 1: AutoRestTest (API Testing)

### 2.1. Chi tiết phương pháp & Kiến trúc công cụ

Bài báo *"AutoRestTest: A Multi-Agent Approach for REST API Testing with Semantic Graphs and LLM-Driven Inputs"* (Myeongsoo Kim, Tyler Stennett, Saurabh Sinha, Alessandro Orso — ICSE 2025 Research Track, arXiv:2411.07098) giải quyết hai điểm nghẽn kinh điển của các công cụ fuzzing REST API truyền thống: (1) đầu vào sinh ngẫu nhiên thiếu ngữ nghĩa nên bị từ chối ngay tại tầng kiểm tra hợp lệ (`400 Bad Request`), và (2) không suy diễn được chuỗi phụ thuộc trạng thái giữa các endpoint (tạo tài nguyên trước rồi lấy định danh truyền cho thao tác đọc/cập nhật/xóa).

Kiến trúc của AutoRestTest kết hợp 3 kỹ thuật cốt lõi:

1. **Đồ thị phụ thuộc thuộc tính ngữ nghĩa (SPDG — Semantic Property Dependency Graph):**
   - Phân tích đặc tả OpenAPI 3.0 kết hợp mô hình embedding và suy luận ngữ nghĩa để ánh xạ quan hệ sản xuất–tiêu thụ (*producer–consumer*) giữa các trường dữ liệu trong phản hồi của endpoint này với tham số đầu vào (path/query/body) của endpoint khác.
2. **Học tăng cường đa tác tử (MARL với Q-Learning):**
   - Theo thiết kế trong bài báo, 4 tác tử Q-Learning phối hợp tối ưu chính sách sinh kiểm thử theo phần thưởng phản hồi HTTP (`2xx` / `4xx` / `500`): chọn endpoint, chọn tổ hợp tham số, sinh giá trị dữ liệu và cấu hình header.
   - Trong phiên bản mã nguồn mở được kiểm chứng thực tế (`q_tables.json`), hệ thống Q-Learning được tách chi tiết thành 7 bảng tác tử phối hợp gồm: `OPERATION AGENT`, `HEADER AGENT`, `PARAMETER AGENT`, `VALUE AGENT`, `BODY OBJECT AGENT`, `DATA SOURCE AGENT`, và `DEPENDENCY AGENT`.
3. **Sinh dữ liệu định hướng bằng LLM (JSON Mode):**
   - Sử dụng LLM qua giao diện OpenAI-compatible API (bật `response_format={"type": "json_object"}`) để khởi tạo bảng giá trị ngữ nghĩa phù hợp bối cảnh nghiệp vụ trước khi chạy pha sinh request MARL. Trong thực nghiệm của nhóm, công cụ được cấu hình chạy qua endpoint tương thích OpenAI của Google Gemini với model `gemini-3.5-flash-lite`.

---

### 2.2. Kịch bản & Thao tác kiểm nghiệm

#### Giai đoạn 1 — Tái lập kết quả công bố (Benchmark `features-service`, ICSE 2025)

- **Mục tiêu:** Chứng minh khả năng cài đặt, vận hành của AutoRestTest trên dịch vụ chuẩn tích hợp sẵn trong kho mã nguồn (`aratrl-service/jdk8_1`), đồng thời kiểm chứng độ phủ operation, chất lượng dữ liệu ngữ nghĩa từ LLM và khả năng phát hiện lỗi `HTTP 500`.
- **Môi trường & Cấu hình chạy:**
  - Dịch vụ mục tiêu: **`features-service`** (`aratrl-openapi/features.yaml`, `18` operations), build bằng Docker `maven:3.8-eclipse-temurin-8` (`mvn clean install -DskipTests -pl cs/rest/original/features-service,cs/rest/artificial/ncs -am`) và chạy tại `http://localhost:30100`.
  - Cấu hình AutoRestTest (`configurations.toml`): `engine = "gemini-3.5-flash-lite"`, `api_base = "https://generativelanguage.googleapis.com/v1beta/openai/"`, `max_tokens = -1`, `parallelize = false`, `max_workers = 1`, `agents.header.enabled = false`.
  - Lệnh thực thi:
    ```bash
    autoresttest --skip-wizard --spec aratrl-openapi/features.yaml --time 300
    ```

#### Giai đoạn 2 — Thử nghiệm thực tế trên `SUT-EShop` (3 kịch bản đối chứng)

- **Đặc tả đầu vào:** Bản OpenAPI đồng bộ [specs/eshop.openapi.yaml](../../../../specs/eshop.openapi.yaml) (`24` paths, `31` operations), chạy trên [backend/server.js](../../../../backend/server.js) tại `http://localhost:3000` (khởi tạo lại SQLite sạch từ [backend/database.sqlite.baseline](../../../../backend/database.sqlite.baseline) trước mỗi lượt). Thực hiện 2 lượt chạy có kiểm soát cùng thời lượng `120s` để vừa đánh giá Ca 1–Ca 2 vừa đối chứng Ca 3:
  - **Lượt A (`eshop-default`, `120s`):** Cấu hình mặc định (`agents.header.enabled = false`, không cấu hình `[custom_headers]`), khởi tạo mới SPDG và bảng giá trị từ `gemini-3.5-flash-lite`.
  - **Lượt B (`eshop-jwt`, `120s`):** Bật `[custom_headers]` truyền `Authorization = "Bearer ${ACCESS_TOKEN}"` (JWT admin lấy từ `POST /api/login`), tái sử dụng cache SPDG & Q-table (`use_cached_graph = true`, `use_cached_table = true`) để cô lập tác động của xác thực, đồng thời chạy backend kèm vòng lặp tự phục hồi tiến trình khi gặp lỗi crash để đo trọn vẹn `120s`.
- **Ca 1 — Khai thác chuỗi phụ thuộc trạng thái (SPDG):** Kiểm tra khả năng nối chuỗi tài nguyên trên nhóm `/api/products`, `/api/categories` và luồng tài khoản (`registerUser` → `forgot-password` → `reset-password`).
- **Ca 2 — Sinh dữ liệu ngữ nghĩa & săn lỗi `HTTP 500` / Crash:** Quan sát payload tiếng Việt/nghiệp vụ E-Shop do LLM sinh và thống kê các lỗi `HTTP 500` cũng như lỗi làm sập server.
- **Ca 3 — Khảo sát cơ chế xác thực (Bearer JWT):** Định lượng sự khác biệt về độ phủ operation và số lỗi phát hiện được giữa Lượt A (mặc định) và Lượt B (`[custom_headers]` JWT).

---

### 2.3. Báo cáo kết quả chạy kiểm nghiệm

#### 2.3.1. Kết quả tái lập trên dịch vụ benchmark `features-service`

Toàn bộ dữ liệu thô và báo cáo của phiên chạy `300` giây được lưu tại thư mục `benchmark-features/`:
- Báo cáo tổng hợp: [benchmark-features/report.json](../assets/02-autoresttest/benchmark-features/report.json)
- Thống kê theo từng operation: [benchmark-features/operation_status_codes.json](../assets/02-autoresttest/benchmark-features/operation_status_codes.json)
- Bảng Q-table & dữ liệu sinh thành công: [q_tables.json](../assets/02-autoresttest/benchmark-features/q_tables.json), [successful_parameters.json](../assets/02-autoresttest/benchmark-features/successful_parameters.json), [successful_bodies.json](../assets/02-autoresttest/benchmark-features/successful_bodies.json), [successful_responses.json](../assets/02-autoresttest/benchmark-features/successful_responses.json)
- Nhật ký tổ hợp lỗi `HTTP 500`: [benchmark-features/server_errors.json](../assets/02-autoresttest/benchmark-features/server_errors.json)

**a) Thống kê tổng quan & phân bố mã trạng thái (`features-service`, `300s`):**

| Chỉ số đo được | Giá trị | Ghi chú |
|---|---:|---|
| Tổng số request đã gửi | `91,303` | Trung bình ~`304` req/s |
| Tổng số operations trong spec | `18` | `aratrl-openapi/features.yaml` |
| Số operation xử lý thành công (`2xx`) | **`18 / 18` (`100.0%`)** | Đạt `200`, `201` hoặc `204` trên toàn bộ endpoint |
| Số tổ hợp gây `HTTP 500` ghi nhận | `27,003` | Phân bố trên `14 / 18` operations |
| Lỗi gọi LLM (`RateLimitError`) | `3` | Gemini Free Tier (`parallelize = false`) |

| Mã HTTP | Số request | Tỷ lệ | Ý nghĩa |
|---|---:|---:|---|
| `500` | 58,227 | 63.77% | Lỗi máy chủ nội bộ (kích hoạt trên 14/18 operations) |
| `200` | 14,296 | 15.66% | Truy vấn / cập nhật thành công |
| `204` | 8,847 | 9.69% | Xóa / thao tác không trả body thành công |
| `201` | 7,547 | 8.27% | Tạo mới tài nguyên thành công |
| `404` | 1,331 | 1.46% | Không tìm thấy tài nguyên |
| `400` | 870 | 0.95% | Đầu vào không hợp lệ |
| `405` | 185 | 0.20% | Sai HTTP method |

**b) Một số operation tiêu biểu phát hiện lỗi `HTTP 500` (trích [operation_status_codes.json](../assets/02-autoresttest/benchmark-features/operation_status_codes.json) & [server_errors.json](../assets/02-autoresttest/benchmark-features/server_errors.json)):**

| Operation | Tổng `500` | Tổ hợp `500` duy nhất | Tổng `2xx` (`200`/`201`/`204`) |
|---|---:|---:|---:|
| `addFeatureToConfiguration` | 21,585 | 10,763 | 25 |
| `deleteFeature` | 9,534 | 4,621 | 154 |
| `updateFeatureOfProduct` | 4,893 | 2,278 | 238 |
| `deleteFeatureOfProduct` | 3,368 | 1,282 | 358 |
| `deleteConfiguration` | 3,065 | 1,120 | 558 |
| `addFeatureToProduct` | 2,569 | 1,382 | 1,031 |
| `addProduct` | 1,142 | 288 | 2,456 |

**c) Minh chứng chất lượng dữ liệu ngữ nghĩa do LLM sinh ra (trích [successful_parameters.json](../assets/02-autoresttest/benchmark-features/successful_parameters.json)):**
- Đối với tham số `productName` trên `getFeaturesForProduct`, `gemini-3.5-flash-lite` đã sinh các giá trị sát ngữ cảnh sản phẩm công nghệ như `"Wireless Mouse"`, `"Mechanical-Keyboard"`, `"Ergonomic-Chair"`, `"Noise-Canceling Headphones"`, `"USB-C-Hub"`, `"Smart-Speaker"`, `"Smartwatch"` thay vì chuỗi ngẫu nhiên, sau đó SPDG và tác tử phụ thuộc tái sử dụng qua chuỗi `addProduct` → `addFeatureToProduct` → `addConfiguration` → `addFeatureToConfiguration`.

**d) Đối chiếu kết quả tái lập với bài báo ICSE 2025:**

| Trục đối chiếu | Công bố trong Paper ICSE 2025 (`arXiv:2411.07098`) | Kết quả tái lập trên `features-service` (`300s`) | Đánh giá đối chiếu |
|---|---|---|---|
| Độ phủ Operation (`2xx`) | Đạt độ phủ đặc tả cao nhất, vượt trội EvoMaster và RESTler nhờ SPDG + MARL | **`18 / 18` (`100.0%`)** operations đều đạt `2xx` | Khớp hoàn toàn |
| Giảm tỷ lệ `400 Bad Request` nhờ LLM | Dữ liệu ngữ nghĩa từ LLM (`gpt-4o-mini`) giúp vượt qua tầng validate đầu vào | Tỷ lệ `400` chỉ **`0.95%`** (`870 / 91,303` requests) khi chạy với `gemini-3.5-flash-lite` | Khớp hoàn toàn |
| Kiến trúc MARL & SPDG | Kết hợp đồ thị SPDG và học tăng cường đa tác tử | `q_tables.json` ghi nhận đầy đủ 7 bảng tác tử (`OPERATION`, `HEADER`, `PARAMETER`, `VALUE`, `BODY OBJECT`, `DATA SOURCE`, `DEPENDENCY`) | Khớp hoàn toàn |
| Cách đếm lỗi `HTTP 500` | Bài báo báo cáo **`42` lỗi `500` duy nhất trên 12 dịch vụ** (gom nhóm theo **stack trace** ở server) | CLI ghi nhận **`27,003` tổ hợp `(parameters, body)`** gây `500` trên `14/18` endpoint (đếm theo tổ hợp đầu vào) | Khác đơn vị đo (cần tách bạch giữa *unique input combos* và *unique stack traces*) |

#### 2.3.2. Kết quả thử nghiệm thực tế trên `SUT-EShop`

Toàn bộ kết quả và log backend của hai lượt chạy trên `SUT-EShop` được lưu tại:
- Lượt A — Mặc định (`eshop-default`): [report.json](../assets/02-autoresttest/eshop-default/report.json), [operation_status_codes.json](../assets/02-autoresttest/eshop-default/operation_status_codes.json), [successful_bodies.json](../assets/02-autoresttest/eshop-default/successful_bodies.json), [successful_parameters.json](../assets/02-autoresttest/eshop-default/successful_parameters.json), [server_errors.json](../assets/02-autoresttest/eshop-default/server_errors.json), [backend-runA.log](../assets/02-autoresttest/eshop-default/backend-runA.log)
- Lượt B — `[custom_headers]` Bearer JWT (`eshop-jwt`): [report.json](../assets/02-autoresttest/eshop-jwt/report.json), [operation_status_codes.json](../assets/02-autoresttest/eshop-jwt/operation_status_codes.json), [successful_bodies.json](../assets/02-autoresttest/eshop-jwt/successful_bodies.json), [successful_parameters.json](../assets/02-autoresttest/eshop-jwt/successful_parameters.json), [server_errors.json](../assets/02-autoresttest/eshop-jwt/server_errors.json), [backend-runB.log](../assets/02-autoresttest/eshop-jwt/backend-runB.log)

**a) Bảng đối chứng tổng hợp 2 chế độ trên `SUT-EShop` (`120s` / lượt, `gemini-3.5-flash-lite`):**

| Chỉ số | Lượt A — Mặc định (`eshop-default`, không JWT) | Lượt B — Bật `[custom_headers]` JWT (`eshop-jwt`) | Ghi chú so sánh |
|---|---:|---:|---|
| Tổng số request đã gửi | `1,154` *(server sập giữa chừng)* | **`37,032`** *(auto-restart sau crash)* | Lượt B đạt lưu lượng gấp **32×** |
| Độ phủ Operation (`2xx`) | `9 / 31` (**`29.03%`**) | **`31 / 31` (`100.0%`)** | Phủ trọn vẹn các nhóm Cart, Checkout, Admin |
| Số phản hồi `200 OK` | `211` (`18.28%`) | **`18,515`** (`50.00%`) | Tăng mạnh tỷ lệ đi qua tầng xử lý hợp lệ |
| Số phản hồi `401 Unauthorized` | **`473`** (`40.99%`) | `481` (`1.30%`, chỉ ở `POST /api/login` sai mật khẩu) | Giải quyết triệt để rào cản xác thực |
| Số phản hồi `400 / 403 / 404` | `21 / 17 / 166` | `9,494 / 670 / 3,218` | Kích hoạt thêm các nhánh kiểm tra ràng buộc |
| Tổng phản hồi `HTTP 500` | `266` (`23.05%`) | **`4,654`** (`12.57%`) | — |
| Tổ hợp `HTTP 500` duy nhất | `31` trên `7` operations | **`493`** trên `18` operations | Mở rộng phát hiện lỗi sang `11` API bảo vệ mới |
| Token LLM sử dụng | `86,129` (`71,510` in / `14,619` out) | `0` *(dùng cache SPDG/Q-table từ Lượt A)* | `0` lỗi LLM (`Failed LLM Queries: {}`) |

**b) Minh chứng theo 3 kịch bản (Ca 1 – Ca 3):**

1. **Ca 1 — Khai thác chuỗi phụ thuộc trạng thái (SPDG & Dependency Agent):**
   - Trong Lượt A ([successful_parameters.json](../assets/02-autoresttest/eshop-default/successful_parameters.json)), AutoRestTest tự suy diễn được chuỗi liên kết giữa `POST /api/register` → `POST /api/forgot-password` (`email: "tranthib@example.com"`) → `POST /api/reset-password` (trích xuất `resetToken: "8187"` trả về ở bước trước để đổi mật khẩu đạt `200 OK`).
   - Với nhóm sản phẩm, công cụ truyền các `id` được tạo từ `POST /api/products` sang `GET /api/products/{id}`, `PUT /api/products/{id}` và `DELETE /api/products/{id}`.
2. **Ca 2 — Sinh dữ liệu ngữ nghĩa bằng LLM & phát hiện lỗi `HTTP 500` / Fatal Crash:**
   - **Dữ liệu ngữ nghĩa tiếng Việt sát nghiệp vụ E-Shop ([successful_bodies.json](../assets/02-autoresttest/eshop-default/successful_bodies.json)):** `gemini-3.5-flash-lite` tạo ra các bộ giá trị có ngữ nghĩa thực tế như tên người dùng (`"Trần Thị B"`, `"Đỗ Văn I"`), email (`"tranthib@example.com"`), sản phẩm (`"Thắt lưng da nam"`, `"Quần tây nam thanh lịch"`, `"Áo sơ mi nam công sở"`, `"Mũ lưỡi trai thể thao"`), kèm URL ảnh và mức giá hợp lý.
   - **Phát hiện lỗi sập server nghiêm trọng (Fatal DoS Crash):** Chuỗi phụ thuộc `POST /api/products` (gửi `price: null`, SQLite lưu `NULL`) → `GET /api/products/{id chẵn}` (`id = 6` ở Lượt A; `id = 112, 18, 160` ở Lượt B) kích hoạt ngoại lệ chưa bắt `TypeError: Cannot read properties of null (reading 'toString')` tại [backend/server.js#L168](../../../../backend/server.js#L168), làm **sập hoàn toàn tiến trình `node server.js`** (`1` lần ở Lượt A trong [backend-runA.log](../assets/02-autoresttest/eshop-default/backend-runA.log); `3` lần ở Lượt B trong [backend-runB.log](../assets/02-autoresttest/eshop-jwt/backend-runB.log)).
   - **Lỗi `HTTP 500` ở tầng handler ([backend-runB.log](../assets/02-autoresttest/eshop-jwt/backend-runB.log)):** Ghi nhận lỗi `TypeError: Cannot destructure property ... of 'req.body' as it is undefined` trên `15` endpoint nhận JSON body (nhiều nhất tại `post_api_reset_password`: `1,684` lần, `post_api_apply_coupon`: `414` lần, `adminUpdateOrderStatus`: `378` lần, `post_api_forgot_password`: `188` lần).
3. **Ca 3 — Khảo sát giới hạn xác thực:**
   - Ở chế độ mặc định (`agents.header.enabled = false`), Header Agent bị tắt (và vốn chỉ thiết kế cho Basic Auth), khiến `19` endpoint yêu cầu JWT đều trả `401`/`403` (`40.99%` tổng request là `401`) và độ phủ dừng ở `29.03%` (`9/31`).
   - Khi khai báo `Authorization = "Bearer ${ACCESS_TOKEN}"` trong mục `[custom_headers]`, độ phủ vọt lên **`100.0%` (`31/31`)**, đồng thời giúp AutoRestTest phát hiện thêm `462` tổ hợp `500` mới trên các endpoint phải đăng nhập như `adminCreateCoupon` (`372` lần / `112` tổ hợp), `adminUpdateOrderStatus` (`378` lần / `100` tổ hợp), `post_api_admin_import_products` (`179` lần), `checkout` (`131` lần).

---

### 2.4. Nhận định & Đánh giá chuyên sâu

- **Điểm mạnh thực tế khi áp dụng vào dự án JavaScript (`SUT-EShop`):**
  1. **Phát hiện lỗi logic trạng thái + sập tiến trình sâu hơn fuzzing đơn lẻ:** Nhờ chuỗi hóa `POST /api/products` (`price = null`) → `GET /api/products/{id chẵn}`, AutoRestTest tự động kích hoạt được lỗi **Fatal Crash** tại [backend/server.js#L168](../../../../backend/server.js#L168) (`null.toString()`) mà kiểm thử từng endpoint rời rạc rất dễ bỏ sót.
  2. **Dữ liệu ngữ nghĩa LLM vượt trội với ngôn ngữ bản địa:** Khả năng sinh giá trị tiếng Việt tự nhiên cho tên sản phẩm, tên người dùng và từ khóa tìm kiếm giúp vượt qua tầng lọc cơ bản và phản ánh đúng bối cảnh `SUT-EShop`, với chi phí token thấp (`86,129` tokens cho toàn bộ 31 operations trong phiên đầu và `0` token ở phiên dùng lại cache).
- **Hạn chế gặp phải trong quá trình thực nghiệm:**
  1. **Thời gian khởi tạo ban đầu dài khi chạy đơn luồng để tránh rate-limit:** Với cấu hình an toàn cho Free Tier (`parallelize = false`, `max_workers = 1`), pha tạo Q-table qua LLM cho `31` operations và tải embedding mất khoảng `7.5` phút trước khi bước vào pha chạy `120s` (dù có thể rút ngắn xuống vài giây ở các lần sau bằng cache).
  2. **Giới hạn của Header Agent với Bearer JWT:** Cơ chế học tự động của Header Agent mặc định tắt và chỉ hỗ trợ Basic Auth; với các ứng dụng hiện đại dùng JWT như `SUT-EShop`, người kiểm thử bắt buộc phải can thiệp thủ công bằng cách lấy token trước và truyền qua `[custom_headers]` (nếu không độ phủ chỉ đạt `29.03%`).
  3. **Cách thống kê lỗi `500` dễ gây nhiễu nếu không đối chiếu log server:** Số lượng `493` tổ hợp lỗi `500` trong `report.json` phản ánh các biến thể input khác nhau chứ không phải `493` bug riêng biệt trong code; vẫn cần kiểm tra log server để gom nhóm theo dòng code/stack trace gốc.
