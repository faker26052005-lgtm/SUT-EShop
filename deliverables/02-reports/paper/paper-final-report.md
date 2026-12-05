# BÁO CÁO NGHIÊN CỨU VÀ THỰC NGHIỆM: API & CONTRACT TESTING

## Thông tin chung (Trang bìa / Header)

- **Chủ đề Seminar:** T06 — API & Contract Testing (*CS423 / CSC15003 — Kiểm Thử Phần Mềm, FIT @ HCMUS*)
- **Giảng viên hướng dẫn:** M.Sc Hồ Tuấn Thanh
- **Nhóm thực hiện:** Nhóm 11
  - Nguyễn Hoàng Anh Tú (`23120183`)
  - Nguyễn Quốc Kỳ (`23120138`)
  - Hà Quốc Kiên (`23120056`)
- **Hệ thống mục tiêu (SUT):** `SUT-EShop` (JavaScript / Node.js / Express 5 + SQLite)
- **Kho mã nguồn:** `https://github.com/faker26052005-lgtm/SUT-EShop`
- **Ngày cập nhật báo cáo:** 2026-12-05
---

## 1. Tổng quan & Quyết định lựa chọn Paper

### 1.1. Tiêu chí sàng lọc Paper

Để đảm bảo tính học thuật lẫn khả năng thực nghiệm trực tiếp trên hệ thống `SUT-EShop`, nhóm đặt ra 4 tiêu chí sàng lọc bắt buộc khi lựa chọn bài báo cho hai mảng **API Testing** và **Contract Testing**:

1. **Tiêu chuẩn học thuật:** Xuất bản tại hội nghị/tạp chí xếp hạng từ **CORE B / Tier-1** trở lên trong vòng 5 năm gần đây (`2022–2026`).
2. **Mã nguồn mở & Khả năng tái lập:** Có kho mã nguồn công khai trên GitHub kèm dữ liệu hoặc dịch vụ benchmark cho phép tái lập kết quả công bố.
3. **Tính tương thích hộp đen với `SUT-EShop` (JavaScript / Node.js):** Hoạt động qua giao thức HTTP/REST dựa trên đặc tả OpenAPI 3.0 mà không phụ thuộc vào instrumentation mã nguồn Java/JVM.
4. **Tính bổ trợ giữa hai hướng tiếp cận:** Một công cụ chuyên sâu về *fuzzing có ngữ nghĩa & phụ thuộc trạng thái* (tìm lỗi crash/`500`) và một công cụ chuyên sâu về *đối chiếu hợp đồng lược đồ* (bắt sai lệch contract & breaking change trong CI/CD).

---

### 1.2. Bối cảnh hệ thống thực nghiệm (`SUT-EShop`)

- **Kiến trúc & Công nghệ:** Backend của `SUT-EShop` ([backend/server.js](../../../backend/server.js)) được xây dựng bằng **Node.js (v20.18.0) / Express 5.2.1** kết hợp cơ sở dữ liệu **SQLite (`sqlite3`)**, khởi chạy tại `http://localhost:3000`. Hệ thống gồm `24` paths / `31` operations thuộc các phân hệ nghiệp vụ:
  - *Xác thực & Người dùng:* `/api/register`, `/api/login`, `/api/forgot-password`, `/api/reset-password`, `/api/users/me`.
  - *Sản phẩm & Danh mục:* `/api/products`, `/api/products/{id}`, `/api/categories`, `/api/categories/{id}`.
  - *Giỏ hàng, Đơn hàng & Mã giảm giá:* `/api/cart`, `/api/checkout`, `/api/orders/my-orders`, `/api/orders/{id}`, `/api/orders/{id}/cancel`, `/api/apply-coupon`, `/api/coupon-usage`, `/api/coupons`.
  - *Quản trị (Admin):* `/api/admin/users`, `/api/admin/orders`, `/api/admin/orders/{id}/status`, `/api/admin/import-products`, `/api/admin/coupons`.
