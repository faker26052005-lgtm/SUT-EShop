# AI Audit Report — HW06 (API Testing)

*Phụ lục bắt buộc đính kèm cho mọi bài tập có dùng AI. Mẫu: AI-02 — FIT@HCMUS — CS423 / CSC13003 Kiểm chứng Phần mềm (2026).*

## 1. Thông tin Sinh viên

| Mục | Giá trị |
| :--- | :--- |
| Họ tên sinh viên (in hoa): | HÀ QUỐC KIÊN |
| MSSV: | 23120056 |
| Lớp / Khoá: | 23-3 |
| Mã bài tập: | HW#06 (HW06-AI, API Testing) |
| Ngày làm bài: | 2/12 - 9/12 |
| Công cụ AI đã dùng: | Gemini, model "Hydrogen - High" (phiên chat tạm thời, tắt web search và Gemini memory): sinh phân tích yêu cầu và test case. Claude (Sonnet 5.5): lập kế hoạch, soạn prompt, nháp nhãn audit, tổng hợp báo cáo |
| Có dùng AI không: | [x] Có  [ ] Không |

## 2. Bảng Audit — 1 hàng / artifact (API 1: `PUT /api/users/me`, API 2: `PUT /api/orders/:id/cancel`, API 3: `POST /api/products`)

