# AI Audit Report (Mandatory Appendix)

## Declaration
**"I use AI tools for the following tasks"**

* **Công cụ AI sử dụng**: Google Antigravity / Gemini AI Assistant
* **Sinh viên thực hiện & Kiểm duyệt (Human Reviewer)**: MSSV `23120183`
* **Hệ thống kiểm thử (SUT)**: EShop Backend API (`http://localhost:3000`, nhánh `hw05/23120183`)

---

## Nhật ký Tương tác AI Chi tiết (Interaction Log)

### Interaction 1 — Phân tích đặc tả & Chọn luồng Endpoint không trùng lặp
* **Name of the AI tool**: Antigravity (Gemini)
* **Date and time**: `2026-11-20 20:19 – 20:35 (+07:00)`
* **Your prompt**:
  > *"Hãy đọc đặc tả bài tập tuần 5 về performance testing, Hãy tóm gọn việc phải làm, chọn công cụ, luồng như thế nào. Tôi đã bổ sung hình ảnh 2 lựa chọn của thành viên trong nhóm. Chọn hướng admin, hãy dùng repo sẵn có của các bài tập trước tại: C:\Coding\SoftwareTesting\Seminar\src\eshop-sut, yêu cầu tạo nhánh mới tránh ảnh hưởng nhánh cũ."*
* **The AI output**:
  * Tóm tắt yêu cầu Task 1, 2, 3, Agent Skill và chọn Apache JMeter 5.6.3.
  * Đối chiếu `choice_1.jpg` và `choice_2.png` của 2 thành viên nhóm (đều chọn luồng User mua hàng), đề xuất luồng **Web Admin E2E** trên nhánh mới `hw05/23120183` dựa trên `server.js` và `database.js`.

---

### Interaction 2 — Sinh dữ liệu CSV và 3 Test Plan JMeter ban đầu (`Load`, `Stress`, `Spike`)
* **Name of the AI tool**: Antigravity (Gemini)
* **Date and time**: `2026-11-20 20:36 – 21:05 (+07:00)`
* **Your prompt**:
  > *"OK bắt đầu. Trước tiên cần giải thích về test plan jmeter là gì, các thành phần, listener là gì. Cách để đọc test plan, viết dưới dạng xml khá khó đọc. Chạy cách 3."*
* **The AI output**:
  * Sinh 3 file CSV (`users.csv`, `categories.csv`, `products.csv`) và 3 file `.jmx` đầu tiên (`23120183_Load_20261120.jmx`, `23120183_Stress_20261120.jmx`, `23120183_Spike_20261120.jmx`) gắn 3 Listener khác nhau (`Summary Report`, `Aggregate Report`, `View Results Tree`). Commit `f67d4cc`.
  * Viết script Python `inspect_jmx.py` in cấu trúc cây `.jmx` gọn gàng để phục vụ Human Review.

---

### Interaction 3 — Human Review & Sửa 8 lỗi thiết kế trong Test Plan JMeter
* **Name of the AI tool**: Antigravity (Gemini)
* **Date and time**: `2026-11-21 19:19 – 20:00 (+07:00)`
* **Your prompt**:
  > 1. *"Spike test tại sao không có baseline và recovery và lại chạy bằng loops=5"*
  > 2. *"Stress test cần tăng tải theo bậc thay vì một mức 100 thread"*
  > 3. *"Login bị lặp liên tục có thể trở thành bottleneck giả, nên đưa vào Once Only Controller"*
  > 4. *"Lỗi dây chuyền khi giá trị mặc định NOT_FOUND và category_id=1 khiến một lỗi login/tạo category kéo theo hàng loạt lỗi và che mất nguyên nhân thật"*
  > 5. *"Dữ liệu test CSV không quote, tên category dễ trùng, DB phình dần và không cleanup nên các lần chạy không so sánh được, cần kiểm tra thêm mã 200 hay 201 của POST."*
  > 6. *"Assertion chỉ kiểm tra status code, chưa có kiểm tra nội dung, ngưỡng SLA hay Transaction Controller để đo cả flow."*
  > 7. *"Mỗi file dùng một listener khác nhau, không lưu file .jtl, nên khó so sánh và không xem được percentile theo thời gian."*
  > 8. *"06 - DELETE /api/products/:id thiếu header Authorization"*
  > 9. *"Thread có thể quay vòng không nghỉ nếu login thất bại... If Controller bỏ qua mọi request và thread chạy loop vô hạn mà không có sampler nào để timer chen vào"*
  > 10. *"File .jtl cố định tên sẽ bị ghi nối thêm khi chạy lại... Hãy xoá file cũ trước mỗi lần chạy hoặc thêm timestamp vào tên file"*