- **Hiện trạng đặc tả OpenAPI:** Ban đầu tệp [specs/eshop.openapi.yaml](../../../specs/eshop.openapi.yaml) của kho mã nguồn đang để trống (`paths: {}`), trong khi bản đặc tả đầy đủ OpenAPI 3.0.3 nằm tại [tests/ai-agent/inputs/openapi.yaml](../../../tests/ai-agent/inputs/openapi.yaml) (`1,251` dòng) nhưng chưa có khai báo `links:`. Ở Giai đoạn 0, nhóm đã đồng bộ toàn bộ `24` paths / `31` operations sang [specs/eshop.openapi.yaml](../../../specs/eshop.openapi.yaml) và bổ sung `operationId` cùng OpenAPI `links:` cho các chuỗi CRUD & đơn hàng.
- **Cơ chế xác thực & điểm đặc thù cần kiểm chứng:** Hệ thống sử dụng **Bearer JWT** (`Authorization: Bearer <token>`, sinh từ `POST /api/login`) cho đa số API cá nhân, giỏ hàng, đặt hàng và quản trị. Tuy nhiên, trong [backend/server.js](../../../backend/server.js) tồn tại một số sai lệch thực tế giữa code và đặc tả (như API `/api/products` `POST/PUT/DELETE` chưa gắn middleware `authenticateToken`, [GET /api/products/:id](../../../backend/server.js#L165-L171) ép `price` sang chuỗi ở ID chẵn và trả `200 {}` thay vì `404`), tạo thành bài toán kiểm chứng thực tế rất rõ nét cho cả hai công cụ.

---

### 1.3. Chốt danh sách Paper lựa chọn & Lý do

| Mảng | Bài báo lựa chọn | Kênh & Xếp hạng | Kỹ thuật cốt lõi | Lý do chọn & Điểm cần lưu ý |
|---|---|---|---|---|
| **API Testing** | *AutoRestTest: A Multi-Agent Approach for REST API Testing with Semantic Graphs and LLM-Driven Inputs* | **ICSE 2025 Research Track** (Tier-1 / CORE A*) | **SPDG** (đồ thị phụ thuộc ngữ nghĩa), **MARL Q-Learning** đa tác tử, sinh giá trị qua **LLM (JSON mode)** | Đại diện mới nhất năm 2025 vượt trội EvoMaster và RESTler trong săn lỗi `HTTP 500` và suy diễn phụ thuộc trạng thái. *Lưu ý:* Header Agent mặc định tắt và chỉ hỗ trợ Basic Auth; cần kiểm chứng thêm `[custom_headers]` cho JWT. |
| **Contract Testing** | *Schemathesis: Deriving Semantics-Aware Fuzzers from Web API Schemas* | **ICSE-Companion 2022** (Tier-1) | **Property-Based Testing** (Hypothesis) từ OpenAPI, **Stateful links + Shrinking**, **Contract Conformance Oracles** đa tầng | Chuẩn mực hàng đầu cho OpenAPI Contract Testing; hỗ trợ đầy đủ `Bearer Token`, bắt sai lệch JSON Schema / status code / Breaking Change nhanh và tích hợp trực tiếp vào GitHub Actions CI/CD. |

---

### 1.4. Quy trình & Thao tác kiểm nghiệm tổng quát

Cả hai bài báo đều được thực nghiệm theo cùng một **quy trình 2 bước chuẩn hóa**:

```mermaid
flowchart LR
    P0["Giai đoạn 0: Chuẩn hóa specs/eshop.openapi.yaml & Cài toolchain"] --> B1["Bước 1: Tái lập trên Benchmark gốc của Paper"]
    B1 --> B1A["AutoRestTest: features-service (JDK 8 Docker, port 30100)"]
    B1 --> B1B["Schemathesis: Swagger PetStore v3 (Docker, port 8080)"]
    B1A --> CMP1["Đối chiếu số liệu công bố (ICSE 2025 / ICSE 2022)"]
    B1B --> CMP1
    CMP1 --> B2["Bước 2: Thử nghiệm có kiểm soát trên SUT-EShop (localhost:3000)"]
    B2 --> B2A["AutoRestTest: SPDG, LLM inputs, 500/Crash, Default vs JWT"]
    B2 --> B2B["Schemathesis: Baseline, Stateful links, Breaking Change, CI Gate"]
    B2A --> SUM["Tổng hợp, So sánh & Đề xuất quy trình CI/CD"]
    B2B --> SUM
```

**Bảng cấu hình môi trường thực nghiệm đã kiểm chứng:**

| Thành phần | Phiên bản / Cấu hình thực tế | Ghi chú triển khai |
|---|---|---|
| Hệ điều hành & Runtime SUT | Linux x86_64, `Node.js v20.18.0`, SQLite 3 | Khởi tạo DB sạch từ [backend/database.sqlite.baseline](../../../backend/database.sqlite.baseline) trước mỗi lượt |
| Quản lý môi trường Python | `uv 0.13.13` | Tách biệt hoàn toàn khỏi Python hệ thống |
| Công cụ Paper 1 (AutoRestTest) | `autoresttest 0.1.0` (`Python 3.10.22`), `selab-gatech/autoresttest` | Dùng LLM `gemini-3.5-flash-lite` qua OpenAI-compatible endpoint (`parallelize = false`, `max_workers = 1`) |
| Công cụ Paper 2 (Schemathesis) | `schemathesis 4.35.0` (`Python 3.12.16`), `seed = 42` | Chạy native CLI và tích hợp CI workflow [.github/workflows/schemathesis-ci.yml](../../../.github/workflows/schemathesis-ci.yml) |
| Hạ tầng dịch vụ Benchmark | Docker (`maven:3.8-eclipse-temurin-8` cho `features-service`; `swaggerapi/petstore3:unstable` cho PetStore v3) | Cô lập hoàn toàn môi trường benchmark khỏi máy host |
---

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

- **Đặc tả đầu vào:** Bản OpenAPI đồng bộ [specs/eshop.openapi.yaml](../../../specs/eshop.openapi.yaml) (`24` paths, `31` operations), chạy trên [backend/server.js](../../../backend/server.js) tại `http://localhost:3000` (khởi tạo lại SQLite sạch từ [backend/database.sqlite.baseline](../../../backend/database.sqlite.baseline) trước mỗi lượt). Thực hiện 2 lượt chạy có kiểm soát cùng thời lượng `120s` để vừa đánh giá Ca 1–Ca 2 vừa đối chứng Ca 3:
  - **Lượt A (`eshop-default`, `120s`):** Cấu hình mặc định (`agents.header.enabled = false`, không cấu hình `[custom_headers]`), khởi tạo mới SPDG và bảng giá trị từ `gemini-3.5-flash-lite`.
  - **Lượt B (`eshop-jwt`, `120s`):** Bật `[custom_headers]` truyền `Authorization = "Bearer ${ACCESS_TOKEN}"` (JWT admin lấy từ `POST /api/login`), tái sử dụng cache SPDG & Q-table (`use_cached_graph = true`, `use_cached_table = true`) để cô lập tác động của xác thực, đồng thời chạy backend kèm vòng lặp tự phục hồi tiến trình khi gặp lỗi crash để đo trọn vẹn `120s`.
- **Ca 1 — Khai thác chuỗi phụ thuộc trạng thái (SPDG):** Kiểm tra khả năng nối chuỗi tài nguyên trên nhóm `/api/products`, `/api/categories` và luồng tài khoản (`registerUser` → `forgot-password` → `reset-password`).
- **Ca 2 — Sinh dữ liệu ngữ nghĩa & săn lỗi `HTTP 500` / Crash:** Quan sát payload tiếng Việt/nghiệp vụ E-Shop do LLM sinh và thống kê các lỗi `HTTP 500` cũng như lỗi làm sập server.
- **Ca 3 — Khảo sát cơ chế xác thực (Bearer JWT):** Định lượng sự khác biệt về độ phủ operation và số lỗi phát hiện được giữa Lượt A (mặc định) và Lượt B (`[custom_headers]` JWT).

---

### 2.3. Báo cáo kết quả chạy kiểm nghiệm

#### 2.3.1. Kết quả tái lập trên dịch vụ benchmark `features-service`

Toàn bộ dữ liệu thô và báo cáo của phiên chạy `300` giây được lưu tại thư mục `benchmark-features/`:
- Báo cáo tổng hợp: [benchmark-features/report.json](assets/02-autoresttest/benchmark-features/report.json)
- Thống kê theo từng operation: [benchmark-features/operation_status_codes.json](assets/02-autoresttest/benchmark-features/operation_status_codes.json)
- Bảng Q-table & dữ liệu sinh thành công: [q_tables.json](assets/02-autoresttest/benchmark-features/q_tables.json), [successful_parameters.json](assets/02-autoresttest/benchmark-features/successful_parameters.json), [successful_bodies.json](assets/02-autoresttest/benchmark-features/successful_bodies.json), [successful_responses.json](assets/02-autoresttest/benchmark-features/successful_responses.json)
- Nhật ký tổ hợp lỗi `HTTP 500`: [benchmark-features/server_errors.json](assets/02-autoresttest/benchmark-features/server_errors.json)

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

**b) Một số operation tiêu biểu phát hiện lỗi `HTTP 500` (trích [operation_status_codes.json](assets/02-autoresttest/benchmark-features/operation_status_codes.json) & [server_errors.json](assets/02-autoresttest/benchmark-features/server_errors.json)):**

| Operation | Tổng `500` | Tổ hợp `500` duy nhất | Tổng `2xx` (`200`/`201`/`204`) |
|---|---:|---:|---:|
| `addFeatureToConfiguration` | 21,585 | 10,763 | 25 |
| `deleteFeature` | 9,534 | 4,621 | 154 |
| `updateFeatureOfProduct` | 4,893 | 2,278 | 238 |
| `deleteFeatureOfProduct` | 3,368 | 1,282 | 358 |
| `deleteConfiguration` | 3,065 | 1,120 | 558 |
| `addFeatureToProduct` | 2,569 | 1,382 | 1,031 |
| `addProduct` | 1,142 | 288 | 2,456 |

**c) Minh chứng chất lượng dữ liệu ngữ nghĩa do LLM sinh ra (trích [successful_parameters.json](assets/02-autoresttest/benchmark-features/successful_parameters.json)):**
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
- Lượt A — Mặc định (`eshop-default`): [report.json](assets/02-autoresttest/eshop-default/report.json), [operation_status_codes.json](assets/02-autoresttest/eshop-default/operation_status_codes.json), [successful_bodies.json](assets/02-autoresttest/eshop-default/successful_bodies.json), [successful_parameters.json](assets/02-autoresttest/eshop-default/successful_parameters.json), [server_errors.json](assets/02-autoresttest/eshop-default/server_errors.json), [backend-runA.log](assets/02-autoresttest/eshop-default/backend-runA.log)
- Lượt B — `[custom_headers]` Bearer JWT (`eshop-jwt`): [report.json](assets/02-autoresttest/eshop-jwt/report.json), [operation_status_codes.json](assets/02-autoresttest/eshop-jwt/operation_status_codes.json), [successful_bodies.json](assets/02-autoresttest/eshop-jwt/successful_bodies.json), [successful_parameters.json](assets/02-autoresttest/eshop-jwt/successful_parameters.json), [server_errors.json](assets/02-autoresttest/eshop-jwt/server_errors.json), [backend-runB.log](assets/02-autoresttest/eshop-jwt/backend-runB.log)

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
   - Trong Lượt A ([successful_parameters.json](assets/02-autoresttest/eshop-default/successful_parameters.json)), AutoRestTest tự suy diễn được chuỗi liên kết giữa `POST /api/register` → `POST /api/forgot-password` (`email: "tranthib@example.com"`) → `POST /api/reset-password` (trích xuất `resetToken: "8187"` trả về ở bước trước để đổi mật khẩu đạt `200 OK`).
   - Với nhóm sản phẩm, công cụ truyền các `id` được tạo từ `POST /api/products` sang `GET /api/products/{id}`, `PUT /api/products/{id}` và `DELETE /api/products/{id}`.
