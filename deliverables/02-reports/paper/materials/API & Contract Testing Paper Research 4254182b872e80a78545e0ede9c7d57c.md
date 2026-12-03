# API & Contract Testing Paper Research

[Report Template](https://app.notion.com/p/Report-Template-4254182b872e80d88489de9367d2f074?pvs=21)

### 1. API Testing: *AutoRestTest: A Multi-Agent Approach for REST API Testing with Semantic Graphs and LLM-Driven Inputs*

- **Tác giả:** Myeongsoo Kim, Tyler Stennett, Saurabh Sinha, Alessandro Orso (Georgia Tech & IBM Research)
- **Kênh & Năm công bố:** *IEEE/ACM International Conference on Software Engineering (ICSE 2025 Research Track)* — *Rank: Tier-1 / CORE A (CCF-A)*
- **Link Paper:**
    - [Paper chính thức ICSE 2025 (arXiv PDF)](https://arxiv.org/pdf/2411.07098)
    - [Companion Tool Paper (arXiv PDF)](https://arxiv.org/pdf/2501.08600)
- **Link Mã nguồn:** [GitHub: selab-gatech/autoresttest](https://github.com/selab-gatech/autoresttest)

#### Khái quát nội dung chính

- **Vấn đề giải quyết:** Các công cụ fuzzing REST API truyền thống thường sinh dữ liệu ngẫu nhiên hoặc dựa vào từ điển đơn giản, dẫn đến hai điểm nghẽn lớn: (1) đầu vào thiếu ngữ nghĩa thực tế nên bị hệ thống từ chối ngay tại tầng kiểm tra hợp lệ (`400 Bad Request`), và (2) không suy diễn chính xác chuỗi phụ thuộc trạng thái giữa các endpoint (ví dụ: tạo tài nguyên trước, lấy ID để cập nhật hoặc xóa sau).
- **Phương pháp & Kỹ thuật cốt lõi:**
    - **Đồ thị phụ thuộc thuộc tính ngữ nghĩa (SPDG — Semantic Property Dependency Graph):** Phân tích đặc tả OpenAPI kết hợp độ tương đồng ngữ nghĩa để ánh xạ mối quan hệ sản xuất–tiêu thụ (producer–consumer) giữa các tham số đầu vào và trường dữ liệu phản hồi của các endpoint khác nhau.
    - **Học tăng cường đa tác tử (MARL với Q-Learning):** Sử dụng 4 tác tử độc lập phối hợp học chính sách tối ưu hóa trong quá trình chạy: chọn endpoint, chọn tổ hợp tham số, sinh giá trị dữ liệu và cấu hình header.
    - **Sinh dữ liệu định hướng bằng LLM:** Kết hợp mô hình ngôn ngữ lớn (hỗ trợ OpenAI API như `gpt-4o-mini` hoặc mô hình chạy cục bộ qua Ollama, LM Studio, vLLM) để tạo ra các giá trị đầu vào sát ngữ cảnh nghiệp vụ thực tế (tên sản phẩm, địa chỉ, số lượng, mã định danh).
- **Kết quả thực nghiệm công bố:** Trên tập 12 dịch vụ REST chuẩn mực (tổng hợp từ bộ benchmark quốc tế), AutoRestTest phát hiện **42 lỗi máy chủ (HTTP 500)**, vượt trội rõ rệt so với EvoMaster (20 lỗi) và RESTler (14 lỗi), đồng thời đạt độ phủ mã nguồn và độ phủ đặc tả cao nhất.

### Thao tác kiểm chứng

#### Bước 1: Chạy lại kết quả được công bố (Tái lập thực nghiệm)

Trong kho mã nguồn của AutoRestTest có tích hợp sẵn bộ benchmark các dịch vụ REST mà nhóm tác giả đã dùng để đánh giá trong bài báo (thư mục `services/`):

1. **Dựng môi trường:**
    - Clone repo `selab-gatech/autoresttest`, cài đặt bằng Python 3.10 + Poetry (`poetry install`) hoặc build qua Docker (`docker build -t autoresttest .`).
    - Cấu hình khóa API LLM trong file `.env` (khuyên dùng `gpt-4o-mini` để tiết kiệm chi phí, khoảng 0,1 USD cho ~15 endpoint, hoặc kết nối mô hình chạy cục bộ qua Ollama/LM Studio/vLLM hỗ trợ JSON mode).
2. **Chạy trên dịch vụ benchmark của bài báo:**
    - Build và khởi chạy 1–2 dịch vụ mẫu có sẵn trong thư mục `services/` (ví dụ `features-service`, `ncs` hoặc `scs` thông qua script `build_jdk8_1_services.sh` và `run_service_mac.py`).
    - Cấu hình file `config.yaml` trỏ tới đặc tả OpenAPI của dịch vụ mẫu đó và chạy AutoRestTest.
3. **Đối chiếu số liệu báo cáo:**
    - Thu thập nhật ký thực thi (số lượng yêu cầu đã gửi, độ phủ đặc tả/endpoint coverage và số lỗi `HTTP 500 Internal Server Error` phát hiện được) rồi so sánh với bảng kết quả trong mục *Evaluation* của bài báo ICSE 2025 để chứng minh công cụ vận hành đúng như công bố.

#### Bước 2: Thử nghiệm trên các trường hợp thực tế của `SUT-EShop` (JavaScript)

1. **Chuẩn bị đầu vào từ `SUT-EShop`:**
    - Khởi chạy server Node.js/JavaScript của `SUT-EShop` trên môi trường local (ví dụ `http://localhost:3000`).
    - Xuất tệp đặc tả `openapi.json` / `openapi.yaml` của `SUT-EShop` (nếu dự án chưa có sẵn tệp tĩnh, dùng thư viện Node.js như `swagger-jsdoc` hoặc `swagger-autogen` để trích xuất từ các route).
2. **Thiết kế các ca thử nghiệm thực tế:**
    - **Ca 1 — Khai thác chuỗi phụ thuộc trạng thái (SPDG):** Chạy AutoRestTest trên nhóm API sản phẩm và danh mục (`GET /products`, `POST /products`, `GET /products/:id`, `PUT /products/:id`, `DELETE /products/:id`) để kiểm tra xem tác tử đồ thị ngữ nghĩa có tự lấy được `productId` vừa tạo để truyền sang bước cập nhật/xóa hay không.
    - **Ca 2 — Sinh dữ liệu đầu vào sát ngữ nghĩa nghiệp vụ E-Shop:** Quan sát cách LLM tạo giá trị cho các trường phức tạp khi tạo sản phẩm hoặc đơn hàng (tên sản phẩm, email khách hàng, địa chỉ giao hàng, số lượng, giá tiền) và kiểm tra xem hệ thống có phát sinh lỗi `500` khi nhận dữ liệu biên hoặc dữ liệu ngữ nghĩa bất thường không.
    - **Ca 3 — Kiểm thử API có xác thực (Lưu ý kỹ thuật):** Tác tử Header của AutoRestTest mặc định đang tắt và chỉ hỗ trợ `Basic Auth`. Với các API giỏ hàng/đặt hàng của `SUT-EShop`, nhóm có thể thử nghiệm trên các endpoint công khai/Basic Auth, hoặc tạm mở/giả lập xác thực trên nhánh test để đo lường khả năng sinh dữ liệu của công cụ.

### 2. Contract Testing: *Schemathesis: Deriving Semantics-Aware Fuzzers from Web API Schemas*

- **Tác giả:** Zac Hatfield-Dodds, Dmitry Dygalo
- **Kênh & Năm công bố:** *IEEE/ACM International Conference on Software Engineering: Companion Proceedings (ICSE-Companion 2022)* — **Rank: Hội nghị ICSE (Tier-1)**
- **Link Paper:** [Paper trên arXiv](https://arxiv.org/abs/2112.10328)
- **Link Mã nguồn:**
    - [GitHub: schemathesis/schemathesis](https://github.com/schemathesis/schemathesis)
    - [Trang chủ & Tài liệu hướng dẫn chính thức](https://schemathesis.io/)

#### Khái quát nội dung chính

- **Vấn đề giải quyết:** Trong phát triển API hiện đại, hợp đồng giao tiếp giữa nhà cung cấp dịch vụ (Provider) và bên sử dụng (Consumer) được định nghĩa qua lược đồ (OpenAPI, GraphQL, gRPC). Tuy nhiên, mã nguồn thực thi rất dễ lệch khỏi hợp đồng đã công bố (trả về sai kiểu dữ liệu, thiếu trường bắt buộc, trả mã HTTP không khai báo hoặc sập máy chủ trước dữ liệu biên).
- **Phương pháp & Kỹ thuật cốt lõi:**
    - **Kiểm thử dựa trên thuộc tính (Property-Based Testing) suy diễn từ Schema:** Tự động biên dịch đặc tả OpenAPI (2.0, 3.0, 3.1, 3.2), GraphQL hoặc gRPC thành các bộ sinh dữ liệu nhận thức ngữ nghĩa (semantics-aware generators) phủ toàn bộ kiểu dữ liệu, định dạng chuỗi (email, UUID, date-time), ràng buộc độ dài và giá trị biên.
    - **Kiểm thử hợp đồng có trạng thái (Stateful Contract Testing):** Khai thác các liên kết (`links`) và quan hệ tài nguyên trong lược đồ để tự động ghép nối chuỗi lời gọi CRUD (ví dụ: đăng nhập → tạo giỏ hàng → thêm sản phẩm → kiểm tra đơn hàng) và tự động thu nhỏ (shrinking) chuỗi yêu cầu khi phát hiện lỗi về kịch bản tối giản nhất.
    - **Đối chiếu hợp đồng đa tầng (Contract Conformance Oracles):** Ở mọi phản hồi HTTP, công cụ tự động kiểm tra tính tuân thủ hợp đồng trên cả 3 khía cạnh: mã trạng thái HTTP hợp lệ, cấu trúc Header và lược đồ JSON Schema của dữ liệu trả về, kèm lệnh `curl` tái hiện lỗi tức thì.
- **Kết quả thực nghiệm công bố:** Đánh giá trên hàng loạt dịch vụ web thực tế mã nguồn mở và thương mại, Schemathesis phát hiện từ 1,4 đến 4,5 lần số lỗi sập hệ thống và vi phạm hợp đồng schema so với các công cụ kiểm thử API trước đó, đồng thời tích hợp trực tiếp vào quy trình CI/CD (GitHub Actions, GitLab CI) cho mọi ngôn ngữ lập trình (bao gồm Node.js/JavaScript).

### Thao tác kiểm chứng

#### Bước 1: Chạy lại kết quả được công bố (Tái lập thực nghiệm)

1. **Dựng môi trường:**
    - Cài đặt trực tiếp qua `uvx schemathesis` / `pip install schemathesis` hoặc chạy qua Docker (`docker pull schemathesis/schemathesis:stable`).
2. **Chạy trên dịch vụ mẫu công bố:**
    - Chạy kiểm thử đối chiếu hợp đồng trên các dịch vụ benchmark chuẩn (như dịch vụ mẫu của Schemathesis hoặc một API trong bộ REST benchmark như `features-service` / `PetStore` mà bài báo dùng để đo tỷ lệ phát hiện lỗi vi phạm schema).
    - Thực thi lệnh với đầy đủ bộ kiểm tra hợp đồng (`-checks all` hoặc mặc định trên phiên bản mới):
        
        Bash
        
        ```
        schemathesis run http://localhost:8080/openapi.json --stateful=links
        ```
        
3. **Đối chiếu kết quả:**
    - Ghi nhận các nhóm vi phạm hợp đồng công bố trong bài báo: mã trạng thái không khai báo (`not_a_server_error` / `status_code_conformance`), sai kiểu dữ liệu/thiếu trường bắt buộc trong JSON phản hồi (`response_schema_conformance`), sai `Content-Type` và lỗi chuỗi trạng thái (`stateful links`).

#### Bước 2: Thử nghiệm trên các trường hợp thực tế của `SUT-EShop` (JavaScript)

Với `SUT-EShop`, nhóm nên thiết kế **4 kịch bản kiểm thử hợp đồng thực tế** mang tính đối chứng cao để trình bày trong seminar:

1. **Ca 1 — Kiểm chứng tuân thủ hợp đồng mặc định trên `SUT-EShop` gốc:**
    - Chạy Schemathesis quét toàn bộ đặc tả OpenAPI của `SUT-EShop` kèm token xác thực người dùng (`-header "Authorization: Bearer <JWT_TOKEN>"`) để rà soát xem các API hiện tại có trả về đúng cấu trúc JSON và mã HTTP như tài liệu đã cam kết hay không.
2. **Ca 2 — Kiểm thử hợp đồng có trạng thái trên luồng mua sắm (Stateful Contract Testing):**
    - Kích hoạt kiểm thử chuỗi (`-stateful=links`) trên luồng: *Tạo giỏ hàng / Thêm sản phẩm vào giỏ (`POST`) → Xem chi tiết giỏ hàng (`GET`) → Cập nhật số lượng (`PUT/PATCH`) → Xóa khỏi giỏ (`DELETE`)* để kiểm tra xem hợp đồng dữ liệu giữa các bước có nhất quán không (ví dụ: ID trả về ở bước tạo có dùng hợp lệ ở bước xem/cập nhật không).
3. **Ca 3 — Giả lập Breaking Change ở Backend để chứng minh vai trò Contract Testing:**
    - Tạo một nhánh Git mới trên `SUT-EShop` (ví dụ `feat/breaking-change-demo`) và cố tình sửa đổi code trả về của một API quan trọng nhưng **không cập nhật file OpenAPI** (ví dụ: đổi tên trường `price` thành `unitPrice` trong JSON response của `GET /products`, hoặc đổi kiểu dữ liệu `stock` từ số nguyên sang chuỗi).
    - Chạy lại Schemathesis và thu kết quả báo lỗi `response_schema_conformance` chỉ rõ vị trí sai lệch hợp đồng kèm lệnh `curl` tái hiện lỗi.
4. **Ca 4 — Tích hợp kiểm soát hồi quy hợp đồng vào CI/CD:**
    - Sử dụng tùy chọn `-baseline` (hoặc cấu hình trong GitHub Actions của `SUT-EShop`) để minh họa cách chặn tự động một Pull Request làm phá vỡ hợp đồng API trước khi merge vào nhánh chính.