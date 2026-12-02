# Task 3: Đề xuất mô hình Continuous Performance Testing

## 1. Mục tiêu

Theo dõi từng commit của SUT, quyết định **có cần chạy performance test hay không**, chạy ở **mức nào**, và **cảnh báo khi p95 bị hồi quy**, mà không biến CI thành nút thắt (chậm, tốn tiền, báo động giả).

## 2. Flowchart

```mermaid
flowchart TD
  A([Push hoặc Pull Request]) --> B{Thay đổi có chạm mã backend,<br/>schema DB, package.json<br/>hoặc kịch bản perf?}
  B -- Không: chỉ tài liệu, giao diện --> C[Bỏ qua perf test<br/>ghi lại quyết định vào log]
  B -- Có --> D[Runner riêng, cố định cấu hình<br/>restart server, seed dữ liệu]
  D --> E[Smoke perf: 60 s, 20 VU]
  E --> F{Lỗi > 0,5% hoặc<br/>assertion chức năng hỏng?}
  F -- Có --> X[[Fail check, comment lên PR]]
  F -- Không --> G{Nhánh đích là main<br/>hoặc chạy đêm?}
  G -- Chỉ PR --> H[So p95 từng endpoint<br/>với baseline]
  G -- main / đêm --> I[Load 5 phút + Spike]
  I --> H
  H --> J{p95 > baseline x 1,2<br/>VÀ chênh > 10 ms?}
  J -- Không --> K[[Pass; nếu ở main thì cập nhật baseline]]
  J -- Có --> L[Chạy lại 1 lần]
  L --> M{Vẫn vượt ngưỡng?}
  M -- Không --> N[Đánh dấu flaky, ghi log] --> K
  M -- Có --> O[[Flag hồi quy p95: fail check,<br/>comment, mở Issue]]
  W([Hằng tuần]) --> P[Stress + Endurance 14 phút]
  P --> Q[Cập nhật trần RPS, RAM,<br/>và ngưỡng baseline]
```

## 3. Quyết định "có chạy hay không"

Chạy perf test khi commit hoặc PR chạm vào các đường dẫn ảnh hưởng hiệu năng: mã backend (route, truy vấn DB), schema DB, `package.json` (đổi phiên bản thư viện), và chính các kịch bản perf. Bỏ qua khi chỉ đổi tài liệu hoặc nội dung giao diện, và **ghi lại quyết định bỏ qua** để kiểm tra được sau này. Có thể cấu hình bằng bộ lọc đường dẫn (`paths`) của GitHub Actions.

## 4. Ba tầng chạy

| Tầng | Khi nào | Nội dung | Thời gian | Mục đích |
| :-- | :-- | :-- | :-- | :-- |
| 1 | Mỗi PR có thay đổi liên quan | Smoke perf: 20 VU trong 60 s | ~2 phút (gồm khởi động) | Bắt lỗi chức năng và hồi quy lớn |
| 2 | Merge vào `main` hoặc chạy đêm | Load 5 phút, Spike | ~12 phút | So với baseline, cập nhật baseline |
| 3 | Hằng tuần | Stress và Endurance 14 phút | ~25 phút | Đo lại trần RPS, RAM, hiệu chỉnh ngưỡng |

## 5. Phát hiện hồi quy p95: ngưỡng và lý do

**Quy tắc đề xuất**: coi là hồi quy khi p95 của một endpoint vượt `baseline × 1,2` **và** chênh lệch tuyệt đối lớn hơn 10 ms. Nếu vi phạm thì **chạy lại một lần** trước khi báo.

