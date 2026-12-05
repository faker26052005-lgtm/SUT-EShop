## 4. Tổng hợp, So sánh & Kết luận

### 4.1. Bảng so sánh tổng hợp hiệu quả hai hướng tiếp cận trên `SUT-EShop`

| Tiêu chí so sánh | AutoRestTest (ICSE 2025 — API Testing) | Schemathesis `v4.35.0` (ICSE 2022 — Contract Testing) |
|---|---|---|
| **Mục tiêu trọng tâm** | Khai thác chuỗi phụ thuộc trạng thái (SPDG + MARL Q-Learning) và sinh giá trị ngữ nghĩa (LLM) để đạt độ phủ sâu và săn lỗi sập server (`HTTP 500` / crash). | Đối chiếu tính tuân thủ hợp đồng đa tầng theo lược đồ OpenAPI (status code, JSON Schema, header, method, auth, stateful links) và chặn Breaking Change. |
| **Độ dễ cài đặt & tích hợp JS** | Trung bình–cao: cần Python `3.10`, nhiều thư viện ML (`gensim`, `scikit-learn`, `scipy`), model embedding (`~376MB`), và cấu hình LLM API key (`API_KEY`). | Rất cao: cài qua `uv`/`pip`/`Docker` trong vài giây; chạy trực tiếp trên OpenAPI YAML/JSON của Node.js không cần API key hay model AI. |
| **Xử lý xác thực (`Bearer JWT`)** | Hạn chế ở cấu hình mặc định: Header Agent tắt và chỉ hỗ trợ Basic Auth (`40.99%` request dính `401`, độ phủ `29.03%`). Phải truyền thủ công qua `[custom_headers]` mới đạt `100%` độ phủ (`31/31`). | Hỗ trợ tự nhiên và đầy đủ qua cờ `-H "Authorization: Bearer <TOKEN>"`, `--auth` hoặc kiểm tra tự động `ST401` (phát hiện `4` endpoint `SUT-EShop` quên gắn `authenticateToken`). |
| **Thời gian chạy & Chi phí** | Chậm hơn: mất ~`7.5` phút khởi tạo Q-table đơn luồng (`86,129` tokens `gemini-3.5-flash-lite`) + `120s` MARL (những lần sau dùng cache khởi động trong vài giây). | Cực nhanh, miễn phí: `12.96s` cho toàn bộ `31` operations (stateless, `692` cases), `4.91s` cho pha stateful (`631` cases), và `0.21s–0.24s` cho cổng CI trên 1 endpoint. |
| **Loại lỗi phát hiện nổi bật trên `SUT-EShop`** | • **Fatal DoS Crash ([backend/server.js#L168](../../../../backend/server.js#L168))** qua chuỗi `POST /api/products` (`price: null`) → `GET /api/products/{id chẵn}` (`null.toString()`).<br>• `493` tổ hợp `500` trên `18` ops (nhiều `req.body === undefined` `TypeError`).<br>• Chuỗi `register → forgot-password → reset-password` thành công `200 OK`. | • `75` unique failures (stateless) & `38` unique failures (stateful).<br>• Lỗi hợp đồng có điều kiện: `GET /api/products/4` trả `price` dạng `string` (`ST108`).<br>• Lỗ hổng `ST301` (`DELETE` → `GET /api/products/16` vẫn `200 {}`).<br>• Thiếu auth (`ST401`), sai kiểu `ST108`, lỗi `ST101`/`ST105` & Breaking Change (`unitPrice`). |
| **Độ phù hợp với CI/CD** | Phù hợp chạy định kỳ (nightly / pre-release soak testing) hơn là chạy mỗi PR do chi phí LLM và thời gian khởi tạo/fuzzing dài. | Phù hợp hoàn hảo làm **PR Quality Gate** trong GitHub Actions ([.github/workflows/schemathesis-ci.yml](../../../../.github/workflows/schemathesis-ci.yml)) nhờ tốc độ dưới `15s`, `--seed`, `--baseline` và xuất `JUnit`/`JSON`. |

---

### 4.2. Kết luận & Hướng phát triển

#### 4.2.1. Tổng kết mức độ hoàn thành mục tiêu
Nhóm đã hoàn thành đầy đủ quy trình nghiên cứu và thực nghiệm đối chứng cho cả 2 bài báo khoa học thuộc mảng **API Testing** và **Contract Testing**:
1. **Chuẩn hóa đặc tả cho `SUT-EShop`:** Đồng bộ `24` paths / `31` operations từ tài liệu nội bộ sang [specs/eshop.openapi.yaml](../../../../specs/eshop.openapi.yaml) và bổ sung `operationId` cùng OpenAPI `links:` phục vụ kiểm thử có trạng thái.
2. **Tái lập benchmark gốc:** Kiểm chứng thành công **AutoRestTest** trên `features-service` (`18/18` = `100%` độ phủ `2xx`, `91,303` requests, `0.95%` tỷ lệ `400`, `27,003` tổ hợp `500` trên `14/18` operations trong `300s`) và **Schemathesis** trên **Swagger PetStore v3** (`19/19` operations, `892` test cases, `60` unique failures trong `9.61s`).
3. **Thực nghiệm chuyên sâu trên `SUT-EShop`:** Hai công cụ đã phát hiện bổ sung lẫn nhau cả các lỗi hợp đồng âm thầm (sai kiểu dữ liệu `price`, thiếu `authenticateToken`, `ST301` trả `200 {}` sau xóa, Breaking Change `unitPrice`) lẫn lỗi sập tiến trình nghiêm trọng (`null.toString()` làm chết `node server.js`) và `HTTP 500` ở `18` operations.

#### 4.2.2. Đề xuất kiến trúc kết hợp cho quy trình phát triển `SUT-EShop`
Từ kết quả đối chứng, **AutoRestTest và Schemathesis không thay thế mà bổ trợ trực tiếp cho nhau**. Nhóm đề xuất mô hình kiểm thử API 3 lớp cho `SUT-EShop`:

1. **Lớp 1 — PR Contract Gate (Schemathesis + GitHub Actions):** Chạy tự động trên mọi Pull Request qua [.github/workflows/schemathesis-ci.yml](../../../../.github/workflows/schemathesis-ci.yml) (kết hợp `--baseline` để kiểm soát nợ kỹ thuật cũ và chặn tức thì mọi *Breaking Change* mới trong `< 1–15s`).
2. **Lớp 2 — Business Logic & Regression Tests (Karate / Postman / Pact):** Đảm bảo các quy tắc nghiệp vụ sâu mà kiểm thử dựa trên schema chưa tự suy luận được (như công thức tính mã giảm giá `POST /api/apply-coupon`, kiểm tra chuyển trạng thái đơn hàng `canceled → delivered`, phân quyền RBAC chi tiết).
3. **Lớp 3 — Nightly Deep Fuzzing & Crash Hunting (AutoRestTest):** Chạy định kỳ theo lịch trên môi trường staging (với `[custom_headers]` truyền JWT và cơ chế tự khởi động lại/thu gom stack trace server) để khai thác dữ liệu ngữ nghĩa bằng LLM và phát hiện sớm các lỗi chuỗi trạng thái hoặc *Fatal Crash* tiềm ẩn trước khi phát hành.