# TÀI LIỆU KIỂM THỬ API (API TESTING)
**Từ Yêu cầu, Kỹ thuật đến Ví dụ thực tiễn**

## I. Tổng quan về API và Kiểm thử API (Fundamentals)

### 1. API là gì?
* **API (Application Programming Interface)** là giao diện cho phép hai hệ thống phần mềm giao tiếp với nhau bằng cách nhận các yêu cầu (requests) và trả về các phản hồi (responses) có cấu trúc.
* API định nghĩa cách thức tạo request và định dạng dữ liệu trao đổi giữa hai hệ thống mà không có giao diện người dùng (GUI) ở giữa.
* Trọng tâm của API là tầng logic nghiệp vụ (business-logic layer), không phải giao diện mà người dùng cuối nhìn thấy.

### 2. Kiểm thử API là gì và tại sao lại quan trọng?
* Kiểm thử API là việc sử dụng phần mềm hoặc mã lệnh để gửi các lời gọi đến API và kiểm tra mã trạng thái (status), phần thân (body), cấu trúc dữ liệu (schema), cũng như thời gian phản hồi (timing).
* Phương pháp này kiểm tra tính năng, độ tin cậy, hiệu năng và tính bảo mật của bản thân giao diện.
* **Tầm quan trọng:**
    * **Phát hiện lỗi sớm:** Tìm ra lỗi ở tầng logic nghiệp vụ, nơi có chi phí sửa chữa rẻ hơn so với lỗi trên UI.
    * **Nhanh và ổn định:** Tốc độ thực thi chỉ tính bằng mili-giây cho mỗi lời gọi và không bị ảnh hưởng bởi giao diện người dùng (flaky UI).
    * **Đảm bảo tính hợp đồng (Contract):** Các hệ thống tiêu thụ (consumer) luôn phụ thuộc vào cấu trúc phản hồi của API.
    * **Bao phủ yêu cầu phi chức năng:** Kiểm tra hiệu năng, bảo mật và tính khả dụng vốn không thể nhìn thấy trên UI.

### 3. Cấu trúc của một bài kiểm thử API (Anatomy)
Mọi bài kiểm thử API đều kiểm tra cấu trúc của Request và Response. Bạn cần kiểm chứng (assert) các yếu tố sau:
* **Mã trạng thái (Status code):** Đảm bảo mã phản hồi đúng (VD: 200, 4xx, 5xx).
* **Giá trị dữ liệu (Body values):** Đảm bảo dữ liệu trả về chính xác.
* **Cấu trúc (Schema):** Kiểm tra tên trường và kiểu dữ liệu.
* **Headers:** Kiểm tra thông tin xác thực, giới hạn tốc độ (rate-limit), hoặc loại dữ liệu (content-type).
* **Độ trễ (Latency):** Thời gian API trả về kết quả.
* **Tác động phụ (Side-effects):** Đảm bảo trạng thái hệ thống thực sự thay đổi sau lời gọi API.

---

## II. Phân loại Yêu cầu: Chức năng và Phi Chức năng

Mọi API đều phải trả lời hai câu hỏi: API có thực hiện đúng công việc không, và nó có thể hoạt động tốt trên môi trường thực tế (production) không?
* **Yêu cầu chức năng (Functional Requirements - FR):** Xác định những gì API *phải làm*. Ví dụ: trả về số dư tài khoản hiện tại chính xác. FR giúp API hoạt động đúng.
* **Yêu cầu phi chức năng (Non-Functional Requirements - NFR):** Xác định API thực hiện công việc đó *tốt đến mức nào* dưới các điều kiện thực tế (tốc độ, khả năng mở rộng, bảo mật). Cần có các mục tiêu đo lường được, giúp API sẵn sàng để đưa lên môi trường production.

---

## III. Các Kỹ thuật Kiểm thử Cốt lõi

### 1. Kiểm thử Chức năng (Functional Testing)
* **Mục tiêu:** Đảm bảo API trả về đúng kết quả.
* **Kỹ thuật:** Áp dụng kiểm thử tích cực (positive) và tiêu cực (negative), phân vùng tương đương và phân tích giá trị biên trên các đầu vào.
* **Xác nhận (Assertion):** Phải kiểm tra không chỉ mã trạng thái (VD: 200) mà còn cả schema, giá trị và các tác động phụ lên hệ thống.

### 2. Kiểm thử Hợp đồng (Contract Testing)
* **Mục tiêu:** Đảm bảo sự đồng thuận về cấu trúc dữ liệu (schema) giữa Consumer (bên gọi API) và Provider (bên cung cấp API) mà không cần môi trường end-to-end hoàn chỉnh.
* **Tại sao cần thiết:** Giúp các dịch vụ microservices duy trì tính tương thích mà không cần môi trường tích hợp chung. Lỗi do đổi tên trường dữ liệu hoặc sai kiểu dữ liệu sẽ bị phát hiện ngay ở giai đoạn build, thay vì chờ đến lúc deploy mới lỗi.
* **Công cụ phổ biến:** Schemathesis (dựa trên OpenAPI), Pact (Consumer-driven).

### 3. So sánh các tầng kiểm thử
* **Functional API test:** Chạy cực kỳ nhanh, kiểm tra trạng thái và giá trị ở một endpoint, yêu cầu API thực tế phải đang chạy.
* **Contract test:** Kiểm tra cấu trúc dữ liệu giữa 2 dịch vụ, tốc độ nhanh như unit test, chỉ cần hợp đồng (không cần API chạy thực tế).
* **End-to-End (E2E) test:** Kiểm tra toàn bộ luồng, chậm, đắt đỏ và cần triển khai toàn bộ hệ thống hạ tầng.

---

## IV. 9 Yêu cầu Phi Chức năng (Non-Functional Requirements)