Vì sao cần cả hai điều kiện, dựa trên dữ liệu thật:
- **Độ phân giải của JMeter là 1 ms.** Ở tải nhẹ, p95 chỉ vài ms (Load 100 VU: p95 = 12 ms toàn hệ thống, đa số endpoint ~2-10 ms). Một thay đổi 20% ở mức 2 ms là 0,4 ms, nhỏ hơn độ phân giải và chắc chắn là nhiễu. Điều kiện chênh tuyệt đối 10 ms loại bỏ các báo động như vậy.
- **Nhiễu tự nhiên ở tải ổn định.** Trong Endurance, cùng một mức tải 600 VU, p95 của các khoảng 30 s dao động 118-146 ms quanh trung bình 134 ms (khoảng ±10%). Ngưỡng 20% nằm trên mức nhiễu này.
- **Nhiễu từ môi trường.** Việc mở Firefox trong lúc chạy làm throughput giảm ~40% và p95 vọt lên 974 ms trong một khoảng 30 s, dù server không đổi và không có lỗi. Vì vậy cần runner riêng và quy tắc chạy lại.
- **Baseline là trung vị của N lần chạy gần nhất trên `main`** (ví dụ N = 10), không phải một lần duy nhất, để một lần chạy xấu không kéo lệch chuẩn.

Các cổng khác: tỷ lệ lỗi > 0,5% hoặc assertion chức năng hỏng thì fail ngay; throughput ổn định giảm > 10% so với baseline thì cảnh báo; loại 30 s đầu (khởi động) khỏi số liệu.

Ví dụ giá trị baseline từ HW05 (chỉ để minh họa, cần đo lại trên runner CI): Load 100 VU p95 = 12 ms; Endurance 600 VU p95 = 134 ms, throughput ổn định ~3.395 req/s.

## 6. Phần "Disrupt" (G9.6): AI làm trợ lý phân loại, không làm người phán xử

Khi phát hiện hồi quy, một AI có thể đọc diff của commit và bảng p95 trước/sau để **gợi ý nguyên nhân khả dĩ** trong comment trên PR. Đây là phần mới so với CI truyền thống. Có hai ràng buộc rút từ kinh nghiệm HW05:
- AI chỉ **gợi ý**, không tự quyết định pass/fail. Trong bài này, AI từng đọc sai số liệu (script bỏ sót lỗi, đoán nguyên nhân khi mới có một phần dữ liệu), nên kết luận của nó phải được kiểm chứng bằng log thô.
- Cổng pass/fail dùng quy tắc xác định ở mục 5, không dùng ý kiến của AI.

## 7. Đánh đổi (trade-offs)

| Khía cạnh | Lợi ích | Chi phí hoặc rủi ro | Cách giảm |
| :-- | :-- | :-- | :-- |
| **Chi phí** | Bắt hồi quy sớm, rẻ hơn sửa sau khi lên production | Tầng 2, 3 tốn phút CI và runner riêng; JMeter và server chạy chung máy nên số liệu phụ thuộc cấu hình | Chỉ chạy khi có thay đổi liên quan; PR chỉ chạy tầng 1; tầng 3 chạy hằng tuần |
| **Báo động giả** | Chạy lại một lần và ngưỡng kép giảm báo động | Ngưỡng quá chặt thì CI luôn đỏ, nhóm sẽ bỏ qua cảnh báo; quá lỏng thì bỏ sót hồi quy nhỏ | Hiệu chỉnh ngưỡng bằng dữ liệu tầng 3 hằng tuần; theo dõi tỷ lệ "flaky" |
| **Bỏ sót** | Tầng 1 nhanh nên tác giả nhận phản hồi sớm | Smoke 20 VU không thấy lỗi chỉ xuất hiện ở tải cao (ví dụ lỗi `Connection refused` chỉ thấy khi 1.550 VU đột biến) | Giữ Spike và Stress ở tầng 2, 3 |
| **Độ tin cậy số liệu** | Baseline rolling theo trung vị chống lệch | Môi trường thay đổi (nâng cấp runner) làm baseline mất ý nghĩa | Ghi cấu hình runner cùng baseline; đo lại baseline khi đổi cấu hình |
| **Công sức duy trì** | Kịch bản dùng lại được (xem Agent Skill) | Dữ liệu seed và kịch bản phải cập nhật theo API | Dùng chung một bộ plan tham số hóa |

## 8. Giới hạn

- Môi trường đo (một máy, JMeter chung với server) khác runner CI; số liệu HW05 chỉ dùng để chọn bậc độ lớn của ngưỡng.