2. **Ca 2 — Sinh dữ liệu ngữ nghĩa bằng LLM & phát hiện lỗi `HTTP 500` / Fatal Crash:**
   - **Dữ liệu ngữ nghĩa tiếng Việt sát nghiệp vụ E-Shop ([successful_bodies.json](assets/02-autoresttest/eshop-default/successful_bodies.json)):** `gemini-3.5-flash-lite` tạo ra các bộ giá trị có ngữ nghĩa thực tế như tên người dùng (`"Trần Thị B"`, `"Đỗ Văn I"`), email (`"tranthib@example.com"`), sản phẩm (`"Thắt lưng da nam"`, `"Quần tây nam thanh lịch"`, `"Áo sơ mi nam công sở"`, `"Mũ lưỡi trai thể thao"`), kèm URL ảnh và mức giá hợp lý.
   - **Phát hiện lỗi sập server nghiêm trọng (Fatal DoS Crash):** Chuỗi phụ thuộc `POST /api/products` (gửi `price: null`, SQLite lưu `NULL`) → `GET /api/products/{id chẵn}` (`id = 6` ở Lượt A; `id = 112, 18, 160` ở Lượt B) kích hoạt ngoại lệ chưa bắt `TypeError: Cannot read properties of null (reading 'toString')` tại [backend/server.js#L168](../../../backend/server.js#L168), làm **sập hoàn toàn tiến trình `node server.js`** (`1` lần ở Lượt A trong [backend-runA.log](assets/02-autoresttest/eshop-default/backend-runA.log); `3` lần ở Lượt B trong [backend-runB.log](assets/02-autoresttest/eshop-jwt/backend-runB.log)).
   - **Lỗi `HTTP 500` ở tầng handler ([backend-runB.log](assets/02-autoresttest/eshop-jwt/backend-runB.log)):** Ghi nhận lỗi `TypeError: Cannot destructure property ... of 'req.body' as it is undefined` trên `15` endpoint nhận JSON body (nhiều nhất tại `post_api_reset_password`: `1,684` lần, `post_api_apply_coupon`: `414` lần, `adminUpdateOrderStatus`: `378` lần, `post_api_forgot_password`: `188` lần).
3. **Ca 3 — Khảo sát giới hạn xác thực:**
   - Ở chế độ mặc định (`agents.header.enabled = false`), Header Agent bị tắt (và vốn chỉ thiết kế cho Basic Auth), khiến `19` endpoint yêu cầu JWT đều trả `401`/`403` (`40.99%` tổng request là `401`) và độ phủ dừng ở `29.03%` (`9/31`).
   - Khi khai báo `Authorization = "Bearer ${ACCESS_TOKEN}"` trong mục `[custom_headers]`, độ phủ vọt lên **`100.0%` (`31/31`)**, đồng thời giúp AutoRestTest phát hiện thêm `462` tổ hợp `500` mới trên các endpoint phải đăng nhập như `adminCreateCoupon` (`372` lần / `112` tổ hợp), `adminUpdateOrderStatus` (`378` lần / `100` tổ hợp), `post_api_admin_import_products` (`179` lần), `checkout` (`131` lần).

---

### 2.4. Nhận định & Đánh giá chuyên sâu

- **Điểm mạnh thực tế khi áp dụng vào dự án JavaScript (`SUT-EShop`):**
  1. **Phát hiện lỗi logic trạng thái + sập tiến trình sâu hơn fuzzing đơn lẻ:** Nhờ chuỗi hóa `POST /api/products` (`price = null`) → `GET /api/products/{id chẵn}`, AutoRestTest tự động kích hoạt được lỗi **Fatal Crash** tại [backend/server.js#L168](../../../backend/server.js#L168) (`null.toString()`) mà kiểm thử từng endpoint rời rạc rất dễ bỏ sót.
  2. **Dữ liệu ngữ nghĩa LLM vượt trội với ngôn ngữ bản địa:** Khả năng sinh giá trị tiếng Việt tự nhiên cho tên sản phẩm, tên người dùng và từ khóa tìm kiếm giúp vượt qua tầng lọc cơ bản và phản ánh đúng bối cảnh `SUT-EShop`, với chi phí token thấp (`86,129` tokens cho toàn bộ 31 operations trong phiên đầu và `0` token ở phiên dùng lại cache).
- **Hạn chế gặp phải trong quá trình thực nghiệm:**
  1. **Thời gian khởi tạo ban đầu dài khi chạy đơn luồng để tránh rate-limit:** Với cấu hình an toàn cho Free Tier (`parallelize = false`, `max_workers = 1`), pha tạo Q-table qua LLM cho `31` operations và tải embedding mất khoảng `7.5` phút trước khi bước vào pha chạy `120s` (dù có thể rút ngắn xuống vài giây ở các lần sau bằng cache).
  2. **Giới hạn của Header Agent với Bearer JWT:** Cơ chế học tự động của Header Agent mặc định tắt và chỉ hỗ trợ Basic Auth; với các ứng dụng hiện đại dùng JWT như `SUT-EShop`, người kiểm thử bắt buộc phải can thiệp thủ công bằng cách lấy token trước và truyền qua `[custom_headers]` (nếu không độ phủ chỉ đạt `29.03%`).
  3. **Cách thống kê lỗi `500` dễ gây nhiễu nếu không đối chiếu log server:** Số lượng `493` tổ hợp lỗi `500` trong `report.json` phản ánh các biến thể input khác nhau chứ không phải `493` bug riêng biệt trong code; vẫn cần kiểm tra log server để gom nhóm theo dòng code/stack trace gốc.

---

## 3. Nghiên cứu & Thực nghiệm Paper 2: Schemathesis (Contract Testing)

### 3.1. Chi tiết phương pháp & Cơ chế kiểm chứng hợp đồng

Bài báo *"Schemathesis: Deriving Semantics-Aware Fuzzers from Web API Schemas"* (Zac Hatfield-Dodds & Dmitry Dygalo, ICSE-Companion 2022, arXiv:2112.10328) giải quyết bài toán cốt lõi trong phát triển Web API hiện đại: mã nguồn triển khai ở phía nhà cung cấp dịch vụ (Provider) thường bị sai lệch âm thầm so với hợp đồng giao tiếp (API Contract) đã công bố qua lược đồ OpenAPI, GraphQL hoặc gRPC.

Kiến trúc và cơ chế hoạt động của Schemathesis gồm 3 trụ cột chính:

1. **Kiểm thử dựa trên thuộc tính (Property-Based Testing) suy diễn trực tiếp từ Schema:**
   - Thay vì dùng các bộ dữ liệu tĩnh hoặc fuzzing ngẫu nhiên mù quáng (dễ tạo input vô nghĩa hoặc bị từ chối ở tầng phân tích cú pháp), Schemathesis biên dịch đặc tả OpenAPI (2.0 / 3.0 / 3.1) thành các bộ sinh dữ liệu nhận thức ngữ nghĩa (*semantics-aware generators*) dựa trên thư viện **Hypothesis**.
   - Công cụ tuân thủ chặt chẽ kiểu dữ liệu, định dạng (`email`, `uuid`, `date-time`), `enum`, ràng buộc biên (`minimum`, `maximum`, `minLength`, `pattern`) và tổ hợp nhiều `Content-Type` (`application/json`, `application/xml`, `application/x-www-form-urlencoded`).
2. **Kiểm thử hợp đồng có trạng thái (`Stateful`) & Thu nhỏ ca lỗi (`Shrinking`):**
   - Khai thác OpenAPI `links` (cùng cơ chế tự động suy diễn quan hệ phụ thuộc giữa các endpoint ở các phiên bản mới) để ghép nối chuỗi lời gọi có trạng thái (ví dụ: tạo tài nguyên `POST` → đọc `GET` → cập nhật `PUT` → xóa `DELETE`).
   - Khi phát hiện chuỗi lời gọi gây lỗi, bộ *shrinking* của Hypothesis tự động rút gọn chuỗi request và payload về kịch bản tối giản nhất có thể tái hiện lỗi, đồng thời xuất ra lệnh `curl` và `st replay <ID>` để lập trình viên kiểm chứng tức thì.
3. **Hệ thống đối chiếu hợp đồng đa tầng (Contract Conformance Oracles):**
   - Trên mỗi cặp Request–Response, Schemathesis tự động đánh giá nhiều lớp thuộc tính hợp đồng thay vì chỉ kiểm tra mã `200 OK`:
     - **`not_a_server_error` (`ST101`):** Không được phát sinh lỗi sập máy chủ `HTTP 5xx`.
     - **`status_code_conformance` (`ST103`):** Mã trạng thái HTTP trả về phải nằm trong tập mã đã khai báo của endpoint đó.
     - **`response_schema_conformance` (`ST108` / `ST109`):** Dữ liệu JSON phản hồi và cấu trúc Header phải khớp chính xác JSON Schema tương ứng với mã trạng thái trả về.
     - **`content_type_conformance`:** Kiểu MIME trả về phải khớp đặc tả.
     - **Các bộ kiểm tra mở rộng trên Schemathesis v4.x:** Kiểm tra từ chối dữ liệu sai đặc tả (`ST201`), chấp nhận dữ liệu hợp lệ (`ST202`), phản hồi đúng `405` cho HTTP method không khai báo (`ST204`), và kiểm tra lỗ hổng xác thực (`ST401`).

---

### 3.2. Kịch bản & Thao tác kiểm nghiệm

#### Giai đoạn 1 — Tái lập kết quả công bố trên dịch vụ benchmark chuẩn (Swagger PetStore v3)

- **Mục tiêu:** Kiểm chứng tính đúng đắn, độ ổn định khi xử lý OpenAPI phức tạp, khả năng bắt lỗi `HTTP 500`, bắt sai lệch hợp đồng đa tầng và khả năng kiểm thử `Stateful` của Schemathesis như đã công bố trong bài báo ICSE-Companion 2022.
- **Môi trường & Dịch vụ mục tiêu:**
  - Công cụ kiểm thử: `Schemathesis v4.35.0` (chạy trên Python 3.12).
  - Dịch vụ benchmark: **Swagger PetStore v3** chạy cục bộ qua Docker (`swaggerapi/petstore3:unstable` tại `http://localhost:8080/api/v3`, đặc tả `http://localhost:8080/api/v3/openapi.json`, chuẩn OpenAPI `3.0.2`, gồm `19` operations).
- **Lệnh thực thi tái lập (với `seed = 42` để đảm bảo tái lập):**

```bash
schemathesis run http://localhost:8080/api/v3/openapi.json \
  --checks all \
  --phases examples,coverage,fuzzing,stateful \
  --max-examples 50 \
  --seed 42 \
  --no-color \
  --report json,junit \
  --report-dir deliverables/02-reports/paper/assets/03-schemathesis/benchmark-petstore \
  2>&1 | tee deliverables/02-reports/paper/assets/03-schemathesis/benchmark-petstore/run.log
```

#### Giai đoạn 2 — Thử nghiệm thực tế trên `SUT-EShop` (4 kịch bản đối chứng)

> *(Ghi chú triển khai trên `SUT-EShop`: File đặc tả chuẩn được đồng bộ tại [specs/eshop.openapi.yaml](../../../specs/eshop.openapi.yaml) gồm `24` paths / `31` operations và đã bổ sung `operationId` + OpenAPI `links:`. Do [backend/server.js](../../../backend/server.js#L290-L301) hiện chỉ có `GET/POST /api/cart` chứ chưa có `PUT/DELETE /api/cart`, kịch bản stateful ở Ca 2 sẽ kiểm chứng trên 2 luồng có thật là chuỗi CRUD `/api/products` & `/api/categories` và luồng mua sắm `/api/checkout → /api/orders/{id} → /api/orders/{id}/cancel`.)*

- **Ca 1 — Rà soát tuân thủ hợp đồng mặc định trên nhánh gốc `SUT-EShop`:** Đăng nhập lấy JWT admin qua `POST /api/login`, chạy Schemathesis trên toàn bộ [specs/eshop.openapi.yaml](../../../specs/eshop.openapi.yaml) (`--phases examples,coverage,fuzzing`, `--checks all`, `--max-examples 30`, `--seed 42`) kèm header `Authorization: Bearer <TOKEN>`.
- **Ca 2 — Kiểm thử hợp đồng có trạng thái (`--phases stateful` qua OpenAPI `links:`):** Khởi động lại server để làm mới SQLite DB và chạy pha `stateful` (`--max-examples 30`, `--seed 42`) trên 2 nhóm chuỗi đã khai báo `links:` (CRUD Products/Categories và Checkout → Order) để kiểm tra tính nhất quán dữ liệu và hành vi thu nhỏ chuỗi lỗi (shrinking).
- **Ca 3 — Giả lập *Breaking Change* ở mã nguồn JavaScript:** Chạy một bản sao cô lập của backend tại cổng `3001` có thay đổi cấu trúc response của `GET /api/products` (đổi trường `price` thành `unitPrice`, lưu diff tại [breaking-change.diff](assets/03-schemathesis/eshop-ca3-breaking-change/breaking-change.diff)) trong khi giữ nguyên [specs/eshop.openapi.yaml](../../../specs/eshop.openapi.yaml), sau đó chạy lại Schemathesis để kiểm chứng khả năng bắt lỗi `ST108`.
- **Ca 4 — Tích hợp kiểm soát hồi quy hợp đồng vào CI/CD:** Tạo file baseline ([schemathesis-baseline.json](assets/03-schemathesis/eshop-ca4-ci/schemathesis-baseline.json)) ghi nhận các lỗi đã biết, kiểm thử đối chiếu với `--baseline` trên bản sạch vs bản Breaking Change, kiểm chứng cổng kiểm tra response contract (`--include-operation-id listProducts`) và cấu hình GitHub Actions workflow tại [.github/workflows/schemathesis-ci.yml](../../../.github/workflows/schemathesis-ci.yml).

---

### 3.3. Báo cáo kết quả chạy kiểm nghiệm

#### 3.3.1. Kết quả tái lập trên dịch vụ benchmark chuẩn (Swagger PetStore v3)

Toàn bộ nhật ký và báo cáo gốc của phiên chạy được lưu tại:
- Log thực thi: [benchmark-petstore/run.log](assets/03-schemathesis/benchmark-petstore/run.log)
- Báo cáo JSON: [json-20261205T171222Z.json](assets/03-schemathesis/benchmark-petstore/json-20261205T171222Z.json)
- Báo cáo JUnit XML: [junit-20261205T171222Z.xml](assets/03-schemathesis/benchmark-petstore/junit-20261205T171222Z.xml)

**a) Thống kê tổng quan và theo từng pha kiểm thử (`Seed: 42`):**

| Hạng mục | Kết quả đo được | Ghi chú chi tiết |
|---|---|---|
| Độ phủ đặc tả | `19 / 19` operations (`100%`) | OpenAPI `3.0.2`, nạp trong `0.17s` |
| Tổng số test case & thời gian | `892` test cases / `9.61s` | `43` test case phát hiện `60` lỗi riêng biệt |
| Pha `Examples` (`0.99s`) | `1 passed`, `5 failed`, `13 skipped` | Kiểm tra theo ví dụ tĩnh trong spec |
| Pha `Coverage` (`0.52s`) | `19 failed` | Phủ biên dữ liệu và HTTP method |
| Pha `Fuzzing` (`3.51s`) | `2 passed`, `17 failed` | Property-based fuzzing đa định dạng |
| Pha `Stateful` (`4.56s`) | `123 passed`, `30 failed` | `153` scenarios; phủ `20 / 56` API links (`56 inferred`) |

**b) Phân loại chi tiết 60 lỗi vi phạm hợp đồng phát hiện được:**

| Mã lỗi | Nhóm kiểm tra (Contract Oracle) | Số lượng |
|---|---|---:|
| `ST103` | Undocumented status code (trả mã HTTP không khai báo trong spec) | 17 |
| `ST101` | Server error (`HTTP 500 Internal Server Error`) | 11 |
| `ST108` | Response violates schema (sai kiểu dữ liệu / thiếu trường bắt buộc) | 9 |
| `ST202` | Schema-valid request rejected (từ chối request hợp lệ theo schema) | 9 |
| `ST401` | API accepts requests without authentication | 7 |
| `ST204` | Wrong response to undeclared method (`TRACE` trả `403` thay vì `405`) | 3 |
| `ST108` | Response header does not conform to the schema | 1 |
| `ST401` | API accepts invalid authentication | 1 |
| `ST109` | JSON deserialization error | 1 |
| `ST201` | Schema-violating request accepted (chấp nhận input vi phạm schema) | 1 |
| **Tổng** | **Tổng số lỗi duy nhất (unique failures)** | **60** |

**c) Đối chiếu kết quả tái lập với bài báo ICSE-Companion 2022:**

> *Lưu ý phạm vi đối chiếu:* Trong bài báo gốc, nhóm tác giả đánh giá **8 fuzzer trên 16 dịch vụ web mã nguồn mở** (tìm được `136` lỗi `HTTP 500` duy nhất so với `33` lỗi của công cụ đứng nhì, và gấp `1.4×` đến `4.5×` số lỗi duy nhất trên từng dịch vụ). Do đó, thực nghiệm trên **Swagger PetStore v3** đóng vai trò kiểm chứng cơ chế và các nhóm oracle đặc trưng của bài báo trên 1 dịch vụ benchmark chuẩn:

| Trục đối chiếu | Công bố trong Paper (ICSE-Companion 2022) | Kết quả tái lập trên PetStore v3 (`v4.35.0`) | Đánh giá |
|---|---|---|---|
| Độ ổn định xử lý schema thực tế | Công cụ duy nhất chạy ổn định > 2/3 số dịch vụ phức tạp mà không bị crash nội bộ | Nạp spec `3.0.2` trong `0.17s`, chạy đủ `19/19` operations qua `JSON`/`XML`/`form-urlencoded` trong `9.61s`, **0 crash nội bộ** | Khớp hoàn toàn |
| Săn lỗi sập máy chủ (`HTTP 500`) | Sinh dữ liệu nhận thức ngữ nghĩa & biên giúp phát hiện lỗi `500` vượt trội (`136` crash trên 16 dịch vụ) | Phát hiện **`11` lỗi `ST101 Server error (500)`** chỉ sau `9.61s` (vd: `PUT /pet` thiếu `id`, `DELETE /user/0`, `GET /pet/findByTags?tags=0`) | Khớp hoàn toàn |
| Bộ Oracle kiểm chứng đa tầng | Phát hiện đồng thời lỗi `5xx`, mã HTTP ngoài spec, sai JSON Schema và sai `Content-Type` | Bắt đủ các nhóm: `ST103` (**17**), `ST108` (**9 + 1**), `ST201/ST202` (**1 + 9**), `ST109` (**1**) | Khớp & toàn diện |
| Kiểm thử `Stateful` & `Shrinking` | Ghép chuỗi lời gọi theo trạng thái và tự thu nhỏ ca lỗi kèm lệnh `curl` tái hiện | Pha `Stateful` chạy `153` scenarios (`20/56` links), bắt `30` lỗi chuỗi và tự in lệnh `curl` + `st replay` | Khớp hoàn toàn |
| Tiến hóa phiên bản (`2022` → `v4.35.0`) | Bản 2022 chủ yếu dựa vào OpenAPI `links` tường minh và các check contract cơ bản | Bản `v4.35.0` tự suy diễn thêm link (`56 inferred`), bổ sung pha `Coverage`, check auth `ST401` (**8**) và method `ST204` (**3**) | Mở rộng tích cực |

**d) Minh chứng 3 lỗi tiêu biểu kèm lệnh `curl` tái hiện (trích từ [benchmark-petstore/run.log](assets/03-schemathesis/benchmark-petstore/run.log)):**