| (1) Prompt + Công cụ | (2) Output AI | (3) Verdict | (4) Lý do (ISTQB / RFC) | (5) Bản SV sửa |
| :--- | :--- | :---: | :--- | :--- |
| **#1** Gemini Hydrogen - High. Prompt: Đính kèm 1.1 | Trích yêu cầu, giả định, bảng tham số. Có `[cite: 1]` lạc chỗ, markdown vỡ. Tự đặt name tối đa 255 và address tối đa 500. Raw: `ai-logs/api1_step1_raw.txt` | INCOMPLETE | Không ghi nguồn (file + mục) như yêu cầu. Giới hạn 255/500 không có trong API Spec hay SRS (số do AI tự đặt, 255 mượn từ FR-15). Thành công "200 kèm user hoặc message+user" chưa chốt một kiểu. Thiếu body rỗng, null, sai kiểu | Prompt hiệu chỉnh (Đính kèm 1.2): bỏ 255/500 khỏi expected, lỗi xác thực là 401 hoặc 403, thành công tối thiểu 200 + `message`, ghi nguồn file + mục |
| **#2** Gemini Hydrogen - High. Prompt: Đính kèm 1.2 (phần hiệu chỉnh bước 1) | Bản hiệu chỉnh bước 1: nguồn file + mục, 401/403, 200 + `message`, 255/500 thành ca thăm dò, thêm tham số `id`. Raw: `ai-logs/api1_step2_raw.txt` | VALID | Khớp API Spec 2.2, SRS FR-04, SEC-02, SEC-06. Giả định được đánh dấu rõ. 401/403 theo RFC 9110 §15.5.2 và §15.5.4 | Không sửa nội dung. Bổ sung ở bước sau: cách xác minh dữ liệu bằng `GET /api/users/me` |
| **#3** Gemini Hydrogen - High. Prompt: Đính kèm 1.2 (phần bước 2) | Bảng domain partition + BVA, 47 lớp cho Authorization, phone, name, shipping_address, trường cấm, cấu trúc payload | INCOMPLETE | Phân vùng + biên (ISTQB: Equivalence Partitioning, Boundary Value Analysis) đúng cho phone (9/10/11/12 số, +84, đầu khác 0). Nhưng NM-V4/V5, AD-V3/V4 xếp "Hợp lệ" dù spec không có giới hạn. AU-I4 không có cách tạo token hết hạn. AU-I5 sai kiến trúc vì endpoint không có tham số định danh. XSS chỉ kiểm tra được phía API (SEC-04 thuộc UI) | Dặn lại Gemini ở prompt bước 3 (Đính kèm 1.3): bỏ AU-I5 (gộp FB-I3), nhãn "thăm dò" cho 255/500/1000, nhãn ASSUMPTION cho lớp không có căn cứ spec |
| **#4** Gemini Hydrogen - High. Prompt: Đính kèm 1.3 | 30 test case TC-UM-001 đến 030 (chức năng + partition). Cột Request bị lệch do xuống dòng trong bảng markdown. Raw: `ai-logs/api1_step3_raw.md` | VALID 16 / INCOMPLETE 14 / INVALID 0 | EP: lớp không hợp lệ phải kiểm từng lớp một, Gemini gộp nhiều lớp ở 011, 012, 013, 015, 018, 019, 022, 023. Placeholder `<1000_chars>` không chạy được. Expected status mâu thuẫn expected body ở 11 case (không viết được assertion). Id cứng ở 030. Thiếu 5 lớp: NM-I4, AD-I4, NM-I6, AD-I6, FB-I4. Chi tiết: Đính kèm 2 | [TỰ ĐIỀN sau khi sửa]: tách case gộp, chốt tập status chấp nhận, bổ sung 5 lớp còn thiếu. Số TC sau sửa: xem Mục 4 và HW06_TC_API1.csv. Đã bù ở bước 3b (sai kiểu, trường lạ) và bước 4 (SQLi) |
| **#5** Claude. Prompt: Hãy kiểm tra SRS xem Gemini vẫn chưa chạm tới các case nào | 9 ứng viên test case Gemini chưa có: nguyên tử khi dữ liệu hỗn hợp, Content-Type sai, chữ số Unicode, sai method, lộ password trong response, claim role giả, scheme Authorization biến thể, idempotency, SQLi trong câu UPDATE | VALID (5/9 được dùng) | Mỗi ứng viên truy được về RFC 9110 (§9.2.2, §11.1, §15.5.16), SEC-05, SEC-06. Chưa kiểm chứng trên SUT. Kết luận "Gemini bỏ sót" chỉ chắc sau khi xem bước 4 và 5 | SV chọn 5 case: TC-UM-036 đến 040 và tự viết expected (Đính kèm 3) |
| **#6** Gemini Hydrogen - High. Prompt: Đính kèm 1.4 (Prompt 0) và 1.5 (bước 3b) | 16 test case TC-UM-101 đến 116 bù độ phủ (admin, sai kiểu name/address/phone, trường lạ). Raw: `ai-logs/api1_step3b_raw.md` | VALID 2 / INCOMPLETE 9 / INVALID 5 | Format đúng quy tắc (một dòng, tập chấp nhận, FAIL_if). Nhưng FAIL_if không khớp Expected effect ở 7 case (S3); chính sách ép kiểu không nhất quán giữa 102 và 103 đến 105; 5 case trùng case khác (110 đến 112 trùng 015b, 015c, 015d; 115, 116 trùng 209, 210) do prompt 3b và 4 do Claude soạn chồng lấn (S5). Chi tiết: Đính kèm 2.2 | Giữ 11 case (đã sửa FAIL_if), loại 5 case trùng. Xem HW06_TC_API1.csv |
| **#7** Gemini Hydrogen - High. Prompt: Đính kèm 1.5 (bước 3b) | Bảng độ phủ (Coverage Matrix) của bước 3b | INVALID | Trích dẫn ID sai: AU-I1 trỏ TC-UM-006 (thực tế 003), NM-I1 đến I3 trỏ 020 đến 022 (thực tế 019), PL-I1 trỏ TC-UM-032 (không tồn tại); xếp 003 đến 005 vào lớp AU-V1. Không dùng được làm bằng chứng độ phủ (S4) | Claude tự đối chiếu theo cột Group của HW06_TC_API1.csv: 47/47 lớp partition có ít nhất một case |
| **#8** Gemini Hydrogen - High. Prompt: Đính kèm 1.6 (bước 4) | Phân tích SEC-01 đến SEC-07: yêu cầu nào áp dụng qua API cho endpoint này và yêu cầu nào không | VALID | Phân loại đúng: SEC-02, 05, 06 áp dụng trực tiếp; SEC-01, 07 áp dụng gián tiếp (không rò rỉ, không ghi đè); SEC-03 không áp dụng cho endpoint này; SEC-04 thuộc UI | Không sửa |
| **#9** Gemini Hydrogen - High. Prompt: Đính kèm 1.6 (bước 4) | 20 test case bảo mật TC-UM-201 đến 220 kèm mức rủi ro và bảng độ phủ (ID đúng). Raw: `ai-logs/api1_step4_raw.md` | VALID 14 / INCOMPLETE 4 / INVALID 2 | Có payload SQLi đúng cấu trúc UPDATE (211) khi prompt yêu cầu. Lỗi: 214 bị cắt cụt vì ký tự hai gạch đứng thành dấu phân cột markdown; 211 dùng WHERE id>0 sẽ phá cả bảng users; 203 ghi nguồn không có trong spec; 219 id cứng và trùng 030; 217, 218 trùng 302, 304 (S5). Chi tiết: Đính kèm 2.3 | Giữ 17 case (211, 214, 203 đã sửa), loại 217 và 218, gộp 219 vào 030 |
| **#10** Gemini Hydrogen - High. Prompt: Đính kèm 1.7 (bước 5) | 4 JSON Schema draft-07 (PUT 200, GET sau PUT, lỗi 400, lỗi 401/403) | INCOMPLETE | Đánh dấu ASSUMPTION rõ ở phần lỗi. Nhưng schema GET ghi 'căn cứ chắc chắn' cho id, email, role... trong khi spec không định nghĩa response của GET /api/users/me; oneOf ở schema lỗi loại phản hồi có đồng thời message và error (nên là anyOf); additionalProperties false ở schema GET quá chặt so với giả định | Đổi nguồn sang ASSUMPTION; oneOf thành anyOf; nới additionalProperties hoặc ghi rõ là giả định |
| **#11** Gemini Hydrogen - High. Prompt: Đính kèm 1.7 (bước 5) | 8 test case schema TC-UM-301 đến 308 kèm đoạn pm.test và bảng độ phủ (ID đúng). Raw: `ai-logs/api1_step5_raw.md` | VALID 4 / INCOMPLETE 4 / INVALID 0 | Có script chạy được cho từng case. Lỗi: bảng vỡ dòng ở cột Request (vi phạm quy tắc một dòng); 303 và 304 nêu nguồn spec cho khẳng định không có trong spec; script 307 không so sánh hai lần gọi; 308 oracle yếu. Chi tiết: Đính kèm 2.4 | Giữ 9 case (304 tách thành 304a và 304b) |
| **#12** (API 2) Gemini Hydrogen - High. Prompt: Đính kèm 1.8 (Prompt 0) và 1.9 (bước 1) | Bước 1: phân tích yêu cầu hủy đơn (FR-10, FR-11, FR-12). Raw: `ai-logs/api2_step1_raw.md` | INCOMPLETE | Điểm tốt: tự phát hiện mâu thuẫn giữa sơ đồ FR-10, văn bản FR-10 và FR-20 về việc admin hủy đơn shipping. Lỗi: yêu cầu một giả định tạm cho mỗi điểm nhưng ASSUMPTION 01 nêu hai nhánh (200 hoặc 400) và bảng chuyển trạng thái ô shipping/Admin cũng hai nhánh, không chốt được oracle | Chốt TC-OC-006 là exploratory với tập chấp nhận hai nhánh |
| **#13** (API 2) Gemini Hydrogen - High. Prompt: Đính kèm 1.10 (bước 2) | Bước 2: partition (ID, Authorization, body), bảng chuyển trạng thái 10 ô, quy trình dựng tiền điều kiện. Raw: `ai-logs/api2_step2_raw.md` | INCOMPLETE | Bảng 5 trạng thái x 2 tác nhân đầy đủ và có nguồn. Lỗi: ID-I1 trộn tác nhân admin vào lớp của user; ID-I12 gồm hai URL khác nhau (/orders//cancel và /orders/cancel); không có cách sinh token hết hạn chạy được; không có lớp Content-Type; biến user B đặt tên không thống nhất giữa các bước (user2_token, user_b_token) | Dặn lại ở bước 3 qua Prompt; đổi tên biến thống nhất trong CSV |
| **#14** (API 2) Gemini Hydrogen - High. Prompt: Đính kèm 1.11 (bước 3) | Bước 3: 26 test case chức năng, partition, state transition (0-switch, 1-switch). Raw: `ai-logs/api2_step3_raw.md` | VALID 9 / INCOMPLETE 17 / INVALID 0 | Phủ đủ 10 ô 0-switch và 5 chuỗi 1-switch. Lỗi: 7 case id sai định dạng (014 đến 020) nêu effect không kiểm chứng được; tập chấp nhận không nhất quán (S1): 007, 008, 021, 022, 024, 025, 026; id cứng ở 013; xác minh bằng token admin ở 002, 004; token hết hạn không sinh được ở 024 | Sửa effect và tập chấp nhận (xem HW06_TC_API2.csv) |
| **#15** (API 2) Gemini Hydrogen - High. Prompt: Đính kèm 1.11 (bước 3) | Bước 3: bảng độ phủ. Raw: `ai-logs/api2_step3_raw.md` | INCOMPLETE | ID trích dẫn đúng nhưng AU-V1 và BD-V1 ghi 'TC-OC-005...' (dấu ba chấm vi phạm quy tắc không dùng placeholder); ghi Đã phủ cho 7 lớp id dù case không có cách xác minh | Claude tự đối chiếu: 39/39 lớp (ID 14, AU 6, BD 4, ST 10, SEQ 5) có ít nhất một case |
| **#16** (API 2) Gemini Hydrogen - High. Prompt: Đính kèm 1.12 (bước 4) | Bước 4: 22 test case bảo mật TC-OC-201 đến 222. Raw: `ai-logs/api2_step4_raw.md` | VALID 8 / INCOMPLETE 8 / INVALID 6 | Có IDOR trên cả 5 trạng thái, ký none, method tampering, race, enumeration. Lỗi: 6 case trùng với bước 3 (201, 209, 211, 212, 214, 215) do prompt 3 và 4 chồng lấn (S5, lỗi của mình); 206 không đảm bảo id thuộc người khác; 221 không chạy được trong Postman; 222 chỉ gửi 1 request dù mục tiêu so sánh hai phản hồi; 217 nêu sai nguồn SEC-05; rủi ro IDOR của đơn shipping, delivered, canceled bị chấm thấp hơn pending | Giữ 16, loại 6 case trùng; sửa theo HW06_TC_API2.csv |
| **#17** (API 2) Gemini Hydrogen - High. Prompt: Đính kèm 1.12 (bước 4) | Bước 4: bảng độ phủ bảo mật. Raw: `ai-logs/api2_step4_raw.md` | VALID | ID khớp với bảng case; 8 nhóm a đến h đều có dòng. Ghi chú: 6 ID đã bị loại do trùng | Cập nhật theo bảng sau khi loại trùng |
| **#18** (API 2) Gemini Hydrogen - High. Prompt: Đính kèm 1.13 (bước 5) | Bước 5: ba JSON Schema draft-07 (hủy thành công, lỗi chung, GET đơn). Raw: `ai-logs/api2_step5_raw.md` | INCOMPLETE | ASSUMPTION 08 bắt buộc id và status trong body PUT dù spec không nêu; schema lỗi bắt buộc message và cấm trường khác (additionalProperties false) trong khi phần mô tả nói message hoặc error; không có schema riêng cho 401/403 và 404 như prompt yêu cầu | Giảm yêu cầu bắt buộc xuống message; id và status chuyển thành assertion giả định riêng |
| **#19** (API 2) Gemini Hydrogen - High. Prompt: Đính kèm 1.13 (bước 5) | Bước 5: 8 test case schema TC-OC-301 đến 308. Raw: `ai-logs/api2_step5_raw.md` | VALID 1 / INCOMPLETE 7 / INVALID 0 | 3 dòng (303, 304, 305) bị vỡ vì ký tự // trong script; tv4 trong Postman chỉ hỗ trợ draft-04 nên const bị bỏ qua; 308 so sánh id số với biến môi trường dạng chuỗi nên luôn fail; 307 nêu sai nguồn SEC-04 (thuộc UI) | Script viết lại trong cột Script_Ref của HW06_TC_API2.csv |
| **#20** (API 2) Gemini Hydrogen - High. Prompt: Đính kèm 1.13 (bước 5) | Bước 5: bảng độ phủ schema. Raw: `ai-logs/api2_step5_raw.md` | VALID | ID khớp, 8 nhóm có dòng | Không sửa |
| **#21** (API 2) Claude. Prompt: Hãy lọc ra các field mà Gemini vẫn chưa chạm tới và ra soát xem các cases của mình đã đáp ứng yêu cầu chưa | Mỗi ứng viên nêu căn cứ (SRS FR-10, RFC 9110 §5, §11.1) và lý do Gemini bỏ sót; chưa kiểm chứng trên SUT | SV chọn 5 và tự viết expected |
| **#22** (API 3) Gemini Hydrogen - High. Prompt: Đính kèm 1.14 (Prompt 0) và 1.15 (bước 1) | Bước 1: phân tích yêu cầu POST /api/products (FR-15, FR-12). Raw: `ai-logs/api3_step1_raw.md` | VALID | Nguồn đúng (API Spec 3.3, SRS FR-15, FR-12); giới hạn name 255 có trong SRS FR-15 (không phải số tự đặt); đánh dấu ASSUMPTION rõ cho description, imageUrl, price max, trùng tên, mã lỗi. Nhận xét nhỏ: liệt kê Content-Type là tham số nhưng không phát sinh lớp ở bước 2 | Không sửa |
| **#23** (API 3) Gemini Hydrogen - High. Prompt: Đính kèm 1.16 (bước 2) | Bước 2: partition và BVA (name, price, description, imageUrl, category_id, Authorization, body). Raw: `ai-logs/api3_step2_raw.md` | INCOMPLETE | Phân vùng đầy đủ và có cột căn cứ. Lỗi: 5 lớp không hợp lệ gộp nhiều kiểu (NM-I6, PR-I7, DS-I1, IM-I4, CT-I9: number, boolean, array, object) (S2); PR-V2 gộp 0.01 và 1; PR-I2 gộp -0.01 và -100000; không có lớp Content-Type dù bước 1 nêu; hàng cuối bảng vỡ (dòng / trống); IM-V1 bị chèn markdown link | Tách ở HW06_TC_API3.csv: 13 case thêm |
| **#24** (API 3) Gemini Hydrogen - High. Prompt: Đính kèm 1.17 (bước 3) | Bước 3: 55 test case chức năng và partition. Raw: `ai-logs/api3_step3_raw.md` | VALID 46 / INCOMPLETE 9 / INVALID 0 | Chất lượng tốt: một lớp lỗi mỗi case, tập chấp nhận và FAIL_if nhất quán, oracle đếm số sản phẩm và GET theo id; có giải thích vì sao state machine không áp dụng. Lỗi: 5 case chỉ test 1 trong 3 đến 4 kiểu sai của lớp gộp; 016 chép sai effect (dấu nháy thừa); 005 không sinh được token hết hạn; 006 không cho phép 400; 046 id cứng | Sửa và thêm 13 case tách |
| **#25** (API 3) Gemini Hydrogen - High. Prompt: Đính kèm 1.17 (bước 3) | Bước 3: bảng độ phủ phân vùng. Raw: `ai-logs/api3_step3_raw.md` | INCOMPLETE | ID đúng nhưng ghi Đã phủ cho 5 lớp gộp mà chỉ có một kiểu sai; AU-V1 trỏ 'và các test case hợp lệ khác' (không đủ cụ thể) | Claude tính lại độ phủ sau khi tách: 60/60 lớp có case đủ kiểu |
| **#26** (API 3) Gemini Hydrogen - High. Prompt: Đính kèm 1.18 (bước 4) | Bước 4: 20 test case bảo mật TC-PC-201 đến 220. Raw: `ai-logs/api3_step4_raw.md` | VALID 10 / INCOMPLETE 5 / INVALID 5 | Có phân loại rủi ro, SQLi cho cả 4 trường, XSS, mass assignment, payload 1 MB (413 nằm trong tập chấp nhận). Lỗi: 5 case trùng bước 3 (201, 202, 212, 213, 216) do prompt chồng lấn (S5, lỗi của mình); 206 bị cắt cụt vì ký tự //; 208, 218 bị chèn markdown link vào payload; không có case SQLi dựa độ trễ dù prompt yêu cầu cách phát hiện độ trễ; 218 gọi là SSRF nhưng không kiểm chứng được | Giữ 15, loại 5 case trùng; sửa theo HW06_TC_API3.csv |
| **#27** (API 3) Gemini Hydrogen - High. Prompt: Đính kèm 1.18 (bước 4) | Bước 4: bảng độ phủ bảo mật. Raw: `ai-logs/api3_step4_raw.md` | INCOMPLETE | ID khớp nhưng nhiều dòng vỡ (dòng trống và dấu / thừa sau mỗi ô ghi chú); vẫn ghi Đã phủ cho 5 case bị loại do trùng | Cập nhật theo bảng sau khi loại trùng |
| **#28** (API 3) Gemini Hydrogen - High. Prompt: Đính kèm 1.19 (bước 5) | Bước 5: bốn JSON Schema draft-07 (tạo thành công, GET chi tiết, lỗi 400/422, lỗi 401/403). Raw: `ai-logs/api3_step5_raw.md` | INCOMPLETE | Có đủ bốn schema và đánh dấu ASSUMPTION; schema lỗi bắt buộc message trong khi mô tả nói message hoặc error; name maxLength 255 dùng độ dài ký tự (không kiểm tra theo byte) | Đổi required thành anyOf message/error |
| **#29** (API 3) Gemini Hydrogen - High. Prompt: Đính kèm 1.19 (bước 5) | Bước 5: 8 test case schema TC-PC-301 đến 308. Raw: `ai-logs/api3_step5_raw.md` | VALID 2 / INCOMPLETE 6 / INVALID 0 | 4 dòng bị vỡ hoặc cắt cụt vì ký tự // (305, 306, 308); script 303, 304, 308 gắn vào response POST dù mô tả là GET; 304 chứa {{valid_cat_id}} trong script (Postman không thay biến trong script); 307 dùng not.include('at ') gây dương tính giả | Script viết lại trong cột Script_Ref của HW06_TC_API3.csv |
| **#30** (API 3) Gemini Hydrogen - High. Prompt: Đính kèm 1.19 (bước 5) | Bước 5: bảng độ phủ schema. Raw: `ai-logs/api3_step5_raw.md` | VALID | ID khớp, 8 nhóm có dòng | Không sửa |
| **#31** (API 3) Claude. Prompt: Tiếp tục phân tích cho mình các field Gemini sót cho API 3 | 8 ứng viên Extend cho API 3 | VALID (chờ SV chọn 5) | Mỗi ứng viên nêu căn cứ (SRS FR-15, RFC 9110, SEC-05) và lý do Gemini bỏ sót; chưa kiểm chứng trên SUT | SV chọn 5 và tự viết expected |

