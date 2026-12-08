## 1. Tổng quan & Quyết định lựa chọn Paper

### 1.1. Tiêu chí sàng lọc Paper

Để đảm bảo tính học thuật lẫn khả năng thực nghiệm trực tiếp trên hệ thống `SUT-EShop`, nhóm đặt ra 4 tiêu chí sàng lọc bắt buộc khi lựa chọn bài báo cho hai mảng **API Testing** và **Contract Testing**:

1. **Tiêu chuẩn học thuật:** Xuất bản tại hội nghị/tạp chí xếp hạng từ **CORE B / Tier-1** trở lên trong vòng 5 năm gần đây (`2022–2026`).
2. **Mã nguồn mở & Khả năng tái lập:** Có kho mã nguồn công khai trên GitHub kèm dữ liệu hoặc dịch vụ benchmark cho phép tái lập kết quả công bố.
3. **Tính tương thích hộp đen với `SUT-EShop` (JavaScript / Node.js):** Hoạt động qua giao thức HTTP/REST dựa trên đặc tả OpenAPI 3.0 mà không phụ thuộc vào instrumentation mã nguồn Java/JVM.
4. **Tính bổ trợ giữa hai hướng tiếp cận:** Một công cụ chuyên sâu về *fuzzing có ngữ nghĩa & phụ thuộc trạng thái* (tìm lỗi crash/`500`) và một công cụ chuyên sâu về *đối chiếu hợp đồng lược đồ* (bắt sai lệch contract & breaking change trong CI/CD).

---

### 1.2. Bối cảnh hệ thống thực nghiệm (`SUT-EShop`)

- **Kiến trúc & Công nghệ:** Backend của `SUT-EShop` ([backend/server.js](../../../../backend/server.js)) được xây dựng bằng **Node.js (v20.18.0) / Express 5.2.1** kết hợp cơ sở dữ liệu **SQLite (`sqlite3`)**, khởi chạy tại `http://localhost:3000`. Hệ thống gồm `24` paths / `31` operations thuộc các phân hệ nghiệp vụ:
  - *Xác thực & Người dùng:* `/api/register`, `/api/login`, `/api/forgot-password`, `/api/reset-password`, `/api/users/me`.
  - *Sản phẩm & Danh mục:* `/api/products`, `/api/products/{id}`, `/api/categories`, `/api/categories/{id}`.
  - *Giỏ hàng, Đơn hàng & Mã giảm giá:* `/api/cart`, `/api/checkout`, `/api/orders/my-orders`, `/api/orders/{id}`, `/api/orders/{id}/cancel`, `/api/apply-coupon`, `/api/coupon-usage`, `/api/coupons`.
  - *Quản trị (Admin):* `/api/admin/users`, `/api/admin/orders`, `/api/admin/orders/{id}/status`, `/api/admin/import-products`, `/api/admin/coupons`.
- **Hiện trạng đặc tả OpenAPI:** Ban đầu tệp [specs/eshop.openapi.yaml](../../../../specs/eshop.openapi.yaml) của kho mã nguồn đang để trống (`paths: {}`), trong khi bản đặc tả đầy đủ OpenAPI 3.0.3 nằm tại [tests/ai-agent/inputs/openapi.yaml](../../../../tests/ai-agent/inputs/openapi.yaml) (`1,251` dòng) nhưng chưa có khai báo `links:`. Ở Giai đoạn 0, nhóm đã đồng bộ toàn bộ `24` paths / `31` operations sang [specs/eshop.openapi.yaml](../../../../specs/eshop.openapi.yaml) và bổ sung `operationId` cùng OpenAPI `links:` cho các chuỗi CRUD & đơn hàng.
- **Cơ chế xác thực & điểm đặc thù cần kiểm chứng:** Hệ thống sử dụng **Bearer JWT** (`Authorization: Bearer <token>`, sinh từ `POST /api/login`) cho đa số API cá nhân, giỏ hàng, đặt hàng và quản trị. Tuy nhiên, trong [backend/server.js](../../../../backend/server.js) tồn tại một số sai lệch thực tế giữa code và đặc tả (như API `/api/products` `POST/PUT/DELETE` chưa gắn middleware `authenticateToken`, [GET /api/products/:id](../../../../backend/server.js#L165-L171) ép `price` sang chuỗi ở ID chẵn và trả `200 {}` thay vì `404`), tạo thành bài toán kiểm chứng thực tế rất rõ nét cho cả hai công cụ.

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
| Hệ điều hành & Runtime SUT | Linux x86_64, `Node.js v20.18.0`, SQLite 3 | Khởi tạo DB sạch từ [backend/database.sqlite.baseline](../../../../backend/database.sqlite.baseline) trước mỗi lượt |
| Quản lý môi trường Python | `uv 0.13.13` | Tách biệt hoàn toàn khỏi Python hệ thống |
| Công cụ Paper 1 (AutoRestTest) | `autoresttest 0.1.0` (`Python 3.10.22`), `selab-gatech/autoresttest` | Dùng LLM `gemini-3.5-flash-lite` qua OpenAI-compatible endpoint (`parallelize = false`, `max_workers = 1`) |
| Công cụ Paper 2 (Schemathesis) | `schemathesis 4.35.0` (`Python 3.12.16`), `seed = 42` | Chạy native CLI và tích hợp CI workflow [.github/workflows/schemathesis-ci.yml](../../../../.github/workflows/schemathesis-ci.yml) |
| Hạ tầng dịch vụ Benchmark | Docker (`maven:3.8-eclipse-temurin-8` cho `features-service`; `swaggerapi/petstore3:unstable` cho PetStore v3) | Cô lập hoàn toàn môi trường benchmark khỏi máy host |