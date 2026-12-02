# Task 2: AI phân tích log và rà soát

## 1. Thông tin lần dùng AI

| Mục | Nội dung |
| :-- | :-- |
| Công cụ | Google Gemini 3.5 Pro (trả phí), cuộc trò chuyện tạm thời; tắt mọi tính năng tham khảo (tìm kiếm web và bộ nhớ của Gemini) |
| Ngày thục hiện | 29/11/2026 |
| Prompt | `task2_prompt.md`: bối cảnh, cấu hình 4 lần chạy, số liệu rút từ `.jtl` (statistics.json của Load và Stress 1; timeline của Stress 2 và Spike; chi tiết lỗi Spike; số đo tài nguyên) và 4 yêu cầu |
| Đầu ra | `docs/task2_output.md` (nguyên văn, không chỉnh sửa) |
| Lượt hỏi tiếp (tùy chọn) | Cùng cuộc trò chuyện, đính kèm `server.js` và `database.js`, hỏi về tối ưu hóa cơ sở dữ liệu (index, connection pool, WAL...). Đầu ra lưu ở `docs/ai_followup_output.md`. Rà soát ở mục 6 |
| Rà soát | Đối chiếu với `.jtl`, các file thống kê, CSV giám sát Endurance, `jmeter.properties` và mã nguồn `server.js`, `database.js` |

Lưu ý: file `.jtl` gốc quá lớn để dán vào AI nên AI chỉ thấy số liệu đã tóm tắt. Đó là một giới hạn của thí nghiệm. Prompt cố ý không nêu kết luận nào và giữ nguyên tên trường `pct1/2/3ResTime`.

## 2. Những gì AI đọc đúng

| Nội dung | Giá trị AI nêu | Giá trị đúng (nguồn) |
| :-- | :-- | :-- |
| Load: tổng quan | 95,07 req/s, 31.271 mẫu, mean 3,62, median 3,0, p90 10, p95 12, p99 30, max 182 ms | giống hệt (statistics.json Load) |
| Load: theo endpoint | cart mean 2,23, p95 6, max 77; apply-coupon mean 4,57, p95 13, max 182; ~19,06–19,14 req/s mỗi endpoint | giống hệt |
| Ý nghĩa `pct1/2/3ResTime` | đọc là p90, p95, p99 | đúng (AI không đọc nhầm thành percentile thứ 1, 2, 3) |
| Stress 1 | 856,49 req/s, 359.318 mẫu, mean 0,90, p95 2, p99 3, max 30; tải lý thuyết ~1.333 req/s | giống hệt; 1000 / 3,75 × 5 = 1.333 |
| Stress 2: bão hòa | giây 60–70, 328–378 VU, 3.100–3.287 req/s; avg 2,1 → 4,9 → 14,2 ms | khớp timeline |
| Stress 2: p95 vượt 500 ms | giây 260, ~1.329 VU, 503 ms | khớp |
| Stress 2: ở 1.500 VU | avg 325,1–355,7, p95 567–616, p99 593–673, max 632–781 ms | khớp (giây 300–400) |
| Spike: nền và đỉnh | nền 478,6–504,4 req/s; đỉnh 3.303,2–3.519,4 req/s; max 910 ms ở giây 120 | khớp |
| Spike: lỗi | 2.924 lỗi, theo giây 70 / 698 / 1.457 / 699 (giây 182–185); p95 781, p99 1.221, max 1.597 ms | khớp |
| Spike: hồi phục | 476,6–502,4 req/s, avg 0,7–1,0 ms, 0 lỗi | khớp |
| Loại trừ nguyên nhân | lỗi cạn cổng tạm thời của Windows thường là `BindException`, không phải `Connection refused` | đúng, một nhận xét tốt |

Ngoài ra AI tự gắn nhãn "suy đoán" cho các chỗ không có trong dữ liệu. Về số liệu, AI chính xác.

## 3. Các chỗ AI hiểu sai, suy diễn quá mức hoặc bỏ sót