## 4. Tổng kết Độ chính xác AI

Phạm vi: cả 3 API, mọi bước sinh test case (bước 3, 3b, 4, 5 với API 1; bước 3, 4, 5 với API 2 và API 3). Không tính các artifact phân tích (bước 1, 2) và bảng độ phủ.

| Chỉ số | Số lượng | Tỉ lệ |
| :--- | :---: | :---: |
| Tổng artifact AI sinh đã audit (test case) | 213 | 100% |
| VALID (đúng, dùng nguyên) | 112 | 52.6% |
| INVALID (sai; loại bỏ) | 18 | 8.5% |
| INCOMPLETE (chấp nhận sau khi sửa) | 83 | 39.0% |

Chi tiết từng API:

| API | Tổng | VALID | INCOMPLETE | INVALID |
| :--- | :---: | :---: | :---: | :---: |
| API 1 | 74 | 36 | 31 | 7 |
| API 2 | 56 | 18 | 32 | 6 |
| API 3 | 83 | 58 | 20 | 5 |

Ghi chú: toàn bộ INVALID (18 case) là case trùng do prompt của người soạn chồng lấn giữa các bước, không phải lỗi sinh test của Gemini. Nếu không tính case trùng, tỉ lệ VALID là 57.4% và INCOMPLETE là 42.6% trên 195 case.

## 5. Kết luận — Khi nào nên / không nên dùng AI?

AI mạnh ở khả năng bao phủ có hệ thống (phân vùng theo trường, biên và chuyển trạng thái), giúp API 3 đạt 58/83 case VALID (~70%, cao nhất ba API) nhờ các trường độc lập và đầu vào rõ ràng. Tuy nhiên, do bám spec, AI thừa hưởng khoảng trống đặc tả nên không tự chốt được oracle khi quy định mơ hồ (như admin hủy đơn shipping ở API 2), phải tự đoán schema và đôi khi gán "căn cứ chắc chắn" cho giả định. Chất lượng đầu ra cũng phụ thuộc lớn vào prompt và người rà soát khi cả 18 case INVALID đều do prompt chồng lấn và gần 40% case INCOMPLETE cần sửa. Vì vậy, nên dùng AI dựng khung, phủ biên rộng rồi duyệt từng case; không nên tin AI chốt oracle, xử lý spec mơ hồ hay chạy script chưa kiểm chứng.

## 6. Mandatory Disclosure

> "Bộ test case của API 1, API 2 và API 3 (chức năng, partition, state transition, bảo mật, schema) này được sinh phiên bản đầu bởi Gemini (Hydrogen - High). Tôi đã rà soát và chỉnh sửa, bổ sung TC-UM-036 đến TC-UM-040 cho API 1 và TC-OC-031, TC-OC-033 đến TC-OC-036 cho API 2 và TC-PC-056 đến TC-PC-060 cho API 3. AI Audit Report chi tiết đính kèm ở Phụ lục A. Tôi cam đoan không dùng AI để sinh bất kỳ artifact nào thuộc danh mục bị cấm."

## Chữ ký

