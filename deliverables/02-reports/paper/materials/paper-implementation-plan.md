# Kế hoạch chi tiết hoàn thành Paper API & Contract Testing

> **Tài liệu nguồn:** [API & Contract Testing Paper Research](API%20&%20Contract%20Testing%20Paper%20Research%204254182b872e80a78545e0ede9c7d57c.md)  
> **Đề cương báo cáo:** [paper-report-template.md](paper-report-template.md)  
> **Hệ thống mục tiêu (SUT):** `SUT-EShop` (`backend/server.js`, Express 5 + SQLite, chạy mặc định tại `http://localhost:3000`)

---

## 1. Phân tích hiện trạng & các điểm cần lưu ý

### 1.1. Hiện trạng bộ khung báo cáo (`deliverables/02-reports/paper/`)
- Cấu trúc modular đã được dựng sẵn theo hướng dẫn tại `deliverables/02-reports/paper/README.md` và script gộp `deliverables/02-reports/paper/build-report.sh`.
- Các file `sections/01-overview.md` đến `sections/05-references.md` và `paper-final-report.md` (80 dòng) hiện mới dừng ở mức khung đề cương; `sections/00-header.md` mới có thông tin cơ bản (`Nhóm 11`, `SUT-EShop`).
- Các thư mục minh chứng `assets/01-overview/`, `assets/02-autoresttest/`, `assets/03-schemathesis/` hiện đang trống (chỉ có `.gitkeep`).

### 1.2. Sai lệch & phát hiện kỹ thuật trên `SUT-EShop`
1. **Đặc tả OpenAPI chính đang rỗng:**
   - `specs/eshop.openapi.yaml` hiện chỉ có khung cơ bản với `paths: {}`.
   - Trong repo đã có sẵn đặc tả OpenAPI 3.0.3 đầy đủ (1.251 dòng) tại `tests/ai-agent/inputs/openapi.yaml`, nhưng file này **chưa định nghĩa `links:`** trong `responses` — cần bổ sung nếu chạy Schemathesis với `--stateful=links`.
2. **Điều chỉnh kịch bản Stateful Cart cho khớp `backend/server.js`:**
   - Tài liệu nghiên cứu ban đầu dự kiến luồng Giỏ hàng `POST → GET → PUT/PATCH → DELETE`, nhưng `backend/server.js` (dòng 290–301) hiện **chỉ có `GET /api/cart` và `POST /api/cart`**.
   - Cần ánh xạ kịch bản stateful sang các luồng thực tế có trong `SUT-EShop`:
     - **Luồng CRUD đầy đủ (`POST → GET → PUT → DELETE`):** `/api/products` + `/api/products/{id}` hoặc `/api/categories` + `/api/categories/{id}`.
     - **Luồng mua sắm có trạng thái:** `POST /api/login` → `POST /api/cart` → `GET /api/cart` → `POST /api/checkout` → `GET /api/orders/{id}` → `PUT /api/orders/{id}/cancel`.
3. **Các lỗi & sai lệch có sẵn trong `backend/server.js` phục vụ kiểm chứng 2 paper:**
   - *Cho AutoRestTest (săn HTTP 500 & dữ liệu biên/ngữ nghĩa):*
     - `GET /api/products?search=...` (dòng 150–155): ghép chuỗi SQL trực tiếp, dễ trả `HTTP 500` dạng HTML (`<h1>Database Error</h1>`).
     - `POST /api/register` (dòng 26–36): trả `HTTP 500` khi gặp lỗi DB.
   - *Cho Schemathesis (Contract Conformance):*
     - `GET /api/products/:id` (dòng 165–170): trả `200 {}` khi không tìm thấy bản ghi (lệch schema `Product` / thiếu `404`), và ép `row.price = row.price.toString()` với `row.id % 2 === 0` (sai kiểu `number` → `string`).
     - `POST/PUT/DELETE /api/products` (dòng 173–202) và `GET /api/orders/:id` (dòng 350–355): thiếu middleware `authenticateToken`, không khớp khai báo `bearerAuth` trong OpenAPI.
4. **Hiện trạng môi trường thực thi:**
   - Máy hiện có `node v20.18.0`, `python3` (3.14.4), `git`.
   - Cần cài bổ sung `schemathesis` (qua virtualenv/pip hoặc `uv`) và môi trường chạy AutoRestTest (`Docker` hoặc `Python 3.10 + Poetry + JDK 8/11` + LLM API key / local model JSON mode).

---

## 2. Kế hoạch triển khai chi tiết (4 Giai đoạn)

### Giai đoạn 0: Chuẩn bị đặc tả & môi trường
- [ ] **0.1. Chuẩn hóa OpenAPI Spec (`specs/eshop.openapi.yaml`):**
  - Đồng bộ đặc tả từ `tests/ai-agent/inputs/openapi.yaml` sang `specs/eshop.openapi.yaml`.
  - Bổ sung OpenAPI `links:` cho các cặp tài nguyên (ví dụ `POST /api/products` → `GET/PUT/DELETE /api/products/{id}`, `POST /api/checkout` → `GET /api/orders/{id}` và `PUT /api/orders/{id}/cancel`).
  - Chuẩn bị bản spec/cấu hình phù hợp cho AutoRestTest (lưu ý giới hạn về xác thực của công cụ).
