# Danh sách bug

| Bug ID | Màn hình | Tiêu đề | Mức độ | Mục checklist liên quan | Issue |
| :--- | :--- | :--- | :-: | :--- | :-: |
| API-BUG-01 | POST /api/apply-coupon | POST /api/apply-coupon: mã giảm giá phần trăm trả discount_amount âm, final_amount lớn hơn tổng ban đầu | High | SRS FR-09 | https://github.com/faker26052005-lgtm/SUT-EShop/issues/192 |
| API-BUG-02 | POST /api/cart, GET /api/cart | POST /api/cart: thêm cùng một sản phẩm tạo thêm dòng mới thay vì tăng số lượng | Low | SRS FR-07 | https://github.com/faker26052005-lgtm/SUT-EShop/issues/193 |
| PERF-BUG-01 | Spike test (toàn bộ workflow) | Dưới tải đột biến 1.550 VU, kết nối mới bị từ chối (Connection refused) trong khi các kết nối đang mở vẫn ổn | Medium | Spike test | https://github.com/faker26052005-lgtm/SUT-EShop/issues/194 |
| PERF-BUG-02 | Toàn bộ workflow (Stress và Endurance) | Throughput bão hòa ở ~3.400 req/s từ ~380 VU do Node dùng đầy một nhân CPU, độ trễ tăng tuyến tính sau đó | Low | Stress test, Endurance test | https://github.com/faker26052005-lgtm/SUT-EShop/issues/195 |
