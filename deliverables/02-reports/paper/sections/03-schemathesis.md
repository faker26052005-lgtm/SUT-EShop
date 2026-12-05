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

> *(Ghi chú triển khai trên `SUT-EShop`: File đặc tả chuẩn được đồng bộ tại [specs/eshop.openapi.yaml](../../../../specs/eshop.openapi.yaml) gồm `24` paths / `31` operations và đã bổ sung `operationId` + OpenAPI `links:`. Do [backend/server.js](../../../../backend/server.js#L290-L301) hiện chỉ có `GET/POST /api/cart` chứ chưa có `PUT/DELETE /api/cart`, kịch bản stateful ở Ca 2 sẽ kiểm chứng trên 2 luồng có thật là chuỗi CRUD `/api/products` & `/api/categories` và luồng mua sắm `/api/checkout → /api/orders/{id} → /api/orders/{id}/cancel`.)*

- **Ca 1 — Rà soát tuân thủ hợp đồng mặc định trên nhánh gốc `SUT-EShop`:** Đăng nhập lấy JWT admin qua `POST /api/login`, chạy Schemathesis trên toàn bộ [specs/eshop.openapi.yaml](../../../../specs/eshop.openapi.yaml) (`--phases examples,coverage,fuzzing`, `--checks all`, `--max-examples 30`, `--seed 42`) kèm header `Authorization: Bearer <TOKEN>`.
- **Ca 2 — Kiểm thử hợp đồng có trạng thái (`--phases stateful` qua OpenAPI `links:`):** Khởi động lại server để làm mới SQLite DB và chạy pha `stateful` (`--max-examples 30`, `--seed 42`) trên 2 nhóm chuỗi đã khai báo `links:` (CRUD Products/Categories và Checkout → Order) để kiểm tra tính nhất quán dữ liệu và hành vi thu nhỏ chuỗi lỗi (shrinking).
- **Ca 3 — Giả lập *Breaking Change* ở mã nguồn JavaScript:** Chạy một bản sao cô lập của backend tại cổng `3001` có thay đổi cấu trúc response của `GET /api/products` (đổi trường `price` thành `unitPrice`, lưu diff tại [breaking-change.diff](../assets/03-schemathesis/eshop-ca3-breaking-change/breaking-change.diff)) trong khi giữ nguyên [specs/eshop.openapi.yaml](../../../../specs/eshop.openapi.yaml), sau đó chạy lại Schemathesis để kiểm chứng khả năng bắt lỗi `ST108`.
- **Ca 4 — Tích hợp kiểm soát hồi quy hợp đồng vào CI/CD:** Tạo file baseline ([schemathesis-baseline.json](../assets/03-schemathesis/eshop-ca4-ci/schemathesis-baseline.json)) ghi nhận các lỗi đã biết, kiểm thử đối chiếu với `--baseline` trên bản sạch vs bản Breaking Change, kiểm chứng cổng kiểm tra response contract (`--include-operation-id listProducts`) và cấu hình GitHub Actions workflow tại [.github/workflows/schemathesis-ci.yml](../../../../.github/workflows/schemathesis-ci.yml).

---

### 3.3. Báo cáo kết quả chạy kiểm nghiệm

#### 3.3.1. Kết quả tái lập trên dịch vụ benchmark chuẩn (Swagger PetStore v3)

Toàn bộ nhật ký và báo cáo gốc của phiên chạy được lưu tại:
- Log thực thi: [benchmark-petstore/run.log](../assets/03-schemathesis/benchmark-petstore/run.log)
- Báo cáo JSON: [json-20261205T171222Z.json](../assets/03-schemathesis/benchmark-petstore/json-20261205T171222Z.json)
- Báo cáo JUnit XML: [junit-20261205T171222Z.xml](../assets/03-schemathesis/benchmark-petstore/junit-20261205T171222Z.xml)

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

**d) Minh chứng 3 lỗi tiêu biểu kèm lệnh `curl` tái hiện (trích từ [benchmark-petstore/run.log](../assets/03-schemathesis/benchmark-petstore/run.log)):**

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
- Ca 1 (Baseline Scan): [run.log](../assets/03-schemathesis/eshop-ca1-baseline/run.log), [JSON](../assets/03-schemathesis/eshop-ca1-baseline/json-20261205T172210Z.json), [JUnit](../assets/03-schemathesis/eshop-ca1-baseline/junit-20261205T172210Z.xml)
- Ca 2 (Stateful Testing): [run.log](../assets/03-schemathesis/eshop-ca2-stateful/run.log), [JSON](../assets/03-schemathesis/eshop-ca2-stateful/json-20261205T172314Z.json), [JUnit](../assets/03-schemathesis/eshop-ca2-stateful/junit-20261205T172314Z.xml)
- Ca 3 (Breaking Change): [run.log](../assets/03-schemathesis/eshop-ca3-breaking-change/run.log), [breaking-change.diff](../assets/03-schemathesis/eshop-ca3-breaking-change/breaking-change.diff), [JSON](../assets/03-schemathesis/eshop-ca3-breaking-change/json-20261205T172502Z.json), [JUnit](../assets/03-schemathesis/eshop-ca3-breaking-change/junit-20261205T172502Z.xml)
- Ca 4 (Baseline & CI Gate): [schemathesis-baseline.json](../assets/03-schemathesis/eshop-ca4-ci/schemathesis-baseline.json), [clean-with-baseline.log](../assets/03-schemathesis/eshop-ca4-ci/clean-with-baseline.log), [breaking-with-baseline.log](../assets/03-schemathesis/eshop-ca4-ci/breaking-with-baseline.log), [ci-gate-clean-pass.log](../assets/03-schemathesis/eshop-ca4-ci/ci-gate-clean-pass.log), [ci-gate-breaking-fail.log](../assets/03-schemathesis/eshop-ca4-ci/ci-gate-breaking-fail.log)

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
   - Trong [backend/server.js#L168](../../../../backend/server.js#L168), sản phẩm có `id` chẵn bị ép `row.price = row.price.toString()`. Khi gọi `GET /api/products/4`, backend trả `"price": "6000000"` (kiểu `string`) thay vì `number` như khai báo trong schema `Product` (chi tiết tại [eshop-ca1-baseline/run.log](../assets/03-schemathesis/eshop-ca1-baseline/run.log)).
2. **Thiếu middleware xác thực (`ST401`) — `DELETE /api/products/{id}` (Test Case `deKUFm`, Ca 1):**
   - Dù OpenAPI khai báo `bearerAuth`, handler trong [backend/server.js#L197-L202](../../../../backend/server.js#L197-L202) không gắn `authenticateToken`, khiến request xóa sản phẩm không kèm token vẫn trả `200 OK` (`{"message":"Product deleted"}`):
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

- **Ở Ca 3**, khi đổi trường `price` thành `unitPrice` trong response của `GET /api/products` ([breaking-change.diff](../assets/03-schemathesis/eshop-ca3-breaking-change/breaking-change.diff)) mà không cập nhật [specs/eshop.openapi.yaml](../../../../specs/eshop.openapi.yaml), Schemathesis phát hiện ngay trong `1.22s` (Test Case `294XvL`, [eshop-ca3-breaking-change/run.log](../assets/03-schemathesis/eshop-ca3-breaking-change/run.log)):
  ```text
  - ST108 Response violates schema
      "price" is a required property
      Value: {"id": 1, ..., "unitPrice": 30000000}
  Reproduce with:
      curl -X GET -H 'Authorization: [Filtered]' 'http://localhost:3001/api/products?search='
  ```
- **Ở Ca 4**, việc kết hợp `--baseline` ([schemathesis-baseline.json](../assets/03-schemathesis/eshop-ca4-ci/schemathesis-baseline.json), `11` lỗi nền) cho phép theo dõi hồi quy mới (`ST108: 0` tại [clean-with-baseline.log](../assets/03-schemathesis/eshop-ca4-ci/clean-with-baseline.log) so với `ST108: 1` mới tại [breaking-with-baseline.log](../assets/03-schemathesis/eshop-ca4-ci/breaking-with-baseline.log)), còn cổng kiểm tra nhanh trên `listProducts` hoàn tất dưới `0.25s` với mã thoát **`0`** trên nhánh sạch ([ci-gate-clean-pass.log](../assets/03-schemathesis/eshop-ca4-ci/ci-gate-clean-pass.log)) và **`1`** ngay lập tức khi có Breaking Change ([ci-gate-breaking-fail.log](../assets/03-schemathesis/eshop-ca4-ci/ci-gate-breaking-fail.log)). Cấu hình tự động hóa đã được tích hợp vào [.github/workflows/schemathesis-ci.yml](../../../../.github/workflows/schemathesis-ci.yml).

---

### 3.4. Nhận định & Đánh giá chuyên sâu

- **Hiệu quả thực tế trên `SUT-EShop`:** Không cần viết tay test case, Schemathesis quét toàn bộ `31` operations chỉ trong `12.96s` (stateless) và `4.91s` (stateful), phát hiện chính xác các lỗi thật tồn tại trong mã nguồn JavaScript của `SUT-EShop`: thiếu `authenticateToken` ở API sản phẩm, ép kiểu `price` thành `string` ở ID chẵn, trả `200 {}` thay vì `404` dẫn tới lỗi `ST301` sau `DELETE`, và sập handler (`500 TypeError` / `SQLITE_CONSTRAINT`) khi thiếu validate body. Ở góc độ CI/CD, công cụ đóng vai trò chốt chặn Breaking Change hiệu quả với thời gian phản hồi dưới `1` giây cho nhóm endpoint trọng tâm.
- **Hạn chế quan sát được khi áp dụng:**
  1. **Không phát hiện lỗi logic nghiệp vụ thuần túy:** Schemathesis không thể tự biết sai lệch nghiệp vụ nếu phản hồi vẫn trả đúng mã `200 OK` và đúng kiểu JSON Schema (ví dụ: sai công thức tính giảm giá trong `POST /api/apply-coupon` hoặc cho phép chuyển trạng thái `canceled → delivered` ở `PUT /api/admin/orders/:id/status` khi `status` vẫn nằm trong enum hợp lệ).
  2. **Ảnh hưởng của trạng thái DB dùng chung khi chạy lặp lại:** Các lượt fuzzing ghi dữ liệu (`POST`/`PUT`/`DELETE /api/products`) làm thay đổi bảng SQLite giữa các lần chạy nếu không khởi tạo lại DB sạch từ [backend/database.sqlite.baseline](../../../../backend/database.sqlite.baseline), có thể làm lệch đối chiếu `--baseline` nếu chạy đè liên tiếp trên cùng một instance DB. Vì vậy trong CI/CD cần tách DB sạch cho mỗi job hoặc giới hạn cổng kiểm tra nhanh ở các endpoint chỉ đọc kết hợp kiểm thử đầy đủ trên môi trường cô lập.