- [ ] **0.2. Cài đặt công cụ:**
  - Cài **Schemathesis** trong môi trường Python tách biệt (`venv` hoặc `uvx schemathesis`).
  - Cài **AutoRestTest** từ `selab-gatech/autoresttest` (Docker hoặc Python 3.10 + Poetry) và cấu hình `.env` cho LLM (`gpt-4o-mini` hoặc local LLM qua Ollama/vLLM hỗ trợ JSON mode).
  - Cài/dùng Docker (hoặc JDK) để chạy được các dịch vụ benchmark Java trong thư mục `services/` của AutoRestTest.
- [ ] **0.3. Quy ước dữ liệu sạch:**
  - Khởi động `backend/server.js` ổn định tại `http://localhost:3000`.
  - Khôi phục `backend/database.sqlite` từ `backend/database.sqlite.baseline` trước mỗi lượt chạy chính thức để đảm bảo kết quả đo lường tái lập được.

**Tiêu chí hoàn thành Giai đoạn 0:** `specs/eshop.openapi.yaml` hợp lệ, có `links:`; chạy được CLI của Schemathesis và AutoRestTest.

---

### Giai đoạn 1: Thực nghiệm Paper 2 — Schemathesis (Contract Testing)
*Ưu tiên thực hiện trước vì không phụ thuộc LLM API và cho kết quả baseline nhanh trên `SUT-EShop`.*

- [ ] **1.1. Tái lập kết quả trên dịch vụ mẫu công bố:**
  - Khởi chạy dịch vụ API mẫu chuẩn (dịch vụ mẫu của Schemathesis hoặc `features-service` / PetStore).
  - Thực thi kiểm thử với bộ kiểm tra hợp đồng đầy đủ và `--stateful=links`.
  - Ghi nhận: tổng số test case sinh ra, thời gian chạy, phân loại vi phạm (`not_a_server_error`, `status_code_conformance`, `response_schema_conformance`, `content_type_conformance`, lỗi stateful) để đối chiếu với paper ICSE-Companion 2022.
- [ ] **1.2. Thực nghiệm 4 kịch bản trên `SUT-EShop`:**
  - **Ca 1 — Rà soát tuân thủ hợp đồng mặc định:** Lấy JWT token từ `POST /api/login` (tài khoản mẫu trong `backend/database.js`), chạy Schemathesis trên toàn bộ `specs/eshop.openapi.yaml` kèm header `Authorization: Bearer <TOKEN>`. Thống kê các lỗi contract có sẵn trong `backend/server.js`.
  - **Ca 2 — Kiểm thử hợp đồng có trạng thái (`--stateful=links`):** Chạy trên luồng CRUD Products/Categories (`POST → GET → PUT → DELETE`) và luồng đặt hàng (`POST /api/checkout → GET /api/orders/{id} → PUT /api/orders/{id}/cancel`). Thu thập chuỗi request tối giản (shrinking) và lệnh `curl` tái hiện.
  - **Ca 3 — Giả lập Breaking Change:** Tạo nhánh Git tạm (không merge làm hỏng nhánh chính), chỉnh sửa response trong `backend/server.js` nhưng không cập nhật `specs/eshop.openapi.yaml` (ví dụ đổi tên trường `price` → `unitPrice` ở `GET /api/products` hoặc đổi kiểu dữ liệu). Chạy lại Schemathesis để ghi nhận lỗi `response_schema_conformance`.
  - **Ca 4 — Tích hợp hồi quy hợp đồng vào CI/CD:** Xuất báo cáo chuẩn (JUnit/JSON/baseline) và thiết lập/minh họa bước chạy tự động trong GitHub Actions (tương tự `.github/workflows/karate-ci.yml`) để chứng minh khả năng chặn PR làm gãy hợp đồng API.
- [ ] **1.3. Lưu trữ minh chứng (`assets/03-schemathesis/`):**
  - Ảnh chụp kết quả chạy tổng hợp, chi tiết shrinking + lệnh `curl` tái hiện, kết quả Ca 3 Breaking Change và cấu hình/log CI.

---

### Giai đoạn 2: Thực nghiệm Paper 1 — AutoRestTest (API Testing)
- [ ] **2.1. Tái lập kết quả công bố (ICSE 2025 Benchmark):**
  - Clone `selab-gatech/autoresttest` ở thư mục làm việc riêng (ngoài phạm vi commit của repo báo cáo).
  - Build và chạy 1–2 dịch vụ benchmark trong `services/` (ví dụ `features-service` và `ncs`).
  - Cấu hình `config.yaml`, chạy AutoRestTest và thu thập: số lượng request gửi đi, độ phủ endpoint/đặc tả, số lỗi `HTTP 500` phát hiện được.
  - Lập bảng đối chiếu với số liệu công bố trong mục *Evaluation* của bài báo ICSE 2025.