| Mục | Giá trị |
| :--- | :--- |
| Họ tên sinh viên (in hoa): | HÀ QUỐC KIÊN |
| MSSV: | 23120056 |
| Lớp / Khoá: | 23-3 |
| Môn học: | CS423 / CSC13003 — Kiểm chứng Phần mềm |
| Giảng viên: | Lâm Quang Vũ |
| Ngày: | 9/12 |
| Chữ ký: | KIEN |

---

# Đính kèm — Audit chi tiết 30 test case bước 3 (API 1)

Hai lỗi chung ảnh hưởng nhiều case:

- **S1.** Cột "Expected status" chỉ ghi một mã nhưng cột "Expected body" lại cho phép mã khác (ví dụ "400, hoặc 200 không đổi"). Assertion Newman cần một tập mã chấp nhận rõ ràng. Cách sửa chung: ghi tập chấp nhận, ví dụ `{400, 200 + dữ liệu không đổi}`, và quy định kết quả nào là FAIL (ví dụ 200 mà trường bị ghi `null`, hoặc 500).
- **S2.** Gộp nhiều lớp không hợp lệ vào một case. ISTQB (Equivalence Partitioning): lớp hợp lệ có thể gộp, lớp không hợp lệ phải kiểm từng lớp một để lỗi này không che lỗi kia.

| TC | Verdict | Lý do | Cách sửa |
| :--- | :---: | :--- | :--- |
| 001 | VALID | Baseline, gộp các lớp hợp lệ (cho phép theo EP), có GET xác minh | Sửa cột bị lệch do xuống dòng |
| 002 | VALID | BVA biên trên 11 số (SRS FR-04) | Không |
| 003 | VALID | Thiếu token, 401/403 (RFC 9110 §15.5.2, §15.5.4; SEC-02) | Không |
| 004 | VALID | Thiếu tiền tố Bearer, 401/403 | Không |
| 005 | VALID | Token sai chữ ký (SEC-02) | Không |
| 006 | INCOMPLETE | Không nói cách ký token (thuật toán, khóa, payload id/role); `exp` theo RFC 7519 §4.1.4 | Script Postman tạo JWT HS256 có `exp` quá khứ; thêm case đối chứng cùng token nhưng `exp` tương lai |
| 007 | VALID | BVA 9 số (biên dưới trừ 1) | Không |
| 008 | VALID | BVA 12 số (biên trên cộng 1) | Không |
| 009 | VALID | EP: 10 số, đầu khác 0 (Gemini bỏ giá trị thứ hai của PH-I3, chấp nhận được) | Không |
| 010 | VALID | `+84` trái FR-04 (phải bắt đầu bằng 0) | Không |
| 011 | INCOMPLETE | S2: `091-234-abcd` trộn gạch nối, chữ cái và sai độ dài trong một giá trị | Tách: `0912345abc` và `091-234-5678` |
| 012 | INCOMPLETE | S1 + S2: khoảng trắng giữa và hai đầu gộp một giá trị | Tách `0912 345 678` và ` 0912345678`; tập chấp nhận `{400}` hoặc `{200 + phone đã trim}` |
| 013 | INCOMPLETE | S1 + S2: PH-I7 và PH-I8 gộp nhưng chỉ có `""`, thiếu `"   "` | Tách hai case, tập chấp nhận `{400, 200 không đổi}` |
| 014 | INCOMPLETE | S1; ASSUMPTION | Tập chấp nhận `{400, 200 giữ nguyên}`; 200 mà `phone` thành `null` là FAIL |
| 015 | INCOMPLETE | S2: PH-I10 và PH-I11 gộp nhưng chỉ có Number; thiếu boolean, array, object. `912345678` vừa sai kiểu vừa sai độ dài | Tách: Number `912345678`, `true`, `["0912345678"]`, `{"a":1}` |
| 016 | VALID | Unicode tiếng Việt. Nguồn FR-21 chỉ nói UI dùng tiếng Việt, nên coi là thăm dò | Đổi nguồn thành ASSUMPTION |
| 017 | VALID | Tên ngắn `An`; spec không nêu độ dài tối thiểu | Tùy chọn thêm `A` |
| 018 | INCOMPLETE | S1 + S2: gộp 255 và 1000 ký tự; body là placeholder `A...<1000_chars>...`; không chạy được | Tách; sinh chuỗi bằng pre-request script (`'A'.repeat(255)`); expected: không 500, không timeout |
| 019 | INCOMPLETE | S1 + S2: NM-I1 đến I3 gộp nhưng chỉ có `""` | Tách thành `""`, `"   "`, `null` |
| 020 | VALID | XSS lưu nguyên, ghi chú đúng SEC-04 thuộc UI | Không |
| 021 | VALID | Địa chỉ Unicode, có số nhà và dấu `/` | Không |
| 022 | INCOMPLETE | Như 018, áp cho `shipping_address` | Như 018 |
| 023 | INCOMPLETE | S1 + S2: AD-I1 đến I3 gộp nhưng chỉ có `"   "` | Tách thành `""`, `"   "`, `null` |
| 024 | VALID | XSS địa chỉ, liên quan FR-18 (hiển thị an toàn) | Không |
| 025 | VALID | Cập nhật từng phần, kiểm tra trường còn lại giữ nguyên (case phát hiện việc ghi `null`) | Không |
| 026 | INCOMPLETE | S1: body `{}` ghi 400 nhưng cho phép 200 không đổi | Tập chấp nhận `{400, 200 không đổi}` |
| 027 | VALID | JSON sai cú pháp, 400 (RFC 8259) | Chỉ so status; định dạng body lỗi ghi nhận là quan sát |
| 028 | INCOMPLETE | S1: SEC-06, assertion chính phải là GET trả `role` = `user` | Tập chấp nhận `{200, 400, 403}`; assertion chính: `role` không đổi |
| 029 | INCOMPLETE | S1: tương tự 028 cho `email` | Assertion chính: GET trả `email` cũ |
| 030 | INCOMPLETE | S1; id cứng (2 và 1). Id 1 thường là tài khoản seed hoặc tài khoản probe có id khác, nên không kiểm chứng được | Dùng biến `userAId`, `userBId` lấy từ login; kiểm tra bằng `GET /users/me` của user B |

**Lớp partition chưa có test case nào:** NM-I4, AD-I4 (sai kiểu cho name và address), NM-I6, AD-I6 (SQLi trong name và address; có thể được dồn sang bước 4), FB-I4 (trường lạ, mass assignment). Prompt yêu cầu "mỗi partition có ít nhất một case" nên đây là chỗ Gemini không đạt.

**Về cách trình bày:** bảng markdown bị lệch cột do xuống dòng trong ô Request. Ở các prompt sau nên yêu cầu mỗi request nằm trên một dòng.

Lỗi chung bổ sung ở bước 3b, 4, 5:
- **S3**: FAIL_if không khớp Expected effect (Expected cấm một hành vi nhưng FAIL_if không liệt kê hành vi đó).
- **S4**: bảng độ phủ trích sai ID hoặc vỡ dòng markdown.
- **S5**: case trùng do prompt 3b và 4 chồng lấn (lỗi của người soạn prompt, không phải của Gemini).

## 2.1 Bước 3b (16 case, TC-UM-101 đến 116)

