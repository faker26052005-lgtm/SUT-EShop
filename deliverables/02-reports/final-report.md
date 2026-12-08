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
3. [Phần II — Khảo Sát, Sàng Lọc & Lựa Chọn Công Cụ](#3-phần-ii--khảo-sát-sàng-lọc--lựa-chọn-công-cụ)
   - [3.1. Bối cảnh hệ thống SUT EShop & Bộ tiêu chí đánh giá công cụ](#31-bối-cảnh-hệ-thống-sut-eshop--bộ-tiêu-chí-đánh-giá-công-cụ)
   - [3.2. Khảo sát toàn cảnh các công cụ theo 2 nhóm](#32-khảo-sát-toàn-cảnh-các-công-cụ-theo-2-nhóm)
   - [3.3. Sàng lọc ứng viên & Biện minh lý do lựa chọn cụ thể](#33-sàng-lọc-ứng-viên--biện-minh-lý-do-lựa-chọn-cụ-thể)
   - [3.4. Khi nào Contract Testing bổ trợ vs thay thế API Testing truyền thống?](#34-khi-nào-contract-testing-bổ-trợ-vs-thay-thế-api-testing-truyền-thống)
   - [3.5. Cây quyết định lựa chọn công cụ (Decision Tree)](#35-cây-quyết-định-lựa-chọn-công-cụ-decision-tree)
4. [Phần III — Triển Khai Thực Hành Trên Hệ Thống SUT EShop](#4-phần-iii--triển-khai-thực-hành-trên-hệ-thống-sut-eshop)
   - [4.1. Giới thiệu hệ thống kiểm thử SUT EShop](#41-giới-thiệu-hệ-thống-kiểm-thử-sut-eshop)
   - [4.2. Công cụ 1 — Postman & Newman (Kịch bản P1, P2, P3)](#42-công-cụ-1--postman--newman-kịch-bản-p1-p2-p3)
     - [4.2.1. Giới thiệu Postman & Newman](#421-giới-thiệu-postman--newman)
     - [4.2.2. Khái niệm và kiến thức nền tảng](#422-khái-niệm-và-kiến-thức-nền-tảng)
     - [4.2.3. Luồng và cách thức hoạt động](#423-luồng-và-cách-thức-hoạt-động)
     - [4.2.4. Tích hợp vào dự án & CI/CD Pipeline](#424-tích-hợp-vào-dự-án--cicd-pipeline)
     - [4.2.5. Thiết kế kịch bản kiểm thử cho EShop (P1, P2, P3)](#425-thiết-kế-kịch-bản-kiểm-thử-cho-eshop-p1-p2-p3)
     - [4.2.6. Kết quả thực thi và phân tích](#426-kết-quả-thực-thi-và-phân-tích)
     - [4.2.7. Lợi thế và đánh đổi](#427-lợi-thế-và-đánh-đổi)
     - [4.2.8. Checklist: Khi nào nên / không nên dùng Postman & Newman](#428-checklist-khi-nào-nên--không-nên-dùng-postman--newman)
     - [4.2.9. Best Practices & 3 Bẫy Kỹ Thuật (Failure Modes)](#429-best-practices--3-bẫy-kỹ-thuật-failure-modes)
     - [4.2.10. Kết luận và hướng phát triển](#4210-kết-luận-và-hướng-phát-triển)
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
     - [4.4.1. Giới thiệu Pact JS & Consumer-Driven Contract Testing (CDCT)](#441-giới-thiệu-pact-js--consumer-driven-contract-testing-cdct)
     - [4.4.2. Khái niệm và kiến thức nền tảng](#442-khái-niệm-và-kiến-thức-nền-tảng)
     - [4.4.3. Luồng và cách thức hoạt động](#443-luồng-và-cách-thức-hoạt-động)
     - [4.4.4. Tích hợp vào dự án & CI/CD Pipeline](#444-tích-hợp-vào-dự-án--cicd-pipeline)
     - [4.4.5. Thiết kế kịch bản kiểm thử cho EShop (C1, C2, C3)](#445-thiết-kế-kịch-bản-kiểm-thử-cho-eshop-c1-c2-c3)
     - [4.4.6. Kết quả thực thi và phân tích](#446-kết-quả-thực-thi-và-phân-tích)
     - [4.4.7. Lợi thế và đánh đổi](#447-lợi-thế-và-đánh-đổi)
     - [4.4.8. Checklist: Khi nào nên / không nên dùng Pact JS](#448-checklist-khi-nào-nên--không-nên-dùng-pact-js)
     - [4.4.9. Best Practices & 3 Bẫy Kỹ Thuật (Failure Modes)](#449-best-practices--3-bẫy-kỹ-thuật-failure-modes)
     - [4.4.10. Kết luận và hướng phát triển](#4410-kết-luận-và-hướng-phát-triển)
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
   - **Postman & Newman CLI:** Xây dựng hai bộ sưu tập kiểm thử (`v3.1` và `00 RUN ALL`) với kỹ thuật Token Chaining, JSON Schema Checkpoints, Data-Driven CSV và tự động hóa Newman CLI trên CI (`postman-ci.yml`), qua đó **phát hiện 42 lỗi (`B1–B42`) và 3 ghi nhận bảo mật (`O2–O4`)** trên SUT EShop (P1, P2, P3).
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

## 3. Phần II — Khảo Sát, Sàng Lọc & Lựa Chọn Công Cụ

> **Tư liệu nghiên cứu nền:** Phần khảo sát và biện minh lựa chọn công cụ được tổng hợp từ hồ sơ nghiên cứu tiền kỳ của nhóm tại [`tools-comparison-matrix.md`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/02-reports/research/tools-comparison-matrix.md), [`api-contract-testing-tools-research.md`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/02-reports/research/api-contract-testing-tools-research.md), [`tool-research-overview.md`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/02-reports/research/tool-research-overview.md) và [`theory-api-contract-testing.md`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/02-reports/research/theory-api-contract-testing.md), đối chiếu trực tiếp với đề bài [`T06_Topic_Specification.md`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/00-requirements/T06_Topic_Specification.md).

### 3.1. Bối cảnh hệ thống SUT EShop & Bộ tiêu chí đánh giá công cụ

#### 1.1. Đặc thù kiến trúc đa kênh (`1 Provider – 3 Consumers`) của EShop
Khác với một ứng dụng đơn khối nội bộ, hệ thống thương mại điện tử **EShop** được tổ chức theo mô hình **một nhà cung cấp API phục vụ đồng thời nhiều khách hàng tiêu thụ có vòng đời phát hành khác nhau**:

| Thành phần hệ thống | Công nghệ thực tế | Vai trò kiến trúc | Đặc thù vòng đời phát hành |
|---|---|---|---|
| **Backend API (`backend/`)** | Node.js + Express + SQLite | **Provider** duy nhất | Triển khai tập trung tại cổng `3000`, thay đổi nhanh theo từng sprint |
| **Web Storefront (`frontend-web/`)** | React + Vite + Tailwind CSS | **Consumer 1** | Cập nhật tức thời qua máy chủ web/CDN khi phát hành bản mới |
| **Admin Portal (`frontend-admin/`)** | React + Vite + Tailwind CSS | **Consumer 2** | Gọi các endpoint quản trị đặc quyền (`/api/admin/*`) |
| **Mobile App (`frontend-mobile/`)** | React Native + Expo | **Consumer 3 (Nhạy cảm nhất)** | Chịu kiểm duyệt App Store/Google Play; người dùng giữ bản cũ ngoài thị trường nhiều tháng nên rất dễ crash khi xảy ra *API Drift* |

Bên cạnh đó, ở thời điểm khởi đầu đồ án, tài liệu giao tiếp đi kèm SUT chỉ là tệp Markdown mô tả ngắn gọn ([`specs/api_specification.md`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/specs/api_specification.md)) — nêu danh sách 30 endpoint và request cơ bản nhưng hầu như chưa đặc tả chi tiết cấu trúc JSON phản hồi hay toàn bộ mã lỗi thực tế.

#### 1.2. Năm tiêu chí sàng lọc công cụ theo bối cảnh EShop & Yêu cầu T06
Để lựa chọn công cụ đúng trọng tâm thay vì chọn theo cảm tính, nhóm thiết lập **5 tiêu chí đánh giá**:
1. **Tương thích Tech Stack (`JS/Node.js`):** Ưu tiên công cụ hòa nhập tự nhiên với hệ sinh thái Node.js/React/React Native của EShop, hạn chế khóa chặt (*technology lock-in*) vào hệ sinh thái khác nếu không cần thiết.
2. **Phủ trọn hai trường phái cốt lõi của đề tài T06:** Đề tài yêu cầu thực hành song song **API Functional/E2E Testing** (Postman, Karate hoặc REST Assured) và **Contract Testing** (Pact hoặc giải pháp tương đương), đồng thời trả lời câu hỏi khi nào hai hướng này bổ trợ hay thay thế nhau.
3. **Chi phí hạ tầng & Đường cong học tập:** Dễ triển khai cục bộ trong phạm vi 4–6 tuần của môn học mà không phải dựng cụm dịch vụ quá nặng nề.
4. **Năng lực tự động hóa CI/CD & Quản lý phiên bản (Git):** Chạy được ở chế độ không giao diện (*headless*), trả `exit code` rõ ràng cho GitHub Actions và xuất báo cáo làm minh chứng.
5. **Khả năng kết hợp với AI-Augmented Testing:** Thuận lợi tiếp nhận đầu vào từ tệp `OpenAPI 3.0` do AI chuyển đổi và hỗ trợ sinh khung kịch bản cho giai đoạn *Human-in-the-Loop* (Phần IV).

---

### 3.2. Khảo sát toàn cảnh các công cụ theo 2 nhóm

Trước khi chốt bộ công cụ triển khai thực hành, nhóm tiến hành khảo sát diện rộng các công cụ chủ đạo trên thị trường theo **2 nhóm bài toán** riêng biệt:

#### 2.1. Nhóm công cụ Kiểm thử API Chức năng, Lược đồ & Tự động hóa E2E

| Công cụ | Mô hình & Ngôn ngữ | Đặc điểm kỹ thuật chính | Vị thế trong khảo sát T06 |
|---|---|---|---|
| **Postman & Newman CLI** | GUI kết hợp JS Sandbox (`pm.*`, Chai.js BDD, `ajv` JSON Schema); Newman chạy trên Node.js | Thăm dò trực quan cực nhanh, lưu *Saved Examples*, hỗ trợ Chained Token, Data-driven CSV và `pm.sendRequest`. | Đề xuất chính trong T06 cho bước khảo sát & collection nền tảng. |
| **Karate Framework** | Gherkin BDD DSL (`.feature`) chạy trên JVM (Maven/Gradle + JUnit 5) | Kiến trúc 2 tầng **loại bỏ 100% Java Glue Code & POJO**; tích hợp sẵn HTTP Client, `match each`, Fuzzy Matchers (`#number`), `callonce` và HTML report kèm HTTP Wire Logs. | Một trong hai lựa chọn chuyển đổi kịch bản trọng yếu của T06. |
| **REST Assured** | Java Fluent API DSL tích hợp JUnit/TestNG (nhánh `5.5.x` / `6.0.x` Java 17+) | Mạnh về kiểm soát OOP, tái sử dụng class `BaseTest` và debug sâu trong IDE Java; đòi hỏi viết mã Java, POJO/Jackson và nạp file JSON Schema ngoài. | Đối thủ trực tiếp với Karate trong cặp lựa chọn *"REST Assured hoặc Karate"* của T06. |
| **Nhóm bổ trợ (`Schemathesis`, `Portman`, `Bruno`)** | CLI / Property-based Fuzzing (Python), OpenAPI-to-Postman (`npm`), Git-native API Client | *Schemathesis* tự sinh test ngẫu nhiên từ OpenAPI để tìm lỗi `500` và lệch schema; *Portman* tự bơm test schema vào Postman collection; *Bruno* lưu collection thành tệp `.bru` thân thiện Git. | Công cụ bổ trợ / hướng mở rộng (riêng Schemathesis được nhóm tách thành nhánh nghiên cứu chuyên sâu riêng). |

#### 2.2. Nhóm công cụ Kiểm thử Hợp đồng (Contract Testing)

| Công cụ | Trường phái hợp đồng | Nguồn chân lý (Source of Truth) | Hạ tầng & Hỗ trợ đa nền tảng | Rào cản chính với EShop |
|---|---|---|---|---|
| **Pact (`pact-js`) + Pact Broker / PactFlow** | **CDCT** (Consumer-Driven) & hỗ trợ **BDCT** | Tệp Pact JSON sinh trực tiếp từ code test phía Consumer (`EShopMobile`) | Đa ngôn ngữ (JS/TS, Swift, Kotlin, Java, Go, Python); chạy local bằng `Verifier` hoặc mở rộng qua Pact Broker (`can-i-deploy`). | Cần nắm vững tư duy Consumer-Driven và viết `stateHandlers` phía Backend. |
| **Spring Cloud Contract** | Thiên về **Provider-Driven** (Producer-led) | Groovy DSL hoặc YAML đặt tại repo Provider | **Khóa chặt hệ sinh thái JVM / Spring Boot**; phát sinh JUnit test và WireMock JAR stubs. | Không tương thích backend Node.js và client React Native của EShop. |
| **Specmatic** | **Contract-Driven (Spec-First)** | Tệp đặc tả chuẩn **OpenAPI 3.0**, AsyncAPI hoặc GraphQL | Độc lập ngôn ngữ (chạy qua CLI/Docker); kiểm tra tương thích ngược giữa 2 phiên bản spec. | Phụ thuộc tuyệt đối vào tệp OpenAPI YAML đầy đủ từ đầu; ít thể hiện rõ tư duy *Consumer-Driven* riêng từng client. |
| **Microcks** | **Mock-First & Specification Conformance** | OpenAPI, AsyncAPI, GraphQL, Protobuf, Postman Collections | Nền tảng CNCF hỗ trợ cả REST và Event-driven (Kafka), có Web Dashboard trực quan. | Yêu cầu dựng Docker Compose nặng (Microcks + MongoDB + Keycloak); thiên về API Mocking tổng quát hơn CDCT per-consumer. |
| **Postman + JSON Schema** | **Schema Conformance Testing** | JSON Schema Draft-07 viết tay (hoặc qua Portman) trong `Tests` script | Cực nhẹ (Postman Desktop + Newman CLI), chạy thuần Node.js. | **Không phải CDCT thực thụ:** thiếu khái niệm hợp đồng theo từng Consumer, không có Broker và dễ mất đồng bộ khi không bảo trì schema tay. |

---

### 3.3. Sàng lọc ứng viên & Biện minh lý do lựa chọn cụ thể

#### 3.1. Bảng sàng lọc ứng viên: Quyết định Chọn / Loại trên bối cảnh EShop
Áp dụng 5 tiêu chí ở Mục `3.1.2` lên toàn bộ danh sách công cụ khảo sát, nhóm đưa ra quyết định sàng lọc tường minh như sau:

| Công cụ | Nhóm bài toán | Quyết định | Lý do cụ thể (Chọn / Loại / Tham chiếu) |
|---|---|:---:|---|
| **Postman & Newman** | Functional, Schema & Security API | **✅ Chọn (Công cụ 1)** | Ngưỡng tiếp cận bằng `0`; giải quyết nhanh việc khảo sát 30+1 endpoint chưa rõ schema thật của `api_specification.md`, lưu *Saved Examples*, chạy `00 RUN ALL` và tích hợp CI thuần Node.js (`postman-ci.yml`). |
| **Karate Framework** | Automated E2E & Regression API | **✅ Chọn (Công cụ 2)** | Vượt qua REST Assured nhờ loại bỏ 100% mã Java boilerplate/POJO, diễn đạt luồng stateful 7 bước và kiểm tra mảng (`match each` + `#number`) cực gọn bằng Gherkin DSL, sẵn báo cáo HTTP Wire Logs. |
| **REST Assured** | Automated API (Java DSL) | **❌ Loại khỏi bộ chính** | Cân nhắc cùng cặp với Karate; bị loại vì dự án EShop không sử dụng Java trong tầng ứng dụng (Backend là Node.js, Frontend là React), việc ép đội ngũ viết POJO & Step Definitions bằng Java làm tăng chi phí bảo trì không cần thiết. |
| **Pact JS (`pact-js`)** | Consumer-Driven Contract Testing | **✅ Chọn (Công cụ 3)** | Khớp 100% stack JavaScript/Node.js của cả `EShopBackend` và `EShopMobile` (React Native); giải quyết đúng điểm đau Mobile kẹt phiên bản cũ và chứng minh trọn vẹn luồng 3 pha chặn Breaking Change. |
| **Spring Cloud Contract** | Contract Testing (JVM) | **❌ Loại** | **Technology lock-in vào Spring Boot/JVM**; không có thành phần Java nào trong SUT EShop và việc tích hợp WireMock JAR stubs cho React Native Mobile gây phức tạp dư thừa. |
| **Specmatic** | Contract-Driven (OpenAPI-first) | **❌ Loại khỏi vai chính** | Đòi hỏi tệp OpenAPI YAML chuẩn chỉnh ngay từ đầu (trong khi EShop khởi đầu từ Markdown thiếu response schema) và không minh họa trực quan cơ chế từng Consumer tự ký hợp đồng (`providerStates`) như Pact. |
| **Microcks** | API Mocking & Conformance | **❌ Loại** | Hạ tầng Docker Compose (MongoDB + Keycloak) quá nặng so với quy mô đồ án 4–6 tuần; thiên về giả lập tập trung hơn là cô lập hợp đồng theo từng Consumer (`Mobile` vs `Web`). |
| **Schemathesis / Portman / Bruno** | Bổ trợ OpenAPI & Git-native | **🔄 Tham chiếu mở rộng** | Đóng vai trò bổ trợ/nghiên cứu chuyên biệt (không đưa vào 3 công cụ triển khai chính ở Phần III để giữ độ sâu đồng đều; riêng phần AI sinh test từ OpenAPI được trình bày ở Phần IV). |

#### 3.2. Lý giải chi tiết kiến trúc phối hợp của bộ 3 công cụ được chọn
Nhóm không chọn 3 công cụ một cách rời rạc mà ghép thành **3 lớp bảo vệ nối tiếp nhau** cho hệ thống EShop:
1. **Công cụ 1 — Postman & Newman (Lớp Khảo sát & Quét lỗi diện rộng — P1, P2, P3):** Khởi đầu từ `api_specification.md`, gửi request thật tới toàn bộ 30 endpoint + 1 endpoint Mobile phát hiện ngoài spec (`POST /api/coupon-usage`), ghi nhận mẫu response làm cơ sở cho OpenAPI/Pact, đồng thời viết bộ test tổng hợp theo SRS để quét sâu lỗi nghiệp vụ và bảo mật.
2. **Công cụ 2 — Karate Framework (Lớp Tự động hóa E2E & Kiểm thử Đặc tả trên Git — K1, K2, K3):** Chuyển hóa các kịch bản trọng tâm (danh mục sản phẩm, truy vấn theo phân vùng ID, chuỗi mua hàng xác thực 7 bước và bảo mật `401`) sang mã kịch bản `.feature` sạch sẽ, dễ review Pull Request, có sẵn HTTP Wire Logs cho CI/CD (`karate-ci.yml`).
3. **Công cụ 3 — Pact JS (Lớp Chốt chặn Hợp đồng Consumer–Provider — C1, C2, C3):** Đứng tại ranh giới giữa `EShopMobile` và `EShopBackend`, tách hẳn việc kiểm chứng tương thích khỏi E2E để chặn ngay Breaking Change (`price` $\rightarrow$ `unit_price`, hoặc đổi kiểu chuỗi) trước khi phát hành, không phụ thuộc môi trường toàn hệ thống. *(Về hạ tầng lưu trữ hợp đồng, nhóm triển khai Local Verification bằng `Verifier` và bộ điều phối `pact-c3-runner.js` để đảm bảo tính tự chủ 100% khi chạy local/CI, đồng thời thiết kế sẵn lộ trình kết nối PactFlow/Pact Broker với `can-i-deploy` ở quy mô doanh nghiệp).*

#### 3.3. Ma trận so sánh kỹ thuật 8 tiêu chí cho bộ 3 công cụ được chọn

| # | Tiêu chí đánh giá | Postman & Newman | Karate Framework | Pact JS (CDCT) |
|:---:|---|---|---|---|
| **1** | **Mục tiêu cốt lõi** | Khảo sát API, kiểm thử chức năng, schema & bảo mật diện rộng | Tự động hóa hồi quy, kiểm chứng đặc tả & luồng E2E stateful | Kiểm thử hợp đồng giao tiếp độc lập giữa Consumer & Provider |
| **2** | **Cú pháp / Format** | JavaScript (GUI + Script Sandbox) | Gherkin BDD DSL (Cucumber-like, `.feature`) | JavaScript / TypeScript (Code-first + Mocha/Chai) |
| **3** | **Cơ chế Assertions** | Chai.js BDD (`pm.test()`, `pm.expect()`) + JSON Schema | Native Fuzzy Matchers (`match each`, `#number`, `#string`) | Pact Matchers (`integer()`, `string()`, `like()`) |
| **4** | **Data-Driven / State** | File CSV/JSON qua Runner & Newman (`-d`) | Bảng `Examples` trực tiếp hoặc `read('*.csv')` | Khởi tạo tiền điều kiện qua `providerStates` & `stateHandlers` |
| **5** | **Khả năng bắt API Drift** | Kém (chỉ phát hiện khi SUT online & bảo trì schema tay) | Trung bình–Khá nếu viết schema chặt, nhưng vẫn cần SUT thật | **Tuyệt vời** (Bắt lỗi trực tiếp từ hợp đồng do Consumer ký) |
| **6** | **Tích hợp CI/CD** | Newman CLI + `htmlextra` trên `.github/workflows/postman-ci.yml` | Maven Surefire + Healthcheck Polling trên `karate-ci.yml` | Exit Code Deployment Gate (`verify.js`, `pact-c3-runner.js`); mở rộng Pact Broker (`can-i-deploy`) |
| **7** | **Độ phức tạp cài đặt** | Cực thấp (Postman Desktop / npm `newman`) | Trung bình (cần cài thêm JDK 17 + Maven trên dự án JS) | Trung bình đến cao (cần tư duy CDCT & đồng bộ `stateHandlers`) |
| **8** | **Tài nguyên tiêu tốn** | Thấp khi chạy Newman, nặng khi mở GUI | Rất nhẹ khi chạy headless, có overhead khởi động JVM (~2–3s) | Cực nhẹ (Mock Server cục bộ & lõi Rust FFI) |

---

### 3.4. Khi nào Contract Testing bổ trợ vs thay thế API Testing truyền thống?

Đây là câu hỏi trọng tâm của đề tài T06. Từ lý thuyết nền tảng ([Phần I](#25-phân-biệt-schema-testing-vs-contract-testing)) và kết quả đối chiếu các công cụ, nhóm rút ra ranh giới rõ ràng: **Contract Testing (Pact JS) bổ trợ chiến lược cho API Testing truyền thống (Postman, Karate), KHÔNG thay thế hoàn toàn.**

| Khía cạnh kiểm chứng | Postman & Karate (API Functional & E2E) | Pact JS (CDCT) | Vai trò kết hợp |
|---|---|---|---|
| **Công thức & Luật nghiệp vụ** (VD: tính giảm giá `B4`, giỏ hàng `B19–B20`) | **Bắt buộc phải có** (kiểm tra logic xử lý bên trong Backend trên dữ liệu thật) | Không kiểm tra (chỉ kiểm tra cấu trúc & kiểu dữ liệu trả về) | API Functional Test giữ vai trò kiểm chứng đúng nghiệp vụ SRS |
| **An toàn & Phân quyền** (VD: SQLi `B17`, leo quyền RBAC `B5`, JWT `O3`) | **Bắt buộc phải có** (gửi payload độc hại & token sai quyền tới SUT thật) | Không bao phủ kiểm thử tấn công hay phân quyền diện rộng | Postman/Karate đảm nhận toàn bộ Security Negative Testing |
| **Luồng nhiều bước có trạng thái** (VD: K3 Register $\rightarrow$ Checkout $\rightarrow$ Orders) | **Sở trường của Karate** (truyền token động & đối chiếu DB qua 7 bước) | Mỗi interaction độc lập; giả lập tiền điều kiện bằng `providerStates` | Karate kiểm chứng tính thông suốt của luồng nghiệp vụ E2E |
| **Tương thích nhiều phiên bản Consumer & Chống Breaking Change** | Dễ *PASS giả* khi chỉ check HTTP `200` hoặc quên cập nhật schema tay | **Bắt buộc phải có** (chỉ rõ chính xác Consumer nào gãy, trường nào thiếu) | Pact JS thay thế phần E2E kiểm tra tương thích nặng nề ở tầng tích hợp |
| **Khả năng xóa bỏ trường cũ an toàn** (*Safe Dead Code Removal*) | Không trả lời được trường nào đang bị client cũ phụ thuộc | **Giải quyết triệt để** thông qua tập hợp đồng của các Consumer | Pact cho phép Backend dọn mã thừa với độ tin cậy cao |

**Kết luận nguyên tắc phối hợp:**
- Dùng **Schema/Functional Testing (Postman, Karate)** ngay từ đầu để khám phá API, kiểm chứng toàn bộ quy tắc nghiệp vụ, bảo mật và luồng dữ liệu E2E trên SUT thật.
- Dùng **CDCT (Pact JS)** tại ranh giới giao tiếp khi hệ thống có nhiều Consumer độc lập (đặc biệt là Mobile App khó ép cập nhật) để thay thế các bài test E2E chậm chạp chỉ nhằm kiểm tra tương thích payload, tạo **Deployment Gate** nhanh và ổn định trước khi phát hành.

---

### 3.5. Cây quyết định lựa chọn công cụ (Decision Tree)

![Cây quyết định lựa chọn công cụ Kiểm thử API & Contract](images/01-tool-decision-tree.svg)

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
*Người thực hiện chính: Hà Quốc Kiên (MSSV: 23120056) — P1, P2*  
*Đồng thực hiện & Tự động hóa CI/CD (P3): Nguyễn Hoàng Anh Tú (MSSV: 23120183)*  
*Mã nguồn & Bộ sưu tập kiểm thử:* [`tests/postman/`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/postman) · *Báo cáo chi tiết:* [`Postman_Test_Report.md`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/02-reports/Postman_Test_Report.md)

---

#### 4.2.1. Giới thiệu Postman & Newman

##### 1.1. Bản chất của Postman & Newman
**Postman** là nền tảng phát triển và kiểm thử API (API Platform) kết hợp giữa **giao diện đồ họa trực quan (GUI)** và **môi trường thực thi JavaScript Sandbox (Postman Runtime)** tích hợp thư viện khẳng định hành vi **Chai.js BDD**. Bên cạnh khả năng gửi và lưu trữ request mẫu phục vụ thăm dò, Postman cho phép gắn script tiền xử lý (`Pre-request`) và script kiểm chứng hậu xử lý (`Post-response / Tests`) ngay trên từng request hoặc thư mục.

**Newman** là công cụ dòng lệnh (CLI Companion) chạy trên nền tảng Node.js, dùng chính lõi **Postman Runtime** để thực thi toàn bộ một tệp Collection JSON ở chế độ không giao diện (*headless*). Kết hợp với plugin `newman-reporter-htmlextra`, Newman biến các bộ sưu tập request trên giao diện thành **bài kiểm thử tự động có mã thoát (`exit code`)** và báo cáo HTML trực quan sẵn sàng nhúng vào đường ống CI/CD.

##### 1.2. Bài toán giải quyết
Trong giai đoạn đầu xây dựng và khảo sát API của một hệ thống mới (như SUT EShop vốn chỉ có tài liệu đặc tả ngắn gọn tại `specs/api_specification.md` mà chưa mô tả chi tiết cấu trúc JSON phản hồi), đội ngũ phát triển và QA thường gặp ba bài toán thực tiễn:
1. **Khoảng trống giữa đặc tả và hành vi thật:** Kỹ sư cần nhanh chóng gửi thử từng endpoint, quan sát HTTP Status, Headers, Response Body thực tế và lưu lại ví dụ mẫu (*Saved Examples*) làm tài liệu sống (*Living Documentation*) cho cả Frontend lẫn Mobile.
2. **Sự lặp lại thủ công khi chuyển token & dữ liệu:** Việc sao chép thủ công JWT token từ API đăng nhập sang hàng chục request bảo mật tiếp theo (giỏ hàng, thanh toán, quản trị) tốn thời gian và dễ sai sót.
3. **Kiểm thử hồi quy diện rộng chỉ dựa vào HTTP Status:** Nhiều lỗi nghiệp vụ nghiêm trọng (như trả về mật khẩu plaintext, tính sai tiền chiết khấu hoặc bỏ qua phân quyền Admin) vẫn trả về `HTTP 200 OK`.

Postman & Newman giải quyết đồng thời cả ba bài toán trên thông qua:
- **Quản lý biến phân tầng & Chained Token:** Tự động trích xuất và luân chuyển `userToken`, `adminToken`, `orderId` xuyên suốt chuỗi request.
- **Kiểm chứng đa tầng theo đặc tả (4-Layer API Testing):** Kết hợp kiểm tra mã trạng thái, cấu trúc JSON Schema (`ajv`/`tv4`), quy tắc nghiệp vụ và bảo mật ngay trong script JavaScript.
- **Thực thi hàng loạt từ GUI đến CI/CD:** Chạy tuần tự qua Collection Runner, chạy một lần bấm với `pm.sendRequest`, hoặc tự động hóa hoàn toàn qua Newman CLI trên GitHub Actions.

##### 1.3. Vị trí trong kiểm thử API & Phân biệt với các loại hình kiểm thử khác
Trong **Kim tự tháp kiểm thử (Test Pyramid)**, Postman & Newman nằm ở **tầng kiểm thử dịch vụ/API (Service / API Layer)**, đảm nhiệm ba vai trò chính: **Kiểm thử thăm dò (Exploratory API Testing)**, **Kiểm thử chức năng & bảo mật theo đặc tả (Functional & Security API Testing)** và **Kiểm thử hồi quy qua CLI**.

| Khía cạnh | Exploratory & Functional API (Postman & Newman) | Automated E2E Workflow DSL (Karate Framework) | Consumer-Driven Contract Testing (Pact JS) |
|---|---|---|---|
| **Mục tiêu cốt lõi** | Khảo sát hành vi thật của mọi endpoint, lưu response mẫu, kiểm tra chức năng, JSON Schema, Data-driven CSV và bảo mật diện rộng. | Tự động hóa kịch bản hồi quy và luồng tích hợp nhiều bước có trạng thái bằng cú pháp Gherkin DSL dễ bảo trì trên Git. | Đảm bảo tương thích giao tiếp (schema & kiểu dữ liệu) giữa Consumer (`EShopMobile`) và Provider (`EShopBackend`) độc lập. |
| **Môi trường thực thi** | Cần Backend SUT đang chạy thật (kèm DB thật). Có thể chạy trực tiếp trên Postman Desktop hoặc headless qua Newman CLI. | Cần Backend SUT thật và môi trường JVM (JDK 17 + Maven). | Tách biệt hoàn toàn: Consumer test chạy với Mock Server cục bộ; Provider verify từ file hợp đồng JSON tĩnh. |
| **Thế mạnh nổi bật** | Khởi tạo nhanh trên GUI, độ phủ rộng 30+1 endpoint EShop, tích hợp `pm.sendRequest` cho kịch bản quét sâu 42 lỗi. | Không cần mã trung gian/POJO, `match each` ngắn gọn, báo cáo HTML kèm HTTP Wire Logs chi tiết, chạy đa luồng bản địa. | Chặn đứng Breaking Change (đổi tên/sai kiểu trường) trước khi deploy mà không cần chạy toàn hệ thống E2E. |
| **Hạn chế chính** | File export `.json` cồng kềnh khó review Git diff; không chạy song song đa luồng trong 1 lệnh Newman. | Không phù hợp để thăm dò ad-hoc nhanh từng request như GUI; đòi hỏi cài đặt Java/Maven cho dự án thuần JS. | Không kiểm chứng logic tính toán nghiệp vụ bên trong (như công thức giảm giá sai) hay lỗ hổng phân quyền/SQLi. |

##### 1.4. So sánh chi tiết Postman/Newman với Karate Framework, REST Assured và Pact JS
Bảng dưới đây đối chiếu góc độ **vận hành kỹ thuật và bảo trì mã kiểm thử** giữa Postman/Newman với ba công cụ còn lại trong hệ sinh thái kiểm thử API:

| Tiêu chí kỹ thuật | Postman & Newman CLI | Karate Framework | REST Assured (Java) | Pact JS (CDCT) |
|---|---|---|---|---|
| **Cách tiếp cận & Ngôn ngữ** | GUI-first kết hợp JavaScript Sandbox (`pm.*` & Chai.js BDD). | DSL-first theo chuẩn Gherkin (`Given/When/Then`) trên JVM. | Code-first (Java Fluent API) tích hợp JUnit/TestNG. | Code-first (JavaScript/TypeScript + Mocha/Chai). |
| **Tốc độ khởi đầu & Thăm dò** | **Nhanh nhất:** Nhập URL và bấm Send để kiểm tra API tức thì, lưu ngay response mẫu. | Trung bình: Cần khởi tạo project Maven, `pom.xml`, `karate-config.js` và Runner Java. | Chậm hơn: Cần cấu hình Maven/Gradle, lớp POJO và thư viện serialize. | Trung bình: Cần viết Consumer test qua Mock Server và Provider Verifier. |
| **Kiểm chứng JSON Schema** | Khai báo JSON Schema (30–50 dòng cho mỗi object) qua `pm.response.to.have.jsonSchema(schema)`. | Cực gọn với Fuzzy Matchers bản địa (`match each`, `#number`, `#string`). | Phải nạp tệp JSON Schema riêng (`JsonSchemaValidator`) hoặc chuỗi path dài. | Dùng Pact Matchers (`integer()`, `string()`, `like()`) trên các trường Consumer cần. |
| **Quản lý biến & Truyền Token** | Lưu/đọc qua `pm.collectionVariables.set/get` hoặc biến cục bộ JS trong `00 RUN ALL`. | Gán biến trực tiếp (`* def token = response.token`) và dùng `callonce` để cache. | Lưu biến Java và truyền qua tham số hàm hoặc test context. | Không truyền token E2E; giả lập tiền điều kiện bằng `providerStates`. |
| **Tái sử dụng logic** | Hạn chế giữa các request rời rạc (phải nhân bản hoặc gom vào 1 script dùng `pm.sendRequest`). | Rất mạnh: tách tệp `.feature` helper (`@ignore`) và gọi lại bằng `call read(...)`. | Rất mạnh: Kế thừa lớp `BaseTest` và hàm tiện ích theo chuẩn OOP Java. | Tái sử dụng qua helper tạo interaction và `stateHandlers`. |
| **Thân thiện với Git Diff** | **Thấp:** Tệp JSON xuất ra dài hàng nghìn dòng kèm UUID và định dạng escape chuỗi trong mảng `exec`. | **Xuất sắc:** Tệp `.feature` ngắn gọn, dễ đọc và review Pull Request. | **Tốt:** Mã nguồn `.java` chuẩn, dễ diff và refactor bằng IDE. | **Tốt:** Mã test `.js` và hợp đồng `.json` có cấu trúc rõ ràng. |
| **Môi trường chạy CI/CD** | **Thuần Node.js:** Chỉ cần cài `newman` và `newman-reporter-htmlextra`, không cần JDK. | Cần môi trường kép (JDK 17 + Maven + Node.js cho SUT). | Cần JDK + Maven/Gradle + Node.js cho SUT. | Thuần Node.js (lõi Rust FFI đóng gói sẵn trong npm package). |

---

#### 4.2.2. Khái niệm và kiến thức nền tảng

##### 2.1. Cấu trúc một Postman Collection & Hai mô hình tổ chức (`v3.1` vs `00 RUN ALL`)
Trong Postman, đơn vị tổ chức cao nhất là **Collection** (lưu dưới dạng tệp JSON chuẩn Collection Schema v2.1.0 để đưa vào Git). Một Collection gồm ba thành phần phân cấp:
- **Collection Root:** Chứa thông tin định danh (`info`), biến dùng chung (`variable`), cấu hình xác thực mặc định (`auth`) và script dùng chung cho toàn bộ các request con.
- **Folders (Thư mục nghiệp vụ):** Nhóm các request theo phân hệ chức năng (trên EShop gồm `Auth`, `Products`, `Cart`, `Orders`, `Coupons`, `Admin`, `Users`, `Categories`, `Orders - Cancel`, `Errors`, và hai thư mục `DataDriven`). Có thể gắn `event` script ở cấp thư mục để áp dụng chung cho mọi request bên trong (như thư mục `Errors` kiểm tra đồng loạt cấu trúc `{"error": "<string>"}`).
- **Requests & Saved Examples:** Mỗi request chứa phương thức HTTP, URL tham số hóa (`{{baseUrl}}/api/...`), Headers, Body, script `Pre-request`/`Tests` và danh sách response mẫu đã lưu lại từ thực nghiệm.

Để đáp ứng cả nhu cầu **khảo sát trực quan** lẫn **kiểm thử hồi quy tự tạo/dọn dữ liệu**, nhóm triển khai song song hai mô hình Collection bổ trợ nhau:
1. **Collection chính (`eshop_api_postman_collection_v3.1.json`):** Mô hình đa request chuẩn (68 request, 130 assertion), mỗi endpoint là một request riêng kèm response mẫu để minh họa rõ ràng cách gọi và dữ liệu thật của EShop.
2. **Bộ test tổng hợp (`eshop_api_all_tests.postman_collection.json`):** Mô hình **"Một lần Send" (`00 RUN ALL`)** gồm 1 request kích hoạt `GET /api/categories` và toàn bộ 201 lời gọi HTTP bất đồng bộ (`pm.sendRequest`) đặt trong tab Post-response script (131 assertion), tự tạo tiền tố dữ liệu riêng theo timestamp (`ZZ-TEST-<run>`) và tự dọn dữ liệu ở cuối phiên chạy.

##### 2.2. Cú pháp cốt lõi & Vòng đời Script (`Pre-request`, `Tests`, `pm.*`, `pm.sendRequest`)
Postman nhúng hai điểm móc thực thi JavaScript xung quanh mỗi lời gọi HTTP:
- **`Pre-request Script`:** Chạy *trước* khi request được gửi đi, dùng để sinh dữ liệu động (ví dụ `newUserEmail` theo thời gian thực) hoặc chuẩn bị tham số trước khi ghép vào URL/Body.
- **`Tests Script` (Post-response):** Chạy *sau* khi nhận đầy đủ HTTP Response, dùng đối tượng `pm.response` để đọc mã trạng thái, thời gian phản hồi, header và JSON body (`pm.response.json()`).
- **`pm.sendRequest(req, callback)`:** Hàm gửi HTTP Request phụ ngay bên trong script JavaScript. Trong bộ test tổng hợp `00 RUN ALL`, nhóm bọc `pm.sendRequest` thành hàm `call(method, path, opt)` trả về `Promise` để viết kịch bản kiểm thử bất đồng bộ tuần tự bằng `async/await`:

```javascript
// Trích đoạn từ tests/postman/collections/eshop_api_all_tests.postman_collection.json
const BASE = String(pm.variables.get("baseUrl") || "http://localhost:3000").replace(/\/+$/, "");
const RUN = Date.now().toString(36);
const PFX = "ZZ-TEST-" + RUN;

function call(method, path, opt) {
  opt = opt || {};
  return new Promise(function (resolve) {
    const req = { url: BASE + path, method: method, header: { "Content-Type": "application/json" } };
    if (opt.token) req.header["Authorization"] = "Bearer " + opt.token;
    if (opt.body !== undefined) req.body = { mode: "raw", raw: JSON.stringify(opt.body) };
    pm.sendRequest(req, function (err, res) {
      if (err || !res) { resolve({ code: 0, json: null, text: String(err), ct: "" }); return; }
      const text = res.text();
      let json = null;
      try { json = JSON.parse(text); } catch (e) { json = null; }
      resolve({ code: res.code, json: json, text: text, ct: res.headers.get("Content-Type") || "" });
    });
  });
}
```

##### 2.3. Assertion đa tầng & Xác thực lược đồ (`Chai.js BDD`, `pm.response.to.have.jsonSchema`)
Postman tích hợp thư viện **Chai.js** (cú pháp `expect`) kết hợp trình kiểm tra **JSON Schema (`ajv`/`tv4`)** thông qua hàm `pm.test(tên_kiểm_tra, callback)`:

| Tầng kiểm chứng | Cú pháp Postman (Chai.js / JSON Schema) | Mục đích áp dụng trên EShop SUT |
|---|---|---|
| **Tầng 1 — Status Code** | `pm.response.to.have.status(200)` hoặc `pm.expect(res.code).to.be.oneOf([401, 403])` | Xác nhận endpoint phản hồi đúng mã RESTful theo đặc tả (404 khi ID không tồn tại, 401/403 khi thiếu/sai quyền). |
| **Tầng 2 — JSON Schema** | `pm.response.to.have.jsonSchema(schema)` | Ràng buộc trường bắt buộc (`required`), kiểu dữ liệu (`type: "number"`, `"string"`, `"integer"`) và cấu trúc mảng/object. |
| **Tầng 3 — Quy tắc nghiệp vụ** | `pm.expect(body.discount_amount).to.equal(100000)` · `pm.expect(body.final_amount).to.equal(900000)` | Kiểm tra tính đúng đắn của công thức chiết khấu, trạng thái đơn hàng, giỏ hàng sau checkout, ngưỡng tối thiểu `>=`. |
| **Tầng 4 — An toàn & Bảo mật** | `pm.expect(body.user).to.not.have.property("password")` | Ngăn rò rỉ dữ liệu nhạy cảm (`password`, `reset_token`), chống leo quyền RBAC, kiểm tra SQL injection & giả mạo JWT. |

*Ví dụ checkpoint kiểm tra cấu trúc JSON Schema cho `POST /api/register` trong Collection `v3.1`:*
```javascript
const schema = {
  "type": "object",
  "required": ["message", "id"],
  "properties": {
    "message": { "type": "string" },
    "id": { "type": "integer" }
  }
};
pm.test("Schema Đăng ký: message và id", () => pm.response.to.have.jsonSchema(schema));
```

##### 2.4. Cơ chế Biến số & Chained Token (`collectionVariables` vs `variables` tạm)
Postman quản lý biến theo độ ưu tiên từ rộng đến hẹp: **Global** $\rightarrow$ **Environment** $\rightarrow$ **Collection** $\rightarrow$ **Data (CSV/JSON)** $\rightarrow$ **Local**.
- Trong **Collection `v3.1`**, toàn bộ cấu hình được đặt ở cấp **Collection Variables** (`baseUrl`, `userToken`, `adminToken`, `orderId`, `newUserEmail`, `newUserId`, `resetToken`, `newProductId`, `newCategoryId`, `newCouponId`), giúp bộ collection tự chạy độc lập mà **không cần kèm file Environment riêng**.
- **Cơ chế Chained Token:** Đăng nhập một lần tại `Auth / Login User` (tài khoản `test@eshop.com` / `Test1234!`), script lưu token để toàn bộ request phía sau kế thừa tự động:

```javascript
// Auth / Login User (POST {{baseUrl}}/api/login)
const body = pm.response.json();
if (body.token) pm.collectionVariables.set("userToken", body.token);

pm.test("Status 200", () => pm.response.to.have.status(200));
pm.test("Có token", () => pm.expect(pm.response.json().token).to.be.a("string"));
pm.test("User không lộ mật khẩu", () => pm.expect(pm.response.json().user).to.not.have.property("password"));
```
Nhờ chuỗi liên kết `userToken` / `adminToken` $\rightarrow$ `orderId` / `newProductId`, luồng nghiệp vụ đăng nhập $\rightarrow$ giỏ hàng $\rightarrow$ thanh toán $\rightarrow$ xem/hủy đơn $\rightarrow$ cập nhật trạng thái quản trị vận hành liền mạch không cần sao chép tay.

##### 2.5. Quản lý Xác thực phân tầng & Đa môi trường
Collection `v3.1` tận dụng cơ chế **Auth Inheritance (Kế thừa xác thực)**:
- **Cấp Collection:** Đặt mặc định `Authorization: Bearer {{userToken}}`. Mọi request nghiệp vụ của người dùng (`Cart`, `Orders`, `Users`) tự động thừa hưởng header này.
- **Cấp Request quản trị (`Admin`, thao tác ghi `Products`/`Categories`/`Coupons`):** Ghi đè tường minh bằng `Bearer {{adminToken}}`.
- **Cấp Request công khai & Negative Security (`Login`, `Register`, `GET /api/products`, `Add product (No token)`, `Order detail (no token)`):** Chọn tường minh `No Auth` để đảm bảo Postman không tự đính kèm `{{userToken}}` từ cấp cha.
- **Đa môi trường:** Khi chạy trên CI hoặc đổi server mục tiêu, có thể ghi đè `baseUrl` trực tiếp qua tham số dòng lệnh Newman (`--env-var "baseUrl=http://staging:3000"`) mà không phải sửa file JSON.

##### 2.6. Kiểm thử hướng dữ liệu (Data-Driven Testing với CSV & Biến `dd_*`)
Postman hỗ trợ kiểm thử hướng dữ liệu thông qua **Iteration Data** (nạp tệp CSV hoặc JSON khi chạy bằng Collection Runner hoặc cờ `-d` của Newman). Mỗi dòng trong tệp CSV được thực thi như một vòng lặp độc lập, và tên cột tự động ánh xạ vào `pm.variables.get("<tên_cột>")`:
- Bộ dữ liệu `tests/postman/data/login_data.csv` (9 ca `L01`–`L09`): kiểm tra đăng nhập đúng, sai mật khẩu, email không tồn tại, mật khẩu rỗng, email rỗng, SQL injection và email dài 250 ký tự qua các biến `dd_case`, `dd_email`, `dd_password`, `dd_expected_status`, `dd_expected_error`.
- Bộ dữ liệu `tests/postman/data/product_ids.csv` (14 ca `P01`–`P14`): kiểm tra ID hợp lệ (`1..5`), ID không tồn tại (`99999`), ID âm (`-1`), chữ (`abc`), `0`, biên kế tiếp (`6`), số thập phân (`1.5`), tràn số (`99999999999`) và SQLi (`1 OR 1=1`) qua các biến `dd_case`, `dd_id`, `dd_expected_status`, `dd_name_contains`.

```javascript
// Script trong DataDriven - Login: mỗi dòng CSV là một lần chạy
const caseId = pm.variables.get("dd_case");
const expected = Number(pm.variables.get("dd_expected_status"));
pm.test(`[${caseId}] Mã trạng thái ${expected}`, () => pm.response.to.have.status(expected));
```
*(Khi chạy đơn lẻ bằng tay trên Postman Desktop mà không nạp CSV, các biến `dd_*` sử dụng giá trị mặc định khai báo sẵn trong Collection Variables để request không bị lỗi biến rỗng).*

---

#### 4.2.3. Luồng và cách thức hoạt động

##### 3.1. Vòng đời một lần chạy kiểm thử (Execution Lifecycle)
Một phiên thực thi Postman/Newman diễn ra theo chu trình tuần tự 5 bước trong **Postman Runtime Sandbox**:
1. **Nạp Collection & Biến:** Runtime đọc tệp `.json` của Collection, khởi tạo bảng `collectionVariables` (như `baseUrl = http://localhost:3000`) và nạp dữ liệu từ tệp CSV (nếu có `-d`).
2. **Duyệt cây Thư mục & Request:** Thực thi lần lượt từng thư mục từ trên xuống dưới (hoặc chỉ một thư mục chỉ định qua `--folder`).
3. **Chạy `Pre-request Script` (cấp Collection $\rightarrow$ Folder $\rightarrow$ Request):** Sinh giá trị động hoặc cập nhật biến trước khi dựng bản tin HTTP.
4. **Thực thi HTTP Request & Chạy `Tests Script`:** Gửi request thật tới `localhost:3000`, nhận response, chạy toàn bộ `pm.test(...)` và ghi đè biến chuỗi (`userToken`, `orderId`...) cho các request kế tiếp. Với `00 RUN ALL`, bước `Tests Script` tự điều phối toàn bộ 201 lời gọi `pm.sendRequest` qua vòng lặp bất đồng bộ.
5. **Tổng hợp kết quả & Kết xuất Báo cáo:** Thống kê tổng số iterations, requests, assertions (Passed/Failed/Skipped), thời gian phản hồi, trả về mã thoát CLI (`0` nếu sạch, `1` nếu có assertion đỏ trừ khi bật `--suppress-exit-code`) và ghi tệp HTML Extra.

##### 3.2. Cách Postman/Newman gửi HTTP Request và xử lý Response
Sau khi chạy xong `Pre-request Script`, Postman Runtime thực hiện:
- **Nội suy biến (`{{...}}`):** Thay thế mọi placeholder trong URL, Query Params, Headers và Request Body theo thứ tự ưu tiên phạm vi biến (ưu tiên `dd_*` từ CSV nếu đang ở chế độ Data-Driven).
- **Áp dụng kế thừa Auth:** Tự động chèn header `Authorization: Bearer <token>` nếu request để chế độ `Inherit auth from parent`.
- **Gửi/nhận qua Node HTTP Client (trong Newman) & Lưu ngữ cảnh:** Phản hồi trả về được nạp vào `pm.response` (`code`, `status`, `headers`, `responseTime`, `text()`, `json()`). Lưu ý: nếu SUT trả về trang HTML lỗi 500 (như khi dính SQL Injection `'` ở `B17`), lệnh `pm.response.json()` sẽ ném ngoại lệ nếu không bọc `try/catch`; vì vậy trong `00 RUN ALL`, hàm `call()` chủ động `JSON.parse` an toàn và giữ nguyên `text` thô để vẫn kiểm chứng được mã lỗi và nội dung HTML.

##### 3.3. Chia sẻ trạng thái giữa các Request và bài toán cô lập dữ liệu trên EShop
Khác với Karate (cô lập mặc định từng `Scenario`), trong Postman **mọi request trong cùng một phiên Runner đều chia sẻ chung trạng thái Collection Variables và cơ sở dữ liệu phía Backend**:
- **Đặc thù của EShop SUT:** Tệp `backend/database.js` xóa và tạo lại toàn bộ bảng SQLite mỗi khi khởi động server, còn giỏ hàng (`userCarts`) được lưu trực tiếp trong RAM của tiến trình Node.js và không có API xóa đơn hàng.
- **Hệ quả thực tế với Collection `v3.1`:** Các ca ghi dữ liệu (đặc biệt `E5` đăng ký trùng email, `E6` đăng ký `{}` và `E21–E25` thêm sản phẩm thiếu trường) để lại bản ghi rác trong SQLite. Nếu chạy lại `v3.1` lần hai mà **không khởi động lại server**, các assertion kiểm tra danh sách hoặc số lượng ban đầu sẽ xuất hiện **4 assertion đỏ giả** (tăng từ 18 lên 22 đỏ).
- **Cách `all_tests` (`00 RUN ALL`) khắc phục:** Bộ test tổng hợp dùng tiền tố duy nhất `PFX = "ZZ-TEST-" + Date.now().toString(36)`, đăng ký user mới riêng cho từng nhóm test (tránh chạm cơ chế khóa tài khoản của SUT), lưu lại ID vào mảng `created` (`users`, `products`, `categories`, `coupons`) và chạy vòng lặp `DELETE` dọn sạch cuối phiên. Nhờ đó `00 RUN ALL` chạy lặp lại hai lần liên tiếp vẫn giữ nguyên **63 xanh / 68 đỏ**.

##### 3.4. Tự động hóa không giao diện (Newman CLI) và Cơ chế báo cáo HTML Extra
Khi chạy qua `newman run` kèm `--reporters cli,htmlextra`:
- **`cli` reporter:** In trực tiếp bảng tiến trình từng request, mã HTTP, kích thước payload, thời gian phản hồi và danh sách chi tiết các assertion thất bại (`AssertionError`) kèm `expected` vs `actual` ngay trên terminal/CI logs.
- **`htmlextra` reporter:** Tạo một trang web tĩnh độc lập (`dashboard-report.html` / `main-collection.html` / `all-tests-suite.html`) gồm tổng quan pass/fail, bộ lọc Request/Failed Tests, toàn bộ Request/Response Headers, Request/Response Body và Console Logs để đính kèm làm bằng chứng kiểm thử.

##### 3.5. Sơ đồ luồng hoạt động minh họa
![Sơ đồ luồng hoạt động Postman & Newman trên SUT EShop](images/02-postman-execution-flow.svg)

---

#### 4.2.4. Tích hợp vào dự án & CI/CD Pipeline

##### 4.1. Cách tích hợp chung (Git Collection v2.1, Newman CLI & Cấu trúc khuyến nghị)
Để đưa bộ test Postman từ máy cá nhân vào quy trình phát triển phần mềm chuyên nghiệp:
1. **Export chuẩn Collection v2.1 JSON:** Toàn bộ collection và dữ liệu CSV/Environment phải được xuất thành tệp văn bản trong thư mục kiểm thử của repository Git (thay vì chỉ lưu trên Postman Cloud bị giới hạn ở gói Free).
2. **Tách riêng thư mục dữ liệu & báo cáo:** Gom file `.json` vào `collections/`, file CSV vào `data/`, và cấu hình `.gitignore` hoặc lưu báo cáo mẫu vào `reports/` để tránh làm phình lịch sử Git sau mỗi lần chạy local.
3. **Đóng gói qua Newman CLI:** Cài đặt `newman` và `newman-reporter-htmlextra` qua npm để bất kỳ thành viên hoặc CI runner nào cũng tái lập được kết quả bằng một dòng lệnh.

##### 4.2. Thiết lập cụ thể cho dự án SUT EShop
Toàn bộ tài nguyên Postman của nhóm được đặt tại [`tests/postman/`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/postman):

1. **Yêu cầu môi trường (Prerequisites):**
   - **Node.js:** v20.x trở lên (đã xác nhận trên Node v20.x GitHub Actions và Node v24.14.0 Windows).
   - **Newman & Reporter:** `npm install -g newman newman-reporter-htmlextra` (Newman 6.x).
   - **Tùy chọn GUI:** Postman Desktop v11.x (dùng để biên tập, xem Saved Examples hoặc bấm Send `00 RUN ALL`).

2. **Cấu trúc thư mục `SUT-EShop/tests/postman/`:**
   ```text
   tests/postman/
   ├── README.md                                              # Hướng dẫn nhanh cấu trúc và lệnh chạy
   ├── collections/
   │   ├── eshop_api_postman_collection_v3.1.json             # Collection chính: 68 requests, 130 assertions, có Saved Examples
   │   └── eshop_api_all_tests.postman_collection.json        # Bộ test tổng hợp: 00 RUN ALL (201 pm.sendRequest, 131 assertions)
   ├── data/
   │   ├── login_data.csv                                     # 9 ca Data-Driven cho POST /api/login (L01–L09)
   │   └── product_ids.csv                                    # 14 ca Data-Driven cho GET /api/products/:id (P01–P14)
   ├── environments/
   │   └── Variables.png                                      # Ảnh tham chiếu biến (Collection tự chứa biến, không cần file env)
   ├── newman/
   │   └── .gitkeep                                           # Thư mục dự phòng script runner mở rộng
   └── reports/
       └── dashboard-report.html                              # Báo cáo Newman HTML Extra Dashboard mẫu
   ```

3. **Khởi động Backend SUT trước khi kiểm thử:**
   ```bash
   # Khởi động lại sạch database SQLite và RAM userCarts trên cổng 3000
   cd backend && node server.js
   ```

##### 4.3. Cách thức thực thi bằng lệnh Newman CLI
Đứng tại thư mục gốc `SUT-EShop/`, kiểm thử viên có thể chạy toàn bộ hoặc chạy từng phần bộ test mà không cần mở giao diện Postman:

```bash
# 1. Chạy Collection chính v3.1 và xuất báo cáo HTML Extra (cần restart backend trước)
newman run tests/postman/collections/eshop_api_postman_collection_v3.1.json \
  --reporters cli,htmlextra \
  --reporter-htmlextra-export tests/postman/reports/main-collection.html \
  --suppress-exit-code

# 2. Chạy riêng thư mục Data-Driven Login với tệp CSV (sau khi chạy xong, restart lại nếu chạy bộ khác)
newman run tests/postman/collections/eshop_api_postman_collection_v3.1.json \
  --folder "DataDriven - Login" \
  -d tests/postman/data/login_data.csv \
  --reporters cli

# 3. Chạy riêng thư mục Data-Driven Products với tệp CSV
newman run tests/postman/collections/eshop_api_postman_collection_v3.1.json \
  --folder "DataDriven - Products" \
  -d tests/postman/data/product_ids.csv \
  --reporters cli

# 4. Chạy Bộ test tổng hợp (00 RUN ALL — 229 requests, 131 assertions)
newman run tests/postman/collections/eshop_api_all_tests.postman_collection.json \
  --reporters cli,htmlextra \
  --reporter-htmlextra-export tests/postman/reports/all-tests-suite.html \
  --suppress-exit-code
```
*(Ghi chú: Không chạy nối tiếp hai collection hoặc chạy lại `v3.1` trên cùng một tiến trình server chưa khởi động lại, vì dữ liệu rác từ các ca `E5`, `E6`, `E16`, `E21–E25` và giỏ hàng RAM sẽ làm sai lệch số test đỏ).*

##### 4.4. Tích hợp CI/CD Pipeline (`postman-ci.yml`) & Xử lý các lỗi Setup thường gặp
1. **Tự động hóa trên GitHub Actions ([`.github/workflows/postman-ci.yml`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/.github/workflows/postman-ci.yml)):**
   Nhóm triển khai workflow tự động kích hoạt khi có `push` (`main`, `feature/**`, `postman/**`) hoặc `pull_request` tác động tới `backend/**`, `tests/postman/**`, `.github/workflows/postman-ci.yml`, hoặc chạy thủ công (`workflow_dispatch`) kèm tham số `fail_on_red` (mặc định `'false'`):
   - **Chiến lược Matrix tách 2 job độc lập (`main-collection` và `all-tests-suite`):** Vì dữ liệu SQLite và giỏ hàng trong RAM bị dùng chung, mỗi collection **bắt buộc** chạy trên một runner Ubuntu mới với một máy chủ Backend khởi động mới hoàn toàn (`fail-fast: false`).
   - **Cài đặt môi trường & Readiness Healthcheck:** Thiết lập Node.js 20.x (cache `backend/package-lock.json`), cài `newman` + `newman-reporter-htmlextra`, khởi chạy `npm start > ../backend.log 2>&1 &`, rồi thăm dò `curl -s -f http://localhost:3000/api/products` tối đa 30 giây trước khi chạy Newman.
   - **Kiểm soát Exit Code thông minh:** Mặc định truyền `--suppress-exit-code` để pipeline không bị chặn giả khi các assertion viết theo SRS bắt đúng lỗi thật của SUT; khi cần dùng làm quality gate nghiêm ngặt, bật `fail_on_red = true` để bỏ cờ này.
   - **Lưu trữ Artifacts (`if: always()`):** Luôn tải lên 2 nhóm Artifact lưu 14 ngày là `postman-report-<name>` (HTML Extra Dashboard) và `backend-log-<name>` (`backend.log`).

2. **Các lỗi Setup thường gặp và cách xử lý:**
   - **Lỗi `ENOENT: no such file or directory` trên CI hoặc local:** Do trỏ đường dẫn cũ từ thư mục báo cáo tuần (`week-05/...`) thay vì [`tests/postman/collections/`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/postman/collections). *Khắc phục:* Luôn tham chiếu đường dẫn chuẩn trong `tests/postman/`.
   - **Newman đọc sai tên cột đầu tiên trong file CSV:** Do file CSV lưu từ Excel có ký tự ẩn **UTF-8 BOM** (`\uFEFF`) làm cột `dd_case` không khớp khi gọi `pm.variables.get("dd_case")`. *Khắc phục:* Lưu file CSV ở chuẩn `UTF-8` không BOM.
   - **Test A22 và A23 trong `00 RUN ALL` bị skip trên môi trường thiếu `crypto-js`:** Hai test kiểm tra giả mạo JWT (`O3`) cần module `crypto-js` trong sandbox; nếu Newman không có thư viện này, script chủ động gọi `pm.test.skip(...)` để không làm gãy cả bộ test.
   - **Số test đỏ ở `v3.1` tăng từ 18 lên 22 khi chạy lặp lại:** Do quên khởi động lại `node server.js` giữa các lần chạy. *Khắc phục:* Restart backend trước mỗi lượt chạy `v3.1`.

---

#### 4.2.5. Thiết kế kịch bản kiểm thử cho EShop (P1, P2, P3)

##### 5.1. Phương pháp thiết kế & Bảng ma trận kịch bản tổng thể
Nhóm áp dụng phương pháp **Specification-Driven Testing** đối chiếu trực tiếp từng yêu cầu chức năng (`FR-01` đến `FR-20`) và bảo mật (`SEC-01` đến `SEC-07`) trong SRS cùng tài liệu `specs/api_specification.md`, kết hợp đối soát hành vi thực tế trong `backend/server.js` và ứng dụng `frontend-mobile`. Toàn bộ assertion được viết theo **hành vi đúng của đặc tả** — mọi assertion đỏ là minh chứng khiếm khuyết của SUT.

| Nhóm kịch bản | Phạm vi & Nguồn dữ liệu | Quy mô | Kỹ thuật Postman/Newman áp dụng | Kết quả & Vai trò chính |
|---|---|---|---|---|
| **P1 — Core Collection & Chained Token** | 30 endpoint trong `api_specification.md` + 1 endpoint Mobile `POST /api/coupon-usage` + 1 biến thể Checkout Mobile (`v3.1`) | 38 request chính (9 thư mục) | Collection Variables, Bearer Auth Inheritance, Chained Token (`userToken`, `adminToken`, `orderId`), Saved Examples | Bao phủ toàn bộ luồng nghiệp vụ, phát hiện 9 lỗi đầu tiên (`B1–B8`, `B28`), lưu mẫu response thật cho OpenAPI & Pact |
| **P2 — JSON Schema Checkpoints** | Các response tạo mới, chi tiết, danh sách trong Collection `v3.1` | 36 JSON Schema checkpoints | `pm.response.to.have.jsonSchema(schema)` kiểm tra `required` và `properties.type` | Phát hiện ngay lỗi sai kiểu `price` (B3) dù server trả HTTP 200 |
| **P2 — Error Response Suite (`Errors`)** | 2 ca chuẩn bị (`S1`, `S2`) + 26 ca phản hồi lỗi (`E1–E26`) trong `v3.1` | 28 request, 32 assertion | Folder-level script kiểm tra HTTP 4xx, `Content-Type: json`, trường `error` | Phát hiện thêm 5 lỗi thiếu validation (`B9–B14`: trùng email, body rỗng, checkout giỏ trống...) |
| **P2 — Data-Driven CSV** | `login_data.csv` (9 dòng `L01–L09`) & `product_ids.csv` (14 dòng `P01–P14`) | 2 request tham số hóa (23 lượt chạy CSV) | `pm.variables.get("dd_*")`, `newman run -d ...`, phân vùng tương đương & giá trị biên + SQLi | Tự động hóa kiểm tra biên ID (`0`, `-1`, `6`, `abc`, `1.5`, `99999`) và đăng nhập |
| **P2/P3 — Bộ test tổng hợp & Newman CI** | Bao phủ sâu 8 phân hệ (`A`, `U`, `P`, `C`, `K`, `O`, `Q`, `D`) trong `eshop_api_all_tests` + `postman-ci.yml` | 1 request kích hoạt, 201 `pm.sendRequest`, 131 assertions | `Promise` + `pm.sendRequest`, tiền tố động `ZZ-TEST-<run>`, tự dọn dữ liệu, Newman CLI + HTML Extra + GitHub Actions Matrix | Xác nhận & phát hiện đủ **42 lỗi (`B1–B42`)** và **3 ghi nhận bảo mật (`O2–O4`)**, chạy lặp lại ổn định trên CI |

##### 5.2. Nhóm cơ bản (P1): Khảo sát 30+1 Endpoint, Xác thực phân tầng & Chained Token
Ở lớp nền tảng, Collection `v3.1` bao phủ **38 request chính** chia vào 9 thư mục nghiệp vụ (`Auth`, `Products`, `Cart`, `Orders`, `Coupons`, `Admin`, `Users`, `Categories`, `Orders - Cancel`):
- Khảo sát cả các điểm **không khớp giữa đặc tả, Mobile và Backend**: phát hiện endpoint `POST /api/coupon-usage` không có trong `api_specification.md` nhưng `frontend-mobile` đang gọi, và biến thể `Checkout (Mobile payload)` gửi `{ items, total_amount, coupon_id }` thay vì `{ total_amount, shipping_address }` như spec.
- Dùng Pre-request Script sinh `newUserEmail` theo thời gian thực cho luồng `Register` $\rightarrow$ `Forgot Password` $\rightarrow$ `Reset Password`, và dùng Tests Script lưu `userToken`, `adminToken`, `orderId`, `newProductId`, `newCategoryId`, `newCouponId` để toàn bộ luồng CRUD và đặt hàng chạy nối tiếp tự động.

##### 5.3. Nhóm Assertion theo đặc tả SRS & JSON Schema Checkpoints (36 Checkpoints)
Thay vì chỉ kiểm tra mã trạng thái, nhóm áp dụng kiểm chứng 4 tầng (Status $\rightarrow$ Schema $\rightarrow$ Business Rules $\rightarrow$ Security) kèm **36 JSON Schema Checkpoints** rải khắp các thư mục của `v3.1`:
- **Phát hiện sai lệch kiểu dữ liệu âm thầm:** Ở request `#8` (`GET /api/products/2`), dù HTTP Status là `200 OK`, checkpoint JSON Schema yêu cầu `"price": { "type": "number" }` lập tức đánh đỏ vì backend ép `price` của sản phẩm ID chẵn thành chuỗi `"28000000"` (**B3**).
- **Bảo vệ dữ liệu nhạy cảm & nguyên tắc SRS:** Ở `#1 Login User` và `#33 Get profile`, assertion `pm.expect(user).to.not.have.property("password")` bắt trọn lỗi lộ mật khẩu plaintext (**B1**, **B2**). Ở `#25 [NEG] Admin get users (user token)`, assertion kỳ vọng `401`/`403` vạch trần lỗi bỏ qua phân quyền RBAC (**B5**) dù HTTP trả về `200 OK`.

##### 5.4. Nhóm Data-Driven & Kiểm thử phản hồi lỗi (P2: CSV & Thư mục `Errors`)
- **Data-Driven CSV (`DataDriven - Login` & `DataDriven - Products`):** Áp dụng kỹ thuật phân vùng tương đương và giá trị biên lên hai endpoint trọng tâm. Trong đó, `product_ids.csv` thử nghiệm 14 phân vùng từ ID hợp lệ (`1..5`), biên ngoài (`0`, `6`, `-1`), sai kiểu (`abc`, `1.5`), tràn số (`99999999999`) đến SQLi (`1 OR 1=1`). Lưu ý khi chạy `login_data.csv` bằng Collection Runner/Newman: nếu thứ tự dòng có 2 ca sai mật khẩu liên tiếp (`L03`...) cần lưu ý cơ chế khóa tài khoản của SUT (`newAttempts = user.login_attempts + 2`, khóa 3 phút ở `B27`), nên nhóm đặt `L04` ngay sau `L03` (chỉ 1 lần sai) để xác nhận `test@eshop.com` vẫn đăng nhập lại được trước khi thử các email khác.
- **Thư mục `Errors` (28 request):** Dùng 2 ca chuẩn bị `S1`, `S2` (tạo và đăng nhập tài khoản tạm `tmpEmail`/`tmpToken`) rồi chạy 26 ca `E1–E26`. Script ở cấp thư mục tự động kiểm tra mọi phản hồi 4xx phải là JSON và có trường `error` kiểu chuỗi (16 ca $\times$ 2 = 32 assertion). Riêng 10 ca `E5`, `E6`, `E13`, `E14`, `E16`, `E21–E25` bị server trả `200 OK` trái kỳ vọng đã trực tiếp lộ ra các lỗi `B9–B13` (như đăng ký với body `{}`, thêm sản phẩm thiếu toàn bộ trường bắt buộc, checkout khi giỏ hàng trống).

##### 5.5. Nhóm phức tạp (P2/P3): Bộ test tổng hợp `00 RUN ALL` (201 `pm.sendRequest`) & Newman HTML Dashboard
Để khắc phục hạn chế phụ thuộc dữ liệu dùng chung và kiểm chứng các giả thuyết đọc từ mã nguồn `backend/server.js`, nhóm thiết kế bộ test tổng hợp trong [`eshop_api_all_tests.postman_collection.json`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/postman/collections/eshop_api_all_tests.postman_collection.json):
- **Kiến trúc tự cô lập và tự dọn dẹp:** Một hàm `main()` bất đồng bộ kích hoạt 201 lời gọi `pm.sendRequest` phủ 8 phân hệ (`A`, `U`, `P`, `C`, `K`, `O`, `Q`, `D`), kiểm tra cả các tình huống phức tạp như **client thao túng giá giỏ hàng (`K04` / `B19`)**, **máy trạng thái chuyển đổi đơn hàng (`O14`, `O20` / `B21`, `B22`)**, **import sản phẩm không rollback (`D13` / `B32`)**, **SQL Injection (`P08`, `P09` / `B17`)**, **admin tự xóa chính mình (`D14` / `B33`)** và **giả mạo JWT bằng khóa cứng trong mã nguồn (`A22`, `A23` / `O3`)**.
- **Đặt tên test gắn truy vết lỗi:** Mỗi `pm.test` có dạng `<Mã nhóm><STT> [Mã lỗi] <Kỳ vọng> (<Mã SRS>)`, ví dụ `Q01 [B4] ...`, giúp nhìn vào báo cáo HTML Extra biết ngay lỗi nào vừa kích hoạt và vi phạm điều khoản SRS nào.

##### 5.6. Nhóm bài toán Postman/Newman không làm tốt hoặc không làm được (Giới hạn & Hướng xử lý)
Dù bao phủ chức năng rất rộng, Postman & Newman không tối ưu cho mọi bài toán kiểm thử:

| Nhóm bài toán | Vì sao Postman/Newman không làm tốt / không làm được? | Hướng xử lý & Công cụ thay thế trong dự án |
|---|---|---|
| **1. Kiểm thử Hợp đồng Hướng Consumer (CDCT)** | • Postman đứng từ góc nhìn tester gọi vào SUT đang chạy thật, không có cơ chế sinh hợp đồng từ mã nguồn Consumer (`EShopMobile`) hay Mock Server ghi nhận interaction.<br>• Không có mô hình Broker/`can-i-deploy` để chặn Breaking Change độc lập trước khi deploy. | **Chuyển giao cho Pact JS (Mục 4.4):** Để `EShopMobile` tự sinh file hợp đồng `EShopMobile-EShopBackend.json` (C1), verify độc lập trên Backend (C2) và chặn Breaking Change tự động (C3). |
| **2. Bảo trì kịch bản E2E phức tạp trên Git theo kiểu BDD** | • Viết luồng dài 7–10 bước trong JS Sandbox hoặc `00 RUN ALL` tạo ra file JSON dài hàng trăm dòng chuỗi escape, rất khó đọc với BA/PO và khó diff/merge khi nhiều người cùng sửa. | **Chuyển giao cho Karate Framework (Mục 4.3):** Dùng Gherkin DSL (`products.feature`, `auth-cart-checkout.feature`) văn bản thuần ngắn gọn, hỗ trợ `match each` và `callonce` tự nhiên. |
| **3. Kiểm thử Chịu tải Cao (High-Load & Stress Testing)** | • Newman chạy đơn luồng trong một tiến trình Node.js; không hỗ trợ mô phỏng hàng nghìn Virtual Users đồng thời với Ramp-up, Rendezvous hay biểu đồ thông lượng/Latency $p95/p99$ chuyên sâu. | **Chuyển giao cho Apache JMeter / k6:** Dùng Postman/Newman để xác nhận đúng chức năng trước, rồi dùng công cụ chuyên dụng để đo tải. |

---

#### 4.2.6. Kết quả thực thi và phân tích

##### 6.1. Kết quả chạy thực nghiệm (Newman CLI, Collection `v3.1` & Bộ test tổng hợp)
Cả hai bộ sưu tập kiểm thử đã được chạy xác nhận đồng bộ giữa máy cục bộ (Postman Desktop + Newman CLI) và pipeline GitHub Actions ([`.github/workflows/postman-ci.yml`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/.github/workflows/postman-ci.yml)) trên backend vừa khởi động sạch:

| Collection kiểm thử | Số Request thực thi | Tổng Assertions | Xanh (Passed) | Đỏ (Failed) | Số lỗi tương ứng & Ghi chú |
|---|---|:---:|:---:|:---:|---|
| **Collection chính (`v3.1`)** | **68** (38 chính + 28 `Errors` + 2 Data-driven) | **130** | **112** | **18** | 17 đỏ ở 10 request luồng chính + 1 đỏ ở Data-driven (`L01/L02` lộ `password`); phát hiện `B1–B8`, `B28` (kèm `B9–B14` trong `Errors`) |
| **Bộ test tổng hợp (`all_tests`)** | **229** (1 kích hoạt + 201 `pm.sendRequest` + vòng lặp kiểm/dọn) | **131** | **63** | **68** | Tương ứng toàn bộ **42 lỗi (`B1–B42`)** và **3 ghi nhận (`O2–O4`)**; chạy lặp 2 lần liên tiếp cho kết quả giống hệt nhau |

- **Bằng chứng báo cáo trực quan:** Kết quả chi tiết từng lần chạy được kết xuất thành bảng điều khiển HTML qua `newman-reporter-htmlextra` (lưu mẫu tại [`tests/postman/reports/dashboard-report.html`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/postman/reports/dashboard-report.html) và tải lên Artifacts `postman-report-main-collection`, `postman-report-all-tests-suite` trên GitHub Actions).

##### 6.2. Phân tích 42 lỗi phát hiện ở SUT EShop (`B1–B42`, `O2–O4`) & Cách đọc báo cáo Newman
Phát hiện quan trọng nhất của đợt thực nghiệm là **toàn bộ 38/38 request chính trong Collection `v3.1` đều nhận mã HTTP `200 OK`**, kể cả những tình huống theo đặc tả bắt buộc phải từ chối (`401`, `403`, `404`). Nếu bộ test chỉ kiểm tra status code, báo cáo sẽ **xanh 100%** và bỏ lọt toàn bộ khiếm khuyết. Nhờ kiểm chứng sâu vào thân response và quy tắc nghiệp vụ, Postman đã ghi nhận tổng cộng **42 lỗi (`B1–B42`)** và **3 ghi nhận bảo mật/nghiệp vụ (`O2–O4`)** (danh mục đầy đủ xem tại [`Postman_Test_Report.md`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/deliverables/02-reports/Postman_Test_Report.md)):

| Mức độ | Số lượng | Nhóm lỗi điển hình |
|---|:---:|---|
| **Cao (High)** | **10** | Lộ mật khẩu plaintext (`B1`, `B2`), tính sai chiết khấu phần trăm (`B4`), leo quyền gọi API Admin (`B5`, `B24`) & tự nâng quyền `role: admin` (`B15`), bỏ qua Auth (`B6`, `B8`), checkout giỏ rỗng (`B13`), SQL Injection (`B17`) |
| **Trung bình (Medium)** | **22** | Giá kiểu String (`B3`), đăng ký trùng email / thiếu kiểm tra input (`B9`, `B10`, `B34–B36`), thêm sản phẩm thiếu trường / giá $\le 0$ (`B11`, `B31`, `B37`), sai biên `>=` mã giảm giá (`B14`), giỏ hàng tin giá client / không xóa sau checkout / số lượng $\le 0$ (`B19`, `B20`, `B40`), sai chuyển trạng thái đơn (`B21`, `B22`), qua mặt giới hạn lượt dùng mã (`B23`), import không rollback (`B32`), admin tự xóa mình (`B33`) |
| **Thấp (Low)** | **10** | Sản phẩm không tồn tại trả `200 {}` (`B7`), sửa/xóa không tồn tại báo thành công (`B12`), thêm trùng sản phẩm vào giỏ tạo 2 dòng (`B25`), khóa tài khoản sau 2 lần sai / 3 phút thay vì 3 lần / 30 giây (`B27`), lộ thông báo lỗi SQLite 500 (`B29`), không kiểm tra SĐT/độ dài tên/danh mục/type coupon (`B30`, `B38`, `B39`, `B42`) |
| **Ghi nhận (`O2–O4`)** | **3** | JWT thiếu hạn `exp` (`O2` / test `A17`), khóa ký JWT `SECRET_KEY` lộ cứng trong mã nguồn cho phép giả mạo token admin (`O3` / test `A23`), thứ tự kiểm tra `EXPIRED` vs `min_order_amount` (`O4` / test `Q23`) |

**Phân tích sâu 4 lỗi nghiêm trọng tiêu biểu kèm bằng chứng từ `backend/server.js`:**
1. 🚨 **B1 — Lộ mật khẩu plaintext khi đăng nhập (`POST /api/login`):** Request trả `200 OK`, nhưng [`backend/server.js`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/backend/server.js#L41-L58) truy vấn `SELECT * FROM users` rồi trả nguyên `res.json({ message: "Login successful", token, user })`, làm lộ `user.password = "Test1234!"` (vi phạm `SEC-01`).
2. 🚨 **B4 — Tính giảm giá phần trăm bị âm (`POST /api/apply-coupon`):** Đơn hàng `1.000.000 ₫` áp mã `SAVE10` (`type: "percent"`, `discount_value: 10`), kỳ vọng `discount_amount = 100.000` và `final_amount = 900.000`. Do [`backend/server.js`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/backend/server.js#L404-L412) viết công thức `total_amount * (1 - coupon.discount_value)` thay vì chia `100`, hệ số thành `1 - 10 = -9`, trả về `discount_amount = -9000000` và `final_amount = 10000000` (tiền phải trả tăng gấp 10 lần) trong khi HTTP vẫn là `200 OK`.
3. 🚨 **B5 — Thiếu kiểm tra vai trò ở API quản trị (`GET /api/admin/users`):** Đăng nhập bằng `userToken` thường gọi endpoint quản trị vẫn nhận `200 OK` kèm danh sách toàn bộ người dùng, vì [`backend/server.js`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/backend/server.js#L500-L508) chỉ gắn middleware `authenticateToken` (kiểm tra JWT hợp lệ) mà không kiểm tra `req.user.role === 'admin'` (vi phạm `FR-12`, `SEC-03`).
4. 🚨 **B17 — Lỗ hổng SQL Injection tại tìm kiếm sản phẩm (`GET /api/products?search=...`):** [`backend/server.js`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/backend/server.js#L150-L155) nối chuỗi trực tiếp `` `SELECT * FROM products WHERE name LIKE '%${searchQuery}%'` ``. Truyền `zzz' OR 1=1 --` trả về toàn bộ danh sách sản phẩm (`200 OK`), còn truyền dấu `'` làm sập truy vấn SQL và trả trang HTML `500` `<h1>Database Error</h1>` (vi phạm `SEC-05`).

- **Đối chiếu trực tiếp với Karate K2:** Hai lỗi mà Karate K2 phát hiện trên `GET /api/products/:id` (ID chẵn trả `price` dạng String `"28000000"`, và ID `9999` không tồn tại trả `200 {}` thay vì `404`) khớp chính xác với **B3** và **B7** trong bộ kết quả của Postman.
- **Cách đọc báo cáo Newman (`cli` & `htmlextra`):** Trên tab **Failed Tests** của `dashboard-report.html` (hoặc mục `failures` ở cuối log Newman CLI), mỗi lỗi hiển thị đủ tên test (gắn mã `Bxx`/`Oxx`), tên request, dòng lệnh assertion thất bại và cặp `expected ... to equal ...`. Ví dụ với `B4`, báo cáo ghi rõ kỳ vọng `100000` nhưng thực tế nhận `-9000000`, giúp lập trình viên định vị ngay hàm tính chiết khấu ở `server.js`.

##### 6.3. Đánh giá chất lượng bộ test Postman & Newman
- **Độ bao phủ (Coverage):** Cao nhất trong 3 công cụ của dự án — quét **30 endpoint đặc tả + 1 endpoint Mobile + 28 ca lỗi + 23 lượt chạy CSV**, kiểm chứng từ lớp giao thức HTTP đến logic tài chính, máy trạng thái đơn hàng và lỗ hổng bảo mật (`SQLi`, `JWT forgery`, `RBAC`).
- **Tính ổn định & Lặp lại (Stability & Determinism):**
  - Bộ test tổng hợp `all_tests` đạt tính lặp lại cao nhờ tiền tố `ZZ-TEST-<run>` và tự dọn `created.*` (chạy 2 lần liên tiếp không restart server vẫn cho đúng `63 passed / 68 failed`, chỉ lưu ý đơn hàng tạo ra chưa có API xóa).
  - Collection `v3.1` ổn định **112/18** nếu chạy trên server mới khởi động lại (như cơ chế matrix job tách biệt của `postman-ci.yml`), nhưng sẽ tăng lên **22 đỏ** nếu chạy đè trên DB đã bị bẩn bởi lần chạy trước.
- **Khả năng bảo trì (Maintainability):** Dễ chỉnh sửa trên Postman Desktop GUI cho người mới; tuy nhiên khi diff trên Git, hai tệp `.json` (đặc biệt `all_tests` nhúng toàn bộ JS vào mảng chuỗi `exec`) kém thuận tiện hơn tệp `.feature` của Karate.

---

#### 4.2.7. Lợi thế và đánh đổi

##### 7.1. Lợi thế cốt lõi (Pros)
1. **Khởi động cực nhanh & Phủ rộng diện bề mặt API:** Phù hợp nhất để khám phá API mới chưa rõ response thật, lưu Saved Examples làm tài liệu tham chiếu cho cả nhóm và cho AI Agent/Pact.
2. **Sức mạnh của JavaScript Sandbox (`pm.sendRequest` & Chai.js):** Cho phép viết cả một bộ test tổng hợp 201 lời gọi lồng nhau chạy chỉ với một nút Send (`00 RUN ALL`), xử lý được các kịch bản phức tạp như tự ký JWT kiểm chứng lỗ hổng (`A22`, `A23`) mà Gherkin DSL khó diễn đạt gọn.
3. **Hỗ trợ Data-Driven CSV & JSON Schema tích hợp sẵn:** Không cần viết vòng lặp đọc file thủ công; Newman nạp thẳng `-d file.csv` và kiểm tra lược đồ JSON qua `pm.response.to.have.jsonSchema`.
4. **Hệ sinh thái Node.js nhẹ, báo cáo HTML Extra đẹp mắt:** Cài đặt nhanh trên CI chỉ bằng `npm install -g newman newman-reporter-htmlextra`, không cần JVM hay Maven.

##### 7.2. Đánh đổi và hạn chế (Trade-offs & Cons)
1. **Khó quản lý phiên bản trên Git:** Export collection tạo ra tệp JSON rất lớn với metadata và mã hóa chuỗi trong script, dễ phát sinh xung đột khi nhiều thành viên sửa cùng lúc trên Postman Desktop.
2. **Dài dòng khi viết JSON Schema thủ công:** Để kiểm tra chặt cấu trúc từng object lồng nhau, JSON Schema Draft-07 đòi hỏi khai báo dài hơn nhiều so với Fuzzy Matchers (`#number`, `#string`) của Karate.
3. **Nhạy cảm với thứ tự chạy & Trạng thái dùng chung (Stateful Coupling):** Khi sử dụng `collectionVariables` (`userToken`, `orderId`, `newProductId`), các request phụ thuộc chặt vào trình tự thực thi từ trên xuống dưới; khó tách chạy đơn lẻ một request giữa luồng nếu chưa có biến từ request trước.
4. **Không hỗ trợ chạy song song đa luồng trong một tiến trình Newman:** Muốn chạy song song các collection phải tách thành nhiều job trên CI (như `strategy.matrix` trong `postman-ci.yml`).

##### 7.3. Đối chiếu trực tiếp với kết quả thực nghiệm ở Mục 4.2.6 (Trải nghiệm thực tế trên EShop)
- **Minh chứng thực nghiệm cho Lợi thế:** Nhờ khả năng thăm dò nhanh kết hợp `00 RUN ALL`, nhóm đã phát hiện **42 lỗi** trên toàn bộ hệ thống EShop (trong đó có những lỗi ẩn sâu như tính giảm giá âm `B4`, leo quyền Admin `B5/B24`, SQLi `B17` và JWT hardcode `O3`) và tìm ra các điểm lệch giữa `api_specification.md` với `frontend-mobile` (`POST /api/coupon-usage`, payload checkout). Đây cũng là nguồn dữ liệu đầu vào giúp thiết kế chính xác đặc tả cho Karate và Pact JS.
- **Minh chứng thực nghiệm cho Đánh đổi:** Vì các ca `E5`, `E6`, `E21–E25` trong `v3.1` làm bẩn SQLite, nhóm **buộc phải tách 2 matrix job riêng biệt** trong `postman-ci.yml` để mỗi collection chạy trên một máy ảo và một server mới hoàn toàn; đồng thời phải bổ sung cờ `--suppress-exit-code` để phân biệt "test đỏ do lỗi thật của SUT" với "pipeline cấu hình lỗi".

---

#### 4.2.8. Checklist: Khi nào nên / không nên dùng Postman & Newman

##### 8.1. Bảng đối chiếu quyết định: "Nên dùng Postman & Newman khi…" vs "Cân nhắc công cụ khác khi…"

| ✅ Nên dùng Postman & Newman khi… | 🔄 Cân nhắc công cụ khác khi… (Gợi ý công cụ thay thế) |
|---|---|
| • Cần **khảo sát nhanh API (Exploratory Testing)**, đối chiếu response thật với đặc tả và lưu **Saved Examples** làm tài liệu dùng chung cho team. | • Cần bộ **hồi quy tự động dạng mã nguồn (Text-based DSL)** gọn nhẹ, dễ review Git Pull Request và chạy song song nhiều luồng $\rightarrow$ **Dùng Karate Framework**. |
| • Cần kiểm tra **diện rộng hàng chục endpoint** (chức năng, JSON Schema, kiểm thử bảo mật tiêu cực, Data-Driven CSV) mà team đã quen JavaScript/Chai.js. | • Mục tiêu chính là **chặn Breaking Change & API Drift** giữa Consumer (Mobile/Web) và Provider độc lập trước khi deploy $\rightarrow$ **Dùng Pact JS (CDCT)**. |
| • Dự án thuần **Node.js / JavaScript** muốn dựng nhanh **CI/CD pipeline với báo cáo HTML** mà không muốn cài đặt thêm JDK/Maven. | • Cần **kiểm thử chịu tải nặng (Load / Stress Testing)** với hàng nghìn Virtual Users đồng thời $\rightarrow$ **Dùng Apache JMeter / k6**. |
| • Muốn đóng gói một bộ test tự chạy độc lập gửi cho dev/QA tái hiện lỗi nhanh chỉ với **1 lần bấm Send** (`00 RUN ALL`). | • Cần sinh tự động hàng trăm test ngẫu nhiên theo kiểu Property-based / Stateful fuzzing từ OpenAPI $\rightarrow$ **Dùng Schemathesis / AI Agent**. |

##### 8.2. Cây quyết định lựa chọn Postman & Newman trong chiến lược kiểm thử API (Decision Tree)

![Cây quyết định lựa chọn Postman & Newman](images/03-postman-decision-tree.svg)

---

#### 4.2.9. Best Practices & 3 Bẫy Kỹ Thuật (Failure Modes)

##### 9.1. Các nguyên tắc thực hành tốt nhất (Best Practices) khi triển khai Postman & Newman
Từ quá trình triển khai `v3.1`, `all_tests` và `postman-ci.yml` trên SUT EShop, nhóm tổng hợp 6 nguyên tắc thực hành tốt nhất:
1. **Viết Assertion bám sát đặc tả SRS/OpenAPI, không nắn theo lỗi SUT:** Một assertion đỏ phải phản ánh lỗi của hệ thống cần sửa (`B1–B42`), tuyệt đối không sửa kỳ vọng thành `200` hay `string` chỉ để báo cáo trông đẹp.
2. **Đặt toàn bộ cấu hình mặc định trong Collection Variables & Nêu rõ phụ thuộc thứ tự:** Giúp collection chạy ngay qua Newman chỉ với một file duy nhất (không thất lạc file Environment), đồng thời khai báo rõ các biến dẫn xuất (`userToken`, `orderId`).
3. **Cô lập dữ liệu động & Tự dọn rác khi viết bộ test tự động (`00 RUN ALL`):** Dùng tiền tố duy nhất theo timestamp (`ZZ-TEST-<run>`) cho tài khoản/sản phẩm/mã giảm giá tạo mới và gọi `DELETE` thu dọn ở cuối script để bộ test chạy lặp lại an toàn.
4. **Reset sạch Server/Database trước mỗi phiên chạy Collection tuần tự (`v3.1`) và tách Job trên CI:** Luôn khởi động lại `node server.js` trước khi chạy `v3.1` hoặc chạy Data-Driven CSV; trên GitHub Actions, tách mỗi collection thành một matrix job độc lập.
5. **Chuẩn hóa mã hóa UTF-8 (không BOM) cho tệp CSV & Khai báo giá trị mặc định cho biến `dd_*`:** Đảm bảo cả chạy tay trên Postman GUI lẫn chạy hàng loạt qua `newman run -d` đều không gặp biến `undefined`.
6. **Kiểm soát chặt cờ `--suppress-exit-code` trên CI:** Chỉ dùng `--suppress-exit-code` khi đang chạy suite chứa các lỗi đã biết của SUT (kết hợp bắt buộc xuất artifact `htmlextra`), và tắt cờ này (`fail_on_red = true`) khi biến bộ test thành cổng chặn regression sau khi đã sửa lỗi.

##### 9.2. Ba Bẫy Kỹ Thuật Khiến Postman/Newman Đánh Lừa Người Dùng (3 Real Failure Modes — Yêu cầu Rubric T06)
> [!WARNING]
> Theo yêu cầu bắt buộc của đề tài **T06 (Mục 9 — Topic-Specific Grading Notes)**, dưới đây là **3 bẫy kỹ thuật thực tế** trong Postman & Newman có thể tạo ra **Báo xanh giả (False Positive — bỏ lọt bug)** hoặc **Báo đỏ giả / Nhiễu kết quả (False Negative)** trên hệ thống SUT EShop:

1. **Bẫy 1: "Ảo giác HTTP 200 OK" — Chỉ kiểm tra Status Code mà thiếu kiểm chứng thân Response & Schema (False Positive)**
   - **Cơ chế đánh lừa:** Mặc định nhiều người mới dùng Postman chỉ viết snippet có sẵn `pm.response.to.have.status(200)`. Tuy nhiên, nhiều backend (điển hình là EShop) vẫn trả mã `200 OK` khi xảy ra lỗi dữ liệu, lỗi tính toán hoặc bỏ qua phân quyền.
   - **Tình huống thực tế trên EShop:** Trong thực nghiệm, **38/38 request chính đều trả HTTP 200**, bao gồm `POST /api/login` làm lộ `user.password` (`B1`), `POST /api/apply-coupon` tính giảm giá thành `-9000000` (`B4`), `GET /api/admin/users` cho user thường lấy hết danh sách người dùng (`B5`), và `GET /api/products/2` trả `price` kiểu chuỗi `"28000000"` (`B3`). Một bộ test chỉ assert `status(200)` sẽ **báo xanh 100% và bỏ lọt toàn bộ các lỗi nghiêm trọng này**.
   - **Cách phòng tránh:** Áp dụng kiểm tra 4 tầng (Status + JSON Schema qua `pm.response.to.have.jsonSchema` + Business Logic + Negative Security), và luôn có assertion phủ định (`to.not.have.property("password")`).

2. **Bẫy 2: Ô nhiễm biến Collection & Dữ liệu Database/RAM tồn dư làm sai lệch kết quả khi chạy lại (State Pollution & Masking Errors)**
   - **Cơ chế đánh lừa:** Postman không tự reset cơ sở dữ liệu hay xóa biến `collectionVariables` sau khi phiên chạy kết thúc. Trong khi đó, các ca tiêu cực của EShop (`E5`, `E6`, `E21–E25`) ghi dữ liệu rác (`name: null`, `price: null`) vào SQLite và `userCarts` tồn tại trong RAM.
   - **Tình huống thực tế trên EShop (đã kiểm chứng):**
     - Chạy lại Collection `v3.1` lần hai mà không restart `server.js` làm phát sinh **4 assertion đỏ giả** (tổng **22 đỏ** thay vì **18 đỏ**).
     - Chạy `v3.1` trước rồi chạy chồng `all_tests` làm tăng lên **69 đỏ** (thêm `P02` đỏ do sản phẩm rác có `price: null`), đồng thời lượt dùng mã `SAVE10` đã ghi cho `test@eshop.com` khiến `Q01/Q02` bị từ chối với lỗi *"đã đạt giới hạn"* — **che khuất hoàn toàn lỗi tính giảm giá âm B4!**
   - **Cách phòng tránh:** Khởi động lại backend trước mỗi lần chạy `v3.1`; tách riêng từng job máy sạch trên CI (`postman-ci.yml`); và dùng tài khoản/dữ liệu tạo mới kèm dọn dẹp (`ZZ-TEST-<run>`) cho bộ test hồi quy.

3. **Bẫy 3: Nắn JSON Schema theo response lỗi hiện tại hoặc bỏ sót `pm.test.skip` khi thiếu thư viện Sandbox (False Green)**
   - **Cơ chế đánh lừa:** Khi dùng công cụ hỗ trợ sinh JSON Schema từ response mẫu vừa gọi được, nếu backend đang có bug (ví dụ `price` ở ID 2 là `"28000000"`), schema sinh ra sẽ mặc định là `"price": { "type": "string" }`, khiến bài test mãi mãi báo PASS dù dữ liệu sai đặc tả (**Characterization Trap**). Ngoài ra, trong Newman CLI, nếu một script phụ thuộc thư viện sandbox như `CryptoJS` bị thiếu mà nhánh dự phòng bỏ qua (`pm.test.skip`), báo cáo tổng thể vẫn có thể kết thúc với exit code `0` khi dùng `--suppress-exit-code` nếu không kiểm tra kỹ mục `Skipped Tests`.
   - **Cách phòng tránh:** Luôn đối chiếu mọi thuộc tính `required` và `type` của JSON Schema với `specs/eshop.openapi.yaml` và SRS thay vì phát sinh mù từ response thật; đồng thời rà soát kỹ số lượng `Skipped` và danh sách `Failed Tests` trong HTML Extra report trên mỗi lượt chạy CI.

---

#### 4.2.10. Kết luận và hướng phát triển

##### 10.1. Tóm tắt giá trị cốt lõi & Bài học kinh nghiệm rút ra
Qua quá trình triển khai **P1, P2, P3** cùng hai bộ sưu tập `v3.1` và `00 RUN ALL` trên hệ thống SUT EShop, nhóm rút ra 3 bài học trọng tâm:
1. **Postman & Newman là bệ phóng khảo sát và phát hiện lỗi diện rộng hiệu quả nhất:** Nhờ tiếp cận nhanh toàn bộ 30+1 endpoints và lưu trữ response thật, nhóm không chỉ vạch trần **42 lỗi (`B1–B42`)** và **3 vấn đề bảo mật (`O2–O4`)** mà còn tìm ra các điểm vênh giữa `api_specification.md`, SRS và `frontend-mobile` — tạo nền tảng dữ liệu thực tế cho cả Karate và Pact JS.
2. **Đừng tin vào HTTP 200 OK đơn thuần:** Thực nghiệm `38/38` request trả `200 OK` nhưng ẩn chứa hàng chục lỗi nghiêm trọng đã chứng minh giá trị của tư duy kiểm chứng 4 tầng (Status $\rightarrow$ Schema $\rightarrow$ Business Rules $\rightarrow$ Security) viết theo đặc tả SRS.
3. **Tính cô lập dữ liệu quyết định độ tin cậy của CI/CD:** Từ hiện tượng nhảy số test đỏ (`18` $\rightarrow$ `22` / `69`) khi dùng chung SQLite và giỏ hàng RAM, việc tách matrix job độc lập trên `postman-ci.yml` và tự tạo/dọn dữ liệu theo tiền tố động trong `00 RUN ALL` là yếu tố bắt buộc để tự động hóa bền vững.

##### 10.2. Hướng mở rộng và phát triển trong tương lai
1. **Thuần hóa Collection `v3.1` bằng cơ chế tạo/dọn dữ liệu tự động:** Bổ sung bước dọn dẹp (`DELETE`) tương tự `00 RUN ALL` cho các ca tạo rác `E21–E25` để `v3.1` có thể chạy lặp lại nhiều lần mà không nhất thiết phải restart backend.
2. **Đóng gói thư viện phụ thuộc (`crypto-js`) cho Newman trên CI:** Cài đặt và nạp tường minh gói hỗ trợ trong môi trường chạy Newman để hai ca kiểm chứng giả mạo JWT (`A22`, `A23` / `O3`) luôn thực thi đầy đủ thay vì rơi vào nhánh `skip`.
3. **Kích hoạt chế độ Gate chặn lỗi (`fail_on_red = true`) sau khi vá SUT:** Khi đội ngũ Backend khắc phục xong danh sách lỗi `B1–B42`, chuyển mặc định workflow `postman-ci.yml` sang chế độ fail khi có assertion đỏ để bảo vệ chống hồi quy lâu dài song song cùng Pact JS và Karate.
4. **Kết hợp AI / Postbot sinh khung test từ OpenAPI 3.0:** Dùng `specs/eshop.openapi.yaml` để sinh nhanh khung JSON Schema cho các endpoint mở rộng, kết hợp rà soát thủ công theo quy trình *Human-in-the-Loop* (trình bày ở Phần IV).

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

![Sơ đồ luồng hoạt động Karate Framework trên SUT EShop](images/04-karate-execution-flow.svg)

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

![Cây quyết định lựa chọn Karate Framework](images/05-karate-decision-tree.svg)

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
*Người thực hiện chính: Nguyễn Hoàng Anh Tú (MSSV: 23120183) — C1, C2 · Nguyễn Quốc Kỳ (MSSV: 23120138) — C3*  
*Mã nguồn & Hướng dẫn kỹ thuật:* [`tests/pact/`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/pact) · [`Pact_C3_Execution_Guide.md`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/pact/breaking-change/Pact_C3_Execution_Guide.md)

---

#### 4.4.1. Giới thiệu Pact JS & Consumer-Driven Contract Testing (CDCT)

##### 1.1. Bản chất của Pact JS
**Pact JS** (`@pact-foundation/pact`, dự án dùng phiên bản `13.2.0` hỗ trợ chuẩn **Pact Specification v3.0.0**) là thư viện kiểm thử hợp đồng mã nguồn mở theo mô hình **Consumer-Driven Contract Testing (CDCT)** dành cho hệ sinh thái JavaScript/Node.js. Bên dưới lớp API JavaScript (`PactV3`, `MatchersV3`, `Verifier`), Pact JS sử dụng lõi **Pact Rust Core FFI** (`ffi 0.4.22`, `models 1.2.3`) đóng gói sẵn trong npm package để dựng Mock Server cục bộ ở phía Consumer và thực thi bộ đối soát HTTP/JSON tốc độ cao ở phía Provider.

Khác với Postman hay Karate vốn phải gửi request vào một máy chủ Backend đang chạy thật, Pact tách quá trình kiểm thử tích hợp thành **hai vế độc lập** thông qua một **tệp hợp đồng JSON trung gian (Pact File)**:
- **Phía Consumer (`EShopMobile`):** Chủ động định nghĩa các tương tác (`interactions`) và ràng buộc dữ liệu tối thiểu mà client cần, chạy kiểm thử trên **Pact V3 Mock Server** để tự động xuất bản hợp đồng.
- **Phía Provider (`EShopBackend`):** Nạp tệp hợp đồng đó và dùng **Pact Verifier** phát lại (*replay*) các HTTP request vào mã nguồn Backend thật (hoặc Stub kiểm chứng), lập tức trả về mã thoát khác 0 nếu cấu trúc hay kiểu dữ liệu bị phá vỡ.

##### 1.2. Bài toán giải quyết
Trong kiến trúc đa nền tảng hoặc Microservices (như SUT EShop có Backend Express phục vụ đồng thời `frontend-web`, `frontend-admin` và `frontend-mobile`), đội ngũ Backend thường tái cấu trúc tên trường hoặc định dạng dữ liệu để phục vụ giao diện mới. Quá trình này làm phát sinh 3 vấn đề nan giải mà kiểm thử API truyền thống khó xử lý triệt để:
1. **"Ảo giác xanh" từ Functional API Test khi xảy ra Breaking Change:** Khi Backend đổi tên trường `price` thành `unit_price` hoặc đổi giá nguyên `30000000` sang chuỗi hiển thị `'30.000.000 ₫'`, server vẫn trả **HTTP `200 OK`**. Các bộ test Postman/Karate nếu chỉ kiểm tra status `200` hoặc chưa cập nhật schema sẽ báo **PASS**, nhưng ứng dụng `EShopMobile` đã phát hành ngoài thị trường lập tức tính `product.price * quantity = NaN` hoặc crash màn hình giỏ hàng.
2. **Chi phí và độ mong manh của kiểm thử E2E toàn hệ thống:** Dựng đồng thời Mobile/Web, Backend và Database để chạy E2E cho mọi commit vừa chậm vừa dễ *flaky*, không phù hợp làm chốt chặn nhanh trên từng PR của Backend.
3. **Nỗi sợ khi xóa bỏ mã nguồn cũ (Dead Code Removal):** Lập trình viên Backend không biết chắc liệu có còn Consumer nào đang đọc một trường dữ liệu cũ hay không nên không dám xóa hoặc tối ưu API.

Pact JS giải quyết tận gốc ba bài toán trên bằng cơ chế **Hợp đồng do chính Consumer ký kết**: bất kỳ thay đổi nào vi phạm kỳ vọng đã ký đều bị **chặn đứng ngay tại pipeline build của Provider**, đồng thời mọi trường không nằm trong hợp đồng đều có thể tiến hóa hoặc dọn dẹp an toàn.

##### 1.3. Vị trí trong kiểm thử API & Phân biệt với các loại hình kiểm thử khác
Trên **Kim tự tháp kiểm thử (Test Pyramid)**, Pact JS nằm ở lớp **Integration Boundary / Contract Layer** — chạy ở tốc độ gần tương đương Unit Test (vài trăm mili-giây đến ~1 giây) nhưng bảo vệ trực tiếp tính tương thích giữa các dịch vụ độc lập.

| Khía cạnh | Consumer-Driven Contract Testing (Pact JS) | Functional & E2E API Testing (Karate / Postman) | Schema Conformance (OpenAPI / Bi-Directional) |
|---|---|---|---|
| **Ai định nghĩa kỳ vọng?** | **Consumer** (`EShopMobile`) tự xác lập qua code gọi API thật của chính nó. | **QA / Developer** viết kịch bản hoặc assertion đối chiếu tài liệu SRS. | **Provider** công bố đặc tả tĩnh (`eshop.openapi.yaml`) làm chuẩn đối chiếu. |
| **Phụ thuộc môi trường** | **Độc lập từng bên:** Consumer chạy với Mock Server (không cần Backend); Provider verify không cần chạy Mobile App. | **Bắt buộc Backend SUT thật** (kèm SQLite DB) phải chạy đồng thời. | Cần Provider thật đang chạy (như Schemathesis) hoặc công cụ đối soát hai tệp đặc tả. |
| **Trọng tâm bảo vệ** | Ranh giới giao tiếp: tên trường, kiểu dữ liệu tối thiểu, HTTP status & headers Consumer cần. | Logic nghiệp vụ phức tạp (tính chiết khấu, giỏ hàng, tồn kho), luồng stateful 7 bước, RBAC & SQLi. | Độ khớp 100% của toàn bộ API với tài liệu OpenAPI (kể cả các trường Consumer chưa dùng). |
| **Xử lý trường mới thêm vào** | **PASS an toàn** theo nguyên lý Postel (bỏ qua các trường Consumer không đăng ký). | Dễ fail nếu dùng exact match (`match response ==`) hoặc strict JSON Schema (`additionalProperties: false`). | Fail nếu OpenAPI chưa cập nhật kịp trường mới của Backend. |

##### 1.4. So sánh chi tiết Pact JS với Postman/Newman, Karate Framework và Spring Cloud Contract
Bên cạnh ma trận tổng quan ở Phần II, bảng dưới đây so sánh trực diện **cơ chế kỹ thuật, độ phủ hợp đồng và vận hành CI/CD** giữa Pact JS với Postman/Newman, Karate và một công cụ Contract Testing phổ biến khác là Spring Cloud Contract:

| Tiêu chí kỹ thuật | Pact JS (CDCT) | Postman & Newman CLI | Karate Framework | Spring Cloud Contract |
|---|---|---|---|---|
| **Hệ sinh thái & Ngôn ngữ** | JavaScript / TypeScript + Rust Core FFI (`@pact-foundation/pact`). | GUI + JavaScript Sandbox (`pm.*` & Chai.js). | JVM + Gherkin BDD DSL (`.feature`). | Java / Groovy DSL (gắn chặt với hệ sinh thái Spring Boot). |
| **Chạy độc lập Consumer / Provider** | **Có:** Consumer test không cần Backend; Provider verify không cần Consumer. | **Không:** Bắt buộc SUT Backend chạy thật. | **Không:** Bắt buộc SUT Backend chạy thật. | **Có:** Nhưng chủ yếu theo hướng Producer-driven (JVM only). |
| **Khả năng đa nền tảng (Polyglot)** | **Rất mạnh:** Hỗ trợ JS/TS, Java, Python, Go, .NET, Swift, Kotlin qua lõi Pact Rust chung. | Chạy HTTP độc lập ngôn ngữ server, nhưng không sinh contract từ code client. | Chạy HTTP độc lập ngôn ngữ server, đòi hỏi JVM để chạy test. | Hạn chế: thiết kế chuyên cho dịch vụ Java/Spring. |
| **Phát hiện Breaking Change** | **Tuyệt đối** trên các trường Consumer đã ký (`missing keys`, `type mismatch`). | Thấp nếu chỉ check HTTP 200; phải tự duy trì JSON Schema thủ công. | Tốt nếu viết `match each` + Fuzzy Matcher chặt, nhưng do QA viết chứ không xuất phát từ Consumer. | Tốt trong nội bộ Spring, kém linh hoạt với React Native Mobile. |
| **Quản lý tiến hóa & CI Gate** | Dùng **Pact Broker / PactFlow** + lệnh `can-i-deploy` hoặc exit code của `Verifier`. | Dùng exit code của Newman (`--suppress-exit-code` nếu cần giữ báo cáo). | Dùng exit code của Maven Surefire JUnit Runner. | Dùng Spring Stub Runner & Maven/Gradle plugin. |

---

#### 4.4.2. Khái niệm và kiến thức nền tảng

##### 2.1. Cấu trúc một bài Consumer Test (`PactV3` DSL)
Trong `@pact-foundation/pact` v13.x, một bài kiểm thử phía Consumer được viết bằng lớp **`PactV3`** kết hợp thư viện runner/assertion tùy chọn (như **Mocha + Chai** trong dự án EShop):
- **Khởi tạo `new PactV3({ consumer, provider, dir, logLevel })`:** Khai báo tên Consumer (`EShopMobile`), tên Provider (`EShopBackend`) và thư mục xuất tệp hợp đồng (`tests/pact/pacts`).
- **Đăng ký `Interaction` theo chuỗi fluent:**
  - `.given('product with ID 1 exists')`: Khai báo **Provider State** (tiền điều kiện dữ liệu phía Backend).
  - `.uponReceiving('a request for product with ID 1')`: Mô tả tên tương tác.
  - `.withRequest({ method, path, headers })`: Request dự kiến Consumer sẽ gửi.
  - `.willRespondWith({ status, headers, body })`: Response tối thiểu Consumer kỳ vọng nhận về.
- **Thực thi qua Mock Server (`.executeTest(async (mockserver) => { ... })`):** Pact bật một HTTP Mock Server tạm tại `mockserver.url`, bài test khởi tạo **`ProductClient(mockserver.url)`** thật để gọi API, kiểm chứng kết quả trả về cho Consumer; chỉ khi mọi assertion phía Consumer đạt **và** Mock Server nhận đúng request đã đăng ký thì Pact mới ghi ra tệp `.json` hợp đồng.

##### 2.2. Hệ thống Pact Matchers (`MatchersV3`), Loose Coupling & Nguyên lý Postel
Thay vì so khớp cứng từng giá trị tĩnh (rất dễ gãy khi dữ liệu hoặc mô tả thay đổi), Pact cung cấp `MatchersV3` để ràng buộc **kiểu dữ liệu và cấu trúc**:
- **`integer(example)`:** Yêu cầu giá trị phải là số nguyên (dùng cho `id`, `price`, `category_id`). Nếu thiếu khóa hoặc trả về chuỗi định dạng tiền tệ như `'30.000.000 ₫'`, Pact lập tức đánh lỗi.
- **`string(example)` / `like(example)`:** Khớp theo kiểu dữ liệu (`type` matcher) dựa trên giá trị mẫu (ví dụ `name`, `description`, `imageUrl`), cho phép dữ liệu nội dung thay đổi miễn đúng kiểu.
- **`regex(pattern, example)` / `eachLike(template)`:** Kiểm tra chuỗi khớp biểu thức chính quy hoặc mảng chứa ít nhất một phần tử khớp cấu trúc mẫu.

Triết lý cốt lõi đứng sau hệ thống matcher này là **Loose Coupling** kết hợp **Nguyên lý Postel (Postel's Law — *"Be conservative in what you send, be liberal in what you accept"*)**:
- Hợp đồng chỉ khóa chặt **những trường Consumer thực sự tiêu thụ**.
- Nếu Provider trả thêm trường mới chưa từng xuất hiện trong hợp đồng (như thêm `brand: "Apple"` ở Pha 2C), Pact tự động **bỏ qua trường dư** và đánh giá **PASS** để Backend tiến hóa tự do mà không làm gãy Consumer hiện hữu.

##### 2.3. Cấu trúc Tệp Hợp Đồng JSON (`EShopMobile-EShopBackend.json`)
Tệp hợp đồng được kịch bản C1 sinh tự động tại [`tests/pact/pacts/EShopMobile-EShopBackend.json`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/pact/pacts/EShopMobile-EShopBackend.json) theo chuẩn **Pact Specification v3.0.0**, gồm 4 khối chính:

```json
{
  "consumer": { "name": "EShopMobile" },
  "provider": { "name": "EShopBackend" },
  "interactions": [
    {
      "description": "a request for product with ID 1",
      "providerStates": [{ "name": "product with ID 1 exists" }],
      "request": {
        "method": "GET",
        "path": "/api/products/1",
        "headers": { "Accept": "application/json" }
      },
      "response": {
        "status": 200,
        "headers": { "Content-Type": "application/json; charset=utf-8" },
        "body": {
          "id": 1,
          "name": "iPhone 15 Pro Max",
          "price": 30000000,
          "description": "Điện thoại cao cấp của Apple",
          "imageUrl": "https://placehold.co/300x300/png?text=iPhone+15",
          "category_id": 1
        },
        "matchingRules": {
          "body": {
            "$.id": { "combine": "AND", "matchers": [{ "match": "integer" }] },
            "$.price": { "combine": "AND", "matchers": [{ "match": "integer" }] },
            "$.name": { "combine": "AND", "matchers": [{ "match": "type" }] }
          }
        }
      }
    }
  ],
  "metadata": {
    "pact-js": { "version": "13.2.0" },
    "pactRust": { "ffi": "0.4.22", "models": "1.2.3" },
    "pactSpecification": { "version": "3.0.0" }
  }
}
```
Trong tệp này, khối `matchingRules.body` lưu luật kiểm tra theo JSONPath (`$.price` $\rightarrow$ `integer`, `$.name` $\rightarrow$ `type`), giúp bộ `Verifier` phân biệt rạch ròi giữa giá trị ví dụ (`30000000`) và ràng buộc hợp đồng (`integer`).

##### 2.4. Provider Verification (`Verifier`) & Cơ chế `providerStates` / `stateHandlers`
Ở phía Backend, lớp **`Verifier`** đọc tệp hợp đồng từ `pactUrls` (hoặc từ Pact Broker) và thực hiện hai nhiệm vụ:
1. **Thiết lập tiền điều kiện thông qua `stateHandlers`:** Trước khi phát lại mỗi `interaction`, Verifier tìm đúng tên trạng thái trong `providerStates` (ở EShop là `'product with ID 1 exists'`) và gọi callback tương ứng để đảm bảo dữ liệu nền trong SQLite sẵn sàng.
2. **Phát lại request & đối chiếu kết quả:** Gửi HTTP request tới `providerBaseUrl` (cổng `3000` ở C2 hoặc cổng `3005` ở C3) rồi so sánh status code, headers và thân JSON theo `matchingRules`. Nếu bất kỳ điều kiện nào sai lệch, `verifyProvider()` ném ngoại lệ (Promise rejected) để làm fail tiến trình.

##### 2.5. Tái sử dụng lớp Client thật (`ProductClient`) & Tách biệt Consumer–Provider
Một nguyên tắc bắt buộc của Pact là **Consumer test phải đi qua chính lớp Service Client của ứng dụng** (`ProductClient` tại [`tests/pact/consumer/product-client.js`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/pact/consumer/product-client.js)) thay vì tự viết lệnh `axios.get` rời rạc trong file test:
- `ProductClient.getProductById(id)` đóng gói URL `/api/products/${id}`, header `Accept: application/json` và cơ chế bóc `response.data`.
- Nhờ vậy, nếu ai đó sửa code trong `ProductClient` (ví dụ đổi đường dẫn hoặc thiếu header), chính Consumer test C1 sẽ fail ngay trước khi kịp xuất hợp đồng sai cho Backend.

---

#### 4.4.3. Luồng và cách thức hoạt động

##### 3.1. Vòng đời 2 pha tách biệt (Consumer Generation vs Provider Verification)
Quy trình CDCT trong Pact JS vận hành theo **hai pha bất đồng bộ theo thời gian và không gian**:
1. **Pha Consumer (`npm run test:consumer`):**
   - Mocha chạy [`product.consumer.test.js`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/pact/consumer/product.consumer.test.js).
   - `PactV3` khởi động Mock Server nội bộ; `ProductClient` gửi `GET /api/products/1` vào Mock Server.
   - Mock Server xác nhận request khớp đăng ký, trả về JSON mẫu; Chai kiểm tra `product.price` là `number` và bằng `30000000`.
   - Khi bài test pass, Pact tự động ghi tệp [`EShopMobile-EShopBackend.json`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/pact/pacts/EShopMobile-EShopBackend.json) và tắt Mock Server. **Backend thật hoàn toàn không cần chạy ở bước này.**
2. **Pha Provider (`npm run test:provider` hoặc C3):**
   - `Verifier` nạp tệp hợp đồng JSON, kích hoạt `stateHandlers['product with ID 1 exists']`.
   - Gửi request `GET /api/products/1` tới máy chủ Provider đang lắng nghe (`http://localhost:3000` hoặc `http://localhost:3005`).
   - Pact Rust Core Verifier đối chiếu toàn bộ phản hồi theo `matchingRules`, in báo cáo từng interaction và trả về exit code `0` (khớp) hoặc khác `0` (vi phạm). **Ứng dụng Mobile hoàn toàn không cần chạy ở bước này.**

##### 3.2. Cách Pact Rust Core Verifier đối soát HTTP Request, Headers & Matching Rules
Khi nhận phản hồi từ Provider, lõi **Pact Rust FFI** kiểm tra theo 3 lớp tuần tự:
1. **Status Code:** Phải khớp chính xác `200` (nếu Backend trả `204`, `404`, `500` đều đánh trượt).
2. **Response Headers:** Kiểm tra sự có mặt và giá trị của header đã ký (`Content-Type: application/json; charset=utf-8`), bỏ qua các header bổ sung khác của Express (như `X-Powered-By`, `ETag`).
3. **Response Body & Matching Rules:** Duyệt mọi khóa đã khai báo trong `response.body` của hợp đồng:
   - Nếu khóa biến mất hoặc đổi tên (ví dụ `price` $\rightarrow$ `unit_price`), báo lỗi `$ -> Actual map is missing the following keys: price`.
   - Nếu giá trị không thỏa mãn `matchingRules` (`$.price` kỳ vọng `integer` nhưng nhận `'30.000.000 ₫'`), báo lỗi `$.price -> Expected '30.000.000 ₫' (String) to be an integer number`.
   - Nếu có khóa mới không có trong hợp đồng (ví dụ `brand: "Apple"`), bộ đối soát **bỏ qua** và giữ kết quả `OK`.

##### 3.3. Quản lý trạng thái & Cô lập môi trường (Port 3000 SUT thật vs Port 3005 Stub C3)
Để vừa chứng minh tính chân thực trên SUT EShop vừa đảm bảo tái lập ổn định trong CI/CD, nhóm triển khai hai cơ chế cô lập cho quá trình kiểm chứng Provider:
- **Kiểm chứng trên SUT thật (Cổng `3000` — `verify.js` & `live-demo-c3.js`):** Script `verify.js` tự động thăm dò cổng `3000`; nếu Backend chưa chạy thì tự động `spawn('node', ['server.js'])` từ `backend/`, chờ HTTP sẵn sàng tối đa `10.000 ms`, chạy `Verifier`, và đóng tiến trình server tạm trong khối `finally`. Với `live-demo-c3.js --auto`, script sao lưu `backend/server.js` thành `server.js.backup`, lần lượt tiêm lỗi vào `/api/products/:id`, khởi động lại Backend thật để Verifier bắt lỗi, rồi hoàn nguyên sạch mã nguồn (kể cả khi nhấn Ctrl+C nhờ hook `SIGINT`).
- **Kiểm chứng bằng Stub Provider có trạng thái (Cổng `3005` — `pact-c3-runner.js`):** Khởi tạo một máy chủ Express nội bộ lắng nghe trên cổng `3005`, điều khiển 4 chế độ động thông qua biến `currentMode` (`BASELINE`, `MUTATION_RENAME`, `MUTATION_TYPE`, `MUTATION_NON_BREAKING`). Cách này chạy khép kín không động vào `backend/server.js` hay SQLite thật, loại bỏ hoàn toàn nhiễu I/O khi kiểm thử độ nhạy của **Verification Gate**.

##### 3.4. Cơ chế Deployment Gate (`Exit Code`) & Hệ sinh thái Pact Broker / `can-i-deploy`
- **Cơ chế chặn tại chỗ (Local Deployment Gate):** Trong môi trường hiện tại của dự án, `verify.js` đặt `process.exitCode = 1` ngay khi `verifyProvider()` ném lỗi. Trong pipeline CI của Provider, bước này đóng vai trò cổng chặn: mọi commit làm gãy hợp đồng khiến job dừng ngay trước bước deploy.
- **Chuẩn công nghiệp mở rộng (Pact Broker / PactFlow & `can-i-deploy`):** Khi hệ thống có nhiều nhóm Consumer/Provider phát triển trên các repository độc lập, file hợp đồng `.json` không gửi tay qua Git mà được Consumer đẩy (*publish*) lên **Pact Broker** gắn theo Git SHA/tag phiên bản. Provider kéo hợp đồng từ Broker về để verify và gửi lại kết quả xác minh. Trước khi phát hành lên bất kỳ môi trường nào (*Dev $\rightarrow$ Staging $\rightarrow$ Production*), pipeline chạy lệnh CLI **`pact-broker can-i-deploy`** để truy vấn ma trận tương thích toàn bộ Consumer–Provider.

##### 3.5. Sơ đồ luồng hoạt động minh họa
![Sơ đồ luồng hoạt động Pact JS Consumer-Provider Deployment Gate](images/06-pact-cdct-flow.svg)

---

#### 4.4.4. Tích hợp vào dự án & CI/CD Pipeline

##### 4.1. Cách tích hợp chung (Multi-repo Consumer/Provider, Git Contract vs Pact Broker)
Trong dự án thực tế:
- **Mô hình Monorepo (như EShop):** Lưu bài test Consumer, bài Verify Provider và thư mục `pacts/` trong cùng repository (`tests/pact/`), giúp cả hai phía kiểm chứng đồng bộ trên cùng nhánh phát triển.
- **Mô hình Multi-repo chuẩn công nghiệp:** Mã Consumer test nằm trong repo Mobile/Web; sau khi chạy test ở CI Consumer, tệp `.json` được publish lên **Pact Broker / PactFlow**; CI của Provider tự động tải các bản hợp đồng mới nhất về xác minh bằng `Verifier` và chặn deploy qua `can-i-deploy`.

##### 4.2. Thiết lập cụ thể cho dự án SUT EShop
Toàn bộ mã nguồn Pact JS được tổ chức tại [`tests/pact/`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/pact):

1. **Yêu cầu môi trường (Prerequisites):**
   - **Node.js:** v18+/v20+ và npm (thuần JavaScript, không cần JDK hay Docker khi chạy local).
   - **Dependencies (trong [`tests/pact/package.json`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/pact/package.json)):**
     - `@pact-foundation/pact`: `^13.2.0`
     - `mocha`: `^10.7.3`, `chai`: `^4.3.10`, `axios`: `^1.7.7`
   - **Cài đặt lần đầu:** `cd tests/pact && npm install`

2. **Cấu trúc thư mục `SUT-EShop/tests/pact/`:**
   ```text
   tests/pact/
   ├── package.json                           # Khai báo dependencies & 9 npm scripts (C1, C2, C3, live demo)
   ├── README.md                              # Hướng dẫn nhanh chạy các kịch bản Pact
   ├── consumer/
   │   ├── product-client.js                  # Lớp ProductClient mô phỏng tầng API service của EShopMobile
   │   └── product.consumer.test.js           # Kịch bản C1: Consumer Test (PactV3) sinh file hợp đồng JSON
   ├── pacts/
   │   └── EShopMobile-EShopBackend.json      # File hợp đồng chính thức (Pact Spec v3.0.0)
   ├── provider/
   │   └── verify.js                          # Kịch bản C2: Provider Verification đối soát Backend thật cổng 3000
   └── breaking-change/
       ├── pact-c3-runner.js                  # Kịch bản C3: Bộ điều phối 3 pha khép kín trên cổng 3005
       ├── verify-breaking.js                 # Demo nhanh lỗi đổi tên trường trên cổng 3001
       ├── live-demo-c3.js                    # Demo tiêm lỗi & tự hoàn nguyên trực tiếp trên backend/server.js (cổng 3000)
       └── Pact_C3_Execution_Guide.md         # Tài liệu hướng dẫn kỹ thuật chi tiết C3
   ```

##### 4.3. Cách thức thực thi bằng lệnh npm CLI
Đứng tại thư mục `tests/pact/`, nhóm cấu hình đầy đủ 9 kịch bản lệnh trong `package.json`:

```bash
# 1. Kịch bản C1: Chạy Consumer Test & sinh lại file hợp đồng EShopMobile-EShopBackend.json
npm run test:consumer

# 2. Kịch bản C2: Xác minh Provider trên Backend thật (tự khởi động cổng 3000 nếu chưa bật)
npm run test:provider

# 3. Kịch bản C3 (Khuyến nghị cho CI): Chạy tự động 3 pha (5 kiểm chứng) trên Stub cổng 3005
npm run test:c3

# 4. Kịch bản C3 trên SUT thật (Cổng 3000): Tự backup, tiêm 2 dạng lỗi vào server.js, verify và hoàn nguyên
npm run test:c3:live

# 5. Demo nhanh lẻ & Thao tác bán tự động khi thuyết trình:
npm run test:breaking         # Chạy verify-breaking.js trên cổng 3001
npm run demo:mutate:rename    # Tiêm lỗi price -> unit_price vào backend/server.js
npm run demo:mutate:type      # Tiêm lỗi price -> '30.000.000 ₫' vào backend/server.js
npm run demo:restore          # Khôi phục backend/server.js về nguyên bản
```

##### 4.4. Tích hợp CI/CD Deployment Gate & Xử lý các lỗi Setup thường gặp
1. **Cách hoạt động như Deployment Gate trong CI/CD:**
   - Khác với `postman-ci.yml` phải bật `--suppress-exit-code` do đang chạy trên SUT có lỗi nghiệp vụ đã biết, các bài kiểm thử Pact (`npm run test:consumer` và `npm run test:provider`) kiểm chứng giao diện tương thích chuẩn của `GET /api/products/1` và mặc định trả về **`Exit Code = 0` khi an toàn** hoặc **`Exit Code != 0` khi có Breaking Change**. Do đó chỉ cần hai bước trong pipeline GitHub Actions (`npm ci && npm run test:provider`) là đủ tạo cổng chặn tự động, hoặc chạy `npm run test:c3` để tự kiểm chứng độ nhạy của chính Verification Gate.
   - Hiện tại nhóm đã có sẵn workflow CI cho Postman (`postman-ci.yml`), Karate (`karate-ci.yml`) và Schemathesis (`schemathesis-ci.yml`); việc bổ sung `pact-ci.yml` chỉ cần tái sử dụng đúng khối cài Node.js 20 + `npm ci` của các workflow hiện hữu.

2. **Các lỗi Setup thường gặp và cách xử lý:**
   - **Xung đột cổng (`EADDRINUSE` trên cổng `3000`, `3001`, `3005` hoặc cổng Mock Server):** Xảy ra nếu một phiên `server.js` hoặc tiến trình test trước bị ngắt ngang chưa đóng socket. *Khắc phục:* Kiểm tra và giải phóng tiến trình đang giữ cổng trước khi chạy lại (`lsof -ti:3000 | xargs kill` hoặc `npx kill-port 3005`).
   - **File `backend/server.js` còn giữ mã đột biến sau khi demo thủ công:** Nếu chạy `npm run demo:mutate:rename` hoặc `demo:mutate:type` mà quên khôi phục, cả Postman lẫn Karate sẽ fail hàng loạt ở endpoint chi tiết sản phẩm. *Khắc phục:* Chạy ngay `npm run demo:restore` (hoặc `git checkout backend/server.js`).
   - **Lỗi không khớp `stateHandlers` khi mở rộng thêm interaction mới:** Nếu Consumer thêm `.given('...')` mới nhưng `verify.js` không khai báo handler tương ứng trong `stateHandlers`, hoặc dữ liệu DB thiếu bản ghi đó, quá trình verify có thể fail. *Khắc phục:* Khai báo đầy đủ `stateHandlers` và khởi tạo dữ liệu sạch từ `database.js` / `database.sqlite.baseline`.

---

#### 4.4.5. Thiết kế kịch bản kiểm thử cho EShop (C1, C2, C3)

##### 5.1. Phương pháp thiết kế CDCT & Bảng ma trận kịch bản tổng thể
Nhóm áp dụng phương pháp **Consumer-Driven Contract Design** xuất phát từ nhu cầu thực tế của ứng dụng di động `EShopMobile` (sử dụng `ProductClient` đọc chi tiết sản phẩm phục vụ hiển thị và tính giỏ hàng), sau đó kết hợp kỹ thuật **Fault Injection (Tiêm lỗi đột biến 3 pha)** để kiểm chứng năng lực chặn Breaking Change của Deployment Gate:

| Mã kịch bản | Đối tượng / Môi trường | API & Điều kiện (`providerStates`) | Kỳ vọng hợp đồng / Kiểm chứng | Vai trò trong kiến trúc chất lượng |
|---|---|---|---|---|
| **C1** | `EShopMobile` $\rightarrow$ Pact V3 Mock Server | `GET /api/products/1` (`product with ID 1 exists`) | Status `200`, JSON object có `id`, `category_id`, **`price`** (`integer`), `name`, `description`, `imageUrl` (`string`/`like`) | Sinh tệp hợp đồng chuẩn [`EShopMobile-EShopBackend.json`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/pact/pacts/EShopMobile-EShopBackend.json) |
| **C2** | Pact Verifier $\rightarrow$ `EShopBackend` thật (Cổng `3000`) | Replay `GET /api/products/1` từ file Pact | `1 interaction, 0 failures` — Backend nguyên bản thỏa mãn 100% hợp đồng | Xác nhận tương thích hiện tại giữa Mobile và Backend |
| **C3 — Pha 1** | `pact-c3-runner.js` (Cổng `3005`) & `live-demo-c3.js` (Cổng `3000`) | `BASELINE`: `price = 30000000` (Integer) | **PASS** — Thiết lập mốc đối chứng ban đầu | Chứng minh Gate không báo đỏ giả ở trạng thái chuẩn |
| **C3 — Pha 2A** | `pact-c3-runner.js` / `live-demo-c3.js` / `verify-breaking.js` | `MUTATION_RENAME`: Đổi `price` $\rightarrow$ `unit_price` (HTTP `200`) | **BLOCKED (FAIL)** với lỗi `missing the following keys: price` | Chứng minh bắt trọn Breaking Change Dạng 1 (tránh Mobile crash `undefined`) |
| **C3 — Pha 2B** | `pact-c3-runner.js` / `live-demo-c3.js` | `MUTATION_TYPE`: `price = '30.000.000 ₫'` (String, HTTP `200`) | **BLOCKED (FAIL)** với lỗi `Expected '30.000.000 ₫' (String) to be an integer number` | Tái hiện lỗi ép kiểu chuỗi ở EShop (tương tự Bug 1 Karate K2), chặn `NaN` |
| **C3 — Pha 2C** | `pact-c3-runner.js` | `MUTATION_NON_BREAKING`: Thêm trường mới `brand: 'Apple'` | **PASS** — Bỏ qua trường thừa Mobile chưa dùng | Chứng minh **Nguyên lý Postel**: Backend tiến hóa an toàn |
| **C3 — Pha 3** | `pact-c3-runner.js` & `live-demo-c3.js` | `BASELINE` (sau khi hoàn nguyên mã nguồn) | **PASS** trở lại | Xác nhận khả năng phục hồi và tính lặp lại của quy trình |

##### 5.2. Kịch bản C1: Consumer Contract Test cho `EShopMobile` (`product.consumer.test.js` & `product-client.js`)
Trong [`product.consumer.test.js`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/pact/consumer/product.consumer.test.js), Consumer test gọi trực tiếp `ProductClient` thay vì giả lập HTTP thủ công:

```javascript
const { PactV3, MatchersV3 } = require('@pact-foundation/pact');
const { like, integer, string } = MatchersV3;
const ProductClient = require('./product-client');

provider
  .given('product with ID 1 exists')
  .uponReceiving('a request for product with ID 1')
  .withRequest({
    method: 'GET',
    path: '/api/products/1',
    headers: { Accept: 'application/json' },
  })
  .willRespondWith({
    status: 200,
    headers: { 'Content-Type': 'application/json; charset=utf-8' },
    body: {
      id: integer(1),
      name: string('iPhone 15 Pro Max'),
      price: integer(30000000), // RÀNG BUỘC THEN CHỐT: price phải là kiểu Number/Integer
      description: like('Điện thoại cao cấp của Apple'),
      imageUrl: like('https://placehold.co/300x300/png?text=iPhone+15'),
      category_id: integer(1),
    },
  });

return provider.executeTest(async (mockserver) => {
  const client = new ProductClient(mockserver.url);
  const product = await client.getProductById(1);
  expect(product.price).to.be.a('number');
  expect(product.price).to.equal(30000000);
});
```
Điểm nhấn thiết kế nằm ở ràng buộc `price: integer(30000000)`: đây là trường tính toán sống còn của giỏ hàng Mobile, buộc Backend luôn phải giữ nguyên tên khóa `price` và kiểu số nguyên.

##### 5.3. Kịch bản C2: Provider Verification trên Backend thật (`verify.js` — Cổng 3000)
Tệp [`tests/pact/provider/verify.js`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/pact/provider/verify.js) tự động kiểm tra cổng `3000` (tự khởi chạy `backend/server.js` nếu chưa bật), cấu hình `stateHandlers` cho `'product with ID 1 exists'`, rồi chạy `new Verifier(verifierOptions).verifyProvider()`. Kết quả trả về xác nhận Backend EShop nguyên bản đáp ứng 100% hợp đồng của `EShopMobile` đối với sản phẩm ID `1`.

##### 5.4. Kịch bản C3: Quy trình 3 Pha mô phỏng & bắt Breaking Change (`pact-c3-runner.js` cổng 3005 & `live-demo-c3.js` cổng 3000)
Để vừa kiểm chứng nhanh trong CI vừa chứng minh thuyết phục trên mã nguồn `backend/server.js` thật, nhóm triển khai **hai góc nhìn bổ trợ**:
- **Phương pháp 1 — Bộ điều phối tự động CI/CD ([`pact-c3-runner.js`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/pact/breaking-change/pact-c3-runner.js), cổng `3005`):** Dựng Stub Provider điều khiển 4 chế độ (`BASELINE` $\rightarrow$ `MUTATION_RENAME` $\rightarrow$ `MUTATION_TYPE` $\rightarrow$ `MUTATION_NON_BREAKING` $\rightarrow$ `BASELINE`) theo quy trình 3 pha khép kín chỉ với một lệnh `npm run test:c3`.
- **Phương pháp 2 — Bằng chứng SUT thật ([`live-demo-c3.js`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/pact/breaking-change/live-demo-c3.js), cổng `3000`):** Tự động sao lưu `backend/server.js`, tiêm trực tiếp đoạn mã đột biến `price -> unit_price` (Pha 2A) và `price: "30.000.000 ₫"` (Pha 2B) vào endpoint `app.get("/api/products/:id")`, khởi động lại Express + SQLite thật để chạy `Verifier`, rồi hoàn nguyên sạch mã nguồn ở Pha 3.

```text
[PHA 1: Baseline Verification]  --> Hợp đồng khớp 100% (PASS)
               ↓
[PHA 2: Mutation & Injection]   --> Tiêm 2 Breaking Changes (Pact FAILED & BLOCKED)
                                    + 1 Non-breaking Change thêm trường brand (Pact PASSED)
               ↓
[PHA 3: Rollback & Re-verify]   --> Hoàn nguyên mã nguồn chuẩn (PASS trở lại)
```

##### 5.5. Phân tích tiến hóa an toàn (`Non-breaking` & `Safe Dead Code Removal`) & So sánh năng lực bắt Breaking Change
Ngoài khả năng chặn lỗi, CDCT đem lại hai giá trị thực tiễn trong tiến hóa API:
1. **Tiến hóa mở rộng (Pha 2C):** Provider thoải mái thêm `brand: "Apple"` hoặc các trường phục vụ riêng cho `frontend-web` mà không làm fail build của `EShopMobile`.
2. **Xóa trường thừa an toàn (Safe Dead Code Removal):** Khi Backend muốn dọn bỏ một cột cũ trong database, chỉ cần kiểm tra tập hợp đồng Pact; nếu không có Consumer nào đăng ký trường đó trong `interactions`, Backend có thể xóa an toàn thay vì đoán mò.

| Tiêu chí so sánh | Postman & Newman (P1–P3) | Karate Framework (K1–K3) | Pact JS CDCT (C1–C3) |
|---|---|---|---|
| **Cơ sở phát hiện lỗi** | Dữ liệu kỳ vọng viết tĩnh trong test script của QA | Fuzzy Matchers trong kịch bản Gherkin của QA | **Hợp đồng độc lập do chính code Consumer ký** |
| **Phản ứng khi đổi tên trường** | Dễ báo **PASS nhầm** nếu chỉ assert status `200` | Bắt được nếu có schema match, nhưng phải bảo trì schema thủ công | **Tự động bắt FAIL 100%**, chỉ rõ chính xác khóa bị thiếu |
| **Phản ứng khi thêm trường mới** | Có thể fail nếu dùng strict JSON Schema | Dễ fail nếu dùng exact match `match response ==` | **PASS an toàn** (tự động bỏ qua trường thừa) |
| **Vai trò trong CI/CD** | Báo cáo chức năng/bảo mật sau khi dựng SUT thật | Báo cáo kiểm thử hồi quy tích hợp E2E | **Deployment Gate** chặn deploy ngay tại bước verify Provider |

##### 5.6. Nhóm bài toán Pact JS không làm tốt hoặc không làm được (Giới hạn & Hướng xử lý)
Pact JS **không thay thế kiểm thử chức năng API hay bảo mật**:

| Nhóm bài toán | Vì sao Pact JS không làm tốt / không làm được? | Hướng xử lý & Công cụ thay thế trong dự án |
|---|---|---|
| **1. Kiểm thử Logic Nghiệp vụ & Công thức Tính toán** | • Pact chỉ kiểm tra *cấu trúc và kiểu dữ liệu* khớp hợp đồng mẫu, không kiểm tra xem phép tính bên trong Backend có đúng quy tắc SRS hay không (ví dụ lỗi tính chiết khấu âm `B4`: `discount_amount = -9000000` vẫn là số nguyên!). | **Chuyển giao cho Postman & Karate:** Viết assertion nghiệp vụ đối chiếu công thức SRS (`1.000.000 * 10% = 100.000`). |
| **2. Kiểm thử Bảo mật (RBAC, SQLi, JWT Forgery)** | • Contract test không mô phỏng tấn công SQL Injection (`B17`), leo quyền Admin (`B5`, `B24`) hay rò rỉ dữ liệu nhạy cảm trên các endpoint không được Consumer đăng ký. | **Chuyển giao cho Postman (`00 RUN ALL`) & Karate (`K3 @security`):** Bao phủ 4 tầng kiểm thử bảo mật và phân quyền. |
| **3. Kiểm thử Luồng Nghiệp vụ Nhiều Bước (Stateful E2E Workflow)** | • Mỗi interaction trong Pact là độc lập (giả lập điều kiện bằng `providerStates`), không thực thi chuỗi hành động phụ thuộc dữ liệu động liên hoàn như Đăng ký $\rightarrow$ Đăng nhập $\rightarrow$ Giỏ hàng $\rightarrow$ Checkout $\rightarrow$ My Orders. | **Chuyển giao cho Karate Framework (K3):** Dùng token chaining `#(authToken)` và `contains deep` kiểm chứng luồng E2E 7 bước. |

---

#### 4.4.6. Kết quả thực thi và phân tích

##### 6.1. Kết quả chạy thực nghiệm (C1, C2, C3 Terminal Walkthrough & Bảng tổng kết 5 pha)
- **Kịch bản C1 (`npm run test:consumer`):** Chạy qua Mocha + Pact V3 Mock Server, sinh thành công tệp [`tests/pact/pacts/EShopMobile-EShopBackend.json`](file:///home/quocky05/academy/software-testing/seminar/SUT-EShop/tests/pact/pacts/EShopMobile-EShopBackend.json) (`1 passing`, `1 interaction`).
- **Kịch bản C2 (`npm run test:provider`):** Đối soát với Backend EShop nguyên bản trên cổng `3000`, kết quả **`1 interaction, 0 failures` (`VERIFICATION SUCCESSFUL`)**.
- **Kịch bản C3 (`npm run test:c3`):** Bộ điều phối `pact-c3-runner.js` thực thi trọn vẹn cả 5 bước kiểm chứng và xuất bảng tổng kết `console.table(results)`:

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
*(Kết quả trên SUT Backend thật cổng `3000` qua `npm run test:c3:live` cũng cho kết quả đồng nhất ở Pha 1, Pha 2A, Pha 2B và Pha 3).*

##### 6.2. Phân tích log lỗi Pact Verifier & Bẫy kỹ thuật `Pact Rust FFI Coercion Trap`
Khi đối soát thất bại ở Pha 2A và Pha 2B, **Pact Rust Core Verifier** in ra chẩn đoán chính xác tới từng JSONPath:
- **Log Pha 2A (Đổi tên trường `price` $\rightarrow$ `unit_price`, HTTP `200 OK`):**
  ```text
  Failures:
  1) Verifying a pact between EShopMobile and EShopBackend Given product with ID 1 exists
     1.1) has a matching body
          $ -> Actual map is missing the following keys: price
  [ERROR] pact-core: Verification unsuccessful (BLOCKED)
  ```
- **Log Pha 2B (Format tiền tệ `'30.000.000 ₫'` thay vì số nguyên, HTTP `200 OK`):**
  ```text
  Failures:
  1) Verifying a pact between EShopMobile and EShopBackend Given product with ID 1 exists
     1.1) has a matching body
          $.price -> Expected '30.000.000 ₫' (String) to be an integer number
  [ERROR] pact-core: Verification unsuccessful (BLOCKED)
  ```

**Phát hiện kỹ thuật chuyên sâu — `Pact Rust FFI Coercion Trap`:**
Trong quá trình thực nghiệm Kịch bản C3, nhóm phát hiện một đặc điểm nội tại quan trọng của lõi **Pact Rust FFI (`0.4.22`)**:
- Khi một trường được khai báo matcher `integer` trong tệp Pact, nếu Provider trả về một **chuỗi chỉ gồm các chữ số** (ví dụ `"30000000"` hoặc `"28000000"` như ở Bug 1 của EShop với sản phẩm ID 2), bộ phân tích của Pact Rust Core có cơ chế **ép kiểu tự động (Type Coercion)** chuỗi số sang số nguyên và có thể đánh giá là hợp lệ!
- **Cách xử lý trong thực nghiệm:** Để minh chứng tuyệt đối lỗi Type Mismatch và phản ánh sát kịch bản định dạng tiền tệ thực tế hay gặp ở Backend, Pha 2B sử dụng chuỗi có ký tự định dạng `'30.000.000 ₫'`; đồng thời với các trường hợp cần chặn tuyệt đối chuỗi thuần số, Consumer cần kiểm chứng nghiêm ngặt kiểu dữ liệu JS (`expect(product.price).to.be.a('number')`) hoặc kết hợp Karate Fuzzy Matcher `'#number'` (vốn phân biệt chặt `"28000000"` là `STRING`).

##### 6.3. Đánh giá chất lượng bộ test Pact JS
- **Độ bao phủ (Coverage):** Tập trung chặt chẽ vào ranh giới hợp đồng trọng yếu của `EShopMobile` trên `GET /api/products/1` (kiểm tra đủ Status `200`, `Content-Type` header và 6 trường dữ liệu). *Lưu ý phạm vi:* Hợp đồng C1 hiện tại mới bảo vệ tương tác cho `id = 1`, chưa đăng ký cho `id = 2` hay các endpoint Giỏ hàng/Checkout/Coupon.
- **Tính ổn định & Lặp lại (Stability & Determinism):** C1 chạy với Mock Server nên ổn định tuyệt đối 100%; C2 dựa vào sản phẩm `id = 1` do `database.js` khởi tạo sẵn; C3 trên cổng `3005` (`pact-c3-runner.js`) chạy hoàn toàn trong RAM nên đạt **0% flaky test** qua mọi lần chạy lặp.
- **Khả năng bảo trì (Maintainability):** Mã nguồn C1 (`57` dòng), `ProductClient` (`31` dòng) và C2 (`120` dòng) ngắn gọn, tách bạch rõ ràng theo vai trò Consumer và Provider, dễ review trên Git.

---

#### 4.4.7. Lợi thế và đánh đổi

##### 7.1. Lợi thế cốt lõi (Pros)
1. **Chặn Breaking Change chính xác ngay cả khi HTTP trả `200 OK`:** Chỉ cần một trường bắt buộc của Consumer bị đổi tên hoặc đổi kiểu, Pact Verifier lập tức chặn bản build kèm thông báo trỏ đúng JSONPath lỗi.
2. **Kiểm thử độc lập & Tốc độ mili-giây:** Consumer test không cần Backend; Provider Verification không cần dựng Mobile App hay cả hệ thống E2E, phù hợp làm chốt chặn nhanh trong CI/CD.
3. **Cho phép Backend tiến hóa an toàn (Postel Law & Safe Dead Code Removal):** Bổ sung trường mới không gây fail giả; xóa trường không có trong hợp đồng trở nên an toàn có cơ sở.
4. **Thuần hệ sinh thái Node.js:** Chỉ cần `npm install`, không đòi hỏi cài đặt Java/Maven như Karate hoặc REST Assured.

##### 7.2. Đánh đổi và hạn chế (Trade-offs & Cons)
1. **Phạm vi bảo vệ phụ thuộc hoàn toàn vào những gì Consumer đã viết:** Vì hợp đồng C1 mới đăng ký `GET /api/products/1`, lỗi ép kiểu ở `GET /api/products/2` hoặc lỗi thiếu validation ở các endpoint khác nằm ngoài tầm bảo vệ của tệp Pact hiện tại.
2. **Chi phí xây dựng & đồng bộ `stateHandlers`:** Với các endpoint phức tạp (đặt hàng, giỏ hàng có user đăng nhập), đội ngũ Backend phải viết và bảo trì các hàm chuẩn bị trạng thái SQLite (`stateHandlers`) khớp từng tên `.given(...)` mà Consumer khai báo.
3. **Không thay thế được kiểm thử chức năng & bảo mật:** Pact không phát hiện được lỗi tính sai tiền (`B4`), thiếu kiểm tra quyền Admin (`B5`) hay SQL Injection (`B17`).
4. **Đòi hỏi hạ tầng Pact Broker khi mở rộng nhiều đội nhóm:** Ở quy mô nhiều service, việc lưu file `.json` thủ công trở nên bất tiện; nhóm cần triển khai Pact Broker / PactFlow (lưu ý gói Starter miễn phí của PactFlow giới hạn 2 integrations).

##### 7.3. Đối chiếu trực tiếp với kết quả thực nghiệm ở Mục 4.4.6 (Trải nghiệm thực tế trên EShop)
- **Minh chứng thực nghiệm cho Lợi thế:** Kịch bản C3 (`npm run test:c3` và `npm run test:c3:live`) đã chứng minh đầy đủ 5 trạng thái: phát hiện chính xác lỗi thiếu khóa `price` (Pha 2A) và sai kiểu `'30.000.000 ₫'` (Pha 2B) trong khi vẫn cho qua trường mở rộng `brand: "Apple"` (Pha 2C) và phục hồi xanh sạch sau rollback (Pha 3).
- **Minh chứng thực nghiệm cho Đánh đổi:** Khi đối chiếu với thực tế EShop, hợp đồng C1 trên `id = 1` không tự động bắt được lỗi `price` kiểu chuỗi `"28000000"` ở `id = 2` (**Bug 1 của Karate K2 / B3 của Postman**) vừa do phạm vi hợp đồng chưa phủ `id = 2`, vừa do **Pact Rust FFI Coercion Trap** đối với chuỗi thuần chữ số — khẳng định vì sao dự án phải kết hợp **Pact JS + Karate + Postman** thay vì chỉ dùng một công cụ đơn lẻ.

---

#### 4.4.8. Checklist: Khi nào nên / không nên dùng Pact JS

##### 8.1. Bảng đối chiếu quyết định: "Nên dùng Pact JS khi…" vs "Cân nhắc công cụ khác khi…"

| ✅ Nên dùng Pact JS (CDCT) khi… | 🔄 Cân nhắc công cụ khác khi… (Gợi ý công cụ thay thế) |
|---|---|
| • Có **nhiều đội ngũ Consumer** (`EShopMobile`, `EShopWeb`, `EShopAdmin`) và Provider phát triển, phát hành độc lập theo chu kỳ riêng. | • Cần kiểm chứng **logic nghiệp vụ sâu, công thức tính toán, luồng E2E có trạng thái** hoặc **bảo mật RBAC/SQLi** $\rightarrow$ **Dùng Karate Framework hoặc Postman/Newman**. |
| • Muốn lập **Deployment Gate tự động** chặn các thay đổi phá vỡ hợp đồng (xóa/đổi tên trường, đổi kiểu dữ liệu) trước khi code Backend lên Production. | • Hệ thống chỉ là một monolith nhỏ do **một người/một nhóm duy nhất** kiểm soát cả Frontend lẫn Backend và ít có nguy cơ API Drift $\rightarrow$ **Dùng Karate / Integration Test truyền thống** để tiết kiệm chi phí maintain `stateHandlers`. |
| • Cần **kiểm thử tích hợp nhanh không phụ thuộc môi trường** (Consumer test chạy khi Backend chưa xong; Provider test chạy không cần app Mobile). | • Không thể can thiệp vào mã nguồn Consumer để viết test Pact (ví dụ API công khai cho bên thứ ba không xác định) $\rightarrow$ **Dùng OpenAPI Schema Testing (Schemathesis / Postman Schema)**. |
| • Backend cần biết chắc trường dữ liệu nào còn được client dùng để **xóa bỏ dead code an toàn**. | • Cần **kiểm thử hiệu năng & chịu tải cao** $\rightarrow$ **Dùng Apache JMeter / k6**. |

##### 8.2. Cây quyết định lựa chọn Pact JS trong chiến lược kiểm thử API (Decision Tree)

![Cây quyết định lựa chọn Pact JS](images/07-pact-decision-tree.svg)

---

#### 4.4.9. Best Practices & 3 Bẫy Kỹ Thuật (Failure Modes)

##### 9.1. Các nguyên tắc thực hành tốt nhất (Best Practices) khi triển khai Pact JS
1. **Luôn gọi qua Service Client thật của Consumer (`ProductClient`), không viết `axios`/`fetch` rời rạc trong test:** Đảm bảo hợp đồng phản ánh đúng đường dẫn, header và cách đọc payload mà ứng dụng thật đang dùng.
2. **Dùng Matcher chặt ở trường sống còn (`integer()` cho tiền tệ/ID), `like()` cho dữ liệu mô tả:** Tránh lạm dụng `like()` cho mọi trường vì `like(30000000)` dễ nới lỏng quá mức, đồng thời tránh hardcode giá trị động (như timestamp) khiến Provider verify bị lỗi giả.
3. **Chỉ đưa vào hợp đồng những trường Consumer thực sự sử dụng:** Giữ hợp đồng tinh gọn để tôn trọng nguyên lý Postel và giúp Provider tự do thêm/xóa các trường ngoài hợp đồng.
4. **Giữ `providerStates` sạch và có thể lặp lại:** Dùng dữ liệu chuẩn hóa hoặc database baseline (`database.sqlite.baseline`) trong `stateHandlers`, tránh để dữ liệu rác giữa các lần verification.
5. **Kiểm chứng cả thông điệp lỗi của Deployment Gate (khi test chính Gate như C3):** Không chỉ kiểm tra `exitCode != 0` mà phải đối soát đúng nguyên nhân (`missing keys: price` ở Pha 2A, `integer` mismatch ở Pha 2B) để tránh ngộ nhận lỗi kết nối/sập server là bắt được Breaking Change.

##### 9.2. Ba Bẫy Kỹ Thuật Khiến Pact JS Đánh Lừa Người Dùng (3 Real Failure Modes — Yêu cầu Rubric T06)
> [!WARNING]
> Theo yêu cầu bắt buộc của đề tài **T06 (Mục 9 — Topic-Specific Grading Notes)**, dưới đây là **3 bẫy kỹ thuật thực tế** trong Pact JS có thể dẫn tới **Báo xanh giả (False Positive — lọt Breaking Change)** hoặc **Phán quyết sai nguyên nhân** nếu kỹ sư không nắm rõ cơ chế bên dưới:

1. **Bẫy 1: Bẫy ép kiểu của lõi Pact Rust FFI đối với chuỗi thuần chữ số (`Type Coercion Trap` — False Positive)**
   - **Cơ chế đánh lừa:** Khi hợp đồng khai báo matcher `integer` cho trường `price`, bộ phân tích của **Pact Rust FFI** có cơ chế ép kiểu tự động đối với các chuỗi chỉ chứa ký tự số (như `"30000000"` hoặc `"28000000"` — đúng dạng Bug 1 của EShop với sản phẩm ID 2). Nếu Provider vô tình trả về `"28000000"` dạng String, Pact Rust Core vẫn có thể cho **PASS**, trong khi phép cộng `"28000000" + 50000` phía JS trên Mobile bị nối chuỗi sai lệch!
   - **Cách phòng tránh:** Kiểm tra chặt kiểu JSON nguyên thủy trong unit test Consumer (`expect(product.price).to.be.a('number')`), kết hợp dùng chuỗi có định dạng đặc biệt (`'30.000.000 ₫'`) khi kiểm chứng độ nhạy của Gate (Pha 2B) và kết hợp thêm lớp kiểm chứng `'#number'` của Karate.

2. **Bẫy 2: Hợp đồng thiếu độ phủ hoặc gọi HTTP thô tách rời code Mobile (False Confidence)**
   - **Cơ chế đánh lừa:** Hợp đồng Pact chỉ bảo vệ đúng những endpoint và trường dữ liệu đã được Consumer đăng ký. Ở EShop, hợp đồng C1 mới ký cho `GET /api/products/1` nên lỗi ở `GET /api/products/2` hay `POST /api/checkout` hoàn toàn nằm ngoài vùng bảo vệ. Tương tự, nếu bài test Consumer tự gọi `fetch` thô thay vì gọi hàm thật của `EShopMobile` (`ProductClient`), hoặc dùng `like()` quá lỏng cho mọi trường, hợp đồng có thể xanh 100% dù code Mobile thật đang đọc sai tên trường hoặc thiếu field.
   - **Cách phòng tránh:** Bắt buộc bọc mọi lời gọi mạng qua lớp Client thật của Consumer, liệt kê đủ các tương tác quan trọng (Products, Cart, Checkout, Coupon) và rà soát độ chặt của từng `MatchersV3`.

3. **Bẫy 3: "Đúng kết quả nhưng sai lý do" & Lệch dữ liệu `stateHandlers` (Misleading Gate Verdict)**
   - **Cơ chế đánh lừa:** Trong CI/CD hoặc script kiểm chứng Gate, nếu chỉ kiểm tra điều kiện `try/catch` (`exitCode != 0`) rồi kết luận "Pact đã chặn đúng Breaking Change", hệ thống có thể bị đánh lừa khi nguyên nhân thực sự khiến `Verifier` lỗi là **chạy nhầm cổng Backend (`3000` vs `3005`)**, server chưa kịp khởi động (`Connection Refused`), hoặc `stateHandlers` dựng dữ liệu giả không khớp với schema thực tế của SQLite. Khi đó Provider Verification có thể fail giả (hoặc pass trên stub giả dù chạy thật vẫn lỗi).
   - **Cách phòng tránh:** Luôn đối soát log/thông điệp lỗi cụ thể từ Pact Verifier (`Actual map is missing the following keys: price`, `Expected ... to be an integer number`), kiểm tra cổng `providerBaseUrl` và đồng bộ `stateHandlers` với dữ liệu SQLite thật.

---

#### 4.4.10. Kết luận và hướng phát triển

##### 10.1. Tóm tắt giá trị cốt lõi & Bài học kinh nghiệm rút ra
Qua quá trình triển khai hoàn chỉnh **C1, C2, C3** giữa `EShopMobile` và `EShopBackend`, nhóm rút ra 3 bài học trọng tâm:
1. **Pact JS giải quyết đúng điểm mù của Functional API Testing:** Chỉ với một tệp hợp đồng `EShopMobile-EShopBackend.json` và tốc độ thực thi dưới ~1 giây, Pact chặn đứng ngay các Breaking Change âm thầm (đổi `price` $\rightarrow$ `unit_price`, đổi số nguyên sang `'30.000.000 ₫'`) mà test kiểm tra HTTP 200 dễ bỏ lọt, đồng thời vẫn cho phép Backend mở rộng an toàn (`brand: "Apple"`).
2. **Consumer-Driven Contract Testing là mảnh ghép bổ trợ chứ không thay thế Karate/Postman:** Pact bảo vệ ranh giới giao tiếp giữa Consumer và Provider, còn Postman và Karate bảo vệ logic nghiệp vụ bên trong, luồng E2E stateful và an toàn bảo mật — ba công cụ tạo thành phòng tuyến nhiều lớp khép kín cho EShop.
3. **Hiểu rõ giới hạn nội tại của engine là điều kiện để kiểm thử tin cậy:** Phát hiện ra **Pact Rust FFI Coercion Trap** và bẫy *"đúng kết quả nhưng sai lý do"* giúp nhóm thiết kế các chốt chặn kiểm chứng chặt chẽ hơn thay vì tin tưởng mù quáng vào màu xanh/đỏ của công cụ.

##### 10.2. Hướng mở rộng và phát triển trong tương lai
1. **Mở rộng phạm vi hợp đồng cho `EShopMobile` và thêm Consumer `EShopWeb` / `EShopAdmin`:** Bổ sung interaction cho `GET /api/products` (danh sách), `POST /api/apply-coupon` và `POST /api/checkout` (đặc biệt để giải quyết trực tiếp các điểm lệch giữa Mobile payload, `api_specification.md` và SRS đã phát hiện ở Phần Postman).
2. **Triển khai Pact Broker / PactFlow tập trung & Lệnh `can-i-deploy`:** Thay thế việc lưu tệp `.json` cục bộ bằng Pact Broker (Docker + PostgreSQL hoặc PactFlow) để quản trị ma trận phiên bản đa nhánh (*Dev $\rightarrow$ Staging $\rightarrow$ Production*).
3. **Đóng gói workflow `.github/workflows/pact-ci.yml` hoàn chỉnh:** Tích hợp `npm run test:consumer`, `npm run test:provider` và `npm run test:c3` vào GitHub Actions chạy song song cùng `postman-ci.yml` và `karate-ci.yml` như Tầng 1 (*Contract Gate*) trong kiến trúc Quality Gate phân tầng của dự án.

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
| **Pact JS** | Xung đột cổng (`EADDRINUSE`) khi chạy test hoặc demo | Tiến trình Mock Server (cổng `1234`) hoặc Provider/Stub (`3000`, `3001`, `3005`) từ lần chạy trước chưa tắt hẳn | Chạy `npx kill-port 1234` (hoặc `3000`/`3005`), hoàn nguyên `backend/server.js` bằng `npm run demo:restore` |
| **Pact JS (C3)** | Kiểm thử Type Mismatch báo PASS giả (False Positive) | Lõi Pact Rust Core FFI tự động ép kiểu (Coercion) chuỗi thuần chữ số thành integer | Sử dụng chuỗi định dạng tiền tệ chuyên biệt (`'30.000.000 ₫'`) để kiểm soát chặt chẽ việc chặn kiểu String |

> **Tham chiếu mở rộng:** Các phân tích chuyên sâu về **3 Bẫy Kỹ Thuật (Failure Modes — Rubric T06)** cho từng công cụ được trình bày chi tiết tại [Mục 4.2.9](#429-best-practices--3-bẫy-kỹ-thuật-failure-modes) (Postman & Newman), [Mục 4.3.9](#439-best-practices--3-bẫy-kỹ-thuật-failure-modes) (Karate Framework) và [Mục 4.4.9](#449-best-practices--3-bẫy-kỹ-thuật-failure-modes) (Pact JS).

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
