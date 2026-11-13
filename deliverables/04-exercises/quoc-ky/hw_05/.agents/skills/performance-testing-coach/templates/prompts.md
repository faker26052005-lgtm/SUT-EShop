# Chuỗi Prompt Từng Bước (Step-by-Step Prompt Chain)

> **Nguyên tắc:** Tuyệt đối không dùng một prompt chung chung. Sử dụng lần lượt các prompt từ P1 đến P8 để dẫn dắt AI qua từng bước có kiểm soát, điền các giá trị thực tế vào dấu `{{...}}`.

---

## P1 – Môi trường & Tiêu chí Hiệu năng (Bước 1–2 Bài giảng)
```text
Bối cảnh: Tôi đang thực hiện bài tập Performance Testing cho Backend REST API của hệ thống EShop (Node.js/Express + SQLite3 tại http://localhost:3000), chạy trên máy cá nhân có cấu hình: {{Điền CPU, RAM, OS, Hostname}}.
Chưa viết kịch bản kiểm thử. Hãy:
1. Liệt kê các thông tin môi trường và dịch vụ cần xác nhận trước khi kiểm thử.
2. Đề xuất các chỉ số đo lường hiệu năng cốt lõi (Response Time P95, Throughput/RPS, Error Rate, CPU, RAM) và tiêu chí thành công (Success Criteria / SLA) cho 4 kịch bản: Load Test, Stress Test, Spike Test, Endurance Test.
3. Giải thích ngắn lý do lựa chọn từng tiêu chí. Tuyệt đối không tự bịa đặt endpoint ngoài hệ thống.
```

---

## P2 – Thiết kế Luồng Kịch bản E2E (Bước 3 Bài giảng)
```text
Dưới đây là danh sách các Endpoint thực tế của Backend SUT EShop:
- Auth-heavy: POST /api/login (nhận email, password; trả về JWT token; có cơ chế khóa tài khoản sau 2 lần sai).
- Read-heavy: GET /api/products (danh sách/tìm kiếm), GET /api/products/:id (chi tiết sản phẩm).
- Transactional: POST /api/cart (thêm vào giỏ với Bearer token), POST /api/checkout (đặt hàng với Bearer token, total_amount, shipping_address).

Hãy thiết kế MỘT kịch bản End-to-End (E2E) Workflow duy nhất mô phỏng hành vi của một Virtual User:
Đăng nhập -> Xem danh sách & Xem chi tiết sản phẩm -> Thêm vào giỏ hàng -> Tiến hành Checkout tạo đơn hàng.
Hãy:
1. Giải thích kịch bản này bao phủ trọn vẹn cả 3 nhóm endpoint như thế nào.
2. Xác định cấu trúc các file dữ liệu kiểm thử hướng dữ liệu (Data-driven CSV) cần thiết (tên cột, số dòng tối thiểu).
3. Đề xuất cách truyền token từ bước Login sang bước Cart và Checkout (Data Correlation).
```

---

## P3 – Tính toán Tham số Tải Thực tế & Công thức Little (Bước 3 Bài giảng)
```text
Với cấu hình máy: {{CPU/RAM}}, think-time trung bình của người dùng thật từ 1.5s đến 2.5s:
Hãy tính toán và đề xuất tham số cụ thể cho 3 kịch bản kiểm thử (Load, Stress, Spike):
1. Số lượng Threads (Virtual Users).
2. Thời gian Ramp-up.
3. Thời gian chạy ổn định (Duration).
4. Cấu hình Timer (Think-time).
Với mỗi con số đề xuất, hãy trình bày phép tính cụ thể dựa trên Công thức Little: Threads = RPS * (Response_Time + Think_Time) và nêu rõ giả định. Không đưa ra số lượng thread quá lớn gây quá tải ảo ngay giây đầu tiên.
```

---

## P4 – Sinh Kịch bản Kiểm thử JMeter JMX (Bước 4–5 Bài giảng)
```text
Dựa trên luồng E2E và các tham số đã thống nhất ở P2 và P3, hãy sinh mã XML kịch bản Apache JMeter (.jmx) cho bài kiểm thử: {{Load | Stress | Spike}}.
Yêu cầu bắt buộc:
1. Tên file kịch bản: {{23120138_Load_YYYYMMDD.jmx | 23120138_Stress_YYYYMMDD.jmx | 23120138_Spike_YYYYMMDD.jmx}}.
2. Cấu hình CSV Data Set Config đọc tài khoản từ file "data/users.csv" (cột email, password), sharing mode All threads, recycle on EOF = false.
3. Cấu hình HTTP Header Manager toàn cục và Header Manager riêng cho các request có Bearer token.
4. Chèn JSON PostProcessor vào sampler Login để trích xuất $.token vào biến ${token}.
5. Chèn Gaussian Random Timer (think-time 1500ms - 2500ms) giữa các thao tác người dùng.
6. Mỗi HTTP Sampler phải có ít nhất 1 Response Assertion kiểm tra cả HTTP Status 200 và nội dung JSON body (không chỉ kiểm tra mỗi mã 200).
7. Chỉ định duy nhất MỘT loại Listener báo cáo: {{Summary Report cho Load | Aggregate Report cho Stress | View Results in Table cho Spike}}.
8. Xuất ra toàn bộ nội dung file JMX hoàn chỉnh, không cắt xén, không hardcode token.
```