1. **Lỗi `HTTP 500` & mã trạng thái ngoài đặc tả (`ST101`, `ST103`) — `PUT /api/v3/pet` (Test Case `amaw4k`):**
   - Payload hợp lệ theo schema (`id` không được đánh dấu `required` trong spec) nhưng làm backend ném `500 Internal Server Error` dù tài liệu chỉ khai báo `200, 400, 404, 405`:
   ```bash
   curl -X PUT -H 'Content-Type: application/json' \
     -d '{"photoUrls": [], "name": "doggie"}' \
     http://localhost:8080/api/v3/pet
   ```
2. **Sai lệch JSON Schema phản hồi (`ST108`) — `GET /api/v3/pet/findByStatus?status=sold` (Test Case `5xfiKb`):**
   - Phản hồi `200 OK` vi phạm 2 điểm trong schema `Pet`: thiếu trường bắt buộc `photoUrls` ở phần tử thứ hai và trường `tags` trả về mảng chuỗi `["name"]` thay vì mảng object `Tag`:
   ```bash
   curl -X GET 'http://localhost:8080/api/v3/pet/findByStatus?status=sold'
   ```
3. **Thiếu kiểm soát xác thực & mã HTTP ngoài đặc tả (`ST401`, `ST103`) — `DELETE /api/v3/pet/{petId}` (Test Case `iwV5XR`):**
   - Request xóa vẫn nhận `200 OK ("Pet deleted")` dù không có xác thực hợp lệ, đồng thời mã `200` không được khai báo trong spec của endpoint này (chỉ khai báo `400`):
   ```bash
   curl -X DELETE -H 'api_key: [Filtered]' http://localhost:8080/api/v3/pet/10
   ```