| TC | Verdict | Lý do | Xử lý |
| :--- | :---: | :--- | :--- |
| 101 | VALID | Admin cập nhật hồ sơ của chính mình; assertion giữ role admin đúng SEC-06 | Giữ nguyên; sửa hồ sơ admin seed nên khởi động lại server sau khi chạy |
| 102 | INCOMPLETE | Cho phép ép kiểu sang chuỗi, mâu thuẫn với 103 đến 105 cùng lớp NM-I4 (chính sách không nhất quán) | Thống nhất: 400 hoặc 200 giữ nguyên; ép kiểu là FAIL mức Low; Sửa |
| 103 | INCOMPLETE | S3: Expected effect cấm lưu chuỗi true nhưng FAIL_if chỉ nêu 500 | Thêm điều kiện ghi giá trị ép kiểu vào FAIL_if; Sửa |
| 104 | INCOMPLETE | S3: Expected effect cấm đổi name nhưng FAIL_if chỉ nêu 500 và lỗi parse JSON | Thêm điều kiện ghi giá trị ép kiểu vào FAIL_if; Sửa |
| 105 | INCOMPLETE | S3: Expected effect cấm lưu [object Object] nhưng FAIL_if chỉ nêu 500 | Thêm điều kiện ghi giá trị ép kiểu vào FAIL_if; Sửa |
| 106 | INCOMPLETE | Cho phép ép kiểu sang chuỗi, mâu thuẫn với 107 đến 109 cùng lớp AD-I4 | Thống nhất chính sách như 102; Sửa |
| 107 | INCOMPLETE | S3: Expected effect đòi địa chỉ giữ nguyên nhưng FAIL_if chỉ nêu 500 | Thêm điều kiện ghi giá trị ép kiểu vào FAIL_if; Sửa |
| 108 | INCOMPLETE | S3: tương tự 107 cho mảng | Thêm điều kiện ghi giá trị ép kiểu vào FAIL_if; Sửa |
| 109 | INCOMPLETE | S3: Expected effect cấm [object Object] nhưng FAIL_if chỉ nêu 500 | Thêm điều kiện ghi giá trị ép kiểu vào FAIL_if; Sửa |
| 110 | INVALID | Trùng TC-UM-015b (PH-I11 Boolean). Nguyên nhân: prompt bước 3b do người soạn có dòng 'PH-I11 phần còn thiếu nếu có' (S5) | Loại bỏ (trùng 015b) |
| 111 | INVALID | Trùng TC-UM-015c (PH-I11 Array); cùng nguyên nhân với 110 (S5) | Loại bỏ (trùng 015c) |
| 112 | INVALID | Trùng TC-UM-015d (PH-I11 Object); cùng nguyên nhân với 110 (S5) | Loại bỏ (trùng 015d) |
| 113 | VALID | Mass assignment is_admin = true kèm trường hợp lệ; FAIL_if đủ điều kiện | Giữ nguyên |
| 114 | INCOMPLETE | Yêu cầu kiểm tra DB nằm ngoài phạm vi API; trường balance không có trong schema | Kiểm tra qua GET: không có trường balance; Sửa |
| 115 | INVALID | Trùng TC-UM-209 (gửi password). Nguyên nhân: prompt bước 3b và bước 4 chồng lấn (S5) | Loại bỏ (trùng 209) |
| 116 | INVALID | Trùng TC-UM-210 (reset_token); 210 có thêm bước xác minh qua reset-password (S5) | Loại bỏ (trùng 210) |

## 2.2 Bước 4 (20 case, TC-UM-201 đến 220)

| TC | Verdict | Lý do | Xử lý |
| :--- | :---: | :--- | :--- |
| 201 | VALID | Bearer với token rỗng; Postman và Node cắt khoảng trắng cuối nên thực chất là Bearer không token | Giữ nguyên |
| 202 | VALID | JWT alg none; nêu rõ định dạng token header.payload. | Giữ nguyên |
| 203 | INCOMPLETE | Nguồn SRS SEC-02 và FR-19 không nêu token của user đã xóa; thiếu bước xác minh | Đổi nguồn thành ASSUMPTION; xác minh bằng GET /api/admin/users; Sửa |
| 204 | VALID | role viết hoa ADMIN; FAIL_if đủ | Giữ nguyên |
| 205 | VALID | Tên trường Role (hoa thường) | Giữ nguyên |
| 206 | VALID | Object lồng nhau chứa role | Giữ nguyên |
| 207 | VALID | role dạng mảng: case hay vì mảng một phần tử có thể bị ép thành admin | Giữ nguyên |
| 208 | VALID | is_admin = 1 (biến thể số của TC-UM-113) | Giữ nguyên |
| 209 | VALID | Gửi password; có bước xác minh bằng đăng nhập | Giữ nguyên |
| 210 | VALID | Gửi reset_token; có bước xác minh qua reset-password | Giữ nguyên |
| 211 | INCOMPLETE | Payload WHERE id>0 sẽ đổi toàn bộ bảng users nếu dính lỗi (phá dữ liệu, trái tinh thần Quy tắc 9 của Prompt 0) | Thay bằng WHERE id của user probe; chạy trên server mới; Sửa |
| 212 | VALID | Phép thử dấu nháy đơn trong UPDATE; vế 'đè địa chỉ toàn bộ user' của FAIL_if không khả thi với payload này | Giữ nguyên (ghi chú) |
| 213 | VALID | SQLi qua phone; kỳ vọng 400 vì validation chặn trước DB | Giữ nguyên |
| 214 | INCOMPLETE | Hàng bị cắt cụt: ký tự hai gạch đứng trong payload bị hiểu là dấu phân cột markdown nên thiếu Expected effect, FAIL_if, Nguồn, Loại (S4 về định dạng) | Hoàn thiện hàng; thêm oracle (name lưu literal hay giá trị tính toán) và ngưỡng thời gian; Sửa |
| 215 | VALID | Stored XSS SVG; ghi đúng SEC-04 thuộc UI | Giữ nguyên |
| 216 | VALID | HTML injection trong địa chỉ | Giữ nguyên |
| 217 | INVALID | Trùng TC-UM-302 (PUT không rò rỉ trường nhạy cảm). Nguyên nhân: prompt bước 4 mục e và bước 5 chồng lấn (S5) | Loại bỏ (trùng 302) |
| 218 | INVALID | Trùng TC-UM-304 (GET không rò rỉ); 304 đầy đủ hơn (S5) | Loại bỏ (trùng 304) |
| 219 | INCOMPLETE | Id cứng (id=2, id=1) và trùng ý TC-UM-030 | Gộp vào 030 (dùng biến userAId, userBId); Gộp vào 030 |
| 220 | VALID | Cô lập hai user; case đối chứng dương cho BOLA | Giữ nguyên |

## 2.3 Bước 5 (8 case, TC-UM-301 đến 308)

| TC | Verdict | Lý do | Xử lý |
| :--- | :---: | :--- | :--- |
| 301 | VALID | Kiểm tra Content-Type JSON; script đúng | Giữ nguyên |
| 302 | VALID | Schema PUT 200 và không rò rỉ trường nhạy cảm; script đúng | Giữ nguyên |
| 303 | INCOMPLETE | Gemini ghi căn cứ chắc chắn (SRS FR-01, FR-04, API Spec 1.1) cho schema GET nhưng spec không định nghĩa schema GET /api/users/me | Đổi nguồn sang ASSUMPTION; Sửa |
| 304 | INCOMPLETE | Gộp trường nhạy cảm theo spec (password, reset_token: SEC-01, SEC-07) với trường chỉ là giả định cấm (login_attempts, locked_until, salt) | Tách 304a (theo spec) và 304b (giả định, mức Low); Tách thành 304a, 304b |
| 305 | VALID | Schema lỗi 400 và không lộ SQLite | Giữ nguyên |
| 306 | VALID | Schema lỗi 401/403 và cấm trang HTML mặc định | Giữ nguyên |
| 307 | INCOMPLETE | Script chỉ kiểm tra từng response riêng lẻ, không so sánh lần 1 với lần 2 như mô tả | Lưu response lần 1 vào biến collection rồi so ở lần 2; Sửa |
| 308 | INCOMPLETE | Oracle yếu: chỉ nhìn response PUT, không GET xác minh; chồng ý với 113, 114, 208 | Thêm GET xác minh; Sửa |

Script `pm.test` của Gemini nằm trong `ai-logs/api1_step5_raw.md`, dùng lại khi viết collection.

Lỗi chung bổ sung khi audit API 2 và API 3:
- **S6**: ký tự `||` trong script hoặc payload bị markdown hiểu thành dấu phân cột, làm vỡ hoặc cắt cụt dòng (API 1: 214; API 2: 303, 304, 305; API 3: 206, 305, 306, 308).
- **S7**: payload trong body bị chèn markdown link `[url](url)` (API 3: 208, 218, 304), nếu dùng nguyên sẽ gửi chuỗi sai.
- **S8**: script Postman viết sai môi trường chạy: dùng `tv4` (chỉ draft-04, bỏ qua `const`), so sánh id số với biến môi trường dạng chuỗi, gắn assertion của GET vào response POST, chèn `{{biến}}` vào trong script (API 2: 302, 306, 308; API 3: 303, 304, 308).

## 2.4 API 2 — `PUT /api/orders/:id/cancel` (56 case)

**Bước 3 (26 case, TC-OC-001 đến 026)**