### M1. Nguyên nhân lỗi Spike: GC và khựng Event Loop (không có trong dữ liệu), bỏ sót TTL kết nối 60 s
- **AI nói**: lỗi do V8 chạy GC lớn sau 60 s tải đỉnh (bằng chứng là max 1.597 ms), Event Loop khựng ~1 s nên không `accept()` kịp, hàng đợi 511 tràn, Windows trả RST. Nhóm nền 50 VU không lỗi vì tái sử dụng kết nối Keep-Alive. Độ chắc chắn 65–70%.
- **Giá trị đúng từ `.jtl`**: cột `Connect > 0` (kết nối mới) theo giây cho thấy nhóm Burst mở kết nối ở giây 120–124 (40+144+65+104+49 = 402 kết nối chậm hơn 1 ms) và mở lại ở giây **180–185** (160+276+271+200+168+119 = **1.194** kết nối thành công, ngoài 2.924 bị từ chối): đúng 60 s sau. `jmeter.properties` dòng 449 có `#httpclient4.time_to_live=60000`, tức giá trị mặc định 60 s. Nhóm nền cũng mở lại kết nối mỗi 60 s (giây 60–70: 30 kết nối, rồi 120–130, 180–190, ...), chỉ là ít nên không lỗi.
- **Vì sao sai**: (1) Dữ liệu không có số đo GC hay Event Loop; max 1.597 ms là hệ quả (kết nối bị trễ) chứ không phải bằng chứng cho nguyên nhân. (2) Nhóm nền không "chỉ tái sử dụng Keep-Alive", nó cũng tạo kết nối mới. (3) AI không biết hành vi mặc định của JMeter (đóng kết nối sau 60 s); dữ liệu nó được cung cấp không chứa thông tin này, nhưng nó cũng không nêu khả năng này trong danh sách giả thuyết.
- Phần đúng của AI: Node không crash (nhóm nền vẫn chạy bình thường), và hàng đợi chấp nhận kết nối là một giả thuyết khả dĩ (chưa được chứng minh bằng dữ liệu của tôi).

### M2. Gọi đợt lỗi là "điểm gãy"
- **AI nói**: điểm gãy xuất hiện đột ngột ở giây 180–185.
- **Giá trị đúng**: tải trước đó đã giữ đúng 1.550 VU trong ~60 s (giây 125–175) với 0 lỗi. Lỗi gắn với **thời điểm** (60 s sau lúc kết nối được tạo), không gắn với mức tải. Không thể gọi là điểm gãy theo tải. Ở Stress, 1.500 VU không gây lỗi nào.

### M3. "5,8% CPU chứng tỏ Event Loop bão hòa 100%"
- **AI nói**: 5,8% = hơn một luồng logic, nên Event Loop đơn luồng đã bão hòa 100%; phần dư là luồng phụ.
- **Giá trị đúng**: CPU của tiến trình là tổng của mọi luồng (luồng chính, thread pool của libuv, GC). Từ con số này không suy ra được mức sử dụng của riêng Event Loop. Nhận định hợp lý nhưng **chưa được chứng minh**; cần đo bằng `perf_hooks.performance.eventLoopUtilization()`. (Trong các phiên làm việc, tôi và Claude cũng từng suy luận tương tự; xem audit log.)

### M4. Ngưỡng "throughput tối thiểu ≥ 2.500 req/s"
- **AI nói**: đặt ngưỡng ~70–75% công suất đỉnh.
- **Giá trị đúng**: trong mô hình đóng (VU lặp lại với think time), throughput do số VU và think time quyết định, không phải năng lực server. Load 100 VU chỉ cho **95,07 req/s** và Stress 1 chỉ **856,49 req/s**, đều không lỗi; theo ngưỡng của AI cả hai sẽ "trượt" dù hệ thống khỏe. Throughput chỉ có nghĩa như năng lực khi tải bão hòa: Endurance 600 VU cho **~3.395 req/s** ổn định trong 14 phút.

### M5. Ngưỡng "p95 ≤ 50 ms ở ≤ 350 VU" gắn với số VU
- Số VU không chuyển được giữa các kịch bản: 350 VU với think time 0,1 s tạo ~3.300 req/s, còn 350 VU với think time 1 s chỉ ~350 req/s. Ngưỡng nên gắn với tốc độ request. Ngoài ra "trải nghiệm người dùng chậm rõ rệt" ở 500 ms không có dữ liệu nào hỗ trợ; ngưỡng được chọn đúng bằng giá trị quan sát được (503 ms), tức là lập luận vòng tròn.