#### 3.3.2. Kết quả thử nghiệm thực tế trên `SUT-EShop`

Toàn bộ nhật ký, báo cáo JSON/JUnit và cấu hình minh chứng được lưu tại:
- Ca 1 (Baseline Scan): [run.log](assets/03-schemathesis/eshop-ca1-baseline/run.log), [JSON](assets/03-schemathesis/eshop-ca1-baseline/json-20261205T172210Z.json), [JUnit](assets/03-schemathesis/eshop-ca1-baseline/junit-20261205T172210Z.xml)
- Ca 2 (Stateful Testing): [run.log](assets/03-schemathesis/eshop-ca2-stateful/run.log), [JSON](assets/03-schemathesis/eshop-ca2-stateful/json-20261205T172314Z.json), [JUnit](assets/03-schemathesis/eshop-ca2-stateful/junit-20261205T172314Z.xml)
- Ca 3 (Breaking Change): [run.log](assets/03-schemathesis/eshop-ca3-breaking-change/run.log), [breaking-change.diff](assets/03-schemathesis/eshop-ca3-breaking-change/breaking-change.diff), [JSON](assets/03-schemathesis/eshop-ca3-breaking-change/json-20261205T172502Z.json), [JUnit](assets/03-schemathesis/eshop-ca3-breaking-change/junit-20261205T172502Z.xml)
- Ca 4 (Baseline & CI Gate): [schemathesis-baseline.json](assets/03-schemathesis/eshop-ca4-ci/schemathesis-baseline.json), [clean-with-baseline.log](assets/03-schemathesis/eshop-ca4-ci/clean-with-baseline.log), [breaking-with-baseline.log](assets/03-schemathesis/eshop-ca4-ci/breaking-with-baseline.log), [ci-gate-clean-pass.log](assets/03-schemathesis/eshop-ca4-ci/ci-gate-clean-pass.log), [ci-gate-breaking-fail.log](assets/03-schemathesis/eshop-ca4-ci/ci-gate-breaking-fail.log)