Một NFR tốt phải **đo lường được** và **kiểm thử được** (ví dụ: "phản hồi trong 2 giây" thay vì nói chung chung là "nhanh").

1. **Hiệu năng (Performance):** Đo lường tốc độ phản hồi của API dưới tải dự kiến.
   * *Kỹ thuật:* Load testing, đo theo phân vị (percentiles - p95/p99) thay vì số trung bình.
   * *Tiêu chí:* Phản hồi p95 < 2s cho 95% request.
2. **Khả năng mở rộng (Scalability):** Khả năng xử lý lượng người dùng và giao dịch gia tăng.
   * *Kỹ thuật:* Stress test (tìm điểm giới hạn), Soak test (duy trì tải thời gian dài), Spike test (chịu tải tăng vọt đột ngột).
3. **Bảo mật (Security):** Bảo vệ API và dữ liệu khỏi các truy cập trái phép.
   * *Kỹ thuật:* Kiểm tra AuthN/AuthZ, kiểm tra BOLA (người dùng A không được đọc dữ liệu của người dùng B), DAST, Fuzzing.
4. **Tính khả dụng (Availability):** Đo lường thời gian hoạt động liên tục (uptime).
   * *Kỹ thuật:* Sử dụng Health/readiness probe, các trình theo dõi tổng hợp (synthetic monitoring) và thử nghiệm lỗi hệ thống (Chaos/Failover).
5. **Độ tin cậy (Reliability):** API phản hồi chính xác khi có lỗi hoặc khi được thử lại (retry).
   * *Kỹ thuật:* Kiểm tra tính lũy đẳng (Idempotency - gửi cùng một tác vụ nhiều lần nhưng không tạo ra dữ liệu trùng lặp).
6. **Giới hạn tốc độ (Rate Limiting):** Giới hạn số lượng request từ một client trong một thời gian nhất định.
   * *Kỹ thuật:* Burst test, kiểm tra mã lỗi 429 (Too Many Requests) cùng header báo thời gian reset `Retry-After`.
7. **Ghi log và Kiểm toán (Logging & Auditability):** Theo dõi mọi lời gọi API phục vụ giám sát.
   * *Kỹ thuật:* Xác nhận log có cấu trúc rõ ràng, sử dụng Correlation-ID để truy vết chéo service, và tuyệt đối không ghi log các thông tin nhạy cảm (secrets/PII).
8. **Xử lý lỗi (Error Handling):** Cách API xử lý và thông báo lỗi cho người dùng.
   * *Kỹ thuật:* Kiểm tra tiêu cực (Negative testing), đảm bảo API trả về mã lỗi HTTP chuẩn, nội dung lỗi rõ ràng và tuyệt đối không rò rỉ mã nguồn (stack trace) qua lỗi 500.
9. **Khả năng bảo trì (Maintainability):** Mức độ dễ dàng nâng cấp, sửa chữa hệ thống.
   * *Kỹ thuật:* Quản lý phiên bản (v1, v2), kiểm tra cấu trúc để đảm bảo các thay đổi mới không phá vỡ (breaking-change) hợp đồng cũ.

---

## V. Tham khảo Thêm: Trạng thái HTTP & Bảo mật

* **Mã trạng thái HTTP phổ biến:**
  * `200`: Thành công.
  * `400`: Dữ liệu đầu vào sai (Bad Request).
  * `401`: Lỗi xác thực (Unauthorized).
  * `403`: Bị cấm quyền truy cập (Forbidden).
  * `404`: Không tìm thấy tài nguyên (Not Found).
  * `429`: Vượt quá giới hạn request (Too Many Requests).
  * `500`: Lỗi máy chủ (Internal Server Error).
* **Bảo mật (OWASP API Top 10 - 2023):** Mục tiêu quan trọng nhất trong danh sách cần chú ý là API1: Broken Object Level Authorization (BOLA), tiếp theo là vấn đề xác thực và phân quyền (API2, API3).

---

## VI. Công cụ và Chiến lược Kiểm thử (Tooling & Strategy)

### 1. Chiến lược và Tích hợp CI/CD
Nên phân tầng kiểm thử: ưu tiên các bài test rẻ và chính xác trước, bài test chậm/đắt đỏ chạy sau.
* Functional và Contract test nên chạy trên mọi Pull Request (PR). Lỗi ở bước này sẽ chặn việc merge code.
* Performance và Security test nên chạy hàng đêm hoặc trước khi release.

### 2. Ngăn xếp Công cụ (Tool Stack)
* **Functional & Contract:** Postman/Newman, REST Assured, Pact, Schemathesis, Dredd.
* **Performance:** k6, JMeter, Gatling.
* **Security (DAST/Fuzzing):** OWASP ZAP, Burp Suite.
* **Mocking:** WireMock, Mockoon.
* **Monitoring:** Prometheus + Grafana.

### 3. Công nghệ AI trong kiểm thử API
AI đóng vai trò như một trợ lý giúp tự động hóa và phát hiện lỗi, tuy nhiên **mọi kết quả do AI sinh ra cần phải được review (kiểm tra lại)**.
* **Công cụ nổi bật:** Postbot (tạo bài test từ request), Apidog AI, Keploy (sinh bài test từ traffic thật), Qodo, Katalon.
* **Ứng dụng:** Sinh test case từ spec, property fuzzing tự động tìm các lỗi edge case, và hỗ trợ phân tích nguyên nhân thất bại (failure triage).

---
> **Tổng kết:** Yêu cầu chức năng đảm bảo API hoạt động đúng, yêu cầu phi chức năng đảm bảo API sẵn sàng đưa vào sử dụng thực tế. Cần phải kiểm thử toàn diện cả hai khía cạnh này bằng các mục tiêu đo lường được và kỹ thuật phù hợp.