---

## P5 – Tự Soát lỗi Kịch bản JMX (Pre-Review)
```text
Hãy đọc lại kịch bản JMX vừa sinh và tự rà soát các rủi ro kỹ thuật:
1. Thời gian ramp-up có quá ngắn không?
2. Có sampler nào bị thiếu Assertion hoặc chỉ assert mã HTTP 200 không?
3. Biến ${token} có được trích xuất và tái sử dụng chính xác ở /api/cart và /api/checkout không?
4. Có nguy cơ kích hoạt cơ chế khóa tài khoản (HTTP 403) do dùng chung user không?
5. Các đường dẫn endpoint có khớp 100% với backend SUT không?
Chỉ nêu các điểm có căn cứ kỹ thuật, không tự khen ngợi kịch bản.
```

---

## P6 – Phân tích Kết quả File Log .jtl Thô (Task 2)
```text
Dưới đây là bảng tổng hợp số liệu đo lường thực tế được trích xuất từ file log .jtl thô bằng công cụ kiểm thử:
{{Dán toàn bộ output của lệnh python scripts/jtl_stats.py <file.jtl>}}

Hãy phân tích chi tiết hiệu năng của hệ thống:
1. Đánh giá thời gian phản hồi (P50, P90, P95, P99), chỉ ra các endpoint có đuôi trễ (long-tail latency) cao nhất.
2. Đánh giá thông lượng thực tế (Throughput / RPS) và tỷ lệ lỗi (Error Rate) theo từng nhóm endpoint.
3. Xác định các nút thắt cổ chai (bottlenecks) chính của hệ thống.
4. Đề xuất các ngưỡng hiệu năng bền vững cho hệ thống SUT EShop.
LƯU Ý NGHIÊM NGẶT: Mọi con số bạn phân tích bắt buộc phải trích xuất chính xác từ dữ liệu trên, tuyệt đối không được tự làm tròn sai lệch hoặc bịa đặt con số không có trong dữ liệu.
```

---

## P7 – Đề xuất Tối ưu Hiệu năng Hệ thống (Task 2: Triage)
```text
Dựa trên các nút thắt cổ chai vừa phát hiện và mã nguồn thực tế của hệ thống SUT EShop (Node.js/Express, thư viện sqlite3 trên file database.sqlite cục bộ, lưu cart trong biến RAM userCarts):
Hãy đề xuất 4 đến 5 giải pháp kỹ thuật cụ thể để tối ưu hóa hiệu năng hệ thống.
Với mỗi đề xuất, hãy làm rõ:
1. Nút thắt hiệu năng mà đề xuất hướng tới giải quyết.
2. Vị trí can thiệp trong mã nguồn hoặc cấu hình hệ thống.
3. Cách thức kiểm chứng lại hiệu năng sau khi áp dụng tối ưu.
Lưu ý: Không đề xuất các công nghệ mà hệ thống không sử dụng (như Redis cache, Prisma connection pool, Postgres) trừ khi bạn giải thích rõ lý do cần bổ sung mới.
```

---

## P8 – Đề xuất Mô hình Continuous Performance Testing (Task 3: G9.6)
```text
Hãy xây dựng đề xuất tích hợp kiểm thử hiệu năng tự động vào quy trình CI/CD (Continuous Performance Testing) cho SUT EShop:
1. Thiết kế Sơ đồ luồng (Flowchart định dạng Mermaid) thể hiện quy trình:
   Commit/PR -> Phân tích thay đổi (Path filtering) -> Quyết định chạy test -> Chạy Smoke Perf Test -> So sánh hồi quy P95 với baseline -> Cảnh báo hoặc Block Release.
2. Phân tích đánh đổi đa chiều (Trade-offs):
   - Chi phí hạ tầng runner CI so với lợi ích bắt lỗi sớm.
   - Thời gian kéo dài của build pipeline và giải pháp tối ưu.
   - Nguy cơ báo động giả (False Alarms) do môi trường ảo hóa dùng chung và cơ chế khắc phục (chạy lặp lại, dynamic threshold).
```
