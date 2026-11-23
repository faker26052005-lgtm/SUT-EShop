# Bảng Giải nghĩa Chỉ số Hiệu năng (Metrics Glossary) & Lỗi Thường Gặp của AI

Tài liệu này định nghĩa chi tiết các chỉ số hiệu năng trích xuất từ file log `.jtl` của Apache JMeter và giám sát tài nguyên phần cứng, đồng thời liệt kê các kiểu đọc sai số liệu phổ biến của AI phục vụ cho **Task 2: AI Misinterpretation Hunt**.

---

## 1. Bảng Chỉ số Đo lường Hiệu năng (Performance Metrics)

| Chỉ số (Metric) | Cột nguồn trong `.jtl` | Đơn vị | Định nghĩa & Ý nghĩa kỹ thuật |
| :--- | :--- | :---: | :--- |
| **Elapsed / Response Time** | `elapsed` | ms (mili-giây) | Tổng thời gian từ lúc bắt đầu gửi byte đầu tiên của request cho đến khi nhận được byte cuối cùng của response từ server. |
| **Latency** | `Latency` | ms | Thời gian từ lúc gửi xong request đến khi nhận được **byte phản hồi đầu tiên (Time to First Byte - TTFB)** từ server. Phản ánh thời gian server xử lý nghiệp vụ nội bộ. |
| **Connect Time** | `Connect` | ms | Thời gian thiết lập kết nối TCP socket (hoặc SSL handshake). Nếu chỉ số này tăng vọt nghĩa là server hết cổng kết nối hoặc backlog queue bị đầy. |
| **Throughput** | `samples / duration` | req/sec (RPS) | Số lượng request được server xử lý thành công trong một giây. Khác hoàn toàn với số Virtual Users (Threads). |
| **Percentiles (p50, p90, p95, p99)** | Tính từ mảng `elapsed` | ms | Thời gian đáp ứng mà $\ge X\%$ số request đạt được. Ví dụ: P95 = 450ms nghĩa là 95% request có thời gian xử lý $\le 450$ms. |
| **Error Rate** | `success = false` | % | Tỷ lệ phần trăm số request thất bại so với tổng số request. |
| **HTTP Response Code** | `responseCode` | Mã số | Mã trạng thái HTTP trả về: 200 (OK), 401 (Unauthorized), 403 (Forbidden - Lockout), 500 (Internal Error). |
| **Bandwidth / Network Throughput**| `bytes` | KB/s | Lượng dữ liệu mạng truyền tải qua lại giữa client và server trong một giây. |
| **CPU Utilization** | Không có trong `.jtl` | % | Phần trăm công suất CPU tiến trình backend tiêu thụ, đo qua `htop` / `scripts/monitor_resources.py`. |
| **Memory RSS (Resident Set Size)**| Không có trong `.jtl` | MB | Dung lượng RAM thực tế tiến trình backend Node.js đang chiếm giữ trong bộ nhớ vật lý. |

---

## 2. Phân biệt Rõ ràng giữa Elapsed Time, Latency và Connect Time

```
Client Gửi Request ─── Connect Time ───► Thiết lập TCP
                     ─── Latency ──────────────────────► Server nhận & Bắt đầu trả Byte 1 (TTFB)
                     ─── Elapsed (Response Time) ──────────────────────────────────────────► Nhận Byte cuối
```
* **Connect Time $\le$ Latency $\le$ Elapsed Time.**
* Nếu **Connect Time cao:** Lỗi tắc nghẽn ở tầng mạng hoặc server không kịp chấp nhận kết nối mới (`accept backlog`).
* Nếu **Connect Time thấp nhưng Latency cao:** Server bị nghẽn ở tầng xử lý logic backend, truy vấn cơ sở dữ liệu (`SQLITE_BUSY`) hoặc thiếu CPU.
* Nếu **Latency thấp nhưng Elapsed cao:** Payload trả về quá lớn hoặc băng thông mạng bị nghẽn khi truyền tải dữ liệu.

---

## 3. Danh mục 8 Kiểu Hiểu Sai Thường Gặp của AI (AI Common Misinterpretations)

Khi yêu cầu AI phân tích file log `.jtl` hoặc bảng tóm tắt số liệu, AI rất dễ mắc các lỗi hiểu sai nghiêm trọng sau. Sinh viên cần đối chiếu trực tiếp với số liệu từ `scripts/jtl_stats.py` để phản biện trong **Task 2**:

1. **Lấy Average (Trung bình cộng) thay vì P95 để kết luận hiệu năng tốt:**
   * *Biểu hiện:* AI thấy thời gian phản hồi trung bình là 200ms nên khen hệ thống chạy rất mượt, bỏ qua việc P95 hoặc P99 lên tới 4000ms–5000ms (hiện tượng đuôi chậm - long-tail latency ảnh hưởng nghiêm trọng đến trải nghiệm 5% người dùng).
2. **Nhầm lẫn giữa Throughput (RPS) và Số lượng Virtual Users (Threads):**
   * *Biểu hiện:* AI phát biểu *"Hệ thống phục vụ được 100 người dùng đồng thời trên giây"* khi thấy Throughput = 100 RPS. Thực tế 100 Virtual Users nếu có think-time 2s thì Throughput chỉ đạt khoảng 30–40 RPS.
3. **Đánh đồng toàn bộ lỗi thành "Sập server / Quá tải backend":**
   * *Biểu hiện:* Khi thấy Error Rate = 15%, AI vội vàng kết luận *"Server bị crash do quá tải phần cứng"*, trong khi thực tế 100% lỗi đó là HTTP 403 do cơ chế **Account Lockout** kích hoạt khi đăng nhập sai, server Node.js và SQLite vẫn hoạt động bình thường!
4. **Nhầm lẫn giữa Latency và Elapsed Time:**
   * *Biểu hiện:* AI trích dẫn giá trị của cột `Latency` nhưng lại gọi tên là `Response Time`, dẫn đến việc báo cáo số liệu phản hồi nhanh hơn thực tế từ 10% đến 30%.
5. **Gán nguyên nhân cho CPU/RAM từ số liệu log `.jtl`:**
   * *Biểu hiện:* AI phát biểu *"CPU của server đã chạm ngưỡng 100% dẫn đến độ trễ cao"* trong khi file `.jtl` **hoàn toàn không chứa thông tin phần cứng**. Đây là hành vi ảo giác suy diễn vô căn cứ.
6. **Bỏ qua giai đoạn Ramp-up khi tính Throughput trung bình:**
   * *Biểu hiện:* Lấy tổng số request chia cho toàn bộ thời gian chạy (kể cả 60s ramp-up khi số thread còn rất ít), làm chỉ số Throughput tính toán bị thấp hơn năng lực thực tế ở trạng thái tải ổn định (Steady State).
7. **Bịa đặt con số không hề tồn tại trong log:**
   * *Biểu hiện:* AI đưa ra các con số chính xác như *"P95 đạt 1243.5ms, error rate 3.42%"* nhưng khi kiểm tra lại bằng `scripts/jtl_stats.py` thì P95 là 890ms và error rate là 0%.
8. **Đếm lặp Sub-samples khi dùng Transaction Controller:**
   * *Biểu hiện:* Nếu trong JMX có dùng Transaction Controller, JMeter ghi cả dòng tổng lẫn các sampler con bên trong, khiến AI cộng dồn làm số lượng request bị nhân đôi hoặc nhân ba.
