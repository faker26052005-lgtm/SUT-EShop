---
name: jmeter-perf-workflow
description: Lập kế hoạch, chạy và phân tích kiểm thử hiệu năng (Load, Stress, Spike, Endurance) bằng JMeter cho một nhóm endpoint của một API web, rồi đọc file .jtl để tìm điểm bão hòa, lỗi và nút cổ chai, kèm danh sách lỗi phân tích hay gặp. Dùng khi cần test hiệu năng một endpoint mới, phân tích file .jtl, hoặc viết báo cáo hiệu năng.
---

# Quy trình kiểm thử hiệu năng JMeter và phân tích log

Skill này gói quy trình đã dùng cho HW05 (EShop SUT) để tái sử dụng trên các nhóm endpoint khác. Mọi con số trong tài liệu là ví dụ từ bài đó; luôn đo lại trên hệ thống mới.

## Khi nào dùng
- Cần test hiệu năng cho một nhóm endpoint mới (đăng nhập, đọc, ghi, ...).
- Có file `.jtl` và cần tóm tắt, tìm điểm bão hòa/điểm gãy, giải thích lỗi.
- Cần viết báo cáo hiệu năng có số liệu kiểm chứng được.

## Đầu vào cần hỏi người dùng (nếu chưa có)
1. Tên SUT, địa chỉ, cách khởi động và **cách reset dữ liệu** (restart server có xóa dữ liệu không?).
2. Nhóm endpoint cần test và thứ tự gọi (workflow), cần xác thực không.
3. Cơ chế khóa tài khoản hoặc giới hạn tốc độ (để tránh tự khóa khi test).
4. Máy chạy test: CPU, RAM, JMeter và SUT có chung một máy không.

## Quy trình (làm lần lượt)

1. **Đọc spec và log lỗi đã biết.** Ghi lại hành vi thật của SUT khác với spec (ví dụ mã trạng thái luôn 200, khóa tài khoản). Xem `reference/lessons_learned.md`.
2. **Chuẩn bị dữ liệu.** Tạo CSV tài khoản/sản phẩm/mã (data-driven). Tài khoản mẫu có thể quá ít; nếu cần, seed thêm qua API ngay sau khi restart server.
3. **Dựng plan JMeter tham số hóa** (xem `reference/plan_checklist.md`): mọi thông số tải qua `${__P(tên,mặc định)}` để dùng một plan cho nhiều kịch bản. Tên file `{MSSV}_{Loại}_{YYYYMMDD}.jmx`.
4. **Smoke test** 1 VU, vài vòng lặp. Mở `.jtl`, kiểm tra mọi request đúng mã và đúng nội dung trước khi tăng tải.
5. **Chạy từng kịch bản** ở chế độ non-GUI, sau khi restart server và seed dữ liệu:
   `jmeter -n -t plans\X.jmx -l results\X.jtl -e -o results\X_report -Jthreads=... -Jrampup=... -Jduration=...`
   Đặt `$env:HEAP="-Xms1g -Xmx4g"` khi chạy nhiều nghìn VU. Mở terminal khác chạy `scripts/monitor_resources.ps1` để ghi RAM/CPU mỗi 10 s.
6. **Tóm tắt log**: `python scripts/analyze_jtl.py results\X.jtl --bucket 10 --out-prefix results\X`. Đọc `_timeline.csv`, `_endpoints.csv`, phần lỗi theo loại và theo giây.
7. **Giải thích, không đoán.** Với mỗi hiện tượng lạ (lỗi, điểm sụt), tìm bằng chứng trong `.jtl` hoặc CSV giám sát trước khi kết luận; ghi rõ cái gì là **giả thuyết**.
8. **Báo cáo**: số liệu theo từng kịch bản, điểm bão hòa (VU, throughput), ngưỡng SLA, lỗi (nếu có) kèm nguyên nhân có bằng chứng, hạn chế của phép đo.

## Chọn tham số tải (từ một hệ thống đã đo)
- **Load**: tải bình thường, ổn định vài phút. Chọn số VU để throughput còn xa trần.
- **Stress**: tăng dần, ramp-up đủ dài (vài phút), think time thấp để mỗi VU tạo nhiều request. Tăng cho đến khi throughput đi ngang (bão hòa) hoặc xuất hiện lỗi. Nếu chưa thấy, giảm think time trước khi tăng VU.
- **Spike**: hai nhóm thread (nền và đột biến). Đột biến ramp rất ngắn, giữ ~1 phút, rồi giảm về nền để đo hồi phục.
- **Endurance**: 10-15 phút ở mức gần trần, ramp-up dài (vài chục giây đến vài phút). Theo dõi độ trôi của p95, throughput và RAM tiến trình theo thời gian.

## Cách đọc số liệu (các lỗi hay gặp, xem chi tiết trong `reference/lessons_learned.md`)
- `pct1ResTime`, `pct2ResTime`, `pct3ResTime` trong `statistics.json` là **p90, p95, p99** (không phải percentile thứ 1, 2, 3).
- Điểm **bão hòa** (throughput đi ngang) khác điểm **vượt SLA** (p95 vượt ngưỡng) và khác điểm **gãy** (lỗi/timeouts). Đừng gộp.
- Kiểm tra bằng định luật Little: `VU / throughput ≈ thời gian mỗi vòng`. Trừ think time để ra độ trễ.
- Mẫu lỗi bị từ chối kết nối rất nhanh và kéo avg xuống; tính độ trễ trên mẫu thành công.
- JMeter mặc định đóng và mở lại kết nối sau 60 s (`httpclient4.time_to_live`); nhiều thread bắt đầu cùng lúc sẽ hết hạn cùng lúc và có thể gây lỗi kết nối đồng loạt.
- Task Manager chuẩn hóa CPU theo tổng số luồng logic: 1 nhân đầy trên máy 20 luồng chỉ là 5%. Node chạy đơn luồng nên chạm trần ở ~5%.
- RAM tiến trình (working set) không phải heap và có thể tụt khi nhàn rỗi; đừng kết luận rò rỉ chỉ từ đường tăng.

## Đầu ra
- Plan `.jmx`, `.jtl` thô, thư mục HTML report, CSV tóm tắt và CSV giám sát tài nguyên.
- Bảng kết quả theo kịch bản, danh sách phát hiện (bug và vấn đề hiệu năng), có bằng chứng trích từ log.
- Một danh sách "AI đã sai ở đâu" nếu có dùng AI để phân tích.

## Tệp đi kèm
- `scripts/analyze_jtl.py`: tóm tắt `.jtl` (timeline, endpoint, lỗi, điểm bão hòa).
- `scripts/summarize_jtl.ps1`: bản PowerShell nếu không có Python.
- `scripts/monitor_resources.ps1`: ghi CPU/RAM của Node, java và toàn máy mỗi N giây.
- `reference/plan_checklist.md`: danh sách kiểm tra khi dựng plan.
- `reference/lessons_learned.md`: các lỗi đã mắc và cách tránh.