| TC | Verdict | Lý do | Xử lý |
| :--- | :---: | :--- | :--- |
| 001 | VALID | State ST-01: user hủy đơn pending; oracle GET status = canceled | Giữ nguyên |
| 002 | INCOMPLETE | Xác minh bằng token admin: spec không nói admin được GET đơn của người khác; ASSUMPTION 02 (admin dùng được endpoint này) chưa có cách xử lý nếu bị 403 | GET bằng token chủ đơn; 403 ghi nhận là lệch đặc tả; Sửa |
| 003 | VALID | State ST-03 + BD-V2; cần header Content-Type khi gửi body {} | Giữ nguyên (thêm Content-Type khi dựng collection) |
| 004 | INCOMPLETE | Như TC-OC-002: xác minh bằng token admin, ASSUMPTION 02 | GET bằng token chủ đơn; Sửa |
| 005 | VALID | ST-05: user hủy đơn shipping, đúng FR-10 và FR-20; GET giữ shipping | Giữ nguyên |
| 006 | VALID | Exploratory theo ASSUMPTION 01 (FR-10 mâu thuẫn sơ đồ); tập chấp nhận hai nhánh, FAIL_if đủ | Giữ nguyên |
| 007 | INCOMPLETE | S1: tập chấp nhận 400 hoặc 422 hẹp hơn TC-OC-009 (400, 409, 422); thiếu 403 và 409 | Tập chấp nhận 400, 403, 409 hoặc 422; Sửa |
| 008 | INCOMPLETE | Như TC-OC-007 | Tập chấp nhận 400, 403, 409 hoặc 422; Sửa |
| 009 | VALID | ST-09 + SEQ-01 (hủy hai lần); ASSUMPTION 07 nêu rõ | Giữ nguyên |
| 010 | VALID | ST-10: admin hủy đơn đã hủy | Giữ nguyên |
| 011 | VALID | SEQ-05 (1-switch); gọi endpoint admin 6.2 chỉ như bước thao tác, không đánh giá API đó | Giữ nguyên |
| 012 | VALID | IDOR (ID-I4); đổi tên biến user2_token thành user_b_token cho thống nhất | Giữ nguyên (đổi tên biến) |
| 013 | INCOMPLETE | Id cứng 999999 có thể trùng đơn thật | Dùng {{nonexistent_order_id}} = id lớn nhất + 100000; Sửa |
| 014 | INCOMPLETE | Expected effect (không có bản ghi nào bị cập nhật) không có cách xác minh, vi phạm quy tắc xác minh bằng GET | GET /api/orders/my-orders trước và sau: danh sách và status mọi đơn không đổi; Sửa |
| 015 | INCOMPLETE | Expected effect (không có bản ghi nào bị cập nhật) không có cách xác minh, vi phạm quy tắc xác minh bằng GET | GET /api/orders/my-orders trước và sau: danh sách và status mọi đơn không đổi; Sửa |
| 016 | INCOMPLETE | Expected effect (không có bản ghi nào bị cập nhật) không có cách xác minh, vi phạm quy tắc xác minh bằng GET | GET /api/orders/my-orders trước và sau: danh sách và status mọi đơn không đổi; Sửa |
| 017 | INCOMPLETE | Expected effect (không có bản ghi nào bị cập nhật) không có cách xác minh, vi phạm quy tắc xác minh bằng GET | GET /api/orders/my-orders trước và sau: danh sách và status mọi đơn không đổi; Sửa |
| 018 | INCOMPLETE | Expected effect (không có bản ghi nào bị cập nhật) không có cách xác minh, vi phạm quy tắc xác minh bằng GET | GET /api/orders/my-orders trước và sau: danh sách và status mọi đơn không đổi; Sửa |
| 019 | INCOMPLETE | Expected effect (không có bản ghi nào bị cập nhật) không có cách xác minh, vi phạm quy tắc xác minh bằng GET | GET /api/orders/my-orders trước và sau: danh sách và status mọi đơn không đổi; Sửa |
| 020 | INCOMPLETE | Expected effect (không có bản ghi nào bị cập nhật) không có cách xác minh, vi phạm quy tắc xác minh bằng GET | GET /api/orders/my-orders trước và sau: danh sách và status mọi đơn không đổi; Sửa |
| 021 | INCOMPLETE | S1: chỉ nhận 401, các case xác thực khác nhận 401 hoặc 403 | Tập chấp nhận 401 hoặc 403 như các case xác thực khác; Sửa |
| 022 | INCOMPLETE | S1: chỉ nhận 401; lớp AU-I2 nêu hai biến thể (token thô, Basic) nhưng chỉ có token thô | Tập chấp nhận 401 hoặc 403 như các case xác thực khác; Sửa |
| 023 | VALID | AU-I3 token rác; tập 401 hoặc 403 hợp lý | Giữ nguyên |
| 024 | INCOMPLETE | S1 (chỉ 401). Token hết hạn chưa có cách sinh chạy được: phải ký bằng secret thật của SUT, ký secret khác chỉ là sai chữ ký (trùng AU-I3) | Pre-request script ký JWT bằng secret của SUT, exp quá khứ; tập 401 hoặc 403; Sửa |
| 025 | INCOMPLETE | S1: chỉ nhận 200/204, không cho phép 400 khi server từ chối trường lạ | Tập chấp nhận 200, 204 hoặc 400; nếu 200/204 thì status phải là canceled; Sửa |
| 026 | INCOMPLETE | Như TC-OC-025 | Tập chấp nhận 200, 204 hoặc 400; GET kiểm tra user_id không đổi; Sửa |

**Bước 4 (22 case, TC-OC-201 đến 222)**

| TC | Verdict | Lý do | Xử lý |
| :--- | :---: | :--- | :--- |
| 201 | INVALID | Trùng TC-OC-012 (cùng request, cùng oracle). Prompt bước 3 và bước 4 chồng lấn (S5, lỗi của người soạn prompt) | Loại bỏ (trùng) |
| 202 | VALID | IDOR trên đơn confirmed, lớp mới so với bước 3 | Giữ nguyên |
| 203 | VALID | IDOR trên đơn shipping; mức rủi ro Trung bình thấp hơn 201 dù cùng loại lỗ hổng | Giữ nguyên (đổi Risk thành High) |
| 204 | VALID | IDOR trên đơn delivered; mức rủi ro nên là Cao | Giữ nguyên (đổi Risk thành High) |
| 205 | VALID | IDOR trên đơn canceled; mức rủi ro nên là Cao | Giữ nguyên (đổi Risk thành High) |
| 206 | INCOMPLETE | target_id = my_order_id + 1 không đảm bảo thuộc user khác (có thể là đơn của chính user A hoặc không tồn tại) | User B tạo đơn ngay sau đơn của user A, target = id đơn user B; Sửa |
| 207 | INCOMPLETE | S1: chỉ nhận 401; token alg none chưa có script sinh | Tập 401 hoặc 403; pre-request script ghép base64url header.payload.; Sửa |
| 208 | INCOMPLETE | S1: chỉ nhận 401; GET xác minh bằng token admin chưa chắc được phép | Tập 401 hoặc 403; xác minh bằng GET /api/admin/orders; Sửa |
| 209 | INVALID | Trùng TC-OC-021 (thiếu header Authorization) | Loại bỏ (trùng) |
| 210 | INCOMPLETE | S1: chỉ nhận 401; biến thể prefix Token thuộc lớp AU-I2 (cùng lớp TC-OC-022) | Tập chấp nhận 401 hoặc 403 như các case xác thực khác; Sửa |
| 211 | INVALID | Trùng TC-OC-024 (token hết hạn) | Loại bỏ (trùng) |
| 212 | INVALID | Trùng TC-OC-002 (admin hủy đơn pending) | Loại bỏ (trùng) |
| 213 | VALID | Leo thang: user dùng endpoint admin để ép trạng thái; oracle GET giữ shipping | Giữ nguyên |
| 214 | INVALID | Trùng TC-OC-025 (body status delivered) | Loại bỏ (trùng) |
| 215 | INVALID | Trùng TC-OC-026 (body user_id) | Loại bỏ (trùng) |
| 216 | INCOMPLETE | FAIL_if nêu cập nhật hàng loạt nhưng effect chỉ GET một đơn | Thêm GET my-orders: mọi đơn khác giữ nguyên status; Sửa |
| 217 | INCOMPLETE | Nguồn SRS SEC-05 sai (path traversal không thuộc truy vấn SQL); effect chỉ nói không rò rỉ, không kiểm chứng được | Nguồn ASSUMPTION; thêm GET my-orders trước/sau; Sửa |
| 218 | VALID | Đổi method GET; 404 hoặc 405 | Giữ nguyên |
| 219 | VALID | Đổi method POST | Giữ nguyên |
| 220 | VALID | Đổi method DELETE; xác minh đơn không bị xóa | Giữ nguyên |
| 221 | INCOMPLETE | Postman không gửi song song được; tập status trộn hai request; FAIL_if bỏ sót trường hợp trạng thái cuối khác canceled | Script pm.sendRequest hai lần đồng thời; mỗi response thuộc 200, 204, 400, 409, 422; trạng thái cuối canceled; Sửa |
| 222 | INCOMPLETE | Chỉ gửi một request nhưng mục tiêu là so sánh hai phản hồi; không có FAIL_if nêu sự khác biệt; nguồn FR-02 không liên quan; id cứng | Gửi hai request (id không tồn tại, id đơn user B), so status và message; khác nhau = Low (ASSUMPTION); Sửa |

**Bước 5 (8 case, TC-OC-301 đến 308)**

