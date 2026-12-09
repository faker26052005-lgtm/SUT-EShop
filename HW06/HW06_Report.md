# Báo cáo HW06 — Kiểm thử API hệ thống EShop

Báo cáo gồm hai phần: kết quả kiểm thử 3 API và đánh giá ngắn về hiệu suất của Gemini. Chi tiết từng test case nằm trong `HW06_TC_API1/2/3.csv`, danh sách lỗi trong `BUG_LIST.md`, audit đầy đủ trong `AI_Audit_Report_HW06.md`.

## 1. Phạm vi và môi trường

| API | Endpoint | Yêu cầu liên quan |
| :-: | :--- | :--- |
| API 1 | `PUT /api/users/me` | FR-04, SEC-02, SEC-06 |
| API 2 | `PUT /api/orders/:id/cancel` | FR-10, FR-11, FR-12, SEC-02 |
| API 3 | `POST /api/products` | FR-15, FR-12, SEC-02, SEC-03 |

- Hệ thống kiểm thử (SUT): backend EShop (Node.js + Express + SQLite) chạy cục bộ tại `http://localhost:3000`.
- Công cụ: Postman (collection `run_all` cho mỗi API) và Newman để chạy hàng loạt.
- Căn cứ thiết kế test: `api_specification.md` và `system_requirements_specification.md`. Hai tài liệu này có chỗ mơ hồ hoặc mâu thuẫn (ví dụ admin hủy đơn đang `shipping` ở API 2, spec không nêu schema phản hồi). Những chỗ đó được ghi là ASSUMPTION và dùng tập status chấp nhận thay vì một mã cố định.

## 2. Kết quả kiểm thử

| API | Tổng case | Pass | Fail | Tỉ lệ pass | Số bug |
| :--- | :-: | :-: | :-: | :-: | :-: |
| API 1 `PUT /api/users/me` | 87 | 44 | 43 | 50,6% | 8 |
| API 2 `PUT /api/orders/:id/cancel` | 55 | 43 | 12 | 78,2% | 6 |
| API 3 `POST /api/products` | 96 | 42 | 54 | 43,8% | 5 |
| **Tổng** | **238** | **129** | **109** | **54,2%** | **19** |

Cả 238 case đều đã được thực thi. Một lỗi có thể làm nhiều case fail cùng lúc nên số case fail lớn hơn nhiều so với số bug (ví dụ BUG-PC-03 chiếm 41 case).

**Cơ cấu case theo loại:**

| API | invalid | valid | exploratory | schema |
| :--- | :-: | :-: | :-: | :-: |
| API 1 | 59 | 11 | 8 | 9 |
| API 2 | 38 | 9 | 8 | 0 |
| API 3 | 62 | 21 | 5 | 8 |

(Ở API 2, các case schema thuộc nhóm `SCH-*` nhưng cột Type trong CSV không có loại `schema` riêng, nên số liệu trên ghi 0.)

**Assertion:** mỗi case dùng nhiều assertion Postman (`pm.test`), chủ yếu gồm: mã trạng thái thuộc tập chấp nhận; xác minh hiệu ứng thật bằng GET (`GET /api/users/me`, `GET /api/orders/:id`, `GET /api/products/:id`, đếm số sản phẩm trước và sau); kiểu dữ liệu và schema; không lộ trường nhạy cảm hoặc stack trace; thời gian phản hồi.

| API | Assertion đạt (tính trên các case PASS) | Assertion fail |
| :--- | :-: | :-: |
| API 1 | 162 | 104 (collection v2, theo Test Summary) |
| API 2 | 86 | chưa thống kê |
| API 3 | 268 | chưa thống kê |
| **Tổng** | **516** | — |

Số assertion fail của API 2 và API 3 không có trong các file kết quả, nên báo cáo không ghi số liệu ước đoán. Có thể lấy từ phần tóm tắt Newman nếu cần bổ sung.

## 3. Bug tìm được

Tổng cộng 19 bug: 1 Critical, 8 High, 8 Medium, 2 Low.

| Bug | Tóm tắt | Mức độ |
| :--- | :--- | :-: |
| BUG-UM-01 | Không kiểm tra định dạng số điện thoại, giá trị sai nào cũng trả 200 | High |
| BUG-UM-02 | Chuỗi rỗng, khoảng trắng, null ghi đè name, phone, shipping_address; phone không được trim | Medium |
| BUG-UM-03 | Cập nhật một phần ghi null vào trường không gửi; body `{}` xóa hồ sơ | High |
| BUG-UM-04 | User tự nâng quyền thành admin qua trường `role` | High |
| BUG-UM-05 | name và shipping_address sai kiểu bị ép thành chuỗi và lưu | Medium |
| BUG-UM-06 | Content-Type `text/plain` trả 500 | Medium |
| BUG-UM-07 | Token của user đã bị xóa vẫn được chấp nhận | Medium |
| BUG-UM-08 | `GET /api/users/me` trả `password` và `login_attempts` | High |
| BUG-OC-01 | Admin hủy đơn của user nhận 404 dù đơn tồn tại | Medium |
| BUG-OC-02 | User tự hủy được đơn đang `shipping` | High |
| BUG-OC-03 | Token của user đã bị xóa vẫn hủy được đơn | High |
| BUG-OC-04 | Chấp nhận scheme `Token` thay cho `Bearer` | Low |
| BUG-OC-05 | User thường gọi API admin đổi trạng thái nhận 400 thay vì 401/403 | Medium |
| BUG-OC-06 | Đơn đã hủy vẫn bị admin chuyển sang `shipping` (race: hủy và chuyển cùng trả 200) | High |
| BUG-PC-01 | `POST /api/products` không kiểm tra xác thực và phân quyền | High |
| BUG-PC-02 | Lưu sản phẩm với `price = null` làm sập server khi `GET` sản phẩm có id chẵn | Critical |
| BUG-PC-03 | Thiếu kiểm tra ràng buộc và kiểu dữ liệu (giá âm, tên rỗng, category không tồn tại, ép kiểu) | Medium |
| BUG-PC-04 | `price` trả về dạng string thay vì number khi id chẵn | Low |
| BUG-PC-05 | Sai Content-Type gây 500 và lộ stack trace HTML | Medium |