- [ ] **2.2. Thực nghiệm 3 kịch bản trên `SUT-EShop`:**
  - **Ca 1 — Chuỗi phụ thuộc trạng thái (SPDG):** Chạy AutoRestTest trên nhóm API sản phẩm và danh mục (`/api/products`, `/api/categories`) để kiểm tra khả năng tự trích xuất `id` từ `POST` sang `GET/PUT/DELETE`.
  - **Ca 2 — Sinh dữ liệu ngữ nghĩa & phát hiện `HTTP 500`:** Ghi nhận các giá trị ngữ nghĩa mà LLM tạo cho sản phẩm, đăng ký, mã giảm giá, tìm kiếm (`?search=`); thống kê các lỗi `HTTP 500` phát hiện được trên `SUT-EShop`.
  - **Ca 3 — Khảo sát giới hạn xác thực:** Chạy AutoRestTest ở cấu hình mặc định trên các endpoint yêu cầu Bearer JWT (`/api/cart`, `/api/checkout`, `/api/categories` POST/PUT/DELETE) để đo tỷ lệ `401 Unauthorized`; đồng thời thử nghiệm giải pháp bổ sung header tĩnh / nhánh test tạm mở auth để đánh giá năng lực sinh dữ liệu khi vượt qua tầng xác thực.
- [ ] **2.3. Lưu trữ minh chứng (`assets/02-autoresttest/`):**
  - Ảnh chụp/log cấu trúc SPDG, quá trình học Q-Learning, mẫu request/payload LLM sinh ra và log lỗi `HTTP 500` trên benchmark lẫn `SUT-EShop`.

---

### Giai đoạn 3: Hoàn thiện nội dung báo cáo (`deliverables/02-reports/paper/sections/`)
- [ ] **`00-header.md`:** Điền đầy đủ thông tin thành viên nhóm, giảng viên hướng dẫn, ngày hoàn thành.
- [ ] **`01-overview.md`:**
  - Tiêu chí sàng lọc paper (xếp hạng, năm công bố, mã nguồn mở, tương thích JS/Node.js).
  - Tổng quan kiến trúc `SUT-EShop`, hiện trạng OpenAPI và cơ chế JWT.
  - Lý do chọn cặp paper AutoRestTest + Schemathesis và sơ đồ quy trình kiểm chứng 2 bước (lưu sơ đồ vào `assets/01-overview/`).
  - Bảng mô tả môi trường thực nghiệm (OS, Node.js, Python, Docker/JDK, cấu hình LLM).
- [ ] **`02-autoresttest.md`:**
  - Chi tiết phương pháp (SPDG, 4 tác tử MARL Q-Learning, LLM input generation).
  - Bảng đối chiếu kết quả tái lập benchmark vs paper ICSE 2025.
  - Bảng tổng hợp 3 ca thực nghiệm trên `SUT-EShop`, kèm hình ảnh/log từ `assets/02-autoresttest/`.
  - Nhận định điểm mạnh, chi phí/thời gian hội tụ Q-table và giới hạn xác thực.
- [ ] **`03-schemathesis.md`:**
  - Chi tiết phương pháp (Property-based testing từ OpenAPI, Stateful links, shrinking, Contract oracles).
  - Kết quả tái lập trên dịch vụ chuẩn.
  - Bảng tổng hợp 4 ca thực nghiệm trên `SUT-EShop`, minh chứng bắt lỗi thật trong `server.js` và kịch bản Breaking Change kèm lệnh `curl`.
  - Đánh giá hiệu quả và giới hạn (chưa phủ logic nghiệp vụ sâu khi status/schema vẫn hợp lệ).
- [ ] **`04-comparison-conclusion.md`:**
  - Bảng so sánh đối chứng dựa trên số liệu đo thực tế trên `SUT-EShop` (mục tiêu, xử lý JWT, chi phí/thời gian chạy, loại lỗi phát hiện, tích hợp CI/CD).
  - Kết luận và đề xuất quy trình kết hợp hai công cụ cho `SUT-EShop`.
- [ ] **`05-references.md`:**
  - Trích dẫn chuẩn IEEE/ACM cho *AutoRestTest* (ICSE 2025 + Companion Tool Paper), *Schemathesis* (ICSE-Companion 2022), các công cụ đối chiếu (RESTler, EvoMaster) và link repo mã nguồn.

---

### Giai đoạn 4: Tổng hợp, rà soát & nghiệm thu
- [ ] Chạy `./deliverables/02-reports/paper/build-report.sh` để sinh `deliverables/02-reports/paper/paper-final-report.md`.
- [ ] Kiểm tra toàn bộ đường dẫn ảnh (`assets/...`), bảng biểu và tính nhất quán số liệu giữa Mục 2, Mục 3 và Mục 4.
- [ ] Rà soát `git status` đảm bảo không commit nhầm `.env`/API key, file DB thử nghiệm bẩn hoặc mã nguồn tạm của công cụ bên ngoài.