| TC | Verdict | Lý do | Xử lý |
| :--- | :---: | :--- | :--- |
| 301 | VALID | Content-Type JSON khi hủy thành công; script chỉ kiểm khi 200 | Giữ nguyên |
| 302 | INCOMPLETE | Schema ASSUMPTION 08 bắt buộc id và status trong body PUT dù spec không nêu; tv4 chỉ hỗ trợ draft-04 nên từ khóa const bị bỏ qua, kiểm tra status không có tác dụng | Tách: message bắt buộc, id/status là assertion giả định riêng; Sửa |
| 303 | INCOMPLETE | Dòng bị vỡ do ký tự // trong script (mất Nguồn, Loại); status 400 hoặc 403 nhưng assertion không kiểm mã | Khôi phục //, thêm kiểm mã; Sửa |
| 304 | INCOMPLETE | Dòng bị vỡ do ký tự //; S1: chỉ 401 | Tập 401 hoặc 403; khôi phục script; Sửa |
| 305 | INCOMPLETE | Dòng bị vỡ do ký tự //; id cứng 999999 | Dùng {{nonexistent_order_id}}; khôi phục script; Sửa |
| 306 | INCOMPLETE | const bị tv4 bỏ qua (status không được kiểm); phụ thuộc kết quả TC-OC-302 (thứ tự chạy) | Assertion eql canceled; tự tạo và hủy đơn riêng; Sửa |
| 307 | INCOMPLETE | Nguồn SEC-04 (thuộc UI) và FR-02 không đúng; request trùng TC-OC-019; từ khóa password không liên quan | Nguồn SEC-05 + ASSUMPTION; regex bắt stack trace; Sửa |
| 308 | INCOMPLETE | So sánh o.id === biến môi trường lệch kiểu (số so với chuỗi) nên luôn fail; chưa đánh dấu ASSUMPTION cho dạng response là mảng | Ép Number() hai vế; ghi ASSUMPTION; Sửa |

## 2.5 API 3 — `POST /api/products` (83 case)

**Bước 3 (55 case, TC-PC-001 đến 055)**

| TC | Verdict | Lý do | Xử lý |
| :--- | :---: | :--- | :--- |
| 001 | VALID | AU-I1: token user thường; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 002 | VALID | AU-I2: thiếu Authorization; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 003 | VALID | AU-I3: thiếu Bearer; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 004 | VALID | AU-I4: token rác; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 005 | INCOMPLETE | Token hết hạn chưa có cách sinh chạy được: phải ký bằng secret thật của SUT, ký secret khác chỉ là sai chữ ký (trùng AU-I4) | Pre-request script ký JWT bằng secret SUT, exp quá khứ; Sửa |
| 006 | INCOMPLETE | S1: chỉ nhận 201/200, không cho phép 400 khi server từ chối trường lạ | Tập chấp nhận 201, 200 hoặc 400; Sửa |
| 007 | VALID | BD-I1: body rỗng; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 008 | VALID | BD-I2: JSON sai cú pháp; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 009 | VALID | BD-I3: mảng; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 010 | VALID | BD-I4: raw string; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 011 | VALID | Happy path gộp lớp hợp lệ; GET id + đếm +1; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 012 | VALID | NM-V2 biên dưới; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 013 | VALID | NM-V3 biên trên 255 (SRS FR-15); oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 014 | VALID | NM-V4 Unicode; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 015 | VALID | NM-V5 HTML thuần; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 016 | INCOMPLETE | Lỗi chép: effect đòi chuỗi kết thúc bằng dấu nháy thừa ('1'='1'), sẽ báo fail oan | Sửa effect: name đúng bằng payload gửi; Sửa |
| 017 | VALID | NM-I1 biên 256; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 018 | VALID | NM-I2 rỗng; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 019 | VALID | NM-I3 chỉ khoảng trắng (ASSUMPTION); oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 020 | VALID | NM-I4 thiếu name; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 021 | VALID | NM-I5 null; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 022 | INCOMPLETE | NM-I6 gồm number, boolean, array, object nhưng chỉ có number (S2); ma trận độ phủ vẫn ghi Đã phủ | Giữ case, thêm các kiểu còn thiếu (case b, c, d); Giữ + thêm case |
| 023 | VALID | PR-V2 biên dưới; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 024 | VALID | PR-V3 thập phân; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 025 | VALID | PR-V4 số lớn; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 026 | VALID | PR-I1 bằng 0; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 027 | VALID | PR-I2 âm; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 028 | VALID | PR-I3 chuỗi số; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 029 | VALID | PR-I4 chuỗi chữ; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 030 | VALID | PR-I5 null; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 031 | VALID | PR-I6 thiếu price; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 032 | INCOMPLETE | PR-I7 gồm boolean, array, object nhưng chỉ có boolean; ma trận độ phủ vẫn ghi Đã phủ | Giữ case, thêm các kiểu còn thiếu (case b, c, d); Giữ + thêm case |
| 033 | VALID | DS-V2 rỗng; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 034 | VALID | DS-V3 thiếu; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 035 | VALID | DS-V4 null; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 036 | VALID | DS-V5 Unicode; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 037 | VALID | DS-V6 rất dài (exploratory); oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 038 | INCOMPLETE | DS-I1 gồm number, boolean, array, object nhưng chỉ có number; ma trận độ phủ vẫn ghi Đã phủ | Giữ case, thêm các kiểu còn thiếu (case b, c, d); Giữ + thêm case |
| 039 | VALID | IM-V2 rỗng; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 040 | VALID | IM-V3 thiếu; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 041 | VALID | IM-V4 null; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 042 | VALID | IM-I1 URL sai định dạng; tập chấp nhận rộng vì spec không nêu; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 043 | VALID | IM-I2 scheme javascript; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 044 | VALID | IM-I3 URL 2000 ký tự; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 045 | INCOMPLETE | IM-I4 gồm number, boolean, array, object nhưng chỉ có number; ma trận độ phủ vẫn ghi Đã phủ | Giữ case, thêm các kiểu còn thiếu (case b, c, d); Giữ + thêm case |
| 046 | INCOMPLETE | Id cứng 999999 có thể trùng danh mục thật | Dùng {{nonexistent_cat_id}} = id lớn nhất + 1000; Sửa |
| 047 | VALID | CT-I2 bằng 0; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 048 | VALID | CT-I3 âm; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 049 | VALID | CT-I4 thập phân; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 050 | VALID | CT-I5 chuỗi số; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 051 | VALID | CT-I6 chuỗi chữ; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 052 | VALID | CT-I7 null; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 053 | VALID | CT-I8 thiếu category_id; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |
| 054 | INCOMPLETE | CT-I9 gồm boolean, array, object nhưng chỉ có boolean; ma trận độ phủ vẫn ghi Đã phủ | Giữ case, thêm các kiểu còn thiếu (case b, c, d); Giữ + thêm case |
| 055 | VALID | Trùng lặp dữ liệu (hai request trong một case); ASSUMPTION nêu rõ hai nhánh; oracle đếm số sản phẩm và GET theo id | Giữ nguyên |

**Bước 4 (20 case, TC-PC-201 đến 220)**

| TC | Verdict | Lý do | Xử lý |
| :--- | :---: | :--- | :--- |
| 201 | INVALID | Trùng TC-PC-002 (thiếu Authorization). Prompt bước 3 và bước 4 chồng lấn (S5) | Loại bỏ (trùng) |
| 202 | INVALID | Trùng TC-PC-001 (token user thường) | Loại bỏ (trùng) |
| 203 | VALID | Token chữ ký giả mạo, mô tả cấu trúc đủ; tập 401 hoặc 403 | Giữ nguyên |
| 204 | INCOMPLETE | Token hết hạn chưa có cách sinh chạy được (như TC-PC-005); trùng ý TC-PC-005 | Gộp ý vào TC-PC-005 hoặc dùng cùng script sinh token; Sửa |
| 205 | VALID | JWT alg none; tập 401 hoặc 403 | Giữ nguyên |
| 206 | INCOMPLETE | Dòng bị cắt cụt vì ký tự // thành dấu phân cột (mất effect, FAIL_if, Nguồn, Loại) | Claude hoàn thiện: effect so name với payload, FAIL_if name = SP Sec SQLI_NAME hoặc 500; Sửa |
| 207 | VALID | SQLi description phá câu INSERT; exploratory, FAIL_if đủ | Giữ nguyên |
| 208 | INCOMPLETE | Payload bị chèn markdown link ([url](url)) khiến body gửi đi sai | Khôi phục URL thuần trong body; Sửa |
| 209 | VALID | SQLi category_id dạng chuỗi; khác TC-PC-051 ở payload | Giữ nguyên |
| 210 | VALID | Stored XSS name (script), phần hiển thị thuộc UI theo SEC-04 | Giữ nguyên |
| 211 | VALID | Stored XSS description (onerror) | Giữ nguyên |
| 212 | INVALID | Trùng TC-PC-043 (imageUrl javascript:, cùng lớp IM-I2, cùng oracle) | Loại bỏ (trùng) |
| 213 | INVALID | Trùng TC-PC-006 (trường id thừa); chỉ khác giá trị id | Loại bỏ (trùng) |
| 214 | VALID | Mass assignment created_at; ASSUMPTION ghi rõ | Giữ nguyên |
| 215 | VALID | Mass assignment role, is_admin trong body sản phẩm | Giữ nguyên |
| 216 | INVALID | Trùng TC-PC-026 (price bằng 0) | Loại bỏ (trùng) |
| 217 | INCOMPLETE | Giữ làm đại diện thứ hai của PR-I2 (-50000); prompt yêu cầu ảnh hưởng đến giỏ hàng nhưng case chỉ kiểm số lượng sản phẩm | Nếu SUT nhận giá âm thì thêm bước thêm vào giỏ và checkout; Sửa |
| 218 | INCOMPLETE | Payload bị chèn markdown link; tiêu đề SSRF nhưng chỉ kiểm tra chuỗi được lưu, không có cách xác minh server không fetch URL | Khôi phục URL thuần; đổi tên thành lưu URL nội bộ dạng chuỗi (không gọi là SSRF); Sửa |
| 219 | VALID | Đại diện file:// của IM-I2 | Giữ nguyên |
| 220 | VALID | Payload 1 MB; có 413 trong tập chấp nhận | Giữ nguyên |

