# 7 Bước Performance Testing (Giáo trình CSC13003 – FIT@HCMUS)

Theo bài giảng Kiểm thử Hiệu năng môn Kiểm thử Phần mềm (fit@hcmus), quy trình kiểm thử hiệu năng tiêu chuẩn bao gồm 7 bước cốt lõi. Bảng dưới đây thể hiện sự ánh xạ trực tiếp từ 7 bước lý thuyết vào 10 Phase thực thi của Agent Skill:

| Bước lý thuyết (CSC13003) | Nội dung nghiệp vụ | Ánh xạ Phase trong Skill | Công cụ & Đầu ra tương ứng |
| :---: | :--- | :---: | :--- |
| **Bước 1** | **Identify the test environment:** Xác định môi trường phần cứng, phần mềm, công cụ kiểm thử, cấu hình mạng, phiên bản SUT. | **Phase 0** | `fastfetch`/`screenfetch`, `scripts/manage_sut_db.py`, kiểm tra cổng `:3000`, `:5173`, `:5174`. |
| **Bước 2** | **Determine performance criteria:** Xác định các chỉ số đo lường hiệu năng chấp nhận được (SLA, p95 < 2s, error rate < 1%, throughput kỳ vọng). | **Phase 1** | Prompt P1, bảng tiêu chí thành công (Success Criteria) cho từng kịch bản. |
| **Bước 3** | **Plan & design tests:** Lập kế hoạch, thiết kế kịch bản E2E kết hợp 3 nhóm endpoint, mô hình biến thiên người dùng, tính toán think-time, ramp-up. | **Phase 1** | Prompt P2, P3, Công thức Little, bảng tham số tải cho Load, Stress, Spike. |
| **Bước 4** | **Configure test environment:** Thiết lập môi trường kiểm thử, cấu hình công cụ giám sát tài nguyên (CPU/RAM), chuẩn bị dữ liệu test động (CSV). | **Phase 2 & Phase 4** | File `data/*.csv`, `scripts/monitor_resources.py`, lệnh chạy JMeter CLI non-GUI. |
| **Bước 5** | **Implement test design:** Hiện thực hóa kịch bản thành mã kịch bản thực thi, cấu hình assertion, extractor, timer, 3 loại listener độc lập. | **Phase 2 & Phase 3** | 3 file JMX trong `test-plans/`, `scripts/validate_jmx.py`, chạy thử khói 1 VU. |
| **Bước 6** | **Run tests:** Thực thi các bài kiểm thử (Load, Stress, Spike, Endurance) và giám sát chặt chẽ tài nguyên trong suốt quá trình. | **Phase 4 & Phase 5** | Thu thập log `.jtl` thô, sinh thư mục báo cáo HTML, chụp ảnh kép với `htop`, reset lockout. |
| **Bước 7** | **Analyze & retest:** Phân tích số liệu log thô, xác định bottleneck, phản biện lỗi AI (Misinterpretation Hunt), thẩm định đề xuất tối ưu. | **Phase 6 & Phase 7** | `scripts/jtl_stats.py`, `scripts/jtl_compare.py`, bảng phân loại Feasible/Hallucinated, Bug report. |

---

## Các Loại Hình Kiểm Thử Hiệu Năng & Mục Tiêu Trọng Tâm

1. **Load Testing (Kiểm thử tải thông thường):**
   * *Mục tiêu:* Đánh giá khả năng hoạt động của hệ thống dưới mức tải dự kiến của người dùng.
   * *Trọng tâm:* Đo lường thời gian đáp ứng (Response Time / P95), thông lượng (Throughput / RPS), tính ổn định của ứng dụng và mức độ sử dụng tài nguyên CPU/RAM.
2. **Stress Testing (Kiểm thử tải cực hạn):**
   * *Mục tiêu:* Đưa hệ thống vào điều kiện tải vượt xa ngưỡng bình thường để tìm ra **Điểm gãy (Breaking Point)**.
   * *Trọng tâm:* Xác định ngưỡng tải bắt đầu xuất hiện lỗi 5xx, lỗi cơ sở dữ liệu (`SQLITE_BUSY`) hoặc độ trễ tăng đột biến không kiểm soát; quan sát hành vi sập hoặc tự bảo vệ của hệ thống.
3. **Spike Testing (Kiểm thử tải đột biến tức thời):**
   * *Mục tiêu:* Thử thách phản ứng của hệ thống khi lượng người dùng tăng vọt đột ngột trong thời gian rất ngắn rồi hạ về mức nền.
   * *Trọng tâm:* Đánh giá khả năng chống sốc và năng lực **tự phục hồi (Self-Recovery)** về trạng thái bình thường sau khi xung tải kết thúc.
4. **Endurance / Soak Testing (Kiểm thử ngâm tải lâu dài):**
   * *Mục tiêu:* Duy trì tải ở mức ổn định trong thời gian dài (10–15 phút trong bài tập này).
   * *Trọng tâm:* Tìm kiếm các lỗi tiềm ẩn chỉ xuất hiện sau thời gian chạy lâu, đặc biệt là **rò rỉ bộ nhớ (Memory Leak)**, rò rỉ kết nối (Connection Leak) hoặc suy giảm hiệu năng tích lũy.

> [!NOTE]
> **Tuyên ngôn cốt lõi của Performance Testing:**  
> *"Mục tiêu chính của kiểm thử hiệu năng KHÔNG PHẢI là tìm bug chức năng, mà là loại bỏ các nút thắt cổ chai (bottlenecks), đảm bảo tốc độ (Speed), khả năng mở rộng (Scalability) và độ ổn định (Stability) của hệ thống."*
