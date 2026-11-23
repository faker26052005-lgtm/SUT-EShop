# Thiết kế Tham số Kịch bản Kiểm thử & Công thức Little (Scenario Parameters)

Tài liệu này cung cấp cơ sở toán học (Công thức Little) và mô hình tải tham khảo cho 3 kịch bản chính (**Load, Stress, Spike**) và bài kiểm thử ngâm (**Endurance**).

---

## 1. Công thức Little (Little's Law) trong Kiểm thử Hiệu năng

Công thức Little là nền tảng toán học để xác định mối quan hệ giữa **Số lượng Virtual Users (Threads)**, **Thông lượng mục tiêu (Throughput / RPS)** và **Tổng thời gian vòng lặp (Cycle Time)**:

$$\mathbf{N = RPS \times (T_{response} + T_{think})}$$

*Trong đó:*
* $\mathbf{N}$: Số lượng Virtual Users (Threads) chạy đồng thời.
* $\mathbf{RPS}$: Số lượng requests/transactions kỳ vọng trong 1 giây.
* $\mathbf{T_{response}}$: Thời gian trung bình server phản hồi 1 request (tính bằng giây, ví dụ: 0.2s = 200ms).
* $\mathbf{T_{think}}$: Thời gian dừng suy nghĩ (Think-time) của người dùng giữa các hành động (tính bằng giây, thường từ 1s đến 3s).

### Ví dụ Tính toán Đối chiếu:
* **Mục tiêu:** Đạt thông lượng 25 RPS cho một luồng nghiệp vụ.
* Thời gian phản hồi kỳ vọng $T_{response} \approx 0.3s$, Think-time trung bình $T_{think} \approx 1.7s$.
* Tổng thời gian 1 vòng lặp: $T_{cycle} = 0.3s + 1.7s = 2.0s$.
* Số Threads cần thiết: $N = 25 \times 2.0 = 50\text{ threads}$.
* *Quy tắc phản biện:* Nếu AI đề xuất 500 threads chỉ để đạt 25 RPS với think-time 2s thì đó là lỗi suy luận toán học nghiêm trọng (500 threads sẽ tạo ra $\approx 250$ RPS, gây quá tải ảo).

---

## 2. Mô hình Tải cho Từng Kịch bản Kiểm thử

| Kịch bản | Mục tiêu kiểm thử | Mô hình Tải (Workload Model) | Gợi ý tham số trên máy cá nhân |
| :--- | :--- | :--- | :--- |
| **Load Test** | Kiểm tra khả năng chịu tải thông thường | Ramp-up dần từ tốn $\rightarrow$ Duy trì tải ổn định (Steady state) $\rightarrow$ Ramp-down. | **Threads:** 20–50 users<br/>**Ramp-up:** 60s<br/>**Duration:** 5–10 phút<br/>**Think-time:** 1–3s (Gaussian/Uniform Random Timer). |
| **Stress Test** | Tìm điểm gãy (Breaking Point) | Tăng tải theo bậc thang (Step-up): 25 $\rightarrow$ 50 $\rightarrow$ 100 $\rightarrow$ 150 $\rightarrow$ 200 users. Mỗi bậc giữ 2–3 phút. | **Threads:** 150–300 users<br/>**Ramp-up:** Theo bậc (hoặc Ultimate Thread Group)<br/>**Dừng khi:** Error rate > 5% hoặc P95 > 5000ms. |
| **Spike Test** | Đo độ chống sốc & khả năng tự phục hồi | Tải nền thấp (10 users) $\rightarrow$ Đột ngột tăng vọt lên tải cực hạn (150–200 users trong 5–10s) $\rightarrow$ Giữ 60s $\rightarrow$ Hạ về mức nền. | **Baseline:** 10 users<br/>**Spike:** 150 users (ramp-up 5s)<br/>**Hold Spike:** 60s<br/>**Cooldown:** Trở về 10 users trong 3–5 phút. |
| **Endurance / Soak** | Tìm rò rỉ RAM (Memory Leak) và ngưỡng bền | Duy trì mức tải liên tục không đổi trong thời gian dài (ngay dưới điểm gãy từ Stress Test). | **Threads:** 30–50 users (ổn định)<br/>**Ramp-up:** 60s<br/>**Duration:** 10–15 phút<br/>**Theo dõi:** `rss_mb` qua `monitor_resources.py`. |

---

## 3. Tiêu chí Đánh giá Thành công (Success Criteria / SLA)

Dựa trên slide bài giảng Kiểm thử Hiệu năng (CSC13003) và đặc tính hệ thống thương mại điện tử:
* **Load Test:**
  * P95 Response Time $< 2000$ms ($2.0$ giây).
  * Error Rate $< 1.0\%$ (không có lỗi 5xx).
  * CPU Server $< 75\%$, RAM tiêu thụ ổn định.
* **Stress Test:**
  * Xác định chính xác **Breaking Point** (mức RPS hoặc số Virtual Users tối đa mà server bắt đầu xuất hiện lỗi `SQLITE_BUSY` hoặc timeout).
  * Sau khi vượt quá điểm gãy, hệ thống không bị crash vĩnh viễn tiến trình Node.js.
* **Spike Test:**
  * Hệ thống có thể chấp nhận lỗi tạm thời trong lúc đỉnh xung tải xảy ra, nhưng **bắt buộc phải tự phục hồi** về P95 bình thường sau khi xung tải kết thúc.
* **Endurance Test:**
  * P95 không bị trượt tăng dần theo thời gian (No response time degradation).
  * Mức tiêu thụ RAM không được tăng vô hạn tuyến tính (No Memory Leak).

---

## 4. Yêu cầu Dữ liệu Kiểm thử Động (Data-driven CSV)

Để tránh lỗi khóa tài khoản do dùng chung user và đảm bảo tính chân thực:
1. `data/users.csv`: Chứa tối thiểu **200 tài khoản hợp lệ** (`email`, `password`), số lượng dòng $\ge$ số lượng thread tối đa của kịch bản Stress Test.
2. `data/products.csv`: Chứa danh sách các `product_id` có thật trong database SQLite (`id`, `name`, `price`).
3. `data/checkout.csv`: Chứa thông tin đặt hàng động (`shipping_address`, `phone`).
4. **Cấu hình CSV Data Set Config trong JMeter:**
   * `Sharing mode`: *All threads*
   * `Recycle on EOF`: *False* (đối với user để tránh đụng độ) hoặc *True* (đối với danh sách sản phẩm).
   * `Stop thread on EOF`: *True* (nếu hết user).
