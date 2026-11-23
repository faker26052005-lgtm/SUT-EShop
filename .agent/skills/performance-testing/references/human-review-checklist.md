# Danh sách kiểm tra Human Review cho Test Plan JMeter & Phân tích Log

1. **Cấu trúc Spike Test**: Phải có đủ pha **Baseline** (tải nền trước cú sốc), **Spike Burst** (tăng vọt) và **Recovery** (hạ tải để kiểm tra hồi phục) bằng `delay` + `duration`, không chỉ chạy 1 burst `loops=N` đơn lẻ.
2. **Stress Test tăng tải theo bậc**: Phải tăng tải theo từng bậc (vd: `50 → 100 → 200 → 300` users) để xác định chính xác điểm gãy (*breaking point*).
3. **Once Only Auth**: Đưa bước đăng nhập vào `OnceOnlyController` để tránh lặp login ở mọi vòng gây bottleneck giả.
4. **Chặn lỗi dây chuyền**: Không dùng ID hợp lệ (như `1`) làm giá trị mặc định cho JSON Extractor; dùng `NOT_FOUND` / `INVALID_ID` kết hợp `IfController` (`__jexl3`).
5. **Chống busy-loop 100% CPU**: Khi `OnceOnlyController` đăng nhập lỗi, bổ sung nhánh `If Auth Token Invalid` chứa `TestAction` (`Pause 1000ms`) để thread không lặp vô hạn khi thiếu Sampler.
6. **Dữ liệu CSV & Cleanup sạch**: Bật `quotedData=true` cho CSV, dùng `${__UUID}` tránh trùng tên, và thêm bước `DELETE` cleanup (hoặc reset DB) để tránh phình database.
7. **Assertion chặt chẽ**: Kết hợp kiểm tra HTTP `200`, nội dung body dạng `Substring` (`test_type=16`, không dùng nhầm Regex `2`), `DurationAssertion` cho SLA, và `TransactionController` (`includeTimers=false`, `parent=false`) đo cả flow E2E.
8. **Tránh ghi nối đè `.jtl`**: Gắn `${__time(yyyyMMdd_HHmmss)}` vào tên file `.jtl` trong Listener để các lần chạy lại không bị trộn lẫn số liệu.