**a) Bảng tổng hợp 4 kịch bản kiểm nghiệm trên `SUT-EShop` (`Seed: 42`):**

| Kịch bản | Phạm vi & Pha chạy | Test cases / Scenarios | Kết quả & Thời gian | Ý nghĩa thực nghiệm |
|---|---|---|---|---|
| **Ca 1 — Quét mặc định toàn API** | `31/31` operations (`Examples`, `Coverage`, `Fuzzing`) | `692` test cases | `60` case phát hiện **`75` unique failures** trong `12.96s` (`0` crash server) | Phơi bày hàng loạt sai lệch giữa `backend/server.js` và OpenAPI |
| **Ca 2 — Stateful (`links`)** | `25` tested / `31` selected (`Stateful` only) | `631` test cases, `138` scenarios (`110 passed`, `28 failed`), `20/40` links (`30 inferred`) | **`38` unique failures** trong `4.91s` | Phát hiện lỗi dây chuyền giữa các bước và lỗi xóa tài nguyên (`ST301`) |
| **Ca 3 — Breaking Change (`price` → `unitPrice`)** | `5/31` operations (`--include-tag Products`) | `118` test cases | **`11` unique failures** trong `1.22s`; bắt ngay `ST108` trên `GET /api/products` | Chứng minh phát hiện tự động sai lệch schema JSON phản hồi |
| **Ca 4 — CI/CD Gate & `--baseline`** | `5` ops (`--baseline`, `11` entries) & `1` op (`listProducts` gate) | `30` cases (sạch) vs `13` cases (breaking) | Baseline: sạch `ST108=0`, breaking **`ST108=1`**; Gate: sạch **`exit 0` (`0.24s`)**, breaking **`exit 1` (`0.21s`)** | Đóng vai trò cổng chặn PR phá vỡ hợp đồng API trong GitHub Actions |

**b) Chi tiết phân loại lỗi phát hiện được ở Ca 1 & Ca 2 trên `SUT-EShop`:**

| Mã lỗi | Mô tả nhóm vi phạm hợp đồng | Ca 1 (Stateless) | Ca 2 (Stateful) |
|---|---|---:|---:|
| `ST103` | Undocumented status code | 15 | 1 |
| `ST108` | Response violates schema | 14 | 20 |
| `ST201` | Schema-violating request accepted | 14 | 6 |
| `ST204` | Wrong response to undeclared method | 10 | 0 |
| `ST101` | Server error (`HTTP 500`) | 9 | 1 |
| `ST202` | Schema-valid request rejected | 5 | 3 |
| `ST401` | API accepts requests without authentication | 4 | 4 |
| `ST105` | Undocumented Content-Type (`text/html` ở lỗi 400/500) | 3 | 1 |
| `ST109` | JSON deserialization error | 1 | 1 |
| `ST301` | Deleted resource still available (Use-after-free) | 0 | 1 |
| **Tổng** | **Số lỗi duy nhất (unique failures)** | **75** | **38** |

**c) Các lỗi thực tế tiêu biểu trên `SUT-EShop` kèm lệnh tái hiện:**