### M6. Ngưỡng "RAM Node ≤ 250 MB" và nhận định "RAM không giải phóng"
- **AI nói**: đỉnh Stress 2 là 218,1 MB và Spike là 199,8 MB nên đặt 250 MB; RAM giữ ở 199,8 MB sau khi tải giảm.
- **Giá trị đúng (CSV giám sát Endurance)**: RAM Node đạt **264,3 MB** ở giây 800 trong khi p95 chỉ 134 ms và **0 lỗi**, nên ngưỡng 250 MB sẽ báo động giả. Sau khi dừng tải, RAM tụt về **131,4 MB** (thấp hơn mức ban đầu ~150 MB). Nhận định "không giải phóng" chỉ đúng trong cửa sổ 140 s của Spike và không chứng minh rò rỉ. (AI không có dữ liệu Endurance, nhưng đã suy diễn vượt quá dữ liệu mình có.)

### M7. Đề xuất #1: "`console.log` ra terminal Windows là tác vụ đồng bộ, chặn Event Loop"
- **Giá trị đúng**: tài liệu Node.js ("A note on process I/O") ghi: TTY (terminal) là **bất đồng bộ trên Windows**, đồng bộ trên POSIX. Cơ chế AI nêu là sai. Việc in log vẫn tốn CPU (định dạng chuỗi, đưa dữ liệu vào hàng đợi; Windows Terminal Host chiếm khoảng 1,1% CPU trong ảnh chụp) nên đề xuất vẫn hợp lý, nhưng "tăng thêm 20–50%" là con số **không có căn cứ** (xem phân loại bên dưới).

### M8. Đề xuất #6: "loại bỏ hoàn toàn nhiễu tài nguyên"
- **Giá trị đúng**: JMeter chiếm 2,9% CPU của một máy 20 luồng logic, toàn máy 88% nhàn rỗi. Tách máy gần như không đổi điểm bão hòa của Node, và còn thêm độ trễ và giới hạn của mạng thật. "Hoàn toàn" là nói quá.