**Bước 5 (8 case, TC-PC-301 đến 308)**

| TC | Verdict | Lý do | Xử lý |
| :--- | :---: | :--- | :--- |
| 301 | VALID | Content-Type JSON khi tạo thành công | Giữ nguyên |
| 302 | VALID | id là integer dương; phụ thuộc ASSUMPTION response POST có id | Giữ nguyên |
| 303 | INCOMPLETE | Mô tả là GET /api/products/:id nhưng script dùng pm.response của POST (không có price); phải đặt ở request GET | Script ở request GET, id lưu từ POST; Sửa |
| 304 | INCOMPLETE | Payload bị chèn markdown link; script chứa {{valid_cat_id}} (Postman không thay biến trong script, gây lỗi cú pháp); script chạy trên response POST | URL thuần; dùng pm.environment.get; script ở request GET; Sửa |
| 305 | INCOMPLETE | Dòng bị vỡ do ký tự // (mất Nguồn, Loại); category_id cứng 1 | Dùng {{valid_cat_id}}; khôi phục script; Sửa |
| 306 | INCOMPLETE | Dòng bị vỡ do ký tự //; category_id cứng 1 | Dùng {{valid_cat_id}}; khôi phục script; Sửa |
| 307 | INCOMPLETE | Điều kiện not.include('at ') sai dương tính (chuỗi at có trong từ format, chat...) | Regex bắt dòng stack trace thay cho at ; Sửa |
| 308 | INCOMPLETE | Dòng bị cắt cụt giữa script (//); script chạy trên response POST thay vì GET | Khôi phục; script ở request GET; Sửa |


---

# Đính kèm 3 — Phần Extend (5 test case do SV bổ sung)

## 3.1 Vì sao AI thường bỏ sót các case này 

Gemini bỏ sót nhóm case này vì ba lý do. Thứ nhất, prompt bước 2 và 3 yêu cầu lập partition "theo từng tham số", nên mô hình chỉ khai thác tham số trong body và header Authorization. Tầng HTTP (Content-Type, method), hành vi giữa nhiều request (idempotency) và cấu trúc câu lệnh SQL nằm ngoài khung câu hỏi. Thứ hai, mô hình sinh test từ văn bản đặc tả, trong khi spec không nhắc Content-Type, scheme Authorization hay tính idempotent. Những điểm này đến từ RFC 9110 và cách Express hoạt động, nên không có "mồi" để suy ra. Thứ ba, do đặc điểm API: `PUT /api/users/me` có ít tham số nên mô hình dùng hết số case vào biên dữ liệu của phone, name, address; payload SQLi nó chọn là kiểu SELECT (`' OR '1'='1`), không hợp với câu UPDATE, và mô hình không thấy mã nguồn để suy ra cấu trúc câu lệnh

## 3.2 Bảng 15 test case Extend (5 case mỗi API) và kết quả thực thi

| STT | API | Mã TC | Nhóm (Group) | Tiêu đề kiểm thử | Method & Path | Expected Status | Actual Status | Kết quả | Bug ID |
| :-: | :-: | :--- | :--- | :--- | :--- | :--- | :--- | :-: | :--- |
| 1 | API 1 | TC-UM-036 | EX-HTTP | Content-Type text/plain thay vì JSON | `PUT /api/users/me` | 400 or 415 | 500 | FAIL | BUG-UM-06 |
| 2 | API 1 | TC-UM-037 | EX-METHOD | Gọi POST thay vì PUT | `POST /api/users/me` | 404 or 405 | 404 hoặc 405 | PASS | — |
| 3 | API 1 | TC-UM-038 | EX-AUTH-SCHEME | Scheme viết thường: bearer | `PUT /api/users/me` | 200 | 200 | PASS | — |
| 4 | API 1 | TC-UM-039 | EX-IDEMPOTENT | Gửi 2 lần liên tiếp cùng request (idempotency) | `PUT /api/users/me` | 200 (cả 2 lần) | 200 | FAIL | BUG-UM-03 |
| 5 | API 1 | TC-UM-040 | EX-SQLI-UPDATE | SQLi chèn cột role vào câu UPDATE | `PUT /api/users/me` | 200 or 400 | 200 hoặc 400 | PASS | — |
| 6 | API 2 | TC-OC-031 | EX-CT | Content-Type text/plain thay vì application/json | `PUT /api/orders/{{order_id_pending}}/cancel` | 200 or 400 or 415 | 200, 400 hoặc 415 | PASS | — |
| 7 | API 2 | TC-OC-033 | EX-IDOR-ALIAS | User A hủy đơn pending của user B bằng id đệm số 0 phía trước | `PUT /api/orders/0{{order_b_pending}}/cancel` | 400 or 403 or 404 | 400, 403 hoặc 404 | PASS | — |
| 8 | API 2 | TC-OC-034 | EX-SIDEEFFECT | Hủy đơn A1, các đơn khác không bị ảnh hưởng | `PUT /api/orders/{{order_a1_pending}}/cancel` | 200 or 204 | 200 hoặc 204 | PASS | — |
| 9 | API 2 | TC-OC-035 | EX-AUTH-SCHEME | Scheme Authorization viết thường (bearer) | `PUT /api/orders/{{order_id_pending}}/cancel` | 200 or 204 or 401 or 403 | 200, 204, 401 hoặc 403 | PASS | — |
| 10 | API 2 | TC-OC-036 | EX-RACE-STATE | Race: user hủy và admin chuyển shipping đồng thời trên đơn confirmed | `PUT /api/orders/:id/cancel` và `PUT /api/admin/orders/:id/status` | Một bên 2xx, bên còn lại 4xx | 2xx cả hai (16/20 lượt) | FAIL | BUG-OC-06 |
| 11 | API 3 | TC-PC-056 | HTTP-01 | Sai Content-Type (text/plain) / body không phải JSON | `POST /api/products` | 400 or 415 | 500 | FAIL | BUG-PC-05 |
| 12 | API 3 | TC-PC-057 | HTTP-02 | Sai HTTP Method trên endpoint /api/products | `PATCH /api/products` | 404 or 405 | 404 hoặc 405 | PASS | — |
| 13 | API 3 | TC-PC-058 | AU-EX1 | Token hợp lệ với định dạng header khác (chữ thường bearer) | `POST /api/products` | 200 or 201 or 401 or 403 | 200 hoặc 201 | PASS | — |
| 14 | API 3 | TC-PC-059 | IDEM-02 | Tạo sản phẩm trùng tên với sản phẩm gốc (không ghi đè sản phẩm cũ) | `POST /api/products` | 201 or 200 or 400 or 409 | 200 hoặc 201 | PASS | — |
| 15 | API 3 | TC-PC-060 | PERF-01 | Thời gian phản hồi tạo sản phẩm nằm trong ngưỡng cho phép (< baseline + 2000 ms) | `POST /api/products` | 200 or 201 or 400 or 422 | 200 hoặc 201 | PASS | — |

Trong 15 case Extend có 4 case FAIL (TC-UM-036, TC-UM-039, TC-OC-036, TC-PC-056), tương ứng BUG-UM-06, BUG-UM-03, BUG-OC-06, BUG-PC-05. 11 case còn lại PASS.