* **The AI output**:
  * Cập nhật Spike Test thành 2 `ThreadGroup` (Baseline/Recovery + Spike Burst) (`015f8e0`).
  * Cập nhật Stress Test thành Stepped Load 4 bậc (`1d1b56e`).
  * Bọc Login vào `OnceOnlyController` (`6675713`), thêm `IfController` chặn lỗi dây chuyền với `NOT_FOUND` / `INVALID_ID` (`cc24e52`).
  * Quote toàn bộ CSV (`quotedData=true`), dùng `${__UUID}` cho tên danh mục, xác nhận `server.js` trả HTTP `200` cho `POST`, và thêm 2 bước `DELETE` cleanup (`a71fb47`).
  * Bổ sung Body Assertions (`Substring`, `test_type=16`), `DurationAssertion` (`2000ms` / `5000ms`), `TransactionController` (`e8cf0ac`, `623e679`), Bearer Header cho `DELETE /api/products/:id` (`b2088f1`), `TestAction` (`Pause 1000ms`) chống busy-loop (`48d8888`), và gắn timestamp `${__time(yyyyMMdd_HHmmss)}` vào `.jtl` kèm script `run_test.ps1` (`54c20c6`, `d4d0868`).

---

### Interaction 4 — Thiết kế Endurance Test, Điều chỉnh mức tải & Phân tích `.jtl` (Task 1 & Task 2)
* **Name of the AI tool**: Antigravity (Gemini)
* **Date and time**: `2026-11-21 20:11 – 2026-11-23 22:55 (+07:00)`
* **Your prompt**:
  > *"OK trước tiên hãy thiết kế file test [Endurance]. Trên task manager khi chạy endurance test, quan sát thấy CPU tối đa sử dụng của node.exe khoảng 4-6%, RAM khoảng 1-2% có bình thường không và Java SE binary mới là cái tốn nhiều. Có vẻ vẫn chưa thấy rõ sự khác biệt, hãy tăng các bài test lên mức gấp đôi... Tăng thêm gấp đôi. Trước tiên hãy cập nhật các artifact liên quan đến số liệu mới."*
* **The AI output**:
  * Tạo `23120183_Endurance_20261121.jmx` (`4bb3df1`) và nâng mức tải chính thức lên: Load `80` users, Stress `100→200→400→600` users, Spike `40+560=600` users, Endurance `320` users trong 10 phút (`93325f1`, `108d9b9`).
  * Giải thích hiện tượng `node.exe` chỉ chiếm 4–6% CPU (Single-Thread Event Loop chờ khóa ghi SQLite I/O) và 1–2% RAM (không memory leak), trong khi `Java SE binary` (JMeter) tốn tài nguyên do quản lý hàng trăm luồng trên cùng localhost.
  * Trích xuất số liệu chính xác từ 4 file raw `.jtl` (`20261123`) và cập nhật [Task2_AI_Analysis_Critique.md](./Task2_AI_Analysis_Critique.md) cùng [Task3_Continuous_Perf_Proposal.md](./Task3_Continuous_Perf_Proposal.md) (`76f85d9`, `370fe3c`, `96bc7b5`).

---

### Interaction 5 — Xây dựng & Chạy kiểm chứng Agent Skill `performance-testing` (Mục 7)
* **Name of the AI tool**: Antigravity (Gemini)
* **Date and time**: `2026-11-23 22:56 – 2026-11-24 17:36 (+07:00)`
* **Your prompt**:
  > *"Hãy lên kế hoạch cho agent skill... Với skill trên tôi muốn chạy 1 lệnh duy nhất để thực hiện từ đầu tới cuối... Sửa lại skill thành tiếng việt... Áp dụng skill performance testing cho luồng sau: Admin đăng nhập -> Tạo danh mục -> Tạo sản phẩm -> Xem danh sách sản phẩm -> Xóa danh mục -> Xóa sản phẩm. Thực hiện ở chế độ nhanh dành cho demo ngắn."*
* **The AI output**:
  * Xây dựng bộ Agent Skill `.agent/skills/performance-testing/` gồm `SKILL.md` (tiếng Việt), `generate_plans.py`, `inspect_jmx.py`, `analyze_jtl.py`, `run_skill_e2e.py`, `human-review-checklist.md` và các file mẫu JSON (`07b4d23`, `2711c00`, `d11f1dd`, `8a73e4a`, `14401c9`, `9b6768f`).
  * Tự động tạo `admin-product-demo.json` và chạy 1 lệnh `run_skill_e2e.py` ở chế độ `quick` cho cả 4 kịch bản trong thư mục cô lập `tests/performance/skill-runs/admin-product-demo/`, xuất báo cáo `analysis_report.md` (`d4d7eea`).