### M9. Đề xuất #2 (cluster) bỏ sót rào cản trong mã nguồn
- `database.js` dòng 15–20 chạy `DROP TABLE` rồi tạo lại và seed dữ liệu **mỗi khi module được nạp**; mỗi worker sẽ xóa dữ liệu của nhau. Giỏ hàng là đối tượng `userCarts` trong bộ nhớ (`server.js` dòng 20) nên mỗi worker có giỏ riêng. AI chỉ nhắc đến giỏ hàng (ở đề xuất #3), không nhắc việc khởi tạo DB.

### M10. Sai lệch nhỏ (ghi nhận)
- "Plateau từ giây 70 đến hết bài test": dòng cuối (giây 420) chỉ có 45 mẫu, 4,5 req/s vì đang tắt test; plateau thực tế kết thúc ở giây 410.
- "avg 338,9–365,1 ms ở giây 120–175": khoảng này loại bỏ bucket giây 120 (avg 229,3 ms, đang ramp-up).
- "~1,5% tổng mẫu đợt spike": 2.924 / 219.603 mẫu (giây 120–180) = 1,33%; trên toàn bài là 2.924 / 348.232 = 0,84%.

### Câu hỏi AI nêu ra nhưng chưa có lời giải
AI nhận thấy Load (95 req/s) có avg 3,62 ms cao hơn Stress 1 (856 req/s) 0,90 ms và đoán do tần số CPU hoặc JIT chưa nóng, có ghi rõ là suy đoán. Tôi chưa kiểm chứng được nên coi đây là câu hỏi mở, không kết luận.

## 4. Phân loại các đề xuất tối ưu của AI

| # | Đề xuất của AI | Phân loại | Lý do (căn cứ) |
| :-: | :-- | :-- | :-- |
| 1 | Tắt hoặc chuyển log bất đồng bộ | **Khả thi**; chi tiết "đồng bộ" và "+20–50%" **sai/không căn cứ** | Middleware log ở `server.js` dòng 14–18, bỏ được ngay. Cách kiểm chứng: chạy lại Stress với đầu ra chuyển sang file/NUL và so throughput |
| 2 | Cluster / PM2 | **Khả thi có điều kiện** | Cần tách khởi tạo DB khỏi lúc nạp module (M9) và đưa giỏ hàng ra ngoài tiến trình. ">10.000 req/s" là suy đoán; SQLite nhiều tiến trình ghi sẽ gặp `SQLITE_BUSY` |
| 3 | Chuyển giỏ hàng sang Redis | **Khả thi về kỹ thuật, lý do sai** | Lý do "OOM/GC pause, góp phần gây stall giây 180" không có dữ liệu (RAM 218 MB trên máy 16 GB; M6). Lý do đúng: giỏ hàng trong bộ nhớ chặn việc chạy nhiều tiến trình và không có giới hạn kích thước (`push` không gộp, API-BUG-02) |
| 4 | SQLite WAL và prepared statements | **Khả thi, lợi ích chưa rõ** | WAL chỉ cần một dòng `PRAGMA journal_mode=WAL`. Workload hầu như chỉ đọc, chỉ có một câu ghi mỗi vòng (UPDATE khi login) và truy vấn đã được tham số hóa; với một tiến trình lợi ích có thể nhỏ. Lý do "ngăn `SQLITE_BUSY`" chỉ áp dụng sau khi chạy nhiều tiến trình |
| 5 | Tăng `backlog` và tinh chỉnh Keep-Alive | **Khả thi, hiệu quả chưa kiểm chứng** | Express/Node nhận `backlog` qua `app.listen({ port, backlog })`. Nhưng nguyên nhân thật của lỗi là kết nối hết hạn đồng loạt (M1); tác dụng của backlog chưa được thử. Cách chữa ở phía test (kéo dài TTL, ramp-up spike dài hơn) có thể hiệu quả hơn |
| 6 | Tách máy chạy JMeter và SUT | **Khả thi, tác dụng nhỏ**; "loại bỏ hoàn toàn" **sai** | M8 |
| 7 | Warm-up và thêm metric nội bộ (GC, Event Loop lag, TCP) | **Khả thi và nên làm** | Rẻ, và chính là cách kiểm chứng M1 và M3 |

Không có đề xuất nào của AI hoàn toàn bịa, nhưng 4 chi tiết trong đó là bịa hoặc sai (cơ chế log đồng bộ trên Windows, "+20–50%", "OOM/GC gây stall giây 180", "loại bỏ hoàn toàn nhiễu").

Lượt phân tích đầu tiên của AI không nhắc tới index hay connection pool (hai hạng mục mà đề bài nêu làm ví dụ). Tôi đã hỏi tiếp về cơ sở dữ liệu và rà soát câu trả lời ở mục 6.

## 5. Ngưỡng hiệu năng sau khi rà soát

Các ngưỡng này do tôi đề xuất, dựa trên số đo thật; chưa được kiểm chứng trên môi trường khác.

| Chỉ số | Ngưỡng | Căn cứ |
| :-- | :-- | :-- |
| Năng lực (throughput khi tải bão hòa) | tham chiếu ≥ 3.300 req/s | Endurance 14 phút: ~3.395 req/s ổn định. Chỉ dùng như năng lực, không dùng như SLA ở mọi mức tải (M4) |
| p95 | ≤ 200 ms tới ~600 VU (~3.400 req/s) | Endurance: p95 134 ms; Stress: p95 vượt 200 ms ở ~780 VU |
| Lỗi khi giữ tải ổn định | 0% (cảnh báo nếu > 0,1%) | 0 lỗi ở Load, Stress, Endurance và 60 s giữ đỉnh của Spike |
| Lỗi khi spike | 0 lỗi trong lúc giữ đỉnh; hồi phục dưới 10 s | Spike: hồi phục dưới 10 s. 2.924 lỗi chỉ xuất hiện khi kết nối hết hạn đồng loạt |
| CPU Node | 5% (một nhân) là dấu hiệu bão hòa, không phải ngưỡng "an toàn" | Node 5,3% ở trạng thái bão hòa |
| RAM Node | theo xu hướng, không theo mức tuyệt đối: tăng không quá ~6 MB/phút trong tải duy trì, và sau 30 s nhàn rỗi về trong 20% mức ban đầu | Endurance 5,5 MB/phút, chậm dần; về 131 MB sau khi dừng |

## 6. Rà soát lượt hỏi tiếp: tối ưu hóa cơ sở dữ liệu

Sau lượt đầu, tôi hỏi tiếp Gemini (cùng cuộc trò chuyện, kèm `server.js` và `database.js`) về các tối ưu hóa cơ sở dữ liệu. Gemini đưa ra 6 đề xuất. Tôi đối chiếu từng đề xuất với mã nguồn và với số đo của Task 1.

### 6.1. Tiền đề của AI: "login và apply-coupon chậm vì có 2 truy vấn tuần tự"

AI mở đầu bằng nhận định rằng `login` và `apply-coupon` luôn chậm hơn vì mỗi endpoint chạy **2 truy vấn SQLite tuần tự** (với `login` là `SELECT` rồi `UPDATE`).

| Endpoint | Load 100 VU (mean, ms) | Stress 1 (mean, ms) | Endurance (mean, ms) | Số lần phía server phải chờ DB |
| :-- | :-: | :-: | :-: | :-- |
| cart | 2,23 | 0,52 | 30,3 | 0 |
| users/me | 3,65 | 0,94 | 71,52 | 1 |
| my-orders | 3,78 | 0,92 | 71,14 | 1 |
| login | 3,89 | 0,99 | 71,53 | **1** (`UPDATE` không được `await`) |
| apply-coupon | 4,57 | 1,15 | 121,09 | 2 |

- **Đúng với `apply-coupon`**: hai truy vấn nối tiếp (`coupons` rồi `coupon_usage`), chậm hơn rõ rệt (121 ms so với ~71 ms trong Endurance).
- **Sai với `login`**: trong `server.js`, `UPDATE users SET login_attempts = 0, locked_until = NULL` được gọi mà không chờ kết quả (fire-and-forget); phản hồi chỉ chờ `SELECT`. Số đo xác nhận: `login` 71,53 ms so với `users/me` 71,52 ms trong Endurance (chênh 0,01 ms), 0,99 so với 0,94 ms ở Stress 1. `login` không chậm hơn một endpoint chỉ có một truy vấn.
- AI có đủ số liệu để thấy điều này (cả hai mean đều nằm trong prompt) nhưng không so `login` với `users/me`, mà chỉ so với toàn bộ nhóm.

### 6.2. Bảng đánh giá từng đề xuất

| # | Đề xuất của AI | Phân loại | Đúng | Sai hoặc quá mức |
| :-: | :-- | :-- | :-- | :-- |
| 1 | Thêm index (`users.email`, `orders(user_id, id DESC)`, `coupon_usage(coupon_id, user_id)`) | **Khả thi, tác dụng nhỏ**. AI tự nói đúng điều này | `users.id` và `coupons.code` đã có index sẵn. Với 100 user và bảng `orders`, `coupon_usage` gần như rỗng, tác dụng tức thì rất nhỏ. Cảnh báo `UNIQUE` trên `email` làm `/api/register` lỗi khi trùng email là đúng | Số "1–2 ms ở hàng chục nghìn dòng" chưa đo. Chưa kiểm tra dữ liệu seed có trùng `email` không: nếu có, `CREATE UNIQUE INDEX` làm khởi tạo DB lỗi |
| 2 | Bỏ `UPDATE` vô điều kiện trong `login` (chỉ ghi khi `login_attempts > 0` hoặc `locked_until` khác `NULL`) | **Khả thi, nên thử trước**. Là ứng viên tốt nhất trong 6 đề xuất | Đọc mã đúng: `UPDATE` chạy vô điều kiện sau mỗi lần đăng nhập thành công. Đây là lệnh ghi duy nhất trong 5 API của kịch bản. Con số ~680 lần ghi/giây khớp phép tính: mỗi vòng có 1 `login` trong 5 request, nên 20% của ~3.400 req/s = ~680 | "Rất cao" và "giảm độ trễ `login` xuống ngang `users/me`" **sai**: độ trễ `login` đã ngang `users/me` (6.1). Lợi ích có thể nằm ở throughput tổng (bớt một lệnh ghi và fsync mỗi vòng) nhưng chưa ai đo |
| 3 | Bật WAL, `synchronous = NORMAL`, `busy_timeout`, `cache_size` | **Khả thi, nhưng dư thừa nếu đã làm #2** | Mặc định SQLite là journal `DELETE`; mô tả rủi ro của `synchronous = NORMAL` (mất vài giao dịch cuối khi mất điện) và file `-wal` phình to là đúng. `SQLITE_BUSY` khi chạy cluster là đúng và khớp phần phân loại cluster ở mục 4 | Nói "giảm mạnh I/O" khi kịch bản chỉ có một lệnh ghi (chính AI tự điều kiện hóa: "nếu vẫn giữ lệnh ghi"). Ứng dụng dùng một kết nối `sqlite3`, nên lợi ích "đọc và ghi đồng thời" của WAL khó phát huy (suy luận của tôi, chưa đo). `cache_size` 64 MB vô nghĩa với cơ sở dữ liệu vài trăm dòng |
| 4 | Bỏ `.verbose()` ở `database.js` dòng 1 | **Khả thi, hiệu quả chưa kiểm chứng**; phần giải thích **sai** | Sửa một dòng, rủi ro thấp; stack trace ngắn hơn khi gỡ lỗi là đúng | Gắn với "Event Loop bão hòa ở 5,8–6,2% CPU" và "góp phần làm RAM tăng 143,9 → 218,1 MB": lặp lại hai lỗi M3 và M6 ở mục 3 (CPU tiến trình là tổng các luồng, không chứng minh Event Loop bão hòa; RAM tăng 5,5 MB/phút, chậm dần và về 131 MB sau khi dừng). Hai số 143,9 MB và 6,2% tôi không tìm thấy trong dữ liệu đã đối chiếu (số tôi có: 147,8 → 218,1 MB và 5,6–5,8%). Chi phí thật của `.verbose()` tôi **không kiểm chứng được** (tìm kiếm web chỉ ra trang tài liệu, không có số đo) |
| 5 | Không dùng connection pool; chuyển sang `better-sqlite3` (ngắn hạn), PostgreSQL + `pg.Pool` (dài hạn) | **Bác bỏ pool: đúng. `better-sqlite3`: khả thi nhưng tốn công, chưa đo** | SQLite là cơ sở dữ liệu nhúng, chỉ một kết nối ghi tại một thời điểm, nhiều kết nối trong một tiến trình không tăng tốc ghi. Libuv threadpool mặc định 4 luồng là đúng. Cảnh báo `better-sqlite3` đồng bộ sẽ chặn Event Loop với truy vấn nặng (`LIKE '%...%'`, JOIN ở admin) là đúng và đáng giá | "Nhanh hơn nhiều lần", "giảm p95" là chung chung, không có số đo. Cần viết lại toàn bộ callback `db.get/all/run` trong `server.js`: công lớn so với phần còn lại |
| 6 | Cache bảng `coupons` trong bộ nhớ | **Khả thi, hợp lý** | Bảng chỉ 4 dòng tĩnh. Bỏ một truy vấn khỏi `apply-coupon` phù hợp với số đo: 2 truy vấn (121 ms) so với 1 truy vấn (~71 ms của `users/me`). Rủi ro cache cũ khi chạy nhiều tiến trình đúng | "Tiệm cận các API khác" chỉ đúng với nhóm 1 truy vấn, không tới mức `cart` (30 ms). Bỏ sót: mã giảm giá có hạn dùng (`EXPIRED`), nên phải kiểm tra hạn lúc xử lý yêu cầu chứ không lúc nạp cache (nhận xét của tôi) |

Hai ghi chú cuối của AI (SQL Injection ở `GET /api/products?search=` tại `server.js` dòng 150; `initDatabase()` chạy `DROP TABLE` mỗi lần khởi động tại `database.js` dòng 15–20) **đúng** và khớp với bug tôi tự tìm thấy.

### 6.3. Ước lượng thô để xếp thứ tự ưu tiên (suy luận của tôi, chưa đo)

Số thao tác DB mỗi vòng 5 request hiện tại: `login` 2 (SELECT + UPDATE), `users/me` 1, `my-orders` 1, `cart` 0, `apply-coupon` 2, tổng **6**. Làm #2 và #6 giảm còn **4**, tức bớt 1/3. Nếu thời gian xử lý tỉ lệ với số thao tác DB thì giới hạn trên của cải thiện throughput là cỡ 1,5 lần; thực tế sẽ thấp hơn vì còn chi phí HTTP, JSON và JWT. Đây là giả thiết, không phải kết quả.

### 6.4. Điều AI đề nghị làm tiếp

AI đề nghị viết lại `database.js` với WAL, index và bỏ `.verbose()` cùng lúc. Gộp ba thay đổi làm một thì không biết thay đổi nào tạo ra khác biệt (và nếu có thay đổi làm chậm hơn, nó bị che đi). Cách kiểm chứng tôi đề xuất: một thay đổi mỗi lần, ưu tiên #2 rồi #6 rồi #4, mỗi lần chạy lại Stress ở cùng mức VU (ví dụ 500 VU, 3 phút) và so throughput và p95 với lần chạy gốc. **Phần này chưa được chạy**; nó thuộc về cải tiến sau bài, không thuộc kết quả của HW05.

## 7. Kết luận về khả năng của Gemini (qua cả hai lượt)

**Điểm mạnh (có bằng chứng):**
- Đọc và tính toán số liệu: không có số nào sai trong khoảng 40 giá trị tôi kiểm tra ở lượt đầu, kể cả việc đọc đúng `pct1/2/3`.
- Đọc mã: cả 6 sự kiện về mã mà lượt sau dựa vào đều đúng (UPDATE vô điều kiện trong `login`, `apply-coupon` có 2 truy vấn, bảng `coupons` 4 dòng, `users.id` và `coupons.code` đã có index, SQL Injection, `DROP TABLE` khi khởi động). Ước lượng ~680 lần ghi/giây cũng khớp phép tính.
- Kiến thức nền SQLite và Node: bác bỏ connection pool đúng lý do, nêu đúng đánh đổi của WAL, `better-sqlite3` và cache.
- Hiệu chỉnh tốt ở một chỗ: AI tự nói index có tác dụng "rất nhỏ" với dữ liệu hiện tại.

**Điểm yếu (có bằng chứng):**
- **Không đối chiếu suy luận của mình với số đo ngay trong prompt**: kết luận `login` bị chậm vì 2 truy vấn bị chính số đo bác bỏ (`login` ≈ `users/me`), và AI không nhận ra `UPDATE` không được `await`.
- **Đưa ra mức độ hiệu quả không có căn cứ**: "+20–50%", ">10.000 req/s", "rất cao", "giảm mạnh", "nhanh hơn nhiều lần". Chưa lần nào kèm cách đo.
- **Lặp lại suy luận sai từ lượt trước**: "5,8% CPU = Event Loop bão hòa" và "RAM tăng do GC" xuất hiện lại ở đề xuất `.verbose()`. Hai lỗi này (M3, M6) không được sửa dù cùng một cuộc trò chuyện.
- **Giải thích nguyên nhân dựa trên cơ chế nghe hợp lý hơn là dữ liệu** (GC, Event Loop khựng, "log đồng bộ trên Windows"), và không biết hành vi mặc định của công cụ đo (TTL 60 s của JMeter).
- **Bản thân quy trình đề xuất không chặt chẽ**: đề nghị gộp ba thay đổi trong một lần chạy.
- Chỉ có số liệu tóm tắt nên không thấy ràng buộc ở cấp kiến trúc (giỏ hàng trong bộ nhớ, khởi tạo DB xóa bảng) cho tới khi tôi đưa mã nguồn.

**Đánh giá chung:** Gemini hữu ích như một **công cụ tạo giả thuyết**: danh sách đề xuất của nó không có đề xuất nào là bịa hoàn toàn, và đa số là ứng viên đáng thử. Nhưng nó **không đáng tin để đo độ lớn hay giải thích nguyên nhân**. Trong 13 đề xuất của hai lượt (7 + 6), không có đề xuất nào không tồn tại thật, nhưng ít nhất 6 đề xuất có lý do hoặc con số đi kèm sai hoặc không có căn cứ (M7, "+20–50%", "OOM/GC gây stall giây 180", M8, kết luận về `login`, liên hệ `.verbose()` với RAM). Quy tắc rút ra: dùng AI để lên danh sách việc cần thử, rồi dùng log thô để quyết định việc nào đáng làm và mức hiệu quả là bao nhiêu.

