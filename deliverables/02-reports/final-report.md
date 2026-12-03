# Báo Cáo Tổng Hợp Nghiên Cứu & Thực Hành Seminar
# Chủ Đề T06: API Testing & Contract Testing

> **FIT @ HCMUS — Khoa Công Nghệ Thông Tin · Bộ Môn Công Nghệ Phần Mềm**  
> **Môn học:** CS423 / CSC15003 — Kiểm Thử Phần Mềm (Software Testing)  
> **Đợt nộp:** Báo Cáo Hoàn Thiện Giai Đoạn W06 (Đạt $\ge 90\%$ Nội Dung Seminar)  
> **Giảng viên hướng dẫn:** M.Sc Hồ Tuấn Thanh 
> **Hệ thống thử nghiệm (SUT):** EShop (Node.js/Express + SQLite, React Web, Admin, Mobile)  
> **Repository:** [https://github.com/faker26052005-lgtm/SUT-EShop](https://github.com/faker26052005-lgtm/SUT-EShop)

---

## 👥 Thông Tin Nhóm Sinh Viên Thực Hiện — Nhóm 11

| Họ và Tên | Mã Số Sinh Viên | Vai Trò Chính | Đóng Góp Nổi Bật |
|---|:---:|---|---|
| **Nguyễn Hoàng Anh Tú** | **23120183** | Trưởng nhóm / QA Lead | • Pact JS: Consumer Test (C1), Provider Verification (C2)<br>• Newman CLI Tự động hóa CI/CD (P3)<br>• Thiết kế Slide thuyết trình, Báo cáo kỹ thuật tuần |
| **Nguyễn Quốc Kỳ** | **23120138** | Automation Engineer | • Karate Framework: K1 (Smoke), K2 (Data-driven & Bắt 2 Bug SUT), K3 (E2E Shopping Workflow)<br>• GitHub Actions CI/CD: Pipeline kiểm thử tự động (`karate-ci.yml`)<br>• Pact JS: Breaking Change Simulation (C3)<br>• Thiết kế Bài tập Hands-on Lab cho lớp |
| **Hà Quốc Kiên** | **23120056** | Research & AI Engineer | • Postman & Newman: Kịch bản P1, P2 (Data-driven CSV)<br>• AI Agent Testing: Sinh test từ OpenAPI 3.0 & Prompt engineering<br>• Tổng hợp tài liệu nghiên cứu lý thuyết |

---

## 📑 Mục Lục Báo Cáo

1. [Tóm Tắt Điều Hành (Executive Summary)](#1-tóm-tắt-điều-hành-executive-summary)
2. [Phần I — Cơ Sở Lý Thuyết Nền Tảng](#2-phần-i--cơ-sở-lý-thuyết-nền-tảng)
   - [2.1. Bản chất của API Testing & Test Pyramid](#21-bản-chất-của-api-testing--test-pyramid)
   - [2.2. 4 Trọng tâm kiểm thử API & Giải phẫu HTTP](#22-4-trọng-tâm-kiểm-thử-api--giải-phẫu-http)
   - [2.3. Vấn nạn "API Drift" & Vì sao cần Contract Testing?](#23-vấn-nạn-api-drift--vì-sao-cần-contract-testing)
   - [2.4. Consumer-Driven Contract Testing (CDCT) với Pact](#24-consumer-driven-contract-testing-cdct-với-pact)
   - [2.5. Phân biệt Schema Testing vs Contract Testing](#25-phân-biệt-schema-testing-vs-contract-testing)
   - [2.6. 5 Dạng phá vỡ hợp đồng (Breaking Changes) phổ biến](#26-5-dạng-phá-vỡ-hợp-đồng-breaking-changes-phổ-biến)
3. [Phần II — Khảo Sát & So Sánh Các Công Cụ Chủ Đạo](#3-phần-ii--khảo-sát--so-sánh-các-công-cụ-chủ-đạo)
   - [3.1. Tổng quan các công cụ khảo sát](#31-tổng-quan-các-công-cụ-khảo-sát)
   - [3.2. Ma trận so sánh toàn diện 8 tiêu chí kỹ thuật](#32-ma-trận-so-sánh-toàn-diện-8-tiêu-chí-kỹ-thuật)
   - [3.3. Cây quyết định lựa chọn công cụ (Decision Tree)](#33-cây-quyết-định-lựa-chọn-công-cụ-decision-tree)
4. [Phần III — Triển Khai Thực Hành Trên Hệ Thống SUT EShop](#4-phần-iii--triển-khai-thực-hành-trên-hệ-thống-sut-eshop)
   - [4.1. Giới thiệu hệ thống kiểm thử SUT EShop](#41-giới-thiệu-hệ-thống-kiểm-thử-sut-eshop)
   - [4.2. Công cụ 1 — Postman & Newman (Kịch bản P1, P2, P3)](#42-công-cụ-1--postman--newman-kịch-bản-p1-p2-p3)
     - [4.2.1. Kịch bản P1: Cài đặt, Cấu hình Environment & Request Cơ bản](#421-kịch-bản-p1-cài-đặt-cấu-hình-environment--request-cơ-bản)
     - [4.2.2. Kịch bản P2: Runner, Data-Driven CSV & Advanced Checkpoints](#422-kịch-bản-p2-runner-data-driven-csv--advanced-checkpoints)
     - [4.2.3. Kịch bản P3: Tự động hóa Newman CLI & Báo cáo HTML](#423-kịch-bản-p3-tự-động-hóa-newman-cli--báo-cáo-html)
   - [4.3. Công cụ 2 — Karate Framework (Kịch bản K1, K2, K3 & Phát hiện 2 Bug SUT)](#43-công-cụ-2--karate-framework-kịch-bản-k1-k2-k3--phát-hiện-2-bug-sut)
     - [4.3.1. Giới thiệu Karate Framework](#431-giới-thiệu-karate-framework)
     - [4.3.2. Khái niệm và kiến thức nền tảng](#432-khái-niệm-và-kiến-thức-nền-tảng)
     - [4.3.3. Luồng và cách thức hoạt động](#433-luồng-và-cách-thức-hoạt-động)
     - [4.3.4. Tích hợp vào dự án & CI/CD Pipeline](#434-tích-hợp-vào-dự-án--cicd-pipeline)
     - [4.3.5. Thiết kế kịch bản kiểm thử cho EShop (K1, K2, K3)](#435-thiết-kế-kịch-bản-kiểm-thử-cho-eshop-k1-k2-k3)
     - [4.3.6. Kết quả thực thi và phân tích](#436-kết-quả-thực-thi-và-phân-tích)
     - [4.3.7. Lợi thế và đánh đổi](#437-lợi-thế-và-đánh-đổi)
     - [4.3.8. Checklist: Khi nào nên / không nên dùng Karate](#438-checklist-khi-nào-nên--không-nên-dùng-karate)
     - [4.3.9. Best Practices & 3 Bẫy Kỹ Thuật (Failure Modes)](#439-best-practices--3-bẫy-kỹ-thuật-failure-modes)
     - [4.3.10. Kết luận và hướng phát triển](#4310-kết-luận-và-hướng-phát-triển)
   - [4.4. Công cụ 3 — Pact JS Contract Testing (Kịch bản C1, C2, C3)](#44-công-cụ-3--pact-js-contract-testing-kịch-bản-c1-c2-c3)
     - [4.4.1. Kịch bản C1: Consumer Contract Test](#441-kịch-bản-c1-consumer-contract-test-productconsumertestjs)
     - [4.4.2. Kịch bản C2: Provider Verification](#442-kịch-bản-c2-provider-verification-verifyjs)
     - [4.4.3. Kịch bản C3: Giả Lập & Bắt Lỗi Breaking Change](#443-kịch-bản-c3-giả-lập--bắt-lỗi-breaking-change-verify-breakingjs--pact-c3-runnerjs)
5. [Phần IV — Ứng Dụng AI Agent Trong API & Contract Testing](#5-phần-iv--ứng-dụng-ai-agent-trong-api--contract-testing)
   - [5.1. Quy trình Human-in-the-Loop](#51-quy-trình-human-in-the-loop)
   - [5.2. Thực nghiệm sinh test từ OpenAPI 3.0 (eshop.openapi.yaml)](#52-thực-nghiệm-sinh-test-từ-openapi-30-eshopopenapiyaml)
   - [5.3. Đánh giá ưu điểm và phân tích các Failure Modes của AI](#53-đánh-giá-ưu-điểm-và-phân-tích-các-failure-modes-của-ai)
6. [Phần V — Phân Tích Sự Cố Thường Gặp & Cách Khắc Phục (Troubleshooting)](#6-phần-v--phân-tích-sự-cố-thường-gặp--cách-khắc-phục-troubleshooting)
   - [6.1. Bảng phân tích sự cố và giải pháp khắc phục chuẩn](#61-bảng-phân-tích-sự-cố-và-giải-pháp-khắc-phục-chuẩn)
7. [Phần VI — Quản Lý Dự Án, Minh Chứng Đóng Góp & AI Policy](#7-phần-vi--quản-lý-dự-án-minh-chứng-đóng-góp--ai-policy)
   - [7.1. Bảng phân công 4 giai đoạn & Tiến độ](#71-bảng-phân-công-4-giai-đoạn--tiến-độ)
   - [7.2. Minh chứng Git Commits cá nhân](#72-minh-chứng-git-commits-cá-nhân)
   - [7.3. Cam kết AI Policy & Tuyên bố liêm chính học thuật](#73-cam-kết-ai-policy--tuyên-bố-liêm-chính-học-thuật)
8. [Phần VII — Kết Luận & Tài Liệu Tham Khảo](#8-phần-vii--kết-luận--tài-liệu-tham-khảo)
   - [8.1. Kết luận](#81-kết-luận)
   - [8.2. Tài liệu tham khảo](#82-tài-liệu-tham-khảo)

---

## 1. Tóm Tắt Điều Hành (Executive Summary)

Đề tài **T06: API & Contract Testing** thuộc chương trình Seminar môn Kiểm Thử Phần Mềm (FIT@HCMUS) nhằm giải quyết bài toán cốt lõi trong kiến trúc phần mềm hiện đại: **Làm thế nào để đảm bảo tính tương thích và độ tin cậy giữa các thành phần phân tán (Frontend, Mobile, Microservices) mà không phải chịu chi phí khổng lồ và sự bất ổn định của kiểm thử tích hợp End-to-End (E2E)?**

Thông qua quá trình nghiên cứu và thực hành trên hệ sinh thái ứng dụng thương mại điện tử **EShop**, Nhóm 11 đã đạt được các kết quả nổi bật sau:
1. **Nắm vững lý thuyết chuyên sâu:** Phân định rõ ranh giới giữa kiểm thử chức năng (Functional), kiểm thử cấu trúc (Schema Conformance) và kiểm thử hợp đồng giao tiếp (Contract Testing); làm rõ nguyên lý *"Test the contract — not just the response"*.
2. **Làm chủ 3 công cụ đại diện:**
   - **Postman & Newman CLI:** Xây dựng bộ test suite kiểm thử chức năng, kỹ thuật Token Chaining tự động và kiểm thử hướng dữ liệu (Data-driven) với file CSV, tự động hóa báo cáo trên dòng lệnh (P1, P2, P3).
   - **Karate Framework:** Ứng dụng cú pháp Gherkin DSL xây dựng các kịch bản kiểm thử luồng nghiệp vụ phức tạp (K1, K2, K3), qua đó **phát hiện thành công 2 khiếm khuyết thực tế của hệ thống SUT EShop** (lỗi xử lý 404 trả về HTTP 200 và lỗi dữ liệu kiểu String ở trường `price`).
   - **Pact JS:** Triển khai hoàn chỉnh mô hình Consumer-Driven Contract Testing (CDCT) giữa client `EShopMobile` và `EShopBackend` (C1, C2), đặc biệt đã giả lập và chứng minh năng lực phát hiện, ngăn chặn tự động lỗi Breaking Change tại pipeline CI/CD chỉ trong 1 giây (C3).
3. **Tích hợp trí tuệ nhân tạo (AI-Augmented Testing):** Xây dựng quy trình *Human-in-the-Loop* sử dụng AI Agent tự động phân tích OpenAPI 3.0 để sinh khung kiểm thử, đồng thời nhận diện và kiểm soát các giới hạn nghiệp vụ (Failure Modes) của mô hình AI.
4. **Đóng gói sản phẩm hoàn chỉnh:** Biên soạn đầy đủ hồ sơ bàn giao gồm báo cáo kỹ thuật chi tiết, bộ slide thuyết trình chuẩn 30 phút và kịch bản 10 video demo. *(Lưu ý: Để tối ưu hóa thời lượng trình bày 30 phút theo yêu cầu mới của môn học, nhóm tập trung thời gian cho lý thuyết chuyên sâu và demo thực tế 3 công cụ, lược bỏ hoạt động thực hành bài tập tại lớp).*

---

## 2. Phần I — Cơ Sở Lý Thuyết Nền Tảng

### 2.1. Bản chất của API Testing & Test Pyramid

Trong kiến trúc phần mềm hiện đại, API (Application Programming Interface) là giao diện trung gian cho phép các thành phần giao tiếp theo quy ước xác định trước (HTTP Method, Endpoint, Payload, Status Code). 

Mô hình **Kim tự tháp kiểm thử (Test Pyramid)** của Mike Cohn chỉ ra rằng:
```text
          /\
         /  \
        /E2E \          <-- Rất ít, chạy chậm, tốn kém tài nguyên, dễ flaky
       /------\          
      /  API   \        <-- CỐT LÕI: Tốc độ cao, độ phủ lớn, kiểm thử nghiệp vụ
     /----------\        
    / Integration\      <-- Kiểm thử tích hợp trực tiếp với DB/MQ
   /--------------\     
  /   Unit Test    \    <-- Nhiều nhất, chạy nhanh, chi phí thấp
 /------------------\    
```

- **Hạn chế của E2E Testing:** Việc kiểm thử tích hợp toàn bộ hệ thống (dựng đồng thời Backend, Web, Mobile, Database) đòi hỏi hạ tầng phức tạp, thời gian chạy tính bằng hàng chục phút, và thường xuyên gặp lỗi giả (*Flaky tests*) do sự cố mạng hoặc dữ liệu không đồng bộ.
- **Ưu thế của API Testing (Shift-Left Testing):** Kiểm thử trực tiếp tại tầng logic nghiệp vụ ngay khi backend vừa hoàn thành endpoint, không cần chờ giao diện UI. Tốc độ thực thi nhanh gấp $10 - 50$ lần so với UI Test, ổn định và chi phí bảo trì thấp.

### 2.2. 4 Trọng tâm kiểm thử API & Giải phẫu HTTP

Một ca kiểm thử API chuẩn mực cần giải phẫu đầy đủ 2 chiều Request và Response:

```text
HTTP REQUEST                                           HTTP RESPONSE
+------------------------------------------------+     +------------------------------------------------+
| POST /api/cart HTTP/1.1                        |     | HTTP/1.1 200 OK                                |
| Host: localhost:3000                           |     | Content-Type: application/json; charset=utf-8  |
| Authorization: Bearer eyJhbGciOi...            |     | X-Response-Time: 18ms                          |
| Content-Type: application/json                 |     +------------------------------------------------+
+------------------------------------------------+     | {                                              |
| { "productId": 1, "quantity": 2 }              |     |   "success": true, "cartId": 101,              |
+------------------------------------------------+     |   "items": [ { "id": 1, "qty": 2 } ]          |
                                                       | }                                              |
                                                       +------------------------------------------------+
```

Bốn trọng tâm kiểm thử cốt lõi gồm:
1. **Functional Testing (Chức năng):** Kiểm tra mã trạng thái HTTP (200 OK, 201 Created), tính đúng đắn của logic tính tiền, trừ kho, tạo đơn hàng.
2. **Schema Conformance (Cấu trúc):** Xác thực kiểu dữ liệu (`id` là integer, `price` là number, `name` là string) và các trường bắt buộc (`required`).
3. **Negative & Boundary Testing (Biên & Tiêu cực):** Cố ý gửi payload sai định dạng, chuỗi rỗng, số âm, hoặc tấn công SQLi/XSS để kiểm tra API xử lý lỗi chuẩn mực (400 Bad Request, 404 Not Found, 422 Unprocessable).
4. **Security & Authentication (Bảo mật & Phân quyền):** Đảm bảo token hết hạn hoặc giả mạo bị từ chối (401 Unauthorized), người dùng thường không thể truy cập tài nguyên quản trị (403 Forbidden).

### 2.3. Vấn nạn "API Drift" & Vì sao cần Contract Testing?

**Hiện tượng: "API trả về HTTP 200 OK nhưng ứng dụng di động vẫn bị Crash!"**

Trong các hệ thống phân tán, các nhóm phát triển Backend và Frontend làm việc độc lập theo các Agile Sprint khác nhau:
- Đội ngũ Backend quyết định tối ưu mã nguồn hoặc đổi tên trường `price` thành `unit_price` trong phản hồi của API sản phẩm.
- Functional test của Backend vẫn chạy qua 100% (vì server xử lý trơn tru và trả về HTTP 200).
- Tuy nhiên, ứng dụng Mobile Client đã phát hành trên App Store vẫn đọc trường `price`. Khi người dùng mở app, giá trị nhận về là `undefined`, dẫn đến ứng dụng bị crash ngay tại màn hình thanh toán.

**Nguyên nhân gốc rễ:** Kiểm thử chức năng truyền thống chỉ nhìn API theo góc nhìn của *chính Provider* hoặc theo một file tài liệu Swagger/Postman tĩnh (vốn thường xuyên bị lỗi thời so với code thực tế). Nó hoàn toàn không phản ánh **nhu cầu thực tế của từng Consumer cụ thể** đang chạy ngoài thị trường.

### 2.4. Consumer-Driven Contract Testing (CDCT) với Pact

Contract Testing là phương pháp kiểm thử xác minh thỏa thuận giao tiếp giữa hai service độc lập mà không cần khởi chạy toàn bộ hệ thống cùng lúc. Trong đó, **Consumer-Driven Contract Testing (CDCT)** lấy Consumer làm trung tâm:

```text
[ PHA 1: CONSUMER TEST ]
+---------------------+         Gửi Request kỳ vọng             +--------------------+
| EShop Mobile Client | -------------------------------------> |  Pact Mock Server  |
|   (Unit Test Repo)  | <------------------------------------- |  (Ghi nhận hợp đồng)|
+---------------------+         Nhận Mock Response chuẩn        +--------------------+
                                                                          |
                                                    Xuất file Contract    v
                                                    [ EShopMobile-EShopBackend.json ]
                                                                          |
[ PHA 2: PROVIDER VERIFICATION ]                                          |
+---------------------+         Phát lại (Replay) Request                 v
|   EShop Backend     | <------------------------------------- +--------------------+
|  (Cổng 3000 thật)   | -------------------------------------> |   Pact Verifier    |
+---------------------+         Đối soát phản hồi thực tế      | (Bắt lệch schema)  |
                                                               +--------------------+
```

- **Pha 1 (Consumer):** Client viết test mô tả chính xác những trường mình cần $\rightarrow$ Pact tự động sinh ra file hợp đồng chuẩn JSON (`Pact file`).
- **Pha 2 (Provider):** Backend đọc file hợp đồng, phát lại request vào server thật và so sánh response. Nếu thiếu trường hoặc sai kiểu $\rightarrow$ Bài test thất bại ngay tại CI/CD của Backend.

### 2.5. Phân biệt Schema Testing vs Contract Testing

| Tiêu chí so sánh | Schema Testing (Postman + JSON Schema) | Consumer-Driven Contract Testing (Pact) |
|---|---|---|
| **Chủ thể định nghĩa** | Người viết test định nghĩa một schema tĩnh dựa trên phỏng đoán | Chính Consumer định nghĩa dựa trên nhu cầu thực tế sử dụng |
| **Phạm vi kiểm tra** | Toàn bộ cấu trúc response khai báo | Chỉ những trường mà Consumer thực sự tiêu thụ |
| **Phát hiện đối tượng ảnh hưởng** | Không (chỉ biết schema sai, không rõ client nào gãy) | **Có** (Chỉ rõ chính xác Consumer và Version bị ảnh hưởng) |
| **Khả năng tự tiến hóa** | Phải cập nhật thủ công mỗi khi API đổi | Hợp đồng tự động cập nhật khi Consumer chạy lại test |
| **Cổng kiểm soát phát hành** | Exit code thông thường | Công cụ cổng kiểm soát `can-i-deploy` của Pact Broker |

### 2.6. 5 Dạng phá vỡ hợp đồng (Breaking Changes) phổ biến

1. **Đổi tên trường dữ liệu (Field Renaming):** Ví dụ đổi `price` $\rightarrow$ `unit_price`, `productId` $\rightarrow$ `product_id`.
2. **Xóa bỏ trường đang được sử dụng (Field Deletion):** Xóa trường `stock` hoặc `discount`.
3. **Thay đổi kiểu dữ liệu (Type Inconsistency):** Đổi trường `price` từ kiểu `number` ($99.00$) sang kiểu `string` ($"99.00"$).
4. **Thay đổi cấu trúc bao bọc (Wrapper Structure):** Đổi từ mảng trực tiếp `[ { ... } ]` sang đối tượng có phân trang `{ "data": [ ... ], "total": 10 }`.
5. **Thay đổi ngữ nghĩa HTTP Status:** Ví dụ khi không tìm thấy tài nguyên, đổi từ trả về `404 Not Found` sang `200 OK` kèm body rỗng `{}`.

---

## 3. Phần II — Khảo Sát & So Sánh Các Công Cụ Chủ Đạo

### 3.1. Tổng quan các công cụ khảo sát

1. **Postman & Newman CLI:** Nền tảng kiểm thử API phổ biến nhất toàn cầu. Cung cấp môi trường đồ họa trực quan (GUI), hỗ trợ viết script kiểm thử bằng JavaScript (Chai.js BDD), quản lý biến đa tầng và chạy tự động không cần giao diện qua Newman CLI.
2. **Karate Framework:** Công cụ kiểm thử tự động mã nguồn mở độc đáo dựa trên cú pháp Gherkin BDD. Điểm đột phá là không cần viết code Java phức tạp ("No-code / Low-code"), tích hợp sẵn native fuzzy matchers và xử lý JSON mạnh mẽ.
3. **Pact JS:** Framework kiểm thử hợp đồng chuẩn công nghiệp hàng đầu cho hệ sinh thái JavaScript/Node.js, hỗ trợ triển khai hoàn hảo mô hình CDCT và cổng kiểm soát release CI/CD.

### 3.2. Ma trận so sánh toàn diện 8 tiêu chí kỹ thuật

| # | Tiêu chí đánh giá | Postman & Newman | Karate Framework | Pact JS (CDCT) |
|:---:|---|---|---|---|
| **1** | **Mục tiêu cốt lõi** | Kiểm thử chức năng, thăm dò, tài liệu hóa | Tự động hóa E2E API & Luồng nghiệp vụ | Kiểm thử hợp đồng giao tiếp giữa các bên |
| **2** | **Cú pháp / Format** | JavaScript (GUI + Script Sandbox) | Gherkin BDD DSL (Cucumber-like) | JavaScript / TypeScript (Code-first) |
| **3** | **Cơ chế Assertions** | Chai.js BDD (`pm.test()`, `pm.expect()`) | Native Fuzzy Matchers (`#number`, `#string`) | Contract Value & Type Matchers |
| **4** | **Data-Driven Testing** | File CSV/JSON qua Collection Runner | Bảng `Examples` trực tiếp trong Feature | Khởi tạo qua Provider States |
| **5** | **Khả năng bắt API Drift** | Kém (chỉ kiểm tra tại thời điểm SUT online) | Kém (phụ thuộc SUT thật đang chạy) | **Tuyệt vời** (Bắt lỗi từ file hợp đồng độc lập) |
| **6** | **Tích hợp CI/CD** | Newman CLI + Báo cáo HTML Extra (đã tích hợp workflow GitHub Actions tại `.github/workflows/postman-ci.yml`) | GitHub Actions workflow (`karate-ci.yml`) tự động hóa: Quản lý vòng đời Backend SUT (Healthcheck polling), Maven Surefire Runner, xuất HTML Artifacts & Job Summary | Pact CLI + Pact Broker (`can-i-deploy`) |
| **7** | **Độ phức tạp cài đặt** | Cực thấp (giao diện kéo thả + npm) | Trung bình (cần Java 17 + Maven) | Trung bình đến cao (cần tư duy Consumer/Provider) |
| **8** | **Tài nguyên tiêu tốn** | Thấp khi chạy Newman, nặng khi mở GUI | Rất nhẹ, chạy headless tối ưu | Rất nhẹ, mock server cục bộ |

### 3.3. Cây quyết định lựa chọn công cụ (Decision Tree)

```mermaid
flowchart TD
    Start["Bắt đầu lựa chọn công cụ kiểm thử"] --> Q1{"Mục tiêu kiểm thử là gì?"}
    
    Q1 -- "Thăm dò API, làm tài liệu, test thủ công" --> Postman["POSTMAN & NEWMAN\n(Nhanh, trực quan, dễ chia sẻ)"]
    Q1 -- "Tự động hóa luồng E2E tích hợp phức tạp" --> Karate["KARATE FRAMEWORK\n(Gherkin DSL, không cần code Java)"]
    Q1 -- "Đảm bảo tương thích Microservices nhiều team" --> Q2{"Có nhiều Consumer phát triển độc lập?"}
    
    Q2 -- "Có (Web, Mobile, External API)" --> Pact["PACT JS (CDCT)\n(Bắt API Drift, chặn Breaking Change)"]
    Q2 -- "Không (Monolith nội bộ)" --> Karate
```

---

## 4. Phần III — Triển Khai Thực Hành Trên Hệ Thống SUT EShop

### 4.1. Giới thiệu hệ thống kiểm thử SUT EShop

Hệ thống SUT (System Under Test) được cung cấp bởi bộ môn là **EShop**, một kiến trúc thương mại điện tử đa nền tảng hoàn chỉnh:
- **API Provider:** Backend Node.js/Express kết nối cơ sở dữ liệu SQLite (`backend/server.js`, chạy trên cổng 3000).
- **Web Consumer:** Ứng dụng React Web (`frontend-web`, cổng 5173).
- **Admin Consumer:** Cổng quản trị React Admin (`frontend-admin`, cổng 5174).
- **Mobile Consumer:** Ứng dụng di động React Native (`frontend-mobile`).

```bash
# Khởi động toàn bộ SUT EShop
./run_servers.sh
```

---

### 4.2. Công cụ 1 — Postman & Newman (Kịch bản P1, P2, P3)
*Người thực hiện chính: Hà Quốc Kiên & Nguyễn Hoàng Anh Tú*

> **Ghi chú ghép file:** thay mục 4.2.1 và 4.2.2 cũ bằng hai mục bên dưới. Mục 4.2.3 (P3) giữ nguyên bản hiện có. Hai mục 4.2.4 và 4.2.5 là mục mới, đặt ngay sau 4.2.3. Xóa dòng ghi chú này khi ghép.

#### 4.2.1. Kịch bản P1: Thiết lập Collection, Xác thực & Chained Token
Nhóm xây dựng hai collection bổ sung cho nhau, đặt tại [`tests/postman/collections/`](../../tests/postman/collections):

| Collection | Quy mô | Vai trò |
|---|---|---|
| `eshop_api_postman_collection_v3.1.json` (collection chính) | 68 request, 130 assertion | Minh họa từng request, response mẫu, Chained Token, JSON Schema và Data-driven |
| `eshop_api_all_tests.postman_collection.json` (bộ test tổng hợp) | 1 request kích hoạt, hơn 200 lời gọi `pm.sendRequest` bên trong, 131 assertion | Phủ rộng các yêu cầu SRS và bảo mật, tự tạo và tự dọn dữ liệu nên chạy lặp lại được |

- **Biến collection:** `baseUrl = http://localhost:3000` được điền tay. Các biến còn lại (`userToken`, `adminToken`, `orderId`, `newUserId`, `resetToken`, `newProductId`, `newCategoryId`, `newCouponId`...) do script của từng request tự ghi vào. Collection chính dùng biến collection nên không cần file Environment riêng.
- **Xác thực:** Bearer Token `{{userToken}}` đặt ở cấp collection, các request con kế thừa. Request quản trị dùng `{{adminToken}}`. Request công khai và các ca "không có token" chọn No Auth.
- **Chained Token:** đăng nhập một lần, script lưu token để các request sau dùng lại:
  ```javascript
  // Auth / Login User  (POST {{baseUrl}}/api/login, tài khoản test@eshop.com / Test1234!)
  const body = pm.response.json();
  if (body.token) pm.collectionVariables.set("userToken", body.token);

  pm.test("Status 200", () => pm.response.to.have.status(200));
  pm.test("Có token", () => pm.expect(pm.response.json().token).to.be.a("string"));
  pm.test("User không lộ mật khẩu", () => pm.expect(pm.response.json().user).to.not.have.property("password"));
  ```
  Chuỗi `userToken`, `adminToken` $\rightarrow$ `orderId` giúp luồng đăng nhập, thêm giỏ hàng, thanh toán, xem và hủy đơn chạy liền mạch mà không phải sao chép tay.
- **Quy ước assertion:** mọi assertion được viết theo **hành vi đúng của đặc tả SRS**, không viết theo những gì hệ thống đang trả về. Vì vậy một test đỏ nghĩa là hệ thống lệch đặc tả (lỗi của SUT), không phải lỗi của script. Đây cũng là nguyên tắc "kỳ vọng lấy từ đặc tả, không nắn theo lỗi của hệ thống" mà nhóm áp dụng cho Karate.

#### 4.2.2. Kịch bản P2: Runner, Data-Driven CSV & JSON Schema Checkpoints
- **Collection Runner:** chạy tuần tự toàn bộ collection chính. Các thư mục được sắp theo luồng nghiệp vụ: Auth, Products, Cart, Orders, Coupons, Admin, Users, Categories, Orders - Cancel, Errors (28 ca phản hồi lỗi), và hai thư mục Data-driven.
- **Data-driven bằng CSV:** hai request (`DataDriven - Login` và `DataDriven - Products`) đọc dữ liệu từ file CSV, mỗi dòng là một lần chạy. Các cột được nạp vào biến `dd_*`:
  - Đăng nhập: `dd_case`, `dd_email`, `dd_password`, `dd_expected_status`, `dd_expected_error`.
  - Chi tiết sản phẩm: `dd_case`, `dd_id`, `dd_expected_status`, `dd_name_contains`.

  ```javascript
  // DataDriven - Login: mỗi dòng CSV là một lần chạy
  const caseId = pm.variables.get("dd_case");
  const expected = Number(pm.variables.get("dd_expected_status"));
  pm.test(`[${caseId}] Mã trạng thái ${expected}`, () => pm.response.to.have.status(expected));
  ```
  Lệnh chạy riêng từng thư mục bằng Newman (các file `login_data.csv`, `product_ids.csv` đặt tại [`tests/postman/data/`](../../tests/postman/data)):
  ```bash
  newman run tests/postman/collections/eshop_api_postman_collection_v3.1.json \
    --folder "DataDriven - Login" -d tests/postman/data/login_data.csv
  ```
  Khi chạy bằng tay trong Postman, các biến `dd_*` giữ giá trị mặc định đã khai báo trong collection.
- **JSON Schema Checkpoints:** collection chính có 36 checkpoint kiểm tra cấu trúc response bằng `pm.response.to.have.jsonSchema(schema)`, gồm các trường bắt buộc (`required`), kiểu dữ liệu và ràng buộc giá trị. Ví dụ checkpoint của `POST /api/register`:
  ```javascript
  const schema = {
    "type": "object",
    "required": ["message", "id"],
    "properties": { "message": { "type": "string" }, "id": { "type": "integer" } }
  };
  pm.test("Schema Đăng ký: message và id", () => pm.response.to.have.jsonSchema(schema));
  ```
  Nhờ checkpoint này, lỗi kiểu dữ liệu `price` của sản phẩm (B3) được phát hiện ngay, dù server vẫn trả HTTP 200.

#### 4.2.3. Kịch bản P3: Tự động hóa Newman CLI & Báo cáo HTML
Chạy toàn bộ kiểm thử từ dòng lệnh không cần mở giao diện đồ họa:
```bash
newman run deliverables/05-management/weekly-reports/week-05/Ha-Quoc-Kien/api-tests/collections/eshop_api_all_tests.postman_collection.json \
  -e tests/postman/environments/local_env.json \
  -d deliverables/05-management/weekly-reports/week-05/Ha-Quoc-Kien/api-tests/data/login_data.csv \
  --reporters cli,htmlextra \
  --reporter-htmlextra-export deliverables/05-management/weekly-reports/week-05/Ha-Quoc-Kien/api-tests/reports/newman-dashboard.html
```
- **Kết quả:** Báo cáo HTML Dashboard trực quan hóa toàn bộ số lượng passed/failed assertions, biểu đồ thời gian phản hồi phục vụ pipeline CI/CD.

#### 4.2.4. Kết quả kiểm thử Postman trên SUT EShop
Kết quả dưới đây được xác nhận bằng Newman trên hệ thống thật (khởi động lại server trước mỗi lần chạy):

| Collection | Request | Assertion | Đỏ | Xanh |
|---|:---:|:---:|:---:|:---:|
| Collection chính (v3.1) | 68 | 130 | 18 | 112 |
| Bộ test tổng hợp | 229 (Newman đếm cả lời gọi `pm.sendRequest`) | 131 | 68 | 63 |

- **Phát hiện chính:** 38 request chính của luồng nghiệp vụ đều trả **HTTP 200**, kể cả khi đặc tả yêu cầu 401, 403 hoặc 404. Một bộ test chỉ kiểm tra mã trạng thái sẽ báo xanh toàn bộ. Các lỗi chỉ lộ ra khi kiểm tra nội dung response, cấu trúc dữ liệu và quy tắc nghiệp vụ. Đây là minh chứng thực nghiệm cho luận điểm "API trả 200 nhưng vẫn sai" ở mục 2.3.
- **Tổng số lỗi:** 42 lỗi (B1 đến B42) và 3 ghi nhận bảo mật (O2 đến O4), mỗi lỗi đều có request chứng minh, kỳ vọng theo SRS và kết quả thực tế trong báo cáo chi tiết `Postman_Test_Report.md`.

| Mức độ | Số lỗi | Ví dụ |
|---|:---:|---|
| Cao | 10 | Lộ mật khẩu, thiếu phân quyền, tính giảm giá sai, SQL injection |
| Trung bình | 22 | Thiếu kiểm tra dữ liệu đầu vào, sai quy tắc giỏ hàng, đơn hàng, mã giảm giá |
| Thấp | 10 | Mã trạng thái sai, kiểm tra đầu vào nhẹ, lộ lỗi cơ sở dữ liệu |

Bốn lỗi tiêu biểu:

| Lỗi | Kỳ vọng theo SRS | Thực tế |
|---|---|---|
| B1: lộ mật khẩu | Response đăng nhập không chứa mật khẩu (SEC-01) | `user.password` trả về dạng chữ thường (`Test1234!`) |
| B4: tính giảm giá sai | Đơn 1.000.000 dùng mã giảm 10% còn 900.000 | `discount_amount = -9000000`, `final_amount = 10000000` |
| B5: thiếu phân quyền | Người dùng thường gọi API quản trị bị từ chối 403 (FR-12) | 200 kèm danh sách toàn bộ người dùng |
| B17: SQL injection | Chuỗi tìm kiếm chỉ được xử lý như văn bản (SEC-05) | Chuỗi `zzz' OR 1=1 --` trả về toàn bộ sản phẩm; dấu `'` gây lỗi 500 |

- **Đối chiếu với Karate:** hai khiếm khuyết mà Karate K2 phát hiện (kiểu `price` là chuỗi ở sản phẩm có ID chẵn, và sản phẩm không tồn tại trả 200 thay vì 404) tương ứng với B3 và B7 trong danh sách của Postman. Postman khảo sát rộng hơn nên tìm thêm nhiều lỗi nằm ngoài luồng sản phẩm.
- **Lưu ý khi chạy lại:** dữ liệu cơ sở dữ liệu và giỏ hàng bị dùng chung giữa các lần chạy, nên cần khởi động lại server trước mỗi lần. Nếu chạy lại collection chính mà không khởi động lại, số assertion đỏ tăng từ 18 lên 22.

#### 4.2.5. Tích hợp Postman vào CI/CD (GitHub Actions — `postman-ci.yml`)
Để đưa collection Postman vào vòng đời tích hợp liên tục, nhóm triển khai workflow [`.github/workflows/postman-ci.yml`](../../.github/workflows/postman-ci.yml), theo cùng khuôn với workflow Karate.

1. **Kích hoạt:** tự động khi có push hoặc pull request thay đổi `backend/**`, `tests/postman/**` hoặc file workflow; có thể chạy thủ công (`workflow_dispatch`) với tham số `fail_on_red`.
2. **Hai job song song (matrix):** mỗi collection chạy trên một máy ảo mới với một server mới. Việc tách job là bắt buộc, vì dữ liệu và giỏ hàng bị dùng chung giữa các lần chạy; chạy nối tiếp trên một server sẽ cho kết quả đỏ sai.
3. **Vòng đời backend:** cài Node 20 và Newman, `npm ci`, khởi động server nền (`npm start`), rồi dùng Readiness Probe bằng `curl` tới `GET /api/products` (tối đa 30 giây) trước khi chạy test.
4. **Chạy Newman:** `newman run <collection> --reporters cli,htmlextra`. Mặc định dùng `--suppress-exit-code`, vì collection được viết theo đặc tả nên cố ý có test đỏ (lỗi thật của SUT); nếu không thì job luôn đỏ và không thể phân biệt lỗi của hệ thống với lỗi của pipeline. Khi chạy tay, chọn `fail_on_red = true` để job đỏ khi có test thất bại.
5. **Lưu vết:** nhờ `if: always()`, báo cáo HTML của từng collection (`postman-report-*`, lưu 14 ngày) và log máy chủ (`backend-log-*`) luôn được tải lên Artifacts.
6. **Kết quả xác nhận:** chạy thật trên GitHub Actions cho kết quả khớp với chạy cục bộ: collection chính 130 assertion với 18 đỏ, bộ test tổng hợp 131 assertion với 68 đỏ. Hai test giả mạo JWT (A22, A23) cần thư viện `crypto-js`; nếu môi trường Newman không có thư viện này, hai test được bỏ qua (skip) chứ không làm hỏng cả bộ test.

---

### 4.3. Công cụ 2 — Karate Framework (Kịch bản K1, K2, K3 & Phát hiện 2 Bug SUT)
*Người thực hiện chính: Nguyễn Quốc Kỳ (MSSV: 23120138)*  
*Reviewer & Phối hợp tích hợp AI: Hà Quốc Kiên (MSSV: 23120056)*  
*Mã nguồn kiểm thử:* [`tests/karate/`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/karate)

---

#### 4.3.1. Giới thiệu Karate Framework

##### 1.1. Bản chất của Karate
**Karate** là một framework kiểm thử tự động mã nguồn mở (open-source) chạy trên nền tảng máy ảo Java (JVM), được sáng lập bởi Peter Thomas (Intuit). Khác với các thư viện kiểm thử API truyền thống đòi hỏi kỹ năng lập trình chuyên sâu, Karate xây dựng một **ngôn ngữ đặc thù miền (Domain-Specific Language — DSL)** lấy cảm hứng từ cú pháp hành vi **Gherkin BDD** (`Given` / `When` / `Then`). Điểm độc đáo cốt lõi của Karate là tích hợp sẵn toàn bộ các thành phần cần thiết cho kiểm thử dịch vụ web ngay trong lõi framework:
- **Native HTTP Client:** Tích hợp trực tiếp Apache HttpClient dưới tầng JVM để quản lý kết nối, headers, cookies, multipart uploads và SSL/TLS.
- **Native JSON & XML Engine:** Xử lý JSON và XML như những kiểu dữ liệu nguyên thủy (first-class citizens), cho phép khai báo trực tiếp payload đa dòng và truy vấn dữ liệu qua JSONPath hoặc XPath mà không cần định nghĩa các lớp đối tượng Java (POJO / DTO) để serialize/deserialize.
- **Built-in Assertion & Schema Engine:** Cung cấp từ khóa `match` tích hợp sẵn khả năng so khớp cấu trúc sâu (deep equality), kiểm tra mảng (`match each`) và kiểm chứng kiểu dữ liệu linh hoạt qua hệ thống *Fuzzy Matchers* (`#number`, `#string`, `#notnull`...).
- **JavaScript & Java Interop:** Tích hợp engine GraalJS giúp thực thi biểu thức JavaScript và gọi trực tiếp các thư viện Java chuẩn ngay trong kịch bản kiểm thử.

##### 1.2. Bài toán giải quyết
Trong các dự án sử dụng BDD truyền thống (như Cucumber kết hợp với REST Assured) hoặc các framework kiểm thử hướng mã nguồn thuần, đội ngũ QA thường gặp phải **bài toán kiến trúc 3 tầng (3-Tier Overhead)**:
1. Tầng kịch bản ngôn ngữ tự nhiên (`.feature`).
2. Tầng mã trung gian (**Glue Code / Step Definitions** viết bằng Java có gắn biểu thức chính quy Regex để ánh xạ từng câu chữ sang hàm xử lý).
3. Tầng thư viện gọi HTTP và các lớp mô hình dữ liệu (`POJO`, `Jackson/Gson`, `HttpClient`).

Kiến trúc 3 tầng này làm phát sinh lượng lớn mã lặp lại (boilerplate code) và đẩy chi phí bảo trì lên rất cao: mỗi khi API thay đổi cấu trúc payload hoặc thêm một bước kiểm tra mới, kỹ sư phải cập nhật đồng thời cả tệp `.feature`, hàm Step Definition và lớp POJO.

Karate giải quyết triệt để vấn đề này bằng **kiến trúc 2 tầng (No Step Definitions / Glue Code)**: bản thân các từ khóa DSL trong tệp `.feature` (`Given url`, `And path`, `When method`, `Then status`, `And match`) đã là lệnh thực thi HTTP và kiểm chứng dữ liệu trực tiếp. Nhờ đó:
- **Loại bỏ 100% mã trung gian Java Step Definitions** và các lớp POJO ánh xạ JSON.
- **Giảm mạnh chi phí duy trì (Maintenance Cost):** Khi API thay đổi schema, kiểm thử viên chỉ cần sửa trực tiếp biểu thức JSON ngay trong tệp `.feature`.
- **Thu hẹp khoảng cách kỹ năng:** Cả kỹ sư QA, lập trình viên Backend lẫn chuyên viên phân tích nghiệp vụ (BA/PO) đều có thể đọc hiểu, viết và duy trì kịch bản kiểm thử.

##### 1.3. Vị trí trong kiểm thử API & Phân biệt với các loại hình kiểm thử khác
Trong mô hình **Kim tự tháp kiểm thử (Test Pyramid)** đã trình bày ở Phần I, Karate nằm ở **tầng giữa — Service / API Integration & Functional Layer** (phía trên Unit Test và phía dưới UI End-to-End Test). Ở vị trí này, Karate đóng vai trò kiểm chứng trực tiếp logic nghiệp vụ, luồng tích hợp nhiều dịch vụ và cơ sở dữ liệu thông qua giao thức HTTP mà không chịu độ trễ hay sự mong manh của giao diện người dùng (UI).

Để định vị chính xác vai trò của Karate trong chiến lược chất lượng tổng thể, cần phân biệt rõ Karate với **Contract Testing** và **Performance Testing**:

| Khía cạnh | Functional & Integration API Testing (Karate) | Consumer-Driven Contract Testing (Pact JS) | Performance & Load Testing (JMeter / Gatling) |
|---|---|---|---|
| **Mục tiêu cốt lõi** | Kiểm chứng tính đúng đắn của logic nghiệp vụ, trạng thái dữ liệu, phân quyền và chuỗi luồng E2E API. | Đảm bảo sự tương thích giao tiếp (schema & ngữ nghĩa) giữa Consumer và Provider độc lập. | Đánh giá khả năng chịu tải, thông lượng (Throughput), độ trễ (Latency $p95/p99$) dưới áp lực truy cập lớn. |
| **Môi trường thực thi** | Cần hệ thống Backend SUT thật (kèm Database thật như SQLite/PostgreSQL) đang hoạt động. | Tách biệt hoàn toàn: Consumer test chạy với Mock Server; Provider verify từ file hợp đồng JSON tĩnh. | Cần môi trường tương đương Production (Staging/Perf) và hệ thống sinh tải đa luồng quy mô lớn. |
| **Trọng tâm kiểm tra** | *"API tính toán giá tiền, trừ tồn kho, khóa tài khoản và lưu đơn hàng có đúng đặc tả SRS không?"* | *"Nếu Backend đổi tên trường `price` thành `unit_price`, ứng dụng Mobile có bị crash không?"* | *"Khi 5.000 người dùng cùng đặt hàng một lúc, thời gian phản hồi của `/api/checkout` là bao nhiêu ms?"* |
| **Khả năng của Karate** | **Sở trường cốt lõi** (hỗ trợ đầy đủ CRUD, Stateful workflow, Data-driven, Schema validation). | Không hỗ trợ quy trình CDCT/Broker bản địa như Pact (chỉ kiểm tra được schema từ phía người viết test). | Có module `karate-gatling` tái sử dụng feature làm kịch bản tải nhẹ, nhưng không thay thế hoàn toàn JMeter chuyên dụng ở tải cực lớn. |

##### 1.4. So sánh chi tiết Karate với Postman/Newman, REST Assured và Pact
Bên cạnh ma trận tổng quan ở Phần II, bảng dưới đây đi sâu vào so sánh **trực diện về khía cạnh lập trình, cú pháp và vận hành kỹ thuật** giữa Karate với 3 công cụ phổ biến nhất trong hệ sinh thái kiểm thử API (bao gồm cả **REST Assured** — đối thủ trực tiếp của Karate trên nền tảng Java):

| Tiêu chí kỹ thuật | Karate Framework | Postman & Newman CLI | REST Assured (Java) | Pact JS (CDCT) |
|---|---|---|---|---|
| **Mô hình & Ngôn ngữ** | Gherkin DSL bản địa (chạy trên JVM, nhúng JS/Java khi cần). | GUI kết hợp JavaScript Sandbox (Chai.js BDD). | Thư viện Java DSL thuần túy (Fluent API). | Code-first Unit Test (JavaScript / TypeScript / Java). |
| **Yêu cầu viết Glue Code / POJO** | **Không** (0 dòng glue code, thao tác JSON trực tiếp). | **Không** (nhưng phải viết script JS `pm.test()` cho từng assertion). | **Có** (phải viết class Java, cấu hình Jackson/Gson, Hamcrest matchers). | **Có** (viết code khởi tạo Mock Interaction & Verifier script). |
| **Xác thực JSON Schema & Array** | Cực ngắn gọn với `match each` và Fuzzy Matchers (`#number`, `#string`). | Phải khai báo JSON Schema Draft-07 dài dòng (30–50 dòng) kèm thư viện `ajv`/`tv4`. | Cần nạp file `json-schema.json` riêng hoặc chuỗi `.body("...", hasItems(...))` phức tạp. | Dùng Pact Matchers (`like()`, `eachLike()`, `integer()`) tập trung vào các trường Consumer cần. |
| **Truyền trạng thái (Token Chaining)** | Tự nhiên như biến cục bộ: `* def token = response.token` hoặc gọi `callonce`. | Phải ghi/đọc qua biến trung gian `pm.collectionVariables.set/get`. | Lưu biến Java `String token = res.path("token")` và truyền tay qua các hàm. | Không truyền trạng thái E2E; dùng `providerStates` để giả lập tiền điều kiện. |
| **Tái sử dụng mã (Reusability)** | Rất mạnh: tách file `.feature` độc lập và gọi qua `call read('...')` kèm tham số. | Hạn chế: khó gọi chéo request giữa các folder; thường phải nhân bản request hoặc viết `pm.sendRequest`. | Rất mạnh: kế thừa class, tách hàm Helper / BaseTest theo chuẩn OOP Java. | Tái sử dụng qua các hàm helper tạo interaction hoặc state handlers. |
| **Khả năng Quản lý Phiên bản (Git Diff)** | **Xuất sắc:** Tệp `.feature` là văn bản thuần, ngắn gọn, review Pull Request rất rõ ràng. | **Khó khăn:** File export `.json` của Collection dài hàng nghìn dòng kèm UUID, rất dễ xung đột khi merge Git. | **Tốt:** Tệp mã nguồn `.java` chuẩn, dễ quản lý trên Git. | **Tốt:** Mã test `.js` và file hợp đồng `.json` có cấu trúc rõ ràng. |
| **Cơ chế Chạy Song Song (Parallel)** | Hỗ trợ sẵn đa luồng cấp Scenario/Feature chỉ với `parallel(threads)`. | Không hỗ trợ song song trong 1 lần chạy Newman (phải tách nhiều job CI hoặc dùng công cụ ngoài). | Phụ thuộc cấu hình đa luồng phức tạp của JUnit 5 / TestNG / Maven Surefire. | Chạy nhanh ở mức unit test; verification tuần tự theo từng interaction. |
| **Báo cáo & Debug** | Tự động sinh HTML Report đính kèm trọn bộ **HTTP Wire Logs** (Request/Response) tại đúng bước lỗi. | Newman cần cài thêm plugin `htmlextra`; debug trên GUI dễ nhưng trên CLI khó hơn. | Mặc định chỉ có log text của Surefire; muốn đẹp phải tích hợp thêm Allure Report / ExtentReports. | Báo cáo log trên terminal hoặc đẩy kết quả xác minh lên giao diện Pact Broker. |

---

#### 4.3.2. Khái niệm và kiến thức nền tảng

##### 2.1. Cấu trúc một tệp kịch bản (`.feature`)
Một tệp kịch bản Karate có phần mở rộng `.feature` và được tổ chức thành các khối có phân cấp rõ ràng:
- **`Feature:`** Khai báo tên và mục tiêu tổng quát của nhóm chức năng đang kiểm thử (mỗi file có duy nhất một `Feature`). Có thể gắn nhãn (`@tags`) ngay phía trên để phân loại.
- **`Background:`** Chứa các bước khởi tạo tiền điều kiện chung (như khai báo `* url baseUrl`, nạp dữ liệu cấu hình hoặc lấy token dùng chung). Khối `Background` sẽ được Karate **tự động thực thi lại trước mỗi `Scenario`** (hoặc trước mỗi dòng `Examples` của `Scenario Outline`).
- **`Scenario:`** Một ca kiểm thử độc lập kiểm chứng một luồng hành vi cụ thể (ví dụ: lấy danh sách sản phẩm hoặc thực hiện chuỗi mua hàng 7 bước).
- **`Scenario Outline:` & `Examples:`** Khuôn mẫu cho kiểm thử hướng dữ liệu (Data-Driven Testing). Thay vì lặp lại mã Gherkin, kiểm thử viên dùng các biến giữ chỗ `<placeholder>` trong kịch bản và cung cấp bảng dữ liệu `Examples:` bên dưới. Karate sẽ tự động sinh và chạy một `Scenario` riêng biệt cho từng dòng dữ liệu trong bảng.

##### 2.2. Cú pháp cốt lõi (Core Keywords)
Karate kế thừa 5 từ khóa dẫn dắt của Gherkin (`Given`, `When`, `Then`, `And`, `*` — trong đó dấu `*` dùng cho các bước gán biến hoặc thiết lập trung gian mà không mang nặng tính thứ tự ngữ nghĩa) kết hợp với hệ từ khóa HTTP bản địa:

```cucumber
# 1. Thiết lập địa chỉ máy chủ và đường dẫn tài nguyên
Given url 'http://localhost:3000'
And path 'api', 'products', 1        # Tự động nối chuỗi URL an toàn: http://localhost:3000/api/products/1
And param category = 'phone'         # Gắn query parameter: ?category=phone
And header Authorization = 'Bearer ' + authToken

# 2. Khai báo biến và Payload gửi đi
* def newItem = { productId: 1, quantity: 2 }
And request newItem                  # Gắn body JSON cho request POST/PUT

# 3. Thực thi HTTP Method & Kiểm tra mã trạng thái
When method post                     # Kích hoạt gửi HTTP Request thật qua mạng
Then status 200                      # Khẳng định mã HTTP trả về là 200 OK

# 4. Truy xuất dữ liệu từ biến ngầm định 'response' và 'responseStatus'
* def createdId = response.id        # 'response' tự động chứa JSON body phản hồi đã parse
```

- **`url` và `path`:** Tách biệt địa chỉ gốc (`baseUrl`) và các phân đoạn đường dẫn. Việc truyền nhiều tham số vào `path 'api', 'products', productId` giúp Karate tự động xử lý dấu gạch chéo `/` và mã hóa URL (URL encoding), tránh lỗi nối chuỗi thủ công.
- **`def`:** Từ khóa khai báo biến đa năng của Karate, có thể lưu trữ chuỗi, số, đối tượng JSON nguyên bản, mảng, hoặc kết quả trả về từ hàm Java/JavaScript.
- **`response`, `responseStatus`, `responseHeaders`, `responseTime`:** Các biến toàn cục ngầm định được Karate tự động cập nhật ngay sau khi lệnh `When method ...` hoàn tất.

##### 2.3. Assertion và Schema Validation (`match`, `match each`, Fuzzy Matchers)
Trái tim của Karate là động cơ kiểm chứng **`match`**. Khác với `assert` thông thường chỉ trả về `true/false`, `match` thực hiện so khớp cấu trúc sâu (Deep Structural Comparison) trên toàn bộ cây JSON và chỉ ra chính xác đường dẫn thuộc tính nào bị lệch:

1. **Các toán tử `match` chủ đạo:**
   - `match response == { id: 1, name: 'iPhone' }`: So khớp tuyệt đối (cả khóa, giá trị và không được dư trường nào).
   - `match response != { error: 'Not Found' }`: So khớp phủ định.
   - `match response contains { id: 1 }`: So khớp tập con (Partial match) — chỉ kiểm tra các trường được liệt kê, cho phép response thực tế có thêm các trường khác.
   - `match response contains deep { items: [{ productId: 1 }] }`: So khớp tập con đệ quy sâu vào các object hoặc mảng lồng nhau nhiều cấp.
   - **`match each response contains { ... }`:** Tự động lặp qua **từng phần tử** trong một mảng JSON và kiểm chứng mọi phần tử đều thỏa mãn cấu trúc quy định. Nếu phần tử thứ 15 trong mảng 100 phần tử bị sai kiểu dữ liệu, Karate sẽ chỉ rõ lỗi tại `response[14]`.

2. **Hệ thống Fuzzy Matchers (Kiểm chứng lược đồ & dữ liệu động):**
   Khi kiểm thử API thực tế, nhiều trường dữ liệu được sinh động (ID tự tăng, JWT token, thời gian tạo). Karate cung cấp các ký hiệu tiền tố `#` để xác thực kiểu và ràng buộc mà không cần biết trước giá trị cố định:

   | Fuzzy Matcher | Ý nghĩa kiểm chứng | Ví dụ áp dụng trên EShop SUT |
   |---|---|---|
   | `'#number'` | Bắt buộc tồn tại và có kiểu số (Integer hoặc Float). | `{ id: '#number', price: '#number' }` |
   | `'#string'` | Bắt buộc tồn tại và có kiểu chuỗi ký tự. | `{ name: '#string', token: '#string' }` |
   | `'#boolean'` | Bắt buộc là giá trị logic `true` hoặc `false`. | `{ success: '#boolean' }` |
   | `'#array'` hoặc `'#[]'` | Bắt buộc là một mảng JSON (`#[5]` là mảng đúng 5 phần tử). | `match response == '#[]'` |
   | `'#object'` | Bắt buộc là một đối tượng JSON `{ ... }`. | `{ user: '#object' }` |
   | `'#notnull'` / `'#null'` | Trường bắt buộc có mặt và khác `null` (hoặc phải bằng `null`). | `{ created_at: '#notnull' }` |
   | `'#present'` / `'#notpresent'` | Kiểm tra khóa có tồn tại (hoặc tuyệt đối không được xuất hiện, ví dụ trường `password`). | `{ password: '#notpresent' }` |
   | `'#regex <biểu_thức>'` | Chuỗi phải khớp với biểu thức chính quy. | `{ email: '#regex .+@.+\\..+' }` |
   | `'#? <biểu_thức_JS>'` | Kiểm chứng điều kiện tự định nghĩa bằng biến tự thân `_`. | `{ price: '#? _ > 0' }` (giá phải là số dương) |
   | **`'##<type>'` (Hai dấu `#`)** | **Optional Matcher:** Trường có thể không tồn tại, bằng `null`, HOẶC nếu có mặt thì phải đúng kiểu `<type>`. | `{ discount_code: '##string' }` |

##### 2.4. Cơ chế Tái sử dụng (`call`, `callonce`, `read()`, tách Feature dùng chung)
Để tuân thủ nguyên lý **DRY (Don't Repeat Yourself)**, Karate cho phép đóng gói các thao tác lặp đi lặp lại (như đăng nhập lấy token, khởi tạo tài khoản tạm) thành các tệp `.feature` dùng chung (được gắn nhãn `@ignore` để Test Runner không chạy chúng như một bài test độc lập) và gọi lại thông qua hàm **`read()`**:

- **`call read('classpath:...')`:** Thực thi tệp feature được gọi **mỗi lần bước đó chạy** (hoặc chạy lại cho từng `Scenario` nếu đặt trong `Background`). Phù hợp khi mỗi kịch bản cần tạo một bộ dữ liệu hoàn toàn mới.
- **`callonce read('classpath:...')`:** Chỉ thực thi tệp feature được gọi **đúng một lần duy nhất** ở kịch bản đầu tiên, sau đó Karate tự động lưu kết quả vào bộ nhớ đệm (cache) và tái sử dụng lại cho tất cả các `Scenario` tiếp theo trong cùng tệp feature. Kỹ thuật này giúp giảm hàng chục lệnh gọi HTTP `POST /api/login` dư thừa và tăng tốc độ bộ test lên nhiều lần.

*Minh họa thực tế từ bộ helper của dự án tại [`tests/ai-agent/skills/api-test-design/assets/karate/helpers/`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/ai-agent/skills/api-test-design/assets/karate/helpers) và [`coupon.feature`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/ai-agent/executions/run-01-fr09-coupon/features/coupon.feature#L3-L9):*

```cucumber
# --- File 1: helpers/login.feature (Feature dùng chung, gắn @ignore) ---
@ignore
Feature: Đăng nhập lấy token dùng chung
  Scenario: Thực hiện đăng nhập với tham số truyền vào
    Given url baseUrl
    And path 'api', 'login'
    And request { email: '#(email)', password: '#(password)' }
    When method post
    Then status 200
    * def token = response.token

# --- File 2: Kịch bản chính gọi lại helper qua 'callonce' và 'call' ---
Feature: Kiểm thử nghiệp vụ Mã giảm giá (FR-09)
  Background:
    * url baseUrl
    # Đăng nhập 1 lần duy nhất cho cả file feature nhờ 'callonce', truyền tham số JSON
    * def userAuth = callonce read('classpath:helpers/login.feature') { email: 'test@eshop.com', password: 'Test1234!' }
    * def userToken = userAuth.token

  Scenario: Kiểm tra giới hạn lượt dùng mã VIP100 cho người dùng mới
    # Tạo tài khoản mới tinh riêng cho kịch bản này bằng 'call'
    * def newUser = call read('classpath:helpers/create-user.feature')
    Given path 'api', 'apply-coupon'
    And header Authorization = 'Bearer ' + newUser.token
    And request { code: 'VIP100', total_amount: 500000, user_id: '#(newUser.id)' }
    When method post
    Then status 200
```

##### 2.5. Cấu hình và quản lý đa môi trường (`karate-config.js` & Biến môi trường)
Khi khởi động, Karate tự động tìm và thực thi tệp **`karate-config.js`** đặt tại gốc `classpath` (`src/test/java/karate-config.js`). Hàm JavaScript `fn()` trong tệp này trả về một đối tượng JSON; mọi khóa (key) trong đối tượng đó sẽ trở thành **biến toàn cục** có sẵn cho toàn bộ các tệp `.feature`.

*Mã nguồn [`tests/karate/src/test/java/karate-config.js`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/karate/src/test/java/karate-config.js) trong dự án EShop:*
```javascript
function fn() {
  var env = karate.env; // Đọc từ tham số dòng lệnh -Dkarate.env=...
  karate.log('karate.env system property was:', env);
  if (!env) {
    env = 'dev';
  }
  // Cho phép ghi đè linh hoạt baseUrl qua -DbaseUrl=... trên CI/CD
  var baseUrl = karate.properties['baseUrl'] || 'http://localhost:3000';
  var config = {
    env: env,
    baseUrl: baseUrl
  };
  // Thiết lập timeout mạng toàn cục (5 giây) tránh treo pipeline khi server lỗi
  karate.configure('connectTimeout', 5000);
  karate.configure('readTimeout', 5000);
  return config;
}
```
Nhờ cơ chế này, cùng một bộ mã kiểm thử có thể chạy trên máy cá nhân (`http://localhost:3000`) hoặc chuyển sang môi trường Staging/Docker trên CI chỉ bằng tham số dòng lệnh `mvn test -Dkarate.env=staging -DbaseUrl=http://staging.eshop.local:3000` mà không cần sửa bất kỳ tệp `.feature` nào.

##### 2.6. Kiểm thử hướng dữ liệu (Data-Driven Testing)
Karate hỗ trợ hai cấp độ nạp dữ liệu cho `Scenario Outline`:
1. **Bảng `Examples:` trực tiếp (Inline Table):** Khai báo các cột dữ liệu ngay bên dưới kịch bản (như trong kịch bản K2). Đặc biệt, Karate hỗ trợ cú pháp ép kiểu tự động hoặc nhúng trực tiếp đối tượng JSON vào ô dữ liệu (ví dụ cột `expectedMatch` chứa `{ price: '#number' }`).
2. **Đọc dữ liệu động từ tệp JSON hoặc CSV bên ngoài (`Dynamic Examples`):** Khi tập dữ liệu lên tới hàng chục hoặc hàng trăm bản ghi, Karate cho phép truyền trực tiếp hàm `read('classpath:data/products.csv')` hoặc một mảng JSON vào bảng `Examples`:
   ```cucumber
   Scenario Outline: Kiểm thử sản phẩm từ nguồn dữ liệu CSV ngoài: <testCase>
     Given path 'api', 'products', productId
     When method get
     Then status expectedStatus

     # Karate tự động đọc từng dòng trong CSV và ánh xạ tên cột thành biến trong Scenario
     Examples:
       | read('classpath:eshop/data/product_cases.csv') |
   ```

---

#### 4.3.3. Luồng và cách thức hoạt động

##### 3.1. Vòng đời một lần chạy kiểm thử (Execution Lifecycle)
Một chu kỳ thực thi của Karate diễn ra qua 5 giai đoạn tuần tự trên JVM:
1. **Khởi tạo từ JUnit Runner (`EshopTest.java`):** Maven Surefire kích hoạt phương thức `@Karate.Test`. Karate quét classpath để lập danh sách các tệp `.feature` và lọc theo biểu thức `@tags` (nếu có).
2. **Nạp cấu hình toàn cục (`karate-config.js`):** Khởi tạo `ScenarioEngine`, đọc biến hệ thống `karate.env`, chạy `karate-config.js` để nạp `baseUrl` và các thiết lập `connectTimeout`/`readTimeout`.
3. **Phân tích cú pháp Gherkin (Gherkin AST Parsing):** Bộ parser nội tại của Karate đọc tệp `.feature`, tách khối `Background`, nhân bản các dòng trong `Scenario Outline` thành từng đơn vị thực thi (`ScenarioExecutionUnit`) độc lập.
4. **Thông dịch và Thực thi từng Step (Step Execution):** Với mỗi `Scenario`, Karate chạy lại `Background`, sau đó thông dịch từng dòng lệnh Gherkin: dựng HTTP Request, gửi qua mạng tới SUT EShop, nhận HTTP Response, parse sang cấu trúc JSON nội tại và chạy bộ kiểm chứng `match`.
5. **Tổng hợp kết quả & Sinh báo cáo (Report Generation):** Thu thập toàn bộ trạng thái Pass/Fail, thời gian phản hồi và HTTP Wire Logs của từng step để kết xuất ra bộ báo cáo HTML (`karate-summary.html`), JUnit XML và console summary.

##### 3.2. Cách Karate gọi HTTP và xử lý Response
Khi gặp từ khóa `When method <get|post|put|delete>`, Karate thực hiện quy trình xử lý giao thức HTTP tự động ở tầng dưới:
- **Đóng gói Request (Request Building):** Kết hợp `url` + `path` + `param`, tự động suy luận và gắn header `Content-Type: application/json; charset=UTF-8` khi phát hiện payload trong từ khóa `request` là đối tượng JSON, đồng thời đính kèm các custom headers (như `Authorization: Bearer ...`).
- **Giao tiếp mạng & Ghi nhật ký (Wire Logging):** Thực hiện lời gọi qua Apache HttpClient kết nối tới `localhost:3000`. Toàn bộ dữ liệu thô gửi đi và nhận về đều được bộ logger (`logback-test.xml`) ghi nhận chi tiết.
- **Bóc tách Response (Auto-Parsing):** Khi SUT phản hồi, Karate tự động bóc tách 3 phần:
  1. **Mã trạng thái (Status Code):** Lưu vào biến số nguyên `responseStatus` để từ khóa `Then status 200` đối chiếu trực tiếp.
  2. **Tiêu đề phản hồi (Headers):** Lưu vào cấu trúc map `responseHeaders` (có thể kiểm tra qua `match header Content-Type contains 'application/json'`).
  3. **Thân phản hồi (Body):** Tự động parse chuỗi JSON thành cây đối tượng Map/List trong bộ nhớ và gán vào biến `response` (nếu body không phải JSON hợp lệ, Karate giữ nguyên dạng chuỗi để tránh văng ngoại lệ crash luồng).

##### 3.3. Chia sẻ trạng thái giữa các Step và giữa các Scenario (Phạm vi biến & Truyền Token)
Việc hiểu rõ **phạm vi biến (Variable Scope)** là chìa khóa để thiết kế kịch bản Karate không bị xung đột dữ liệu:
- **Giữa các Step trong cùng một Scenario (Shared Scenario Context):** Tất cả các step trong một `Scenario` (bao gồm cả các step kế thừa từ `Background`) chia sẻ chung một không gian bộ nhớ. Biến `* def authToken = response.token` được tạo ra ở Bước 2 (Đăng nhập) sẽ tồn tại xuyên suốt và có thể dùng ngay ở Bước 4 (Thêm giỏ hàng), Bước 6 (Checkout) và Bước 7 (Xem đơn hàng). Mặt khác, biến ngầm định `response` sẽ được **ghi đè mới** sau mỗi lệnh `When method ...`.
- **Giữa các Scenario khác nhau (Strict Scenario Isolation):** Theo thiết kế chuẩn, mỗi `Scenario` chạy trong một ngữ cảnh hoàn toàn cô lập — biến sinh ra ở `Scenario 1` **không tồn tại** ở `Scenario 2`. Điều này giúp các ca kiểm thử không làm bẩn trạng thái của nhau và sẵn sàng chạy độc lập hoặc chạy song song.
- **Khi cần chia sẻ dữ liệu xuyên Scenario (ví dụ Token xác thực):** Thay vì dùng biến tĩnh gây rủi ro phụ thuộc thứ tự chạy, Karate cung cấp cơ chế chuẩn là đặt `* def auth = callonce read('classpath:helpers/login.feature')` trong khối `Background`. Kết quả trả về từ `callonce` được Karate đóng băng (deep-clone/cache) ở cấp Feature và cấp phát an toàn cho mọi `Scenario`.

##### 3.4. Chạy song song (Parallel Execution) và Cơ chế báo cáo
- **Cơ chế chạy song song:** Khác với nhiều công cụ phải chạy tuần tự từng file, Karate được thiết kế Thread-safe ngay từ đầu. Bằng cách gọi `Runner.path("classpath:eshop").parallel(5)` (hoặc cấu hình số thread trong `@Karate.Test`), Karate sẽ phân phối các `Scenario` (kể cả từng dòng trong `Scenario Outline`) vào một Thread Pool để gửi request đồng thời và tự động đồng bộ hóa kết quả về một báo cáo duy nhất.
  *(Lưu ý thực tế với SUT EShop: Do backend EShop sử dụng cơ sở dữ liệu tệp đơn **SQLite** vốn chỉ hỗ trợ một tiến trình ghi tại một thời điểm, việc chạy các kịch bản có ghi dữ liệu với độ song song quá cao có thể gây tranh chấp khóa `SQLITE_BUSY`. Do đó trong `EshopTest.java`, nhóm cấu hình chạy tuần tự mặc định để đảm bảo tính ổn định tuyệt đối cho SQLite, đồng thời dùng email động theo timestamp để cô lập trạng thái).*
- **Cơ chế báo cáo đa định dạng:** Sau mỗi lần chạy, thư mục `target/karate-reports/` tự động sinh ra:
  - **`karate-summary.html`:** Bảng điều khiển tổng hợp toàn bộ các Feature, số lượng Scenario Passed/Failed, thời gian thực thi.
  - **`eshop.<feature-name>.html`:** Trang chi tiết từng kịch bản, cho phép mở rộng từng step để xem trọn bộ HTTP Request/Response Wire Logs và vị trí dòng lệnh bị lỗi.
  - **`karate-timeline.html`:** Biểu đồ trục thời gian trực quan hóa thứ tự và luồng (thread) thực thi của từng kịch bản.

##### 3.5. Sơ đồ luồng hoạt động minh họa
Sơ đồ dưới đây minh họa toàn bộ kiến trúc và luồng thực thi một ca kiểm thử của Karate Framework khi tương tác với hệ thống SUT EShop:

```mermaid
flowchart TD
    subgraph Build_Trigger [" 1. Khởi tạo & Cấu hình (Maven / JUnit 5) "]
        A["Lệnh CLI: mvn clean test\n(hoặc GitHub Actions CI)"] --> B["JUnit 5 Runner: EshopTest.java\n(@Karate.Test relativeTo)"]
        B --> C["Nạp karate-config.js\n(env='dev', baseUrl='http://localhost:3000', timeout=5000ms)"]
    end

    subgraph Karate_Engine [" 2. Karate Execution Engine (JVM) "]
        C --> D["Gherkin Parser đọc *.feature\n(products.feature, auth-cart-checkout.feature)"]
        D --> E["Khởi tạo Scenario Context cô lập\n& Thực thi khối Background (* url baseUrl)"]
        E --> F["Dựng HTTP Request\n(path, param, header Authorization, JSON request body)"]
        F --> G["Native Apache HttpClient"]
    end

    subgraph SUT_Backend [" 3. Hệ thống SUT EShop "]
        G -- "HTTP Request (GET/POST :3000)" --> H["Node.js / Express Server\n(backend/server.js)"]
        H <--> I[("SQLite Database\n(eshop.db)")]
        H -- "HTTP Response (Status, Headers, JSON Body)" --> G
    end

    subgraph Assertion_Report [" 4. Kiểm chứng & Kết xuất Báo cáo "]
        G --> J["Auto-Parse vào biến ngầm định:\nresponseStatus, responseHeaders, response (JSON)"]
        J --> K{"Assertion & Schema Engine\n(status, match, match each, #number, #string)"}
        K -- "Khớp 100% đặc tả" --> L["✅ Step PASSED\n(Lưu biến * def token để truyền sang Step sau)"]
        K -- "Lệch kiểu / Sai Status (VD: K2 Bug 1 & 2)" --> M["❌ Step FAILED\n(Ghi nhận Expected vs Actual & HTTP Wire Log)"]
        L --> N["Tổng hợp kết quả: target/karate-reports/\n(karate-summary.html, timeline, JUnit XML)"]
        M --> N
    end

    style L fill:#ddffdd,stroke:#00aa00,stroke-width:2px
    style M fill:#ffdddd,stroke:#ff0000,stroke-width:2px
```

---

#### 4.3.4. Tích hợp vào dự án & CI/CD Pipeline

##### 4.1. Cách tích hợp chung (Maven/Gradle, JUnit Runner & Cấu trúc khuyến nghị)
Trong các dự án phần mềm tiêu chuẩn, Karate được tích hợp thông qua trình quản lý gói **Maven** (`pom.xml`) hoặc **Gradle** (`build.gradle`) với một dependency cốt lõi duy nhất là `com.intuit.karate:karate-junit5`.
- **Triết lý tổ chức thư mục của Karate:** Khác với chuẩn Maven truyền thống thường tách riêng mã `.java` tại `src/test/java` và tài nguyên tại `src/test/resources`, tài liệu chính thức của Karate khuyến nghị **đặt các tệp kịch bản `.feature` nằm chung thư mục với class JUnit Runner (`.java`)** trong `src/test/java`. Cách tổ chức theo miền nghiệp vụ (package-by-feature) này giúp lập trình viên dễ dàng định vị kịch bản và sử dụng phương thức `Karate.run().relativeTo(getClass())` để tự động quét các tệp kiểm thử cùng cấp.

##### 4.2. Thiết lập cụ thể cho dự án SUT EShop
Mã nguồn kiểm thử Karate của nhóm được đặt độc lập tại thư mục [`tests/karate/`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/karate):

1. **Yêu cầu môi trường (Prerequisites):**
   - **JDK:** OpenJDK 17 LTS trở lên (`java -version`).
   - **Build Tool:** Apache Maven 3.8+ (`mvn -version`).
   - **Runtime cho SUT:** Node.js 18+/20+ và npm để khởi chạy máy chủ `backend/server.js`.

2. **Cấu trúc thư mục `SUT-EShop/tests/karate/`:**
   ```text
   tests/karate/
   ├── pom.xml                                    # Cấu hình Maven, Karate JUnit 5 v1.4.1 & <testResources>
   ├── README.md                                  # Hướng dẫn nhanh thực thi và bàn giao
   └── src/test/java/
       ├── karate-config.js                       # Cấu hình môi trường toàn cục (baseUrl, timeout 5000ms)
       ├── logback-test.xml                       # Cấu hình logger xuất HTTP Wire Logs chi tiết
       └── eshop/
           ├── EshopTest.java                     # JUnit 5 Auto-Discovery Runner
           ├── products.feature                   # Kịch bản K1 (Smoke/Schema) & K2 (Data-Driven/Bắt 2 Bug)
           ├── auth-cart-checkout.feature         # Kịch bản K3 (Stateful E2E Shopping Workflow & Security)
           └── generated/                         # Thư mục tích hợp nhận các file .feature do AI Agent sinh ra
   ```

3. **Cấu hình `pom.xml` và Discovery Runner (`EshopTest.java`):**
   - Trong [`tests/karate/pom.xml`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/karate/pom.xml), thẻ `<testResources>` được cấu hình để chỉ định Maven đóng gói mọi tệp không phải `.java` (bao gồm `.feature`, `.js`, `.xml`, `.csv`) nằm trong `src/test/java` vào `test-classes` khi build.
   - Tệp [`EshopTest.java`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/karate/src/test/java/eshop/EshopTest.java) sử dụng cơ chế quét đệ quy tự động:
     ```java
     package eshop;
     import com.intuit.karate.junit5.Karate;

     class EshopTest {
         @Karate.Test
         Karate testAll() {
             return Karate.run().relativeTo(getClass());
         }
     }
     ```
     Thiết kế này cho phép runner tự động phát hiện và thực thi cả các kịch bản chính (`K1`, `K2`, `K3`) lẫn các kịch bản do AI Agent sinh ra trong thư mục con `eshop/generated/` mà không cần chỉnh sửa mã Java.

4. **Khởi động Backend SUT trước khi kiểm thử:**
   ```bash
   # Khởi động riêng Backend EShop trên cổng 3000 (hoặc dùng ./run_servers.sh ở thư mục gốc)
   cd backend && node server.js
   ```

##### 4.3. Cách thức thực thi bằng lệnh Maven
Đứng tại thư mục `tests/karate/`, kiểm thử viên có thể điều khiển phạm vi chạy linh hoạt qua tham số `-Dkarate.options`:
```bash
# 1. Chạy toàn bộ bộ kiểm thử (K1, K2, K3 và các feature trong thư mục con)
mvn clean test

# 2. Chạy riêng từng tệp Feature đơn lẻ
mvn test -Dkarate.options="classpath:eshop/products.feature"
mvn test -Dkarate.options="classpath:eshop/auth-cart-checkout.feature"

# 3. Chạy lọc theo nhãn phân loại (@tags)
mvn test -Dkarate.options="--tags @k1"            # Chỉ chạy Smoke Test K1
mvn test -Dkarate.options="--tags @k2"            # Chỉ chạy Data-Driven K2
mvn test -Dkarate.options="--tags @k3"            # Chỉ chạy E2E Workflow & Security K3
mvn test -Dkarate.options="--tags @smoke"         # Chạy toàn bộ các ca gắn nhãn @smoke (K1 + K3)
mvn test -Dkarate.options="--tags ~@negative"     # Chạy tất cả ngoại trừ các ca gắn nhãn @negative
```

##### 4.4. Tích hợp CI/CD Pipeline (`karate-ci.yml`) & Xử lý các lỗi Setup thường gặp
1. **Tự động hóa trên GitHub Actions ([`.github/workflows/karate-ci.yml`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/.github/workflows/karate-ci.yml)):**
   Nhóm đã triển khai hoàn chỉnh pipeline CI tự động kích hoạt khi có `push`/`pull_request` tác động tới `backend/**`, `tests/karate/**`, `specs/**` hoặc kích hoạt thủ công (`workflow_dispatch` kèm tham số lọc `karate_options`). Quy trình gồm 4 mắt xích kỹ thuật:
   - **Thiết lập môi trường kép (Dual-runtime & Cache):** Cài đặt song song **Node.js 20.x** (chạy SUT) và **Java 17 Temurin** (chạy Karate Maven), đồng thời bật cache cho `~/.m2` và `npm` giúp rút ngắn thời gian chuẩn bị xuống dưới 30 giây.
   - **Khởi chạy SUT ngầm & Readiness Healthcheck Polling:** Khởi động `npm start > ../backend.log 2>&1 &`, sau đó dùng vòng lặp thăm dò thay vì `sleep` cứng để triệt tiêu lỗi *Race Condition*:
     ```bash
     timeout 30 bash -c 'until curl -s -f http://localhost:3000/api/products > /dev/null; do
       echo "Waiting for backend..."
       sleep 1
     done'
     ```
   - **Thực thi Karate:** Gọi `mvn clean test` ngay khi cổng `3000` phản hồi ổn định.
   - **Bảo toàn bằng chứng với `if: always()`:** Ngay cả khi kịch bản K2 bắt được lỗi thật của SUT khiến Maven trả mã thoát khác 0, pipeline vẫn luôn xuất bảng tổng kết lên **GitHub Job Summary** và tải lên 2 gói Artifacts lưu trữ 14 ngày: `karate-test-reports` (chứa toàn bộ HTML reports) và `backend-server-logs` (`backend.log`).

2. **Các lỗi Setup thường gặp và cách xử lý:**
   - **Lỗi `not found: *.feature` khi chạy `mvn test`:** Do thiếu khai báo `<testResources>` trong `pom.xml` nên Maven chỉ biên dịch file `.java` mà bỏ qua file `.feature`. *Khắc phục:* Bổ sung khối `<testResources>` trỏ vào `src/test/java` (loại trừ `**/*.java`).
   - **Lỗi `ReferenceError: "baseUrl" is not defined`:** Do đặt tệp `karate-config.js` sai vị trí (ví dụ đặt bên trong package `eshop/` thay vì đặt ở gốc `src/test/java/`). *Khắc phục:* Đảm bảo `karate-config.js` nằm trực tiếp dưới `src/test/java/` để nằm ở root của test classpath.
   - **Lỗi `org.apache.http.conn.HttpHostConnectException: Connect to localhost:3000 failed: Connection refused`:** Do chưa bật máy chủ Node.js hoặc trên CI chưa đợi Express nạp xong SQLite. *Khắc phục:* Khởi động backend trước và áp dụng cơ chế Healthcheck Polling như trong `karate-ci.yml`.
   - **Lỗi xung đột cú pháp truyền tham số trên Windows PowerShell:** Trên Windows, dấu chấm hoặc dấu `@` trong `-Dkarate.options="--tags @k1"` bị PowerShell tách sai nếu không bọc chuỗi đúng cách. *Khắc phục:* Bọc toàn bộ tham số trong dấu nháy kép `mvn test "-Dkarate.options=--tags @k1"`.

---

#### 4.3.5. Thiết kế kịch bản kiểm thử cho EShop (K1, K2, K3)

##### 5.1. Phương pháp thiết kế & Bảng ma trận kịch bản tổng thể
Nhóm áp dụng phương pháp **Thiết kế kiểm thử dựa trên đặc tả (Specification-Driven Test Design)** kết hợp với các kỹ thuật kiểm thử hộp đen kinh điển: **Phân tích giá trị biên & Phân vùng tương đương** (trên ID sản phẩm), **Kiểm thử luồng chuyển trạng thái (Stateful Workflow)** (trên chu trình mua hàng) và **Kiểm thử tiêu cực về bảo mật (Security Negative Testing)**.

Bảng ma trận dưới đây tổng hợp toàn bộ các kịch bản kiểm thử cốt lõi đã triển khai trong [`products.feature`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/karate/src/test/java/eshop/products.feature) và [`auth-cart-checkout.feature`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/karate/src/test/java/eshop/auth-cart-checkout.feature):

| Mã ID | Endpoint API | Mục đích kiểm thử | Dữ liệu đầu vào (Input) | Kết quả mong đợi (Theo đặc tả SRS/OpenAPI) | Kỹ thuật Karate áp dụng |
|:---:|---|---|---|---|---|
| **K1** | `GET /api/products` | Smoke test danh mục sản phẩm & xác thực schema toàn bộ danh sách | Request GET không tham số | • HTTP `200 OK`<br>• Body là mảng JSON không rỗng<br>• **Mọi phần tử** đều có `id`, `price`, `category_id` (`#number`) và `name`, `description`, `imageUrl` (`#string`) | Array Matcher (`#[]`), `match each ... contains`, Native Fuzzy Matchers |
| **K2-01** | `GET /api/products/1` | Truy vấn chi tiết sản phẩm hợp lệ (Phân vùng ID lẻ tồn tại) | `productId = 1` (*iPhone 15 Pro Max*) | • HTTP `200 OK`<br>• Object sản phẩm có trường `price` đúng kiểu số (`#number`) | `Scenario Outline`, Schema Type Assertion (`{ price: '#number' }`) |
| **K2-02** | `GET /api/products/2` | Kiểm chứng tính nhất quán kiểu dữ liệu ở phân vùng ID chẵn | `productId = 2` (*Samsung S24 Ultra*) | • HTTP `200 OK`<br>• Trường `price` bắt buộc phải là kiểu số (`#number`) | `Scenario Outline`, Specification Assertion (Phát hiện **Bug 1**: `price` bị ép kiểu thành String) |
| **K2-03** | `GET /api/products/9999` | Kiểm thử biên / tiêu cực khi truy vấn ID sản phẩm không tồn tại | `productId = 9999` (Ngoài biên DB) | • HTTP `404 Not Found` theo đúng chuẩn ngữ nghĩa RESTful | `Scenario Outline`, Negative Status Assertion (Phát hiện **Bug 2**: Server trả `200 OK` + `{}`) |
| **K3-01** | Chuỗi 6 API:<br>`POST /api/register`<br>`POST /api/login`<br>`GET /api/products`<br>`POST /api/cart`<br>`GET /api/cart`<br>`POST /api/checkout`<br>`GET /api/orders/my-orders` | Kiểm thử luồng tích hợp End-to-End mua sắm có xác thực (Stateful Happy Path 7 bước) | • Email động theo `timestamp`<br>• `quantity = 1`, sản phẩm lấy động từ `response[0]`<br>• Header `Bearer <authToken>`<br>• Địa chỉ giao hàng chuẩn | • Đăng ký & Đăng nhập trả về `200 OK` kèm JWT `token`<br>• Thêm & xem giỏ hàng chứa đúng `productId` đã chọn<br>• Checkout sinh ra `orderId` (`#number`)<br>• Lịch sử đơn hàng ghi nhận đúng `orderId` với trạng thái `'pending'` | Dynamic Data Isolation (Java Interop `currentTimeMillis`), Token Chaining, Embedded Expressions `#(...)`, `contains deep` |
| **K3-02** | `GET /api/cart` | Kiểm thử bảo mật tiêu cực khi truy cập tài nguyên cần bảo vệ mà không gửi JWT Token | Request GET **không có** header `Authorization` | • HTTP `401 Unauthorized`<br>• Body trả về `{ error: 'Unauthorized' }` | Security Negative Testing |

##### 5.2. Nhóm đơn giản: Lấy danh sách, chi tiết sản phẩm & Validate Schema toàn bộ danh sách (`K1`)
Ở cấp độ cơ bản nhất, kịch bản **K1** trong [`products.feature`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/karate/src/test/java/eshop/products.feature#L7-L31) kiểm tra khả năng phản hồi của endpoint danh mục sản phẩm và cấu trúc dữ liệu trả về:

```cucumber
@products
Feature: EShop Product API

  Background:
    * url baseUrl

  @k1 @smoke
  Scenario: K1 - Get all products returns a valid array and schema
    # Step 1: Gọi endpoint GET /api/products
    Given path 'api', 'products'
    When method get

    # Step 2: Xác thực mã trạng thái HTTP 200 OK
    Then status 200

    # Step 3: Xác thực cấu trúc phản hồi là một mảng JSON không rỗng
    And match response == '#[]'
    And assert response.length > 0

    # Step 4: Xác thực schema cho toàn bộ danh sách sản phẩm bằng Native 'match each'
    And match each response contains
      """
      {
        "id": '#number',
        "name": '#string',
        "price": '#number',
        "description": '#string',
        "imageUrl": '#string',
        "category_id": '#number'
      }
      """
```
- **Điểm nhấn kỹ thuật:** Thay vì chỉ kiểm tra phần tử đầu tiên (`response[0]`) vốn rất dễ bỏ lọt dữ liệu hỏng ở các bản ghi phía sau, từ khóa `match each response contains` duyệt qua 100% sản phẩm trong danh sách và đối chiếu kiểu dữ liệu của cả 6 thuộc tính chỉ bằng một khối khai báo JSON trực quan. Tương tự, với truy vấn chi tiết một sản phẩm hợp lệ như `GET /api/products/1` (`K2-01`), Karate chỉ cần 4 dòng lệnh để xác nhận trạng thái `200` và kiểu dữ liệu chuẩn `{ price: '#number' }`.

##### 5.3. Nhóm Assertion theo đặc tả: Kiểu dữ liệu (`price` là `number`) & Mã trạng thái (`404` khi ID không tồn tại)
Một nguyên tắc sống còn được nhóm quán triệt khi thiết kế bộ kiểm thử là phân biệt rõ giữa **Characterization Test** (ghi nhận lại hành vi hiện có của hệ thống) và **Specification Test** (kiểm chứng hệ thống dựa trên đặc tả chuẩn):
- **Ràng buộc kiểu dữ liệu theo đặc tả (`price: '#number'`):** Theo tài liệu đặc tả OpenAPI (`specs/eshop.openapi.yaml`) và SRS của EShop, trường `price` của mọi sản phẩm bắt buộc phải là kiểu số (`number`) để phục vụ các phép tính nhân số lượng, cộng tổng giỏ hàng và trừ chiết khấu. Do đó, kịch bản đặt chốt chặn cứng `{ price: '#number' }`.
- **Ràng buộc mã trạng thái RESTful (`404 Not Found`):** Theo chuẩn thiết kế RESTful API và đặc tả endpoint `GET /api/products/{id}`, khi client truy vấn một định danh không tồn tại trong cơ sở dữ liệu (như `id = 9999`), server bắt buộc phải phản hồi mã lỗi **`404 Not Found`** để thông báo tài nguyên không tồn tại.
- **Triết lý "Không nắn test theo lỗi của hệ thống":** Dù biết trước SUT EShop đang có khiếm khuyết ở `id = 2` và `id = 9999`, nhóm tuyệt đối không sửa kỳ vọng của bài test thành `{ price: '#string' }` hay `status 200` chỉ để lấy báo cáo "xanh giả tạo". Việc giữ nguyên assertion theo đúng đặc tả giúp bộ test đóng vai trò là **bằng chứng phát hiện lỗi (Defect Evidence)** chính xác.

##### 5.4. Nhóm Data-Driven: `Scenario Outline` với nhiều phân vùng ID và bộ dữ liệu (`K2`)
Để kết hợp kiểm tra cả trường hợp hợp lệ (Happy Path) lẫn các trường hợp biên/lỗi trên cùng một endpoint `GET /api/products/{id}` mà không phải lặp lại mã nguồn, kịch bản **K2** ([`products.feature`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/karate/src/test/java/eshop/products.feature#L33-L44)) sử dụng `Scenario Outline`:

```cucumber
  @k2 @data-driven
  Scenario Outline: K2 - Query product by ID adheres to specification & catches SUT defects: <testCase>
    Given path 'api', 'products', <productId>
    When method get
    Then status <expectedStatus>
    And match response contains <expectedMatch>

    Examples:
      | productId | expectedStatus | expectedMatch        | testCase                                                                        |
      | 1         | 200            | { price: '#number' } | Valid ID 1 - iPhone 15 Pro Max (Spec: 200 OK & Price is Number -> PASS)         |
      | 2         | 200            | { price: '#number' } | Valid ID 2 - Samsung S24 Ultra (Spec: Price is Number -> CATCH BUG: String)     |
      | 9999      | 404            | {}                   | Non-existent ID (Spec: 404 Not Found -> CATCH BUG: Returns 200 + Empty Object) |
```
- **Cơ chế tham số hóa biểu thức JSON:** Trong bảng `Examples`, cột `<expectedMatch>` không chỉ truyền chuỗi hay số đơn thuần mà truyền trực tiếp một **biểu thức đối tượng JSON chứa Fuzzy Matcher** (`{ price: '#number' }` hoặc `{}`). Karate tự động biên dịch biểu thức đó vào câu lệnh `And match response contains <expectedMatch>`, giúp một khuôn mẫu duy nhất kiểm chứng được nhiều điều kiện schema khác nhau.

##### 5.5. Nhóm phức tạp (Workflow có xác thực): Đăng ký $\rightarrow$ Đăng nhập $\rightarrow$ Lấy Token $\rightarrow$ Thêm giỏ hàng $\rightarrow$ Checkout (`K3`)
Kịch bản **K3** trong [`auth-cart-checkout.feature`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/karate/src/test/java/eshop/auth-cart-checkout.feature) đại diện cho bài toán kiểm thử tích hợp luồng nghiệp vụ phức tạp có duy trì trạng thái (Stateful End-to-End API Workflow):

- **Giải quyết bài toán cô lập dữ liệu & cơ chế khóa tài khoản của SUT:**
  Trong `backend/server.js` (dòng 60–65), hệ thống EShop có ràng buộc `UNIQUE(email)` trong bảng `users` và cơ chế bảo mật khóa tài khoản 3 phút nếu đăng nhập sai quá 2 lần (`login_attempts >= 3`). Ngoài ra, bảng `cart` trong DB được gắn với `user_id`. Nếu bộ test dùng một tài khoản cố định (như `test@eshop.com`), các lần chạy sau sẽ bị chồng chéo giỏ hàng cũ hoặc dính khóa tài khoản. Kịch bản K3 giải quyết triệt để bằng cách gọi trực tiếp hàm Java `java.lang.System.currentTimeMillis()` ở Bước 1 để sinh một định danh người dùng duy nhất (`karate_k3_<timestamp>@eshop.com`) cho mỗi lần chạy.

- **Mã nguồn kịch bản K3 (7 bước liên hoàn + Ca kiểm thử bảo mật 401):**
  ```cucumber
  @workflow
  Feature: EShop Authenticated Shopping & Checkout Workflow (K3)

    Background:
      * url baseUrl

    @k3 @e2e @smoke
    Scenario: K3 - Complete End-to-End Shopping Workflow (Register -> Login -> Add to Cart -> Checkout -> Verify Order)
      # Step 1: Tạo tài khoản động theo timestamp để đảm bảo tính độc lập
      * def timestamp = java.lang.System.currentTimeMillis()
      * def testEmail = 'karate_k3_' + timestamp + '@eshop.com'
      * def testPassword = 'Password123!'
      * def testName = 'Karate Tester ' + timestamp
      * def registerPayload = { name: '#(testName)', email: '#(testEmail)', password: '#(testPassword)' }

      Given path 'api', 'register'
      And request registerPayload
      When method post
      Then status 200
      And match response.message == 'User registered successfully'
      And match response.id == '#number'

      # Step 2: Đăng nhập lấy JWT Auth Token (Token Chaining)
      * def loginPayload = { email: '#(testEmail)', password: '#(testPassword)' }
      Given path 'api', 'login'
      And request loginPayload
      When method post
      Then status 200
      And match response.message == 'Login successful'
      And match response.token == '#string'
      * def authToken = response.token

      # Step 3: Lấy danh mục sản phẩm và chọn sản phẩm đầu tiên
      Given path 'api', 'products'
      When method get
      Then status 200
      And match response == '#[]'
      And assert response.length > 0
      * def selectedProduct = response[0]
      * def selectedProductId = selectedProduct.id
      * def selectedProductName = selectedProduct.name
      * def selectedProductPrice = selectedProduct.price

      # Step 4: Thêm sản phẩm vào giỏ hàng với Bearer Token
      * def cartItem = { productId: '#(selectedProductId)', name: '#(selectedProductName)', price: '#(selectedProductPrice)', quantity: 1 }
      Given path 'api', 'cart'
      And header Authorization = 'Bearer ' + authToken
      And request cartItem
      When method post
      Then status 200
      And match response.message == 'Added to cart'

      # Step 5: Xác minh sản phẩm đã có trong giỏ hàng (Deep Subset Match)
      Given path 'api', 'cart'
      And header Authorization = 'Bearer ' + authToken
      When method get
      Then status 200
      And match response == '#[]'
      And match response contains deep { productId: '#(selectedProductId)', name: '#(selectedProductName)' }

      # Step 6: Thực hiện thanh toán (Checkout) đơn hàng
      * def shippingAddr = '227 Nguyen Van Cu, Ward 4, District 5, HCMC'
      * def checkoutPayload = { total_amount: '#(selectedProductPrice)', shipping_address: '#(shippingAddr)' }
      Given path 'api', 'checkout'
      And header Authorization = 'Bearer ' + authToken
      And request checkoutPayload
      When method post
      Then status 200
      And match response.message == 'Checkout successful'
      And match response.orderId == '#number'
      * def generatedOrderId = response.orderId

      # Step 7: Xác nhận đơn hàng hiển thị trong lịch sử My Orders
      Given path 'api', 'orders', 'my-orders'
      And header Authorization = 'Bearer ' + authToken
      When method get
      Then status 200
      And match response == '#[]'
      And assert response.length > 0
      And match response[0].id == generatedOrderId
      And match response[0].status == 'pending'
      And match response[0].shipping_address == shippingAddr

    @k3 @security @negative
    Scenario: K3 - Security Negative Test: Accessing protected cart without token must return 401 Unauthorized
      Given path 'api', 'cart'
      When method get
      Then status 401
      And match response.error == 'Unauthorized'
  ```
  Chuỗi dữ liệu chảy liền mạch qua 7 bước: `testEmail` (Bước 1) $\rightarrow$ `authToken` (Bước 2) $\rightarrow$ `selectedProductId` & `selectedProductPrice` (Bước 3) $\rightarrow$ `POST /api/cart` (Bước 4) $\rightarrow$ `GET /api/cart` (Bước 5) $\rightarrow$ `generatedOrderId` (Bước 6) $\rightarrow$ đối soát trực tiếp với `GET /api/orders/my-orders` (Bước 7). Nhờ biểu thức nhúng `#(variable)` của Karate, việc lắp ghép dữ liệu động vào payload JSON diễn ra tự nhiên mà không cần phép nối chuỗi phức tạp.

##### 5.6. Nhóm bài toán Karate không làm tốt hoặc không làm được (Giới hạn & Hướng xử lý)
Mặc dù rất mạnh trong kiểm thử chức năng và tích hợp API, Karate **không phải là công cụ vạn năng (Silver Bullet)**. Dưới đây là 3 nhóm bài toán Karate không phù hợp hoặc không giải quyết được, kèm nguyên nhân kỹ thuật và phương án chuyển giao công cụ trong dự án EShop:

| Nhóm bài toán | Vì sao Karate không làm tốt / không làm được? | Hướng xử lý & Công cụ thay thế trong dự án |
|---|---|---|
| **1. Kiểm thử Hợp đồng Hướng Consumer (Consumer-Driven Contract Testing — CDCT)** | • Karate kiểm thử theo góc nhìn của người viết kịch bản lên một máy chủ SUT đang chạy thật.<br>• Karate **không có cơ chế sinh file hợp đồng từ phía code Consumer** (như `EShopMobile`), không có Mock Server ghi nhận interaction của client, và không có hệ sinh thái **Broker / `can-i-deploy`** để theo dõi ma trận phiên bản giữa nhiều microservices độc lập. | **Chuyển giao cho Pact JS (Mục 4.4):** Sử dụng Pact để `EShopMobile` tự sinh hợp đồng `EShopMobile-EShopBackend.json` (C1), xác minh độc lập trên Backend (C2) và làm cổng chặn Breaking Change tự động (C3). |
| **2. Kiểm thử Hiệu năng & Chịu tải Quy mô lớn (High-Load Performance & Stress Testing)** | • Bản thân Karate Core được tối ưu cho kiểm chứng logic và schema chi tiết; mỗi virtual user khởi tạo một ngữ cảnh GraalJS/ScenarioEngine tương đối tốn bộ nhớ nếu nhân lên hàng chục nghìn luồng.<br>• Dù có cầu nối `karate-gatling`, việc cấu hình kịch bản tải phân tán (Distributed Load), giám sát tài nguyên hệ thống, điều chỉnh Thread Group/Ramp-up phức tạp vẫn kém linh hoạt hơn công cụ chuyên dụng. | **Chuyển giao cho Apache JMeter / k6:** Dùng Karate để đảm bảo API chạy đúng chức năng trước, sau đó dùng JMeter (như trong các bài tập thực hành của nhóm) để bắn tải hàng nghìn đồng thời, đo Throughput, Latency $p95/p99$ và tìm ngưỡng nghẽn cổ chai. |
| **3. Kiểm thử Giao diện Người dùng Đa nền tảng & Trải nghiệm Thực tế (Web DOM & Native Mobile UI)** | • Karate có module phụ `karate-robot` / WebDriver cho UI, nhưng cộng đồng nhỏ, thiếu cơ chế Auto-wait thông minh, Trace Viewer, và **hoàn toàn không thể kiểm thử trực tiếp ứng dụng React Native Mobile (`frontend-mobile`)** hay trải nghiệm thị giác (Visual Regression) trên trình duyệt hiện đại. | **Chuyển giao cho Playwright / Appium:** Sử dụng Karate để bao phủ 80% logic nghiệp vụ ở tầng API tốc độ cao, và chỉ dùng Playwright cho một số luồng UI trọng yếu trên `frontend-web` và `frontend-admin`. |

---

#### 4.3.6. Kết quả thực thi và phân tích

##### 6.1. Kết quả chạy thực nghiệm (Terminal, Summary Report & HTML Report)
Khi thực thi lệnh `mvn clean test` tại thư mục `tests/karate/` trên hệ thống SUT EShop thật, bộ kiểm thử hoàn tất toàn bộ 5 kịch bản (thuộc 2 tệp feature) chỉ trong **~0.85 giây** (tổng thời gian gửi nhận HTTP qua mạng chỉ khoảng **350–450 ms**):

```text
---------------------------------------------------------
feature: classpath:eshop/products.feature
scenarios:  4 | passed:  2 | failed:  2 | time: 0.4210
---------------------------------------------------------
feature: classpath:eshop/auth-cart-checkout.feature
scenarios:  2 | passed:  2 | failed:  0 | time: 0.4350
---------------------------------------------------------
Karate version: 1.4.1
=========================================================
elapsed:   1.52 | threads:    1 | thread time: 0.86
features:     2 | skipped:    0 | efficiency: 0.56
scenarios:    6 | passed:     4 | failed:     2
=========================================================
HTML report: (paste into browser to view) | Karate version: 1.4.1
file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/karate/target/karate-reports/karate-summary.html
```

**Bảng tổng hợp trạng thái từng kịch bản trên `karate-summary.html`:**

| Feature File | Kịch bản (Scenario) | Tags | Thời gian | Kết quả | Ghi chú phân tích |
|---|---|---|:---:|:---:|---|
| `products.feature` | `K1 - Get all products returns a valid array and schema` | `@k1`, `@smoke` | ~180 ms | ✅ **PASSED** | Mảng 10 sản phẩm khớp 100% schema qua `match each` |
| `products.feature` | `K2 [1:42] Valid ID 1 - iPhone 15 Pro Max` | `@k2`, `@data-driven` | ~65 ms | ✅ **PASSED** | `status 200`, `price: 30000000` đúng kiểu `#number` |
| `products.feature` | `K2 [2:43] Valid ID 2 - Samsung S24 Ultra` | `@k2`, `@data-driven` | ~90 ms | ❌ **FAILED** | **Bắt Bug 1 của SUT:** `price` trả về chuỗi `"28000000"` |
| `products.feature` | `K2 [3:44] Non-existent ID 9999` | `@k2`, `@data-driven` | ~85 ms | ❌ **FAILED** | **Bắt Bug 2 của SUT:** Trả về `200 OK` + `{}` thay vì `404` |
| `auth-cart-checkout.feature` | `K3 - Complete End-to-End Shopping Workflow (7 steps)` | `@k3`, `@e2e`, `@smoke` | ~385 ms | ✅ **PASSED** | Chuỗi 7 bước Register $\rightarrow$ Login $\rightarrow$ Cart $\rightarrow$ Checkout $\rightarrow$ Order hoàn tất |
| `auth-cart-checkout.feature` | `K3 - Security Negative Test: Accessing protected cart without token` | `@k3`, `@security`, `@negative` | ~50 ms | ✅ **PASSED** | Chặn truy cập trái phép, trả đúng `401 Unauthorized` |

##### 6.2. Phân tích 2 lỗi thực tế phát hiện ở SUT EShop & Cách đọc báo cáo Karate
Hai ca kiểm thử báo **FAILED** tại kịch bản K2 đã chỉ điểm chính xác 2 khiếm khuyết nghiêm trọng nằm trong mã nguồn [`backend/server.js`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/backend/server.js#L165-L171) của SUT EShop:

```javascript
// Trích đoạn mã nguồn thực tế tại backend/server.js (dòng 165–171)
app.get("/api/products/:id", (req, res) => {
  db.get("SELECT * FROM products WHERE id = ?", [req.params.id], (err, row) => {
    if (!row) return res.status(200).json({});                     // <-- BUG 2: Trả về 200 OK thay vì 404 Not Found
    if (row.id % 2 === 0) row.price = row.price.toString();         // <-- BUG 1: Ép kiểu price sang String nếu ID chẵn
    res.json(row);
  });
});
```

1. 🚨 **Lỗi SUT 1 — Bất đồng bộ kiểu dữ liệu theo chẵn/lẻ (`GET /api/products/2` trả `price` dạng `string`):**
   - **Hiện tượng & Hậu quả:** Ở API danh sách `GET /api/products` hoặc chi tiết sản phẩm ID lẻ (`id = 1`), trường `price` là kiểu số (`30000000`). Nhưng khi gọi chi tiết sản phẩm có ID chẵn (`id = 2`), dòng lệnh `if (row.id % 2 === 0) row.price = row.price.toString()` biến giá tiền thành chuỗi `"28000000"`. Trên giao diện Web/Mobile JavaScript, phép cộng tổng tiền `product.price + shippingFee` sẽ biến thành phép nối chuỗi (`"28000000" + 50000 = "2800000050000"`), gây sai lệch nghiêm trọng số tiền thanh toán.
   - **Vì sao Karate bắt được?** Nếu chỉ kiểm tra `status 200` hoặc dùng phép so sánh lỏng `==` của JS, lỗi này sẽ lọt qua. Nhờ Karate sử dụng Fuzzy Matcher kiểm tra kiểu nghiêm ngặt `match response contains { price: '#number' }`, bộ kiểm chứng JSON phát hiện ngay giá trị có dấu nháy kép `"28000000"` là `STRING` chứ không phải `NUMBER`.
   - **Cách đọc log lỗi trên báo cáo HTML (`eshop.products.html`):**
     Khi nhấp vào bước `And match response contains { price: '#number' }` bị tô đỏ ở dòng `Examples` số 2, Karate hiển thị rõ HTTP Wire Log kèm chẩn đoán:
     ```text
     1 > GET http://localhost:3000/api/products/2
     1 < 200
     1 < Content-Type: application/json; charset=utf-8
     {"id":2,"name":"Samsung Galaxy S24 Ultra","price":"28000000","description":"...","category_id":1}

     match failed: CONTAINS
       $ | not equal | match failed for name: 'price' (MAP:MAP)
       {"id":2,"name":"Samsung Galaxy S24 Ultra","price":"28000000",...}
       {"price":"#number"}

       $.price | not a number (STRING:STRING)
       "28000000"
       '#number'
     ```
     Chỉ cần nhìn vào dòng `$.price | not a number (STRING:STRING)`, lập trình viên Backend biết ngay vị trí trường lỗi (`$.price`), giá trị thực tế (`"28000000"`) và kỳ vọng (`'#number'`) mà không cần đặt breakpoint debug.

2. 🚨 **Lỗi SUT 2 — Vi phạm ngữ nghĩa RESTful khi tài nguyên không tồn tại (`GET /api/products/9999` trả `200 OK` kèm `{}`):**
   - **Hiện tượng & Hậu quả:** Khi truy vấn sản phẩm `id = 9999` không có trong DB, biến `row` là `undefined`, nhưng backend lại viết `if (!row) return res.status(200).json({})`. Việc trả về `200 OK` đánh lừa tầng xử lý lỗi của Frontend (`axios`/`fetch` không nhảy vào nhánh `catch`), khiến giao diện cố render một object rỗng `{}` và gây lỗi trắng trang hoặc hiển thị sản phẩm không tên, không giá.
   - **Vì sao Karate bắt được & Cách đọc report:** Kịch bản K2 đặt chốt chặn `Then status 404` cho dòng `productId = 9999`. Trên báo cáo HTML, bước `Then status <expectedStatus>` bị đánh dấu đỏ ngay lập tức với thông điệp:
     ```text
     1 > GET http://localhost:3000/api/products/9999
     1 < 200
     {}

     status code was: 200, expected: 404, response time in milliseconds: 12,
     url: http://localhost:3000/api/products/9999, response:
     {}
     classpath:eshop/products.feature:37
     ```

*(Lưu ý mở rộng: Bên cạnh bộ kịch bản cốt lõi K1–K3, khi nhóm kết hợp Karate với quy trình AI Agent ở Phần IV trên nhánh `tests/ai-agent/executions/run-01-fr09-coupon/features/coupon.feature` với 19 kịch bản `CP01–CP19`, Karate tiếp tục chứng minh sức mạnh khi phát hiện thêm các lỗi logic giảm giá và kiểm tra đầu vào của hệ thống, hoàn toàn đồng nhất với kết quả khảo sát từ Postman).*

##### 6.3. Đánh giá chất lượng bộ test Karate
- **Độ bao phủ API & Nghiệp vụ (Coverage):** Bộ kịch bản K1–K3 bao phủ trọn vẹn **luồng nghiệp vụ xương sống (Core User Journey)** của ứng dụng thương mại điện tử EShop qua 7 endpoints trọng yếu (`GET /api/products`, `GET /api/products/:id`, `POST /api/register`, `POST /api/login`, `POST /api/cart`, `GET /api/cart`, `POST /api/checkout`, `GET /api/orders/my-orders`), kết hợp đầy đủ 3 tầng kiểm chứng: *HTTP Status*, *Array/Object Structure* và *Field-level Schema & Deep Value Match*.
- **Độ ổn định (Stability & Determinism):** Đạt **100% tính tất định (0% Flaky Test)**. Qua hàng chục lần chạy lặp lại liên tiếp trên cả máy cục bộ lẫn GitHub Actions CI, kết quả luôn cố định (`4 Passed, 2 Failed đúng tại 2 bug thật của SUT`). Kỹ thuật sinh tài khoản động theo timestamp ở K3 giúp bộ test miễn nhiễm hoàn toàn với hiện tượng ô nhiễm dữ liệu giỏ hàng hay khóa tài khoản.
- **Khả năng bảo trì (Maintainability):** Toàn bộ 6 kịch bản kiểm thử chuyên sâu chỉ gói gọn trong **~145 dòng mã Gherkin** (44 dòng ở `products.feature` và 103 dòng ở `auth-cart-checkout.feature`), không tốn bất kỳ một dòng mã Java Step Definition hay class POJO nào. Cấu hình `baseUrl` được tách biệt hoàn toàn vào `karate-config.js`, giúp chi phí cập nhật khi thay đổi môi trường bằng 0.

---

#### 4.3.7. Lợi thế và đánh đổi

##### 7.1. Lợi thế cốt lõi (Pros)
1. **Cú pháp Gherkin DSL dễ đọc, không cần mã trung gian (Zero Boilerplate):** Loại bỏ hoàn toàn tầng Java Step Definitions và các lớp POJO ánh xạ JSON; tệp `.feature` vừa là tài liệu sống (Living Documentation) vừa là mã thực thi trực tiếp.
2. **Động cơ Assertion & Schema Validation bản địa cực mạnh:** Từ khóa `match`, `match each`, `contains deep` kết hợp với hệ thống Fuzzy Matchers (`#number`, `#string`, `#[]`, `#?`) giúp kiểm chứng cấu trúc JSON phức tạp chỉ trong vài dòng mà không cần cài đặt thêm thư viện JSON Schema ngoài.
3. **Hỗ trợ Data-Driven và Stateful Workflow tự nhiên:** Bảng `Examples` cho phép truyền trực tiếp đối tượng JSON; việc trích xuất biến từ response trước (`* def authToken = response.token`) và nhúng vào request sau (`#(authToken)`) diễn ra liền mạch.
4. **Báo cáo HTML trực quan tích hợp sẵn HTTP Wire Logs:** Không cần cấu hình plugin báo cáo bên thứ ba, Karate tự động sinh báo cáo HTML chi tiết đính kèm toàn bộ Request/Response tại từng bước để phục vụ truy vết lỗi.
5. **Thân thiện với Git và dễ dàng tích hợp CI/CD:** Kịch bản lưu ở dạng văn bản thuần ngắn gọn, dễ review trên Pull Request và chạy trực tiếp qua chuẩn Maven Surefire / JUnit 5 trên GitHub Actions.

##### 7.2. Đánh đổi và hạn chế (Trade-offs & Cons)
1. **Giới hạn của DSL riêng khi xử lý logic thuật toán phức tạp:** Vì không phải là một ngôn ngữ lập trình đa dụng hoàn chỉnh, khi kịch bản đòi hỏi vòng lặp phức tạp, xử lý điều kiện rẽ nhánh sâu hoặc tính toán mật mã (như ký HMAC/JWT tùy chỉnh), việc viết mã JavaScript nhúng trong file `.feature` trở nên khó đọc và mất đi sự trong sáng của Gherkin.
2. **Khả năng Debug và hỗ trợ từ IDE kém hơn code Java/JS thuần:** Kiểm thử viên không thể đặt breakpoint trực tiếp trên từng dòng Gherkin bằng trình debugger Java tiêu chuẩn của IntelliJ/Eclipse (trừ khi dùng extension trả phí hoặc đọc qua HTTP Wire Logs). Tính năng gợi ý mã (Auto-complete / Refactoring) và kiểm tra lỗi tại thời điểm biên dịch (Compile-time type checking) không mạnh bằng viết REST Assured bằng Java hay Jest bằng TypeScript.
3. **Phụ thuộc vào hệ sinh thái Java (JVM & Maven/Gradle):** Đối với một dự án mà toàn bộ đội ngũ phát triển thuần túy sử dụng JavaScript/Node.js (như EShop với Express + React + React Native), việc đưa Karate vào đòi hỏi phải cài đặt và duy trì thêm môi trường JDK 17 và Maven trên cả máy dev lẫn runner CI/CD.
4. **Hiệu năng khởi động JVM và giới hạn linh hoạt:** Khi chỉ cần chạy nhanh 1–2 request thăm dò, thời gian khởi động JVM và Maven (~2–3 giây) chậm hơn so với việc bấm nút Send trên Postman GUI.

##### 7.3. Đối chiếu trực tiếp với kết quả thực nghiệm ở Mục 4.3.6 (Trải nghiệm thực tế trên EShop)
Những lợi thế và đánh đổi trên không chỉ là lý thuyết mà đã được kiểm chứng rõ nét qua quá trình triển khai thực tế trên hệ thống SUT EShop:
- **Minh chứng thực nghiệm cho Lợi thế:**
  - *Về hiệu quả bắt lỗi và độ ngắn gọn:* Ở kịch bản **K2**, chỉ với đúng **11 dòng mã Gherkin** (`Scenario Outline` + 3 dòng `Examples`), Karate đã phát hiện chính xác cả **2 lỗi thực tế của SUT** (`price` bị ép kiểu thành `"28000000"` ở ID 2 và trả về `200 OK` + `{}` ở ID 9999). Trong khi đó, để kiểm tra cùng lược đồ này bên Postman (Mục 4.2.2), nhóm phải viết một khối JSON Schema Draft-07 kèm hàm `pm.test()` dài gấp 3–4 lần.
  - *Về khả năng xử lý luồng Stateful:* Ở kịch bản **K3**, việc gọi `java.lang.System.currentTimeMillis()` ngay trong tệp `.feature` đã giúp nhóm vượt qua cơ chế khóa tài khoản 3 phút (`login_attempts >= 3`) của `backend/server.js` chỉ bằng 1 dòng lệnh, đồng thời truyền `authToken` và `selectedProductId` qua 7 bước mua hàng mà không gặp bất kỳ trở ngại nào.
- **Minh chứng thực nghiệm cho Đánh đổi:**
  - *Về gánh nặng môi trường kép (Dual-runtime):* Khi xây dựng pipeline [`.github/workflows/karate-ci.yml`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/.github/workflows/karate-ci.yml) (Mục 4.3.4), nhóm đã phải cấu hình cài đặt đồng thời cả **Node.js 20** (để chạy `backend/server.js`) lẫn **Java 17 Temurin + Maven Cache** (để chạy Karate). So với pipeline của Postman/Newman hay Pact JS (chỉ cần duy nhất Node.js), pipeline của Karate tiêu tốn thêm bước nạp môi trường JVM.
  - *Về trải nghiệm Debug:* Trong quá trình tinh chỉnh kịch bản K3, khi payload gửi lên `POST /api/cart` ban đầu thiếu trường `name` hoặc `price`, nhóm không thể dùng IDE Debugger để step-into mà phải mở tệp `target/karate-reports/eshop.auth-cart-checkout.html` để soi HTTP Wire Log và đối chiếu với mã nguồn `backend/server.js`.

---

#### 4.3.8. Checklist: Khi nào nên / không nên dùng Karate

##### 8.1. Bảng đối chiếu quyết định: "Nên dùng Karate khi…" vs "Cân nhắc công cụ khác khi…"

| ✅ Nên dùng Karate Framework khi… | 🔄 Cân nhắc công cụ khác khi… (Gợi ý công cụ thay thế) |
|---|---|
| • Cần tự động hóa **kiểm thử hồi quy API (Automated API Regression)** và các **luồng nghiệp vụ E2E nhiều bước có trạng thái** (như Đăng ký $\rightarrow$ Đăng nhập $\rightarrow$ Giỏ hàng $\rightarrow$ Thanh toán). | • Chỉ cần **thăm dò nhanh API (Ad-hoc / Exploratory Testing)**, chia sẻ tài liệu mẫu cho Frontend hoặc demo thủ công bằng giao diện đồ họa $\rightarrow$ **Dùng Postman GUI**. |
| • Muốn kiểm chứng chặt chẽ **cấu trúc JSON phức tạp, mảng lớn và kiểu dữ liệu động** bằng cú pháp ngắn gọn (`match each`, `#number`, `#string`) mà không muốn viết JSON Schema dài dòng. | • Mục tiêu chính là **chặn lỗi Breaking Change và API Drift** giữa nhiều đội ngũ Consumer (Mobile/Web) và Provider (Backend) phát triển độc lập $\rightarrow$ **Dùng Pact (CDCT)**. |
| • Đội ngũ QA muốn viết kiểm thử tự động dạng mã nguồn (Code-based, quản lý tốt trên Git) nhưng **không muốn tốn chi phí duy trì tầng Java Glue Code / Step Definitions / POJO**. | • Đội ngũ là các lập trình viên Java thuần túy muốn tận dụng 100% sức mạnh OOP, Refactoring, Compile-time check và IDE Debugger ngay trong luồng Unit/Integration test của ứng dụng $\rightarrow$ **Dùng REST Assured**. |
| • Dự án cần tích hợp kiểm thử tự động vào **CI/CD Pipeline** với báo cáo HTML kèm HTTP Wire Logs sinh sẵn mà không cần cài thêm plugin báo cáo. | • Dự án thuần **JavaScript / TypeScript** muốn giữ nguyên một hệ sinh thái duy nhất (không muốn cài đặt thêm JDK/Maven) $\rightarrow$ **Dùng Jest / Supertest / Playwright API Testing hoặc Newman**. |
| • Cần thực hiện **Data-Driven Testing** kết hợp cả bảng dữ liệu trực quan cho BA/PO đọc hiểu lẫn nạp dữ liệu từ file JSON/CSV. | • Cần thực hiện **kiểm thử chịu tải nặng (Stress / High-Load Testing)** với hàng chục nghìn kết nối đồng thời và giám sát chỉ số hạ tầng chuyên sâu $\rightarrow$ **Dùng Apache JMeter / k6 / Gatling thuần**. |

##### 8.2. Cây quyết định lựa chọn Karate trong chiến lược kiểm thử API (Decision Tree)

```mermaid
flowchart TD
    Start(["Bài toán Kiểm thử API trong Dự án"]) --> Q1{"1. Mục tiêu chính là kiểm chứng\nHợp đồng Consumer-Provider độc lập\n(chống API Drift không cần chạy E2E)?"}
    
    Q1 -- "Có" --> UsePact["Chọn PACT (CDCT)\n(Sinh file hợp đồng từ Consumer,\nchặn Breaking Change tại CI)"]
    Q1 -- "Không (Kiểm thử trên SUT đang chạy)" --> Q2{"2. Nhu cầu là thăm dò thủ công,\nsoạn tài liệu API trực quan qua GUI\nhay Kiểm thử Tự động bằng Mã nguồn?"}
    
    Q2 -- "Thăm dò thủ công / GUI" --> UsePostman["Chọn POSTMAN & NEWMAN\n(Giao diện trực quan, dễ khởi đầu)"]
    Q2 -- "Tự động hóa bằng Mã nguồn (Git / CI)" --> Q3{"3. Trọng tâm là Kiểm thử Chức năng/E2E\nhay Kiểm thử Chịu tải lớn (Stress Load)?"}
    
    Q3 -- "Chịu tải quy mô lớn (Thousands VUs)" --> UseJMeter["Chọn JMETER / k6\n(Chuyên dụng cho Load & Stress Testing)"]
    Q3 -- "Chức năng, Schema & Stateful E2E Workflow" --> Q4{"4. Đội ngũ ưu tiên viết kịch bản DSL ngắn gọn\n(không Glue Code/POJO) hay viết\nmã OOP thuần cùng ngôn ngữ dự án?"}
    
    Q4 -- "Muốn OOP thuần (Java / TS)\n& IDE Debugger sâu" --> UseRestAssured["Chọn REST ASSURED (Java)\nhoặc SUPERTEST / PLAYWRIGHT (TS)"]
    Q4 -- "Ưu tiên BDD DSL tinh gọn, Native Schema Match,\nData-Driven & Báo cáo HTML sẵn có" --> UseKarate["✅ CHỌN KARATE FRAMEWORK\n(Tối ưu cho Automated API Regression & E2E Workflow)"]

    style UseKarate fill:#ddffdd,stroke:#00aa00,stroke-width:3px
    style UsePact fill:#e0f2fe,stroke:#0284c7,stroke-width:2px
    style UsePostman fill:#fef3c7,stroke:#d97706,stroke-width:2px
```

---

#### 4.3.9. Best Practices & 3 Bẫy Kỹ Thuật (Failure Modes)

##### 9.1. Các nguyên tắc thực hành tốt nhất (Best Practices) khi triển khai Karate
Từ quá trình thực nghiệm trên dự án EShop, nhóm đúc kết 6 nguyên tắc thực hành chuẩn mực:

1. **Tổ chức thư mục theo miền nghiệp vụ & Tách biệt Helper (`@ignore`):**
   - Đặt các tệp `.feature` theo từng phân hệ chức năng (`products.feature`, `auth-cart-checkout.feature`, `coupon.feature`) cùng cấp với JUnit Runner `EshopTest.java`.
   - Tách các thao tác dùng chung (như đăng nhập, tạo tài khoản tạm) vào thư mục `helpers/` và **bắt buộc gắn nhãn `@ignore`** ở đầu tệp helper để Karate không chạy nhầm chúng như các ca kiểm thử độc lập.
2. **Đảm bảo tính độc lập tuyệt đối giữa các Scenario (Zero Inter-Scenario Dependency):**
   - Không bao giờ thiết kế `Scenario 2` phụ thuộc vào biến hay trạng thái cơ sở dữ liệu do `Scenario 1` để lại. Mỗi `Scenario` phải tự thiết lập tiền điều kiện riêng (qua `Background` hoặc gọi `call read('classpath:helpers/create-user.feature')`), đảm bảo có thể chạy riêng lẻ bất kỳ kịch bản nào bằng `--tags` hoặc chạy song song mà không bị lỗi dây chuyền.
3. **Quản lý và cô lập dữ liệu kiểm thử động (Dynamic Test Data & Cleanup):**
   - Với các luồng có ghi dữ liệu hoặc chịu ràng buộc `UNIQUE` / khóa tài khoản (như K3), luôn sinh dữ liệu định danh động theo thời gian thực (`'karate_k3_' + java.lang.System.currentTimeMillis() + '@eshop.com'`).
   - Với các kịch bản tạo dữ liệu cấu hình tạm thời (như tạo mã coupon âm tiền ở `CP14` trong `coupon.feature`), cần lưu lại `responseStatus`/`response` vào biến tạm, thực hiện lệnh `DELETE` dọn dẹp dữ liệu rác trước, rồi mới chạy lệnh `Then match` cuối cùng.
4. **Chiến lược phân loại bằng hệ thống nhãn (`@tags`) đa chiều:**
   - Gắn nhãn kết hợp theo 3 chiều: **Mã kịch bản** (`@k1`, `@k2`, `@k3`), **Loại hình kiểm thử** (`@smoke`, `@data-driven`, `@e2e`, `@security`, `@negative`) và **Phân hệ** (`@products`, `@workflow`). Điều này giúp pipeline CI có thể chạy nhanh gói `@smoke` trong vài trăm mili-giây ở mỗi commit và chạy toàn bộ suite khi mở Pull Request.
5. **Tách biệt hoàn toàn cấu hình môi trường khỏi kịch bản:**
   - Tuyệt đối không hard-code chuỗi `'http://localhost:3000'` bên trong các tệp `.feature`. Mọi URL, tài khoản mặc định và thiết lập timeout (`connectTimeout`, `readTimeout`) phải được tập trung tại `karate-config.js` và đọc qua `karate.env` / `karate.properties`.
6. **Áp dụng kiến trúc kiểm chứng 3 tầng (Multi-Layer Assertions) theo đúng đặc tả:**
   - Mọi ca kiểm thử cần kiểm tra đủ 3 lớp: (1) Mã trạng thái `Then status ...`, (2) Cấu trúc tổng thể `match response == '#[]'` / độ dài mảng, và (3) Kiểu dữ liệu từng trường bằng Fuzzy Matchers (`#number`, `#string`) hoặc giá trị nghiệp vụ sâu (`contains deep`). Luôn viết kỳ vọng theo đặc tả SRS/OpenAPI chứ không nắn theo lỗi của SUT.

##### 9.2. Ba Bẫy Kỹ Thuật Khiến Karate Đánh Lừa Người Dùng (3 Real Failure Modes — Yêu cầu Rubric T06)
> [!WARNING]
> Theo yêu cầu bắt buộc của đề tài **T06 (Mục 9 — Topic-Specific Grading Notes)**: *"User guide / Report MUST include a 'failure modes' section listing 3 real ways the tool can mislead users"*. Dưới đây là 3 bẫy kỹ thuật thực tế trong Karate có thể gây ra **Báo xanh giả (False Positive — bỏ lọt lỗi)** hoặc **Báo đỏ giả (False Negative / Flaky Test)** nếu kỹ sư QA không nắm vững cơ chế nội tại của công cụ:

1. **Bẫy 1: Lạm dụng Matcher tùy chọn hai dấu thăng `##` gây bỏ lọt lỗi xóa trường (Optional Matcher False Positive)**
   - **Cơ chế của Karate:** Ký hiệu một dấu thăng (`'#number'`) bắt buộc trường đó phải tồn tại và là số. Ngược lại, ký hiệu hai dấu thăng (`'##number'`) được Karate hiểu là *Optional*: trường đó có thể là số, **HOẶC bằng `null`, HOẶC hoàn toàn biến mất khỏi JSON** đều được tính là hợp lệ!
   - **Tình huống đánh lừa:**
     ```cucumber
     # QA viết nhầm '##number' cho trường bắt buộc 'price' hoặc 'stock'
     And match each response contains { id: '#number', price: '##number' }
     ```
     Nếu lập trình viên Backend vô tình xóa mất trường `price` hoặc đổi tên thành `unit_price` (như kịch bản Breaking Change C3), câu lệnh `match` của Karate **vẫn báo PASSED (Xanh 100%)**! Kiểm thử viên bị đánh lừa rằng API vẫn tuân thủ schema trong khi ứng dụng Mobile đã bị crash.
   - **Cách phòng tránh:** Tuyệt đối chỉ dùng `#` đơn (`#number`, `#string`) cho tất cả các trường `required` trong đặc tả OpenAPI. Chỉ dùng `##` cho những trường thực sự tùy chọn (nullable/optional) theo thiết kế.

2. **Bẫy 2: So khớp mảng tuyệt đối `match response == [...]` gây lỗi giả khi cơ sở dữ liệu biến động (Exact Array Match Flaky Test)**
   - **Cơ chế của Karate:** Khi dùng toán tử `==` để so sánh `response` với một mảng cố định, Karate đòi hỏi **cả tổng số lượng phần tử lẫn thứ tự xuất hiện của từng phần tử** phải trùng khớp 100%.
   - **Tình huống đánh lừa:** Trong môi trường kiểm thử tích hợp chia sẻ chung database SQLite, nếu một kịch bản trước đó (hoặc một thành viên khác) vừa thêm một sản phẩm hoặc đơn hàng mới vào DB, kịch bản chạy sau dùng `match response == [...]` sẽ lập tức **báo FAILED (False Negative)** dù API không hề có lỗi.
   - **Cách phòng tránh:** Sử dụng toán tử kiểm tra tập con `contains` hoặc `contains deep` (như ở Bước 5 kịch bản K3: `And match response contains deep { productId: '#(selectedProductId)' }`), kết hợp với `match each` để kiểm tra schema chung mà không phụ thuộc vào số lượng bản ghi biến động trong DB.

3. **Bẫy 3: Bẫy ép kiểu ngầm định (Type Coercion) khi dùng từ khóa JavaScript `assert` thay cho `match`**
   - **Cơ chế của Karate:** Từ khóa `assert` của Karate chuyển biểu thức sang bộ thông dịch **JavaScript** để đánh giá đúng/sai. Trong JavaScript, toán tử so sánh bằng lỏng (`==`) tự động thực hiện ép kiểu ngầm (Type Coercion) giữa chuỗi và số.
   - **Tình huống đánh lừa thực tế trên Bug 1 của EShop:**
     ```cucumber
     # Tại GET /api/products/2, SUT trả về chuỗi "28000000" (Bug 1)
     # Nếu QA dùng 'assert' với toán tử '==' của JavaScript:
     And assert response.price == 28000000    # JS tự ép kiểu: "28000000" == 28000000 -> TRUE (PASS GIẢ!)
     ```
     Bài test sẽ báo **PASSED** và hoàn toàn bỏ lọt lỗi nghiêm trọng `price` bị biến thành kiểu `String` của sản phẩm ID 2!
   - **Cách phòng tránh:** Không dùng `assert` để so sánh giá trị hoặc kiểu dữ liệu của JSON response. Luôn sử dụng động cơ **`match`** bản địa của Karate (`And match response.price == 28000000` hoặc `And match response.price == '#number'`), vì `match` kiểm tra nghiêm ngặt cả giá trị lẫn kiểu dữ liệu (Strict Type & Value Check) và sẽ bắt lỗi `"28000000"` ngay lập tức.

---

#### 4.3.10. Kết luận và hướng phát triển

##### 10.1. Tóm tắt giá trị cốt lõi & Bài học kinh nghiệm rút ra
Qua quá trình nghiên cứu lý thuyết và triển khai thực nghiệm bộ kiểm thử **K1, K2, K3** cùng pipeline **GitHub Actions (`karate-ci.yml`)** trên hệ thống SUT EShop, nhóm rút ra 3 bài học lớn:
1. **Sức mạnh của BDD DSL không tầng trung gian:** Karate chứng minh rằng kiểm thử tự động bằng mã nguồn không nhất thiết phải đi kèm với sự cồng kềnh của hàng trăm dòng code Java boilerplate. Việc tích hợp trực tiếp HTTP Client và Schema Engine vào cú pháp Gherkin giúp tốc độ viết và bảo trì test nhanh vượt trội.
2. **Giá trị thực chiến của Kiểm thử dựa trên Đặc tả (Specification-Driven Testing):** Nhờ tuân thủ nguyên tắc đặt assertion nghiêm ngặt theo đặc tả SRS/OpenAPI (`#number` cho giá tiền, `status 404` cho ID không tồn tại) và tránh 3 bẫy kỹ thuật (Failure Modes), bộ test Karate đã phát hiện và cung cấp bằng chứng rõ ràng cho **2 khiếm khuyết thực tế trong `backend/server.js`** mà các bài test chỉ kiểm tra `status 200` không thể nhìn thấy.
3. **Cô lập dữ liệu là điều kiện tiên quyết của CI/CD:** Việc chủ động xử lý các ràng buộc đặc thù của SUT (như khóa tài khoản sau 3 lần đăng nhập sai và giỏ hàng dùng chung) bằng kỹ thuật sinh dữ liệu động theo timestamp và Readiness Healthcheck Polling là chìa khóa để biến một kịch bản chạy trên máy cá nhân thành một cổng kiểm soát chất lượng bền bỉ trên CI/CD.

##### 10.2. Hướng mở rộng và phát triển trong tương lai
Để nâng tầm hệ thống kiểm thử Karate cho EShop trong các giai đoạn tiếp theo, nhóm đề xuất 4 hướng phát triển:
1. **Mở rộng quy mô bao phủ tự động với AI Agent (`eshop/generated/`):** Tận dụng cơ chế Auto-Discovery trong `EshopTest.java` và bộ helper (`login.feature`, `create-user.feature`) để tích hợp toàn bộ các tệp `.feature` do AI Agent (Phần IV) sinh ra từ `eshop.openapi.yaml` (như phân hệ Coupon, Admin, Order Cancellation) vào nhánh chạy thường trực của `tests/karate/`.
2. **Ứng dụng Karate Netty Mock Server (API Mocking / Service Virtualization):** Khai thác tính năng viết Mock Server bằng chính tệp `.feature` của Karate để giả lập các cổng thanh toán bên thứ ba (VNPay, Stripe) hoặc dịch vụ vận chuyển khi hệ thống EShop mở rộng sang kiến trúc Microservices.
3. **Tái sử dụng kịch bản chức năng cho Kiểm thử Hiệu năng (`karate-gatling`):** Tích hợp plugin `karate-gatling` vào `pom.xml` để tái sử dụng trực tiếp luồng mua hàng 7 bước của kịch bản **K3** làm kịch bản bắn tải (Load Simulation) bằng Gatling mà không phải viết lại kịch bản HTTP từ đầu.
4. **Hiệp đồng đa công cụ trong Pipeline CI/CD (Holistic Quality Gate):** Thiết lập pipeline phân tầng trên GitHub Actions:
   - *Tầng 1 (Contract Gate — ~1 giây):* Chạy **Pact JS (C1–C3)** để chặn sớm mọi lỗi Breaking Change giữa `EShopMobile` và `EShopBackend`.
   - *Tầng 2 (Functional & E2E API Gate — ~2 giây):* Chạy **Karate Framework (K1–K3)** và **Newman CLI (P1–P3)** để kiểm chứng toàn diện logic nghiệp vụ, bảo mật phân quyền và luồng tích hợp cơ sở dữ liệu.
   - *Tầng 3 (Performance Gate — định kỳ):* Chạy **JMeter / Karate-Gatling** để kiểm soát ngưỡng chịu tải trước khi phát hành.

---

### 4.4. Công cụ 3 — Pact JS Contract Testing (Kịch bản C1, C2, C3)
*Người thực hiện chính: Nguyễn Hoàng Anh Tú & Nguyễn Quốc Kỳ*

Mã nguồn đặt tại [`tests/pact/`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/pact).

#### 4.4.1. Kịch bản C1: Consumer Contract Test (`product.consumer.test.js`)
- Mô phỏng ứng dụng di động `EShopMobile` gửi `GET /api/products` đến Pact Mock Server.
- Định nghĩa rõ hợp đồng: Phải trả về Status 200, mảng chứa các trường `id` (int), `name` (string), `price` (number), `stock` (int).
- Lệnh chạy: `npm run test:consumer`
- **Kết quả:** Sinh thành công file hợp đồng JSON tại [`tests/pact/pacts/EShopMobile-EShopBackend.json`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/pact/pacts/EShopMobile-EShopBackend.json).

#### 4.4.2. Kịch bản C2: Provider Verification (`verify.js`)
- Khởi chạy Backend EShop thật trên cổng 3000.
- Pact Verifier đọc file hợp đồng trên và phát lại request vào backend thật.
- Lệnh chạy: `npm run test:provider`
- **Kết quả:** `1 interaction, 0 failures` — Backend thỏa mãn 100% cam kết hợp đồng.

#### 4.4.3. Kịch bản C3: Giả Lập & Bắt Lỗi Breaking Change (`verify-breaking.js` & `pact-c3-runner.js`)
*Người thực hiện chính: Nguyễn Quốc Kỳ (MSSV: 23120138)*  
*Reviewer & Phối hợp: Nguyễn Hoàng Anh Tú (MSSV: 23120183)*  
*Mã nguồn & Hướng dẫn kỹ thuật:* [`tests/pact/breaking-change/`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/pact/breaking-change)

##### 1. Đặt Vấn Đề & Bản Chất Nguy Hiểm Của Breaking Change
Trong quy trình phát triển Microservices, Provider (Backend) thường xuyên tái cấu trúc hoặc tối ưu hóa dữ liệu. Nếu Provider thay đổi cấu trúc trả về mà không thông báo, các Consumer đã phát hành ngoài thị trường (như `EShopMobile` trên App Store / Google Play) sẽ lập tức gặp lỗi.

```mermaid
flowchart TD
    subgraph Consumer_Side [" Consumer (EShopMobile) "]
        A[ProductClient.js] -->|Khai báo kỳ vọng| B[Pact V3 Mock Server]
        B -->|Sinh hợp đồng| C["File Contract JSON<br/>EShopMobile-EShopBackend.json"]
    end

    subgraph CI_Pipeline [" Provider CI/CD Pipeline (Deployment Gate) "]
        C -->|Nạp vào| D[Pact Rust Core Verifier]
        E[EShopBackend Provider] -->|Replay HTTP Request| D
        D -->|Khớp hợp đồng 100%| F[✅ Deploy to Production]
        D -->|Lệch Schema / Thiếu Field| G[❌ Chặn Deploy - Breaking Change Detected]
    end

    style G fill:#ffdddd,stroke:#ff0000,stroke-width:2px;
    style F fill:#ddffdd,stroke:#00aa00,stroke-width:2px;
```

**Giới hạn chết người của Functional API Testing (Postman):**
Khi Provider đổi tên trường `price` thành `unit_price`, server vẫn trả về mã **HTTP 200 OK**. Các bộ test Postman thông thường (nếu chỉ assert status 200) sẽ báo **PASS (False Positive)**. Tuy nhiên, khi ứng dụng Mobile nhận payload này, biểu thức `product.price` trả về `undefined`, phép tính `product.price * quantity` trả về `NaN`, làm văng ứng dụng (crash) ngay tại màn hình giỏ hàng của người dùng.

##### 2. Quy Trình Thực Thi 3 Pha (Three-Phase Protocol)
Để chứng minh năng lực ngăn chặn lỗi tự động của Pact, nhóm đã thiết kế bộ điều phối `pact-c3-runner.js` theo quy trình 3 pha khép kín:

```
[PHA 1: Baseline Verification]  --> Hợp đồng khớp 100% (PASS)
               ↓
[PHA 2: Mutation & Injection]   --> Tiêm 2 dạng Breaking Change (Pact FAILED & BLOCKED)
                                    và 1 dạng Non-breaking Change (Pact PASSED)
               ↓
[PHA 3: Rollback & Re-verify]   --> Khôi phục trạng thái chuẩn (PASS trở lại)
```

1. **Pha 1: Baseline Verification (Kiểm chứng Hợp đồng Chuẩn):**
   - Provider phản hồi đúng cấu trúc cam kết trong hợp đồng (`price = 30000000` kiểu Integer).
   - Kết quả: `1 interaction, 0 failures` (PASS 100%).
2. **Pha 2: Tiêm Biến Thể Đột Biến (Mutation & Injection):**
   - **Pha 2A — Tiêm Breaking Change Dạng 1 (Field Renamed / Missing Property):**
     Backend đổi trường `price` thành `unit_price` nhưng vẫn trả về HTTP 200 OK.
     ```text
     Failures:
     1) Verifying a pact between EShopMobile and EShopBackend Given product with ID 1 exists
        1.1) has a matching body
             $ -> Actual map is missing the following keys: price
     [ERROR] pact-core: Verification unsuccessful (BLOCKED)
     ```
     $\implies$ *Pact Rust Verifier phát hiện thiếu trường bắt buộc `price`, lập tức trả về Exit Code khác 0 để đánh trượt pipeline CI.*

   - **Pha 2B — Tiêm Breaking Change Dạng 2 (Data Type Mismatch):**
     Backend tự ý format giá tiền thành chuỗi hiển thị `'30.000.000 ₫'` thay vì số nguyên thô `30000000` (tái hiện khiếm khuyết SUT EShop tìm thấy ở Karate K2).
     ```text
     Failures:
     1) Verifying a pact between EShopMobile and EShopBackend Given product with ID 1 exists
        1.1) has a matching body
             $.price -> Expected '30.000.000 ₫' (String) to be an integer number
     [ERROR] pact-core: Verification unsuccessful (BLOCKED)
     ```
     $\implies$ *Pact Matcher `integer` bắt trọn lỗi sai kiểu dữ liệu.*

   - **Pha 2C — Tiêm Thay Đổi Không Phá Vỡ (Non-breaking Evolution):**
     Provider bổ sung thuộc tính mới `brand: "Apple"` mà Consumer Mobile chưa sử dụng.
     $\implies$ *Kết quả: PASS 100%. Pact tôn trọng nguyên lý Postel: chỉ kiểm tra những gì Consumer yêu cầu, cho phép Provider tiến hóa mở rộng mà không làm vỡ hệ thống.*

3. **Pha 3: Rollback & Re-verification (Khôi Phục Trạng Thái An Toàn):**
   - Hoàn nguyên mã nguồn backend về định dạng chuẩn.
   - Kết quả: Pact Verifier báo xanh trở lại, xác nhận tính ổn định và khả năng phục hồi hoàn toàn.

##### 3. Bảng Tổng Hợp Kết Quả Thực Nghiệm Kịch Bản C3
Chạy trực tiếp từ terminal bằng lệnh: `npm run test:c3`

```text
┌─────────┬────────────────────────────────────┬────────────────┬───────────┬──────────────────────────────────┐
│ (index) │ phase                              │ expected       │ actual    │ verdict                          │
├─────────┼────────────────────────────────────┼────────────────┼───────────┼──────────────────────────────────┤
│ 0       │ 'Pha 1: Baseline'                  │ 'PASS'         │ 'PASS'    │ 'ĐẠT (Hợp đồng toàn vẹn)'        │
│ 1       │ 'Pha 2A: Rename price->unit_price' │ 'BLOCK (FAIL)' │ 'BLOCKED' │ 'ĐẠT (Bắt đúng breaking change)' │
│ 2       │ 'Pha 2B: Type Integer->String'     │ 'BLOCK (FAIL)' │ 'BLOCKED' │ 'ĐẠT (Bắt đúng type mismatch)'   │
│ 3       │ 'Pha 2C: Add brand (Non-breaking)' │ 'PASS'         │ 'PASS'    │ 'ĐẠT (Tiến hóa an toàn)'         │
│ 4       │ 'Pha 3: Rollback & Re-verify'      │ 'PASS'         │ 'PASS'    │ 'ĐẠT (Hệ thống an toàn)'         │
└─────────┴────────────────────────────────────┴────────────────┴───────────┴──────────────────────────────────┘
```

##### 4. Phân Tích Chuyên Sâu & Bẫy Kỹ Thuật (Pact Rust FFI Coercion Trap)
Trong quá trình thực nghiệm Kịch bản C3, tác giả đã phát hiện và ghi nhận một đặc điểm kỹ thuật chuyên sâu của lõi **Pact Rust FFI Engine**:
- Nếu một trường được khai báo matcher `integer`, nhưng Provider trả về một chuỗi ký tự chỉ chứa các chữ số (ví dụ `"30000000"`), bộ phân tích của Pact Rust Core có cơ chế ép kiểu tự động (Type Coercion) và có thể vẫn đánh giá là hợp lệ.
- **Giải pháp xử lý:** Để kiểm chứng lỗi Type Mismatch một cách tuyệt đối và phản ánh đúng thực tế hiển thị tiền tệ, kịch bản C3 đã cố ý sử dụng chuỗi có ký tự định dạng đặc biệt (`'30.000.000 ₫'`). Điều này giúp kiểm thử viên hoàn toàn kiểm soát hành vi xác thực kiểu dữ liệu, ngăn ngừa rủi ro sai sót trong môi trường thực tế.

##### 5. So Sánh Năng Lực Phát Hiện Breaking Change Giữa 3 Công Cụ
| Tiêu chí so sánh | Postman & Newman (P1–P3) | Karate Framework (K1–K3) | Pact JS CDCT (C1–C3) |
|---|---|---|---|
| **Cơ sở phát hiện lỗi** | So sánh với dữ liệu kỳ vọng viết tĩnh trong test script | So sánh với Fuzzy Matchers trong kịch bản Gherkin | So sánh trực tiếp với **Hợp đồng độc lập do chính Consumer ký** |
| **Phản ứng khi đổi tên trường** | Dễ báo **PASS nhầm** nếu chỉ assert status 200 | Bắt được nếu có schema match, nhưng phải duy trì schema thủ công | **Tự động bắt FAIL 100%**, chỉ rõ chính xác trường bị thiếu |
| **Phản ứng khi thêm trường mới** | Có thể bị fail nếu dùng strict schema | Dễ bị fail nếu dùng exact match `match response ==` | **PASS an toàn** (Tự động bỏ qua trường thừa không cam kết) |
| **Vai trò trong CI/CD** | Báo cáo kiểm thử sau khi đã deploy môi trường test | Báo cáo kiểm thử hồi quy tích hợp E2E | **Deployment Gate (`can-i-deploy`)** chặn deploy ngay tại khâu Provider build |

---

## 5. Phần IV — Ứng Dụng AI Agent Trong API & Contract Testing

### 5.1. Quy trình Human-in-the-Loop

Nhóm triển khai mô hình cộng tác giữa AI và Kỹ sư kiểm thử theo chuẩn **AI-Integrated Work**:

```text
[ OpenAPI 3.0 Spec ] + [ AI Testing Skill ]
               |
               v
      ( AI Prompt / Agent )
               |
               v
  [ Test Matrix & Scaffold Tests ]
               |
               v
  [ Human Reviewer Thẩm Định & Bổ Sung Business Rules ]
               |
               v
  [ Test Suite Chính Thức (Karate / Postman) ]
```

### 5.2. Thực nghiệm sinh test từ OpenAPI 3.0 (eshop.openapi.yaml)
- **Đầu vào:** File đặc tả [`specs/eshop.openapi.yaml`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/specs/eshop.openapi.yaml) và Agent Skill [`tests/ai-agent/skills/api-test-design/SKILL.md`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/ai-agent/skills/api-test-design/SKILL.md).
- **Thực thi:** AI phân tích endpoint `POST /api/coupons/apply` và sinh ma trận ca kiểm thử (Test Matrix) gồm 8 trường hợp: Happy path, Mã không tồn tại, Mã hết hạn, Đơn hàng chưa đạt giá trị tối thiểu, SQL injection trong mã coupon.

### 5.3. Đánh giá ưu điểm và phân tích các Failure Modes của AI

| Khía cạnh đánh giá | Điểm mạnh của AI (Pros) | Giới hạn & Điểm yếu (Failure Modes / Cons) |
|---|---|---|
| **Tốc độ sinh mã** | Sinh toàn bộ khung ca test (scaffold) và schema assertions cho hàng chục endpoints chỉ trong vài giây. | Mã sinh ra đôi khi dùng các thư viện cú pháp cũ hoặc không khớp runner cấu hình sẵn. |
| **Bao phủ Schema** | Bắt trọn vẹn 100% các kiểu dữ liệu và thuộc tính bắt buộc khai báo trong YAML. | **Hoàn toàn mù mờ về logic nghiệp vụ ngầm (Business Rules)**: Ví dụ AI không biết một coupon chỉ dùng được 1 lần/user nếu spec không ghi rõ. |
| **Kiểm thử biên (Edge)** | Đề xuất tốt các giá trị biên thông thường (chuỗi rỗng, số 0). | Thường bỏ qua các lỗi phức tạp về Race Condition hoặc Deadlock dữ liệu. |

> **Kết luận:** AI là công cụ tăng tốc tuyệt vời (tiết kiệm $\approx 70\%$ thời gian boilerplate), nhưng Kỹ sư QA bắt buộc phải giữ vai trò chốt chặn (*Human-in-the-loop*) để thẩm định logic nghiệp vụ.

---

## 6. Phần V — Phân Tích Sự Cố Thường Gặp & Cách Khắc Phục (Troubleshooting)

### 6.1. Bảng phân tích sự cố và giải pháp khắc phục chuẩn

| Công cụ | Sự cố phổ biến (Failure Modes) | Nguyên nhân gốc rễ | Giải pháp khắc phục chuẩn |
|---|---|---|---|
| **Postman / Newman** | Lỗi 401 Unauthorized hàng loạt khi chạy Newman | Token lưu ở biến Global bị ghi đè hoặc hết hạn giữa chừng | Thiết lập Pre-request Script tự động gọi API Login lấy token mới ở cấp Collection |
| **Postman / Newman** | Newman chạy sai bộ dữ liệu CSV | Header file CSV chứa ký tự ẩn (BOM UTF-8) hoặc khoảng trắng thừa | Kiểm tra header file CSV bằng VS Code, loại bỏ BOM |
| **Postman / Newman** | Số test đỏ tăng bất thường khi chạy lại (22 thay vì 18) | Dữ liệu và giỏ hàng của lần chạy trước còn lại trong cơ sở dữ liệu | Khởi động lại server trước mỗi lần chạy; trên CI mỗi job dùng một máy mới |
| **Postman / Newman (CI)** | `ENOENT: no such file or directory` khi chạy Newman | Đường dẫn collection trong workflow sai (collection nằm trong `tests/postman/collections/`) | Khai báo đúng đường dẫn trong `matrix.file` |
| **Postman / Newman (CI)** | Job luôn đỏ dù chỉ có lỗi của SUT | Newman trả mã thoát khác 0 khi có test đỏ | Dùng `--suppress-exit-code` và đọc báo cáo HTML trong Artifacts |
| **Karate** | Lỗi kết nối `Connection Refused: localhost:3000` | Backend SUT chưa được khởi động trước khi chạy lệnh Maven | Cấu hình Hook trong Karate hoặc chạy `./run_servers.sh` trước khi chạy test |
| **Karate** | `match each response` thất bại ngẫu nhiên | Một số phần tử trong cơ sở dữ liệu bị thiếu trường hoặc null | Dùng matcher dạng tùy chọn: `stock: '##number'` (chấp nhận số hoặc null) |
| **Karate** | Kịch bản K3 thất bại do lỗi 403 `Tài khoản đã bị khóa` | SUT EShop tự động khóa tài khoản 3 phút nếu `login_attempts >= 3` khi chạy lặp lại | Khởi tạo tài khoản động theo timestamp (`karate_k3_<timestamp>@eshop.com`) tại Step 1 kịch bản K3 |
| **Karate (CI/CD)** | Lỗi `Connection Refused: localhost:3000` trên GitHub Actions | Backend Node.js chưa kịp nạp SQLite và mở cổng 3000 khi lệnh Maven đã chạy | Bổ sung bước Readiness Healthcheck qua vòng lặp `curl` (timeout 30s) trước khi gọi `mvn test` |
| **Pact JS** | Verification thất bại do sai lệch dữ liệu động | Dữ liệu ngày tháng (timestamp) hoặc ID tự tăng thay đổi giữa các lần chạy | Sử dụng Matchers dạng type (`like()`, `iso8601DateTime()`) thay vì so sánh giá trị cứng |
| **Pact JS** | Port 1234 bị chiếm dụng khi chạy Consumer test | Tiến trình Pact Mock Server của lần chạy trước chưa tắt hẳn | Chạy lệnh `npx kill-port 1234` hoặc khởi động lại terminal |
| **Pact JS (C3)** | Kiểm thử Type Mismatch báo PASS giả (False Positive) | Lõi Pact Rust Core FFI tự động ép kiểu (Coercion) chuỗi thuần chữ số thành integer | Sử dụng chuỗi định dạng tiền tệ chuyên biệt (`'30.000.000 ₫'`) để kiểm soát chặt chẽ việc chặn kiểu String |

---

## 7. Phần VI — Quản Lý Dự Án, Minh Chứng Đóng Góp & AI Policy

### 7.1. Bảng phân công 4 giai đoạn & Tiến độ
Nhóm tuân thủ nghiêm ngặt mô hình xoay vòng công việc (Cross-functional) và review chéo được ghi nhận trong bảng Kanban Notion và Gantt chart:
- **Giai đoạn 1 (W02 - W03):** Khảo sát lý thuyết, thiết lập repository, meeting GV lần 1 (Hoàn thành 100%).
- **Giai đoạn 2 (W03 - W05):** Triển khai mã nguồn kiểm thử Postman, Karate, Pact, và kịch bản AI (Hoàn thành 100%).
- **Giai đoạn 3 (W06):** Hoàn thiện Slide, đóng gói Báo cáo tổng hợp W06, quay video demo (Đạt $\ge 90\%$ tiến độ).
- **Giai đoạn 4 (W07 - W12):** Trình bày thử trước GV, seminar chính thức và nộp bản hiệu chỉnh cuối kỳ.

### 7.2. Minh chứng Git Commits cá nhân
100% thành viên tham gia commit bằng tài khoản Git cá nhân trên GitHub:
- **Nguyễn Hoàng Anh Tú (`faker26052005-lgtm`):** Phụ trách Pact C1/C2, Newman P3, Middleware Backend Request Logger, Slide Markdown, Quản lý hồ sơ nhóm.
- **Nguyễn Quốc Kỳ (`quocky05`):** Phụ trách Karate Setup, Feature K1, K2, K3, Tích hợp GitHub Actions CI Pipeline (`karate-ci.yml` - commit `2fc00df`), Refactor kịch bản K2 bắt lỗi SUT (commit `413f2ec`), Thực nghiệm Pact Breaking Change C3.
- **Hà Quốc Kiên (`kienha5`):** Phụ trách Postman Collection P1, P2, Data-driven CSV, Thực nghiệm AI Agent OpenAPI.

### 7.3. Cam kết AI Policy & Tuyên bố liêm chính học thuật
- Nhóm sử dụng công cụ AI (ChatGPT, Claude, Gemini) để hỗ trợ tra cứu tài liệu và sinh khung ca kiểm thử theo đúng danh mục **AI Use Category 5 (AI-Integrated Work)** của nhà trường.
- Mọi nội dung, mã nguồn và kết quả kiểm thử đều do sinh viên trực tiếp chạy, đối soát và chịu trách nhiệm 100%. Không sao chép nguyên văn văn bản từ AI mà không qua biên tập của con người.

---

## 8. Phần VII — Kết Luận & Tài Liệu Tham Khảo

### 8.1. Kết luận
Seminar **T06: API & Contract Testing** đã giúp nhóm nắm vững cả về chiều sâu lý thuyết lẫn kỹ năng thực chiến tự động hóa kiểm thử phần mềm. Việc kết hợp hài hòa giữa **API Functional Testing** (Postman/Karate) và **Consumer-Driven Contract Testing** (Pact) tạo nên một lá chắn vững chắc giúp các đội ngũ kỹ sư tự tin phát hành phần mềm liên tục mà không lo sợ rủi ro gãy vỡ hệ thống.

### 8.2. Tài liệu tham khảo
1. Mark Winteringham, *API Testing in Action*, Manning Publications, 2022.
2. Pact Documentation, *Consumer Driven Contracts*, [https://docs.pact.io/](https://docs.pact.io/).
3. Karate Framework Official Guide, [https://github.com/karatelabs/karate](https://github.com/karatelabs/karate).
4. Postman Learning Center, *Newman CLI & Continuous Integration*, [https://learning.postman.com/](https://learning.postman.com/).
5. Martin Fowler, *GivenWhenThen & Consumer-Driven Contracts*, martinfowler.com.
6. FIT@HCMUS, *T06 API & Contract Testing Specification & Seminar Master Guide*, 2026.