Nhóm lỗi đáng chú ý nhất là bảo mật và phân quyền: leo thang đặc quyền (UM-04), lộ mật khẩu (UM-08), thiếu phân quyền khi tạo sản phẩm (PC-01), hủy đơn sai quy tắc trạng thái (OC-02, OC-06) và lỗi sập server (PC-02).

## 4. Kỹ thuật kiểm thử đã dùng

| Kỹ thuật | Áp dụng |
| :--- | :--- |
| Equivalence Partitioning (domain partition) | Chia lớp hợp lệ và không hợp lệ cho từng trường (name, phone, price, category_id, id đơn, Authorization...). Mỗi case chỉ chứa một lớp không hợp lệ. |
| Boundary Value Analysis | Phone 9/10/11/12 chữ số; name 255 và 256 ký tự; price quanh 0; id đơn ở các biên. |
| State Transition (0-switch, 1-switch) | API 2: bảng 5 trạng thái x 2 tác nhân (user, admin); chuỗi hủy hai lần, hủy sau khi admin xác nhận, đổi trạng thái đơn đã hủy. |
| Kiểm thử bảo mật | IDOR/BOLA, mass assignment (role, is_admin, created_at), SQL injection (cho câu UPDATE và INSERT), XSS lưu trữ, token giả, token hết hạn, token alg `none`, đổi HTTP method, payload lớn. |
| Schema validation | JSON Schema draft-07 và `pm.test` cho phản hồi thành công, lỗi 400, 401/403 và 404. |
| Error guessing / exploratory (phần Extend) | Content-Type sai, scheme `bearer` viết thường, id đệm số 0, idempotency, race condition, hiệu ứng phụ lên đơn khác, thời gian phản hồi. |

**Cách xác định kết quả (oracle):** dùng tập mã chấp nhận (ví dụ `401 or 403`) kèm điều kiện `FAIL_if`. Mã 500 luôn là FAIL. Hiệu ứng thật được xác minh bằng GET trước và sau request, không chỉ dựa vào status.

**Phần Extend (5 case mỗi API, tổng 15):** 4 case FAIL (TC-UM-036, TC-UM-039, TC-OC-036, TC-PC-056), liên quan BUG-UM-06, BUG-UM-03, BUG-OC-06 và BUG-PC-05. Trong đó BUG-UM-06, BUG-OC-06 và BUG-PC-05 là lỗi mà các case do Gemini sinh không phát hiện.

## 5. Đánh giá ngắn về Gemini (AI Audit)

Gemini (Hydrogen - High) sinh phiên bản đầu của test case cho cả ba API. Kết quả audit trên 213 test case do AI sinh:

| API | Tổng | VALID | INCOMPLETE | INVALID |
| :--- | :-: | :-: | :-: | :-: |
| API 1 | 74 | 36 | 31 | 7 |
| API 2 | 56 | 18 | 32 | 6 |
| API 3 | 83 | 58 | 20 | 5 |
| **Tổng** | **213** | **112 (52,6%)** | **83 (39,0%)** | **18 (8,5%)** |

**Nhận xét:**

- **Điểm mạnh:** bao phủ có hệ thống theo phân vùng, biên và chuyển trạng thái. API 3 đạt 58/83 case VALID (khoảng 70%, cao nhất ba API) nhờ các trường độc lập và đầu vào rõ ràng.
- **Điểm yếu:** do bám spec nên AI thừa hưởng khoảng trống đặc tả, không tự chốt được oracle khi quy định mơ hồ, phải tự đoán schema và đôi khi gán "căn cứ chắc chắn" cho giả định. Các lỗi lặp lại gồm gộp nhiều lớp không hợp lệ vào một case, tập status chấp nhận không nhất quán, id cứng, token hết hạn không sinh được, bảng markdown vỡ khi chứa `||` hoặc `//`, và script Postman viết sai môi trường chạy.
- **Vai trò của người rà soát và prompt:** cả 18 case INVALID đều là case trùng do prompt chồng lấn giữa các bước, không phải lỗi sinh test của Gemini. Gần 40% case INCOMPLETE cần sửa trước khi dùng được.
- **Kết luận:** nên dùng AI để dựng khung và phủ biên rộng, sau đó duyệt từng case. Không nên tin AI chốt oracle, xử lý spec mơ hồ hoặc chạy script chưa kiểm chứng.