1. **Sai kiểu dữ liệu có điều kiện (`ST108`) — `GET /api/products/{id}` (Test Case `4A4w8w`, Ca 1):**
   - Trong [backend/server.js#L168](../../../backend/server.js#L168), sản phẩm có `id` chẵn bị ép `row.price = row.price.toString()`. Khi gọi `GET /api/products/4`, backend trả `"price": "6000000"` (kiểu `string`) thay vì `number` như khai báo trong schema `Product` (chi tiết tại [eshop-ca1-baseline/run.log](assets/03-schemathesis/eshop-ca1-baseline/run.log)).
2. **Thiếu middleware xác thực (`ST401`) — `DELETE /api/products/{id}` (Test Case `deKUFm`, Ca 1):**
   - Dù OpenAPI khai báo `bearerAuth`, handler trong [backend/server.js#L197-L202](../../../backend/server.js#L197-L202) không gắn `authenticateToken`, khiến request xóa sản phẩm không kèm token vẫn trả `200 OK` (`{"message":"Product deleted"}`):
   ```bash
   curl -X DELETE http://localhost:3000/api/products/5
   ```
3. **Lỗi `HTTP 500` do thiếu validate đầu vào / ràng buộc DB (`ST101`, `ST103`) — `POST /api/admin/coupons` & `POST /api/categories` (Ca 1):**
   - Gửi mã giảm giá trùng lặp trả `500` (`SQLITE_CONSTRAINT: UNIQUE constraint failed: coupons.code`); gửi request thiếu body JSON tới `POST /api/categories` làm Express văng `500` (`TypeError: Cannot destructure property 'name' of 'req.body' as it is undefined`).
4. **Lỗi tài nguyên đã xóa vẫn trả `200 OK` (`ST301` + `ST108`) — `DELETE` → `GET /api/products/{id}` (Test Case `qjIZYg`, Ca 2):**
   - Sau khi `DELETE /api/products/16` thành công, bước tiếp theo gọi `GET /api/products/16` vẫn nhận `200 OK` với body `{}` thay vì `404 Not Found` (vi phạm quy tắc `use_after_free` và thiếu trường bắt buộc `id` của schema `Product`).
5. **Lỗi dây chuyền dữ liệu trong pha Stateful (`ST201` → `ST108`) — `POST /api/checkout` → `GET /api/orders/my-orders` (Test Case `M7vuFU`, `iYgLMY`, Ca 2):**
   - `POST /api/checkout` chấp nhận body rỗng `{}` (`200 OK`), tạo ra đơn hàng có `total_amount` là `NULL` trong SQLite, làm lời gọi `GET /api/orders/my-orders` tiếp theo vi phạm schema `Order` (`null is not of type "number"`).

**d) Minh chứng bắt lỗi Breaking Change (Ca 3) và cổng CI/CD (Ca 4):**

- **Ở Ca 3**, khi đổi trường `price` thành `unitPrice` trong response của `GET /api/products` ([breaking-change.diff](assets/03-schemathesis/eshop-ca3-breaking-change/breaking-change.diff)) mà không cập nhật [specs/eshop.openapi.yaml](../../../specs/eshop.openapi.yaml), Schemathesis phát hiện ngay trong `1.22s` (Test Case `294XvL`, [eshop-ca3-breaking-change/run.log](assets/03-schemathesis/eshop-ca3-breaking-change/run.log)):
  ```text
  - ST108 Response violates schema
      "price" is a required property
      Value: {"id": 1, ..., "unitPrice": 30000000}
  Reproduce with:
      curl -X GET -H 'Authorization: [Filtered]' 'http://localhost:3001/api/products?search='
  ```
- **Ở Ca 4**, việc kết hợp `--baseline` ([schemathesis-baseline.json](assets/03-schemathesis/eshop-ca4-ci/schemathesis-baseline.json), `11` lỗi nền) cho phép theo dõi hồi quy mới (`ST108: 0` tại [clean-with-baseline.log](assets/03-schemathesis/eshop-ca4-ci/clean-with-baseline.log) so với `ST108: 1` mới tại [breaking-with-baseline.log](assets/03-schemathesis/eshop-ca4-ci/breaking-with-baseline.log)), còn cổng kiểm tra nhanh trên `listProducts` hoàn tất dưới `0.25s` với mã thoát **`0`** trên nhánh sạch ([ci-gate-clean-pass.log](assets/03-schemathesis/eshop-ca4-ci/ci-gate-clean-pass.log)) và **`1`** ngay lập tức khi có Breaking Change ([ci-gate-breaking-fail.log](assets/03-schemathesis/eshop-ca4-ci/ci-gate-breaking-fail.log)). Cấu hình tự động hóa đã được tích hợp vào [.github/workflows/schemathesis-ci.yml](../../../.github/workflows/schemathesis-ci.yml).

---

### 3.4. Nhận định & Đánh giá chuyên sâu

- **Hiệu quả thực tế trên `SUT-EShop`:** Không cần viết tay test case, Schemathesis quét toàn bộ `31` operations chỉ trong `12.96s` (stateless) và `4.91s` (stateful), phát hiện chính xác các lỗi thật tồn tại trong mã nguồn JavaScript của `SUT-EShop`: thiếu `authenticateToken` ở API sản phẩm, ép kiểu `price` thành `string` ở ID chẵn, trả `200 {}` thay vì `404` dẫn tới lỗi `ST301` sau `DELETE`, và sập handler (`500 TypeError` / `SQLITE_CONSTRAINT`) khi thiếu validate body. Ở góc độ CI/CD, công cụ đóng vai trò chốt chặn Breaking Change hiệu quả với thời gian phản hồi dưới `1` giây cho nhóm endpoint trọng tâm.
- **Hạn chế quan sát được khi áp dụng:**
  1. **Không phát hiện lỗi logic nghiệp vụ thuần túy:** Schemathesis không thể tự biết sai lệch nghiệp vụ nếu phản hồi vẫn trả đúng mã `200 OK` và đúng kiểu JSON Schema (ví dụ: sai công thức tính giảm giá trong `POST /api/apply-coupon` hoặc cho phép chuyển trạng thái `canceled → delivered` ở `PUT /api/admin/orders/:id/status` khi `status` vẫn nằm trong enum hợp lệ).
  2. **Ảnh hưởng của trạng thái DB dùng chung khi chạy lặp lại:** Các lượt fuzzing ghi dữ liệu (`POST`/`PUT`/`DELETE /api/products`) làm thay đổi bảng SQLite giữa các lần chạy nếu không khởi tạo lại DB sạch từ [backend/database.sqlite.baseline](../../../backend/database.sqlite.baseline), có thể làm lệch đối chiếu `--baseline` nếu chạy đè liên tiếp trên cùng một instance DB. Vì vậy trong CI/CD cần tách DB sạch cho mỗi job hoặc giới hạn cổng kiểm tra nhanh ở các endpoint chỉ đọc kết hợp kiểm thử đầy đủ trên môi trường cô lập.

---

## 4. Tổng hợp, So sánh & Kết luận

### 4.1. Bảng so sánh tổng hợp hiệu quả hai hướng tiếp cận trên `SUT-EShop`

| Tiêu chí so sánh | AutoRestTest (ICSE 2025 — API Testing) | Schemathesis `v4.35.0` (ICSE 2022 — Contract Testing) |
|---|---|---|
| **Mục tiêu trọng tâm** | Khai thác chuỗi phụ thuộc trạng thái (SPDG + MARL Q-Learning) và sinh giá trị ngữ nghĩa (LLM) để đạt độ phủ sâu và săn lỗi sập server (`HTTP 500` / crash). | Đối chiếu tính tuân thủ hợp đồng đa tầng theo lược đồ OpenAPI (status code, JSON Schema, header, method, auth, stateful links) và chặn Breaking Change. |
| **Độ dễ cài đặt & tích hợp JS** | Trung bình–cao: cần Python `3.10`, nhiều thư viện ML (`gensim`, `scikit-learn`, `scipy`), model embedding (`~376MB`), và cấu hình LLM API key (`API_KEY`). | Rất cao: cài qua `uv`/`pip`/`Docker` trong vài giây; chạy trực tiếp trên OpenAPI YAML/JSON của Node.js không cần API key hay model AI. |
| **Xử lý xác thực (`Bearer JWT`)** | Hạn chế ở cấu hình mặc định: Header Agent tắt và chỉ hỗ trợ Basic Auth (`40.99%` request dính `401`, độ phủ `29.03%`). Phải truyền thủ công qua `[custom_headers]` mới đạt `100%` độ phủ (`31/31`). | Hỗ trợ tự nhiên và đầy đủ qua cờ `-H "Authorization: Bearer <TOKEN>"`, `--auth` hoặc kiểm tra tự động `ST401` (phát hiện `4` endpoint `SUT-EShop` quên gắn `authenticateToken`). |
| **Thời gian chạy & Chi phí** | Chậm hơn: mất ~`7.5` phút khởi tạo Q-table đơn luồng (`86,129` tokens `gemini-3.5-flash-lite`) + `120s` MARL (những lần sau dùng cache khởi động trong vài giây). | Cực nhanh, miễn phí: `12.96s` cho toàn bộ `31` operations (stateless, `692` cases), `4.91s` cho pha stateful (`631` cases), và `0.21s–0.24s` cho cổng CI trên 1 endpoint. |
| **Loại lỗi phát hiện nổi bật trên `SUT-EShop`** | • **Fatal DoS Crash ([backend/server.js#L168](../../../backend/server.js#L168))** qua chuỗi `POST /api/products` (`price: null`) → `GET /api/products/{id chẵn}` (`null.toString()`).<br>• `493` tổ hợp `500` trên `18` ops (nhiều `req.body === undefined` `TypeError`).<br>• Chuỗi `register → forgot-password → reset-password` thành công `200 OK`. | • `75` unique failures (stateless) & `38` unique failures (stateful).<br>• Lỗi hợp đồng có điều kiện: `GET /api/products/4` trả `price` dạng `string` (`ST108`).<br>• Lỗ hổng `ST301` (`DELETE` → `GET /api/products/16` vẫn `200 {}`).<br>• Thiếu auth (`ST401`), sai kiểu `ST108`, lỗi `ST101`/`ST105` & Breaking Change (`unitPrice`). |
| **Độ phù hợp với CI/CD** | Phù hợp chạy định kỳ (nightly / pre-release soak testing) hơn là chạy mỗi PR do chi phí LLM và thời gian khởi tạo/fuzzing dài. | Phù hợp hoàn hảo làm **PR Quality Gate** trong GitHub Actions ([.github/workflows/schemathesis-ci.yml](../../../.github/workflows/schemathesis-ci.yml)) nhờ tốc độ dưới `15s`, `--seed`, `--baseline` và xuất `JUnit`/`JSON`. |

---

### 4.2. Kết luận & Hướng phát triển

#### 4.2.1. Tổng kết mức độ hoàn thành mục tiêu
Nhóm đã hoàn thành đầy đủ quy trình nghiên cứu và thực nghiệm đối chứng cho cả 2 bài báo khoa học thuộc mảng **API Testing** và **Contract Testing**:
1. **Chuẩn hóa đặc tả cho `SUT-EShop`:** Đồng bộ `24` paths / `31` operations từ tài liệu nội bộ sang [specs/eshop.openapi.yaml](../../../specs/eshop.openapi.yaml) và bổ sung `operationId` cùng OpenAPI `links:` phục vụ kiểm thử có trạng thái.
2. **Tái lập benchmark gốc:** Kiểm chứng thành công **AutoRestTest** trên `features-service` (`18/18` = `100%` độ phủ `2xx`, `91,303` requests, `0.95%` tỷ lệ `400`, `27,003` tổ hợp `500` trên `14/18` operations trong `300s`) và **Schemathesis** trên **Swagger PetStore v3** (`19/19` operations, `892` test cases, `60` unique failures trong `9.61s`).
3. **Thực nghiệm chuyên sâu trên `SUT-EShop`:** Hai công cụ đã phát hiện bổ sung lẫn nhau cả các lỗi hợp đồng âm thầm (sai kiểu dữ liệu `price`, thiếu `authenticateToken`, `ST301` trả `200 {}` sau xóa, Breaking Change `unitPrice`) lẫn lỗi sập tiến trình nghiêm trọng (`null.toString()` làm chết `node server.js`) và `HTTP 500` ở `18` operations.

#### 4.2.2. Đề xuất kiến trúc kết hợp cho quy trình phát triển `SUT-EShop`
Từ kết quả đối chứng, **AutoRestTest và Schemathesis không thay thế mà bổ trợ trực tiếp cho nhau**. Nhóm đề xuất mô hình kiểm thử API 3 lớp cho `SUT-EShop`:

1. **Lớp 1 — PR Contract Gate (Schemathesis + GitHub Actions):** Chạy tự động trên mọi Pull Request qua [.github/workflows/schemathesis-ci.yml](../../../.github/workflows/schemathesis-ci.yml) (kết hợp `--baseline` để kiểm soát nợ kỹ thuật cũ và chặn tức thì mọi *Breaking Change* mới trong `< 1–15s`).
2. **Lớp 2 — Business Logic & Regression Tests (Karate / Postman / Pact):** Đảm bảo các quy tắc nghiệp vụ sâu mà kiểm thử dựa trên schema chưa tự suy luận được (như công thức tính mã giảm giá `POST /api/apply-coupon`, kiểm tra chuyển trạng thái đơn hàng `canceled → delivered`, phân quyền RBAC chi tiết).
3. **Lớp 3 — Nightly Deep Fuzzing & Crash Hunting (AutoRestTest):** Chạy định kỳ theo lịch trên môi trường staging (với `[custom_headers]` truyền JWT và cơ chế tự khởi động lại/thu gom stack trace server) để khai thác dữ liệu ngữ nghĩa bằng LLM và phát hiện sớm các lỗi chuỗi trạng thái hoặc *Fatal Crash* tiềm ẩn trước khi phát hành.
---

## 5. Tài liệu tham khảo (References)

### 5.1. Bài báo khoa học (Academic Papers)

1. M. Kim, T. Stennett, S. Sinha, and A. Orso, *"AutoRestTest: A Multi-Agent Approach for REST API Testing with Semantic Graphs and LLM-Driven Inputs,"* in *Proceedings of the IEEE/ACM 47th International Conference on Software Engineering (ICSE 2025 Research Track)*, 2025. arXiv:2411.07098. [https://arxiv.org/abs/2411.07098](https://arxiv.org/abs/2411.07098)
2. T. Stennett, M. Kim, S. Sinha, and A. Orso, *"AutoRestTest: A Tool for Automated REST API Testing Using LLMs and MARL,"* in *Proceedings of the IEEE/ACM 47th International Conference on Software Engineering: Companion Proceedings (ICSE-Companion 2025)*, 2025. arXiv:2501.08600. [https://arxiv.org/abs/2501.08600](https://arxiv.org/abs/2501.08600)
3. Z. Hatfield-Dodds and D. Dygalo, *"Schemathesis: Deriving Semantics-Aware Fuzzers from Web API Schemas,"* in *Proceedings of the IEEE/ACM 44th International Conference on Software Engineering: Companion Proceedings (ICSE-Companion 2022)*, 2022. arXiv:2112.10328. [https://arxiv.org/abs/2112.10328](https://arxiv.org/abs/2112.10328)
4. A. Arcuri, *"RESTful API Automated Test Case Generation with EvoMaster,"* *ACM Transactions on Software Engineering and Methodology (TOSEM)*, vol. 28, no. 1, 2019 (công cụ đối chiếu trong đánh giá AutoRestTest).
5. V. Atlidakis, P. Godefroid, and M. Polishchuk, *"RESTler: Stateful REST API Fuzzing,"* in *Proceedings of the IEEE/ACM 41st International Conference on Software Engineering (ICSE 2019)*, pp. 748–758, 2019 (công cụ đối chiếu trong đánh giá AutoRestTest).

### 5.2. Kho mã nguồn, Tài liệu kỹ thuật & Dữ liệu thực nghiệm

- **AutoRestTest Official Repository (SELab, Georgia Tech):** [https://github.com/selab-gatech/autoresttest](https://github.com/selab-gatech/autoresttest)
- **Schemathesis Official Repository & Documentation:** [https://github.com/schemathesis/schemathesis](https://github.com/schemathesis/schemathesis) · [https://schemathesis.io/](https://schemathesis.io/)
- **Swagger PetStore v3 Benchmark Image:** `swaggerapi/petstore3:unstable` ([https://github.com/swagger-api/swagger-petstore](https://github.com/swagger-api/swagger-petstore))
- **Hệ thống mục tiêu & Dữ liệu thực nghiệm `SUT-EShop` (Nhóm 11):**
  - Kho mã nguồn chính: [https://github.com/faker26052005-lgtm/SUT-EShop](https://github.com/faker26052005-lgtm/SUT-EShop)
  - Tài liệu nghiên cứu & kế hoạch triển khai: [API & Contract Testing Paper Research](materials/API%20&%20Contract%20Testing%20Paper%20Research%204254182b872e80a78545e0ede9c7d57c.md), [paper-implementation-plan.md](materials/paper-implementation-plan.md), [paper-report-template.md](materials/paper-report-template.md)
  - Đặc tả API & mã nguồn SUT: [specs/eshop.openapi.yaml](../../../specs/eshop.openapi.yaml), [specs/api_specification.md](../../../specs/api_specification.md), [backend/server.js](../../../backend/server.js), [backend/database.js](../../../backend/database.js)
  - Cấu hình CI Contract Gate: [.github/workflows/schemathesis-ci.yml](../../../.github/workflows/schemathesis-ci.yml)
  - Minh chứng thực nghiệm AutoRestTest:
    - Benchmark `features-service`: [report.json](assets/02-autoresttest/benchmark-features/report.json), [operation_status_codes.json](assets/02-autoresttest/benchmark-features/operation_status_codes.json), [successful_parameters.json](assets/02-autoresttest/benchmark-features/successful_parameters.json), [server_errors.json](assets/02-autoresttest/benchmark-features/server_errors.json)
    - `SUT-EShop` mặc định: [report.json](assets/02-autoresttest/eshop-default/report.json), [operation_status_codes.json](assets/02-autoresttest/eshop-default/operation_status_codes.json), [backend-runA.log](assets/02-autoresttest/eshop-default/backend-runA.log)
    - `SUT-EShop` JWT (`[custom_headers]`): [report.json](assets/02-autoresttest/eshop-jwt/report.json), [operation_status_codes.json](assets/02-autoresttest/eshop-jwt/operation_status_codes.json), [backend-runB.log](assets/02-autoresttest/eshop-jwt/backend-runB.log)
  - Minh chứng thực nghiệm Schemathesis:
    - Benchmark PetStore v3: [run.log](assets/03-schemathesis/benchmark-petstore/run.log), [JSON](assets/03-schemathesis/benchmark-petstore/json-20261205T171222Z.json), [JUnit](assets/03-schemathesis/benchmark-petstore/junit-20261205T171222Z.xml)
    - `SUT-EShop` Ca 1–Ca 4: [Ca 1 run.log](assets/03-schemathesis/eshop-ca1-baseline/run.log), [Ca 2 run.log](assets/03-schemathesis/eshop-ca2-stateful/run.log), [Ca 3 run.log](assets/03-schemathesis/eshop-ca3-breaking-change/run.log), [breaking-change.diff](assets/03-schemathesis/eshop-ca3-breaking-change/breaking-change.diff), [schemathesis-baseline.json](assets/03-schemathesis/eshop-ca4-ci/schemathesis-baseline.json), [ci-gate-clean-pass.log](assets/03-schemathesis/eshop-ca4-ci/ci-gate-clean-pass.log), [ci-gate-breaking-fail.log](assets/03-schemathesis/eshop-ca4-ci/ci-gate-breaking-fail.log)