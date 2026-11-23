# Dàn Ý & Kịch Bản Quay Video Thuyết Minh (Video Outline)

> **Ràng buộc bắt buộc (Anti-Cheat):**
> 1. Video chính có thời lượng **$\ge 6$ phút**, upload lên YouTube ở chế độ **Không công khai (Unlisted)**.
> 2. Màn hình quay phải hiển thị **đồng thời cả công cụ kiểm thử (JMeter) và bảng giám sát tài nguyên (`htop`) trong cùng một khung hình**.
> 3. Bắt buộc có **giọng thuyết minh tiếng Việt chính chủ** của sinh viên Nguyễn Quốc Kỳ (tuyệt đối không dùng AI lồng tiếng).
> 4. Video riêng biệt cho phần **Demo Agent Skill** (thực hiện end-to-end trên 1 nhóm endpoint).

---

## 1. Dàn Ý Chi Tiết Video Demo Kiểm Thử Hiệu Năng ($\ge 6$ phút)

### Phân đoạn 1: Mở đầu & Chứng minh Danh tính (~0:45)
- **Hình ảnh:** Mở terminal hiển thị lệnh `hostname`, `fastfetch` (hoặc `screenfetch`), mở code SUT backend đang chạy tại cổng `:3000`.
- **Thuyết minh:** Giới thiệu họ tên (Nguyễn Quốc Kỳ), MSSV (23120138), lớp 23CLC02, môn Kiểm thử Phần mềm FIT@HCMUS. Giới thiệu mục tiêu bài kiểm thử hiệu năng HW05 trên backend EShop.

### Phân đoạn 2: Kịch bản Load Testing & Đánh giá SLA (~1:30)
- **Hình ảnh:** Khung hình chia đôi: Nửa bên trái là cửa sổ chạy JMeter non-GUI CLI (kèm listener Summary Report); nửa bên phải là terminal chạy `htop` lọc theo tiến trình `node server.js`.
- **Thuyết minh:** Giải thích tham số tải (Little's Law: 30 threads, ramp-up 60s, think-time 1.5s–2.5s). Chỉ vào màn hình phân tích Response Time P95, Throughput thực tế và mức độ chiếm dụng CPU/RAM ổn định.

### Phân đoạn 3: Kịch bản Stress Testing & Điểm Gãy (Breaking Point) (~1:45)
- **Hình ảnh:** JMeter chạy tăng tải bậc thang (50 -> 100 -> 150 -> 200 threads). Màn hình `htop` hiển thị CPU nhảy vọt. Terminal server bắt đầu log lỗi `SQLITE_BUSY`.
- **Thuyết minh:** Chỉ rõ thời điểm xuất hiện **Breaking Point** khi RPS bắt đầu bão hòa và xuất hiện lỗi kết nối/khóa DB. Thuyết minh thao tác chạy script `python scripts/manage_sut_db.py unlock` để dọn dẹp các tài khoản bị khóa (lockout) sau bài test.

### Phân đoạn 4: Kịch bản Spike Testing & Năng lực Phục hồi (~1:15)
- **Hình ảnh:** Đột ngột tăng vọt lượng tải từ 10 lên 150 threads trong 5 giây, giữ 60 giây rồi hạ về mức nền.
- **Thuyết minh:** Quan sát độ trễ tăng vọt trong thời gian spike và khả năng tự hồi phục (Self-Recovery) của server Node.js về trạng thái bình thường sau khi xung tải chấm dứt.

### Phân đoạn 5: Kiểm thử Ngâm (Endurance) & Tổng kết Bài học (~1:00)
- **Hình ảnh:** Trình chiếu kết quả bài test ngâm 15 phút, biểu đồ phân tích cửa sổ trượt 60 giây từ `jtl_stats.py`.
- **Thuyết minh:** Công bố số liệu định lượng: Ngưỡng Max Stable Throughput và hiện tượng rò rỉ bộ nhớ (Memory Leak) do biến `userCarts` trong `server.js`. Nêu bài học cốt lõi khi dùng AI làm kiểm thử hiệu năng.

---

## 2. Dàn Ý Video Demo Agent Skill (Mục 7 – 10 điểm)

- **Mục tiêu:** Thể hiện cách thức Agent Skill `performance-testing-coach` tự động hướng dẫn và hỗ trợ sinh viên thực hiện kiểm thử trên nhóm **Read-heavy (Duyệt & Tìm kiếm sản phẩm)**.
- **Thời lượng gợi ý:** 4–6 phút.
- **Các bước trình diễn:**
  1. **Giới thiệu Skill (1:00):** Trình bày cấu trúc thư mục skill tại `.agents/skills/performance-testing-coach/`.
  2. **Chuẩn bị Dữ liệu (1:00):** Chạy `scripts/manage_sut_db.py seed` trích xuất danh sách sản phẩm ra `data/products.csv`.
  3. **Thiết kế & Sinh Test Plan (1:30):** Sử dụng các prompt P1–P4 để sinh kịch bản test cho `GET /api/products`, sau đó chạy `scripts/validate_jmx.py` để tự động rà soát lỗi kịch bản.
  4. **Chạy CLI & Phân tích Log Thô (1:30):** Thực thi test, chạy `scripts/jtl_stats.py` để có số liệu thật, và dùng `scripts/jtl_compare.py` đối chất phát hiện lỗi AI hiểu sai P95/Average.
