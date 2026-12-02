# PERF-BUG-02

**Tiêu đề Issue:** `[PERF] Throughput bão hòa ở ~3.400 req/s từ ~380 VU do Node dùng đầy một nhân CPU, độ trễ tăng tuyến tính sau đó`

| Trường | Giá trị |
| :--- | :--- |
| Bug ID | PERF-BUG-02 |
| Mức độ | Low |
| Màn hình | Toàn bộ workflow (Stress và Endurance) |
| Mục checklist liên quan | Stress test, Endurance test |
| Môi trường | Windows, i7-13650HX (20 luồng logic), RAM 16 GB; JMeter 5.6.3 và backend chạy chung một máy, backend in log mỗi request ra console |
| GitHub Issue | https://github.com/faker26052005-lgtm/SUT-EShop/issues/195 |
| Trạng thái | Open |

## Các bước tái hiện
1. Restart server, chạy `scripts/seed_users.ps1`.
2. Stress: `jmeter -n -t plans\23120056_Stress_20261122.jmx -Jthreads=1500 -Jthink_base=0 -Jthink_range=200 -l results\stress_run2.jtl -e -o results\stress_run2_report`.
3. Endurance: `jmeter -n -t plans\23120056_Load_20261122.jmx -Jthreads=600 -Jrampup=120 -Jduration=840 -Jthink_base=0 -Jthink_range=200 -l results\endurance_run1.jtl -e -o results\endurance_run1_report`, kèm `scripts/monitor_resources.ps1` ở terminal khác.

## Kết quả thực tế
Stress (ramp 300 s lên 1.500 VU): throughput ngừng tăng ở ~3.400 req/s từ ~380 VU, sau đó thêm VU chỉ làm tăng độ trễ. Không có lỗi trên ~1,3 triệu request, nên đây là điểm bão hòa, không phải điểm gãy.

| VU (xấp xỉ) | Throughput | avg | p95 |
| :-- | :-- | :-- | :-- |
| 280 | 2.675 req/s | 2,1 ms | 5 ms |
| 330 | 3.098 req/s | 4,9 ms | 13 ms |
| 380 | 3.287 req/s | 14,2 ms | 31 ms |
| 780 | 3.400 req/s | 127 ms | 224 ms |
| 1.330 | 3.423 req/s | 286 ms | 503 ms |

Endurance (600 VU, 14 phút, 2.690.956 request, 0 lỗi): throughput ổn định 3.395 req/s (trung bình các khoảng 30 s ở trạng thái ổn định, dao động 3.276–3.590), avg 75,8 ms, p95 134 ms, p99 148 ms. Độ trễ không trôi theo thời gian (avg 77,5 ms ở nửa đầu so với 75,0 ms ở nửa sau). Node dùng 5,3% tổng CPU (≈ 1,07 nhân trên máy 20 luồng logic), toàn máy ~10%. Hai lần chạy độc lập cho cùng một trần ~3.400 req/s.

Theo từng endpoint trong Endurance, `POST /api/apply-coupon` chậm nhất (mean 121 ms, p95 146 ms), gấp khoảng 4 lần `POST /api/cart` (mean 30 ms) và khoảng 1,7 lần `login`, `users/me`, `my-orders` (mean ~71 ms). Trong Load 100 VU, apply-coupon cũng là endpoint chậm nhất.

## Kết quả mong đợi
Không có yêu cầu hiệu năng chính thức trong SRS. Đây là ghi nhận hiệu năng, không phải lỗi chức năng.

## Bằng chứng
Ảnh chụp ba cửa sổ (terminal backend, console JMeter, Task Manager với Node mở rộng) lúc `Active` lớn; biểu đồ Throughput và Response Times Over Time từ HTML report; `stress_run2_timeline.csv` và `endurance_run1_timeline.csv`.
- [ ] Ảnh lỗi đã được đính kèm vào Issue
- [ ] Ảnh trang GitHub Issue có đính kèm ảnh

## Ghi chú
- Kiểm tra bằng định luật Little ở 1.500 VU: 1500 / 3400 ≈ 0,44 s mỗi vòng, trừ think time 0,1 s còn ~0,34 s mỗi request, khớp với avg đo được 336–347 ms.
- Hạn chế của phép đo: JMeter và backend dùng chung một máy, log console của backend cũng tốn CPU, nên trần thực tế có thể cao hơn 3.400 req/s.
- Độ trễ theo endpoint phù hợp với số lần chờ truy vấn DB trong mã `server.js` (chỉ là sự nhất quán, chưa phải bằng chứng): `POST /api/cart` không gọi DB (mean 30 ms); `users/me`, `my-orders`, `login` chờ một truy vấn (mean ~71 ms; câu `UPDATE` sau khi login thành công không được chờ); `apply-coupon` chờ hai truy vấn nối tiếp (`coupons` rồi `coupon_usage`, mean 121 ms).
- Middleware log mỗi request nằm ở `server.js` dòng 14–18.
- Hướng giảm thiểu (chưa kiểm chứng): giảm hoặc bỏ log mỗi request; gộp hai truy vấn của apply-coupon hoặc lưu đệm danh sách mã giảm giá; chạy nhiều tiến trình Node (cần tách bước khởi tạo DB, vì `database.js` xóa và tạo lại toàn bộ bảng mỗi lần được nạp, và cần chuyển giỏ hàng khỏi bộ nhớ tiến trình).
