# Báo cáo CI/CD — chạy test API bằng Newman trên GitHub Actions

## 1. Mục tiêu

Mỗi lần đẩy code lên repository, GitHub tự khởi động hệ thống EShop (SUT), chạy bộ test API của HW06 bằng Newman và báo kết quả xanh (đạt) hoặc đỏ (có case lỗi). Nhờ vậy thay đổi nào làm hỏng một hành vi đang đúng sẽ bị phát hiện ngay.

- Repository: `https://github.com/faker26052005-lgtm/SUT-EShop/tree/KIEN-HW06`
- Công cụ: GitHub Actions (CI), Newman (chạy Postman collection bằng dòng lệnh)

## 2. Cấu hình pipeline

File cấu hình: `.github/workflows/api-tests.yml`

| Mục | Giá trị |
| :--- | :--- |
| Khi nào chạy | `push` lên nhánh `main`, `pull_request`, hoặc bấm chạy tay (`workflow_dispatch`) |
| Máy chạy | `ubuntu-latest`, Node.js 20 |
| Chiến lược | Ma trận 3 job song song (API1, API2, API3). Mỗi job có một SUT và cơ sở dữ liệu mới, vì có case sửa hồ sơ admin hoặc làm sập server |
| Kết quả | Mỗi job lưu báo cáo JUnit (`.xml`), báo cáo HTML (`.html`) và log của SUT làm artifact |

Các bước trong mỗi job:

| Bước | Việc làm |
| :-: | :--- |
| 1 | `actions/checkout`: lấy mã nguồn |
| 2 | `actions/setup-node`: cài Node.js 20 |
| 3 | `npm install` trong thư mục backend của SUT |
| 4 | Khởi động SUT nền (`npm start`), dùng `wait-on` chờ `http://localhost:3000/api/products` sẵn sàng |
| 5 | Cài `newman` và `newman-reporter-htmlextra` |
| 6 | `scripts/filter_collection.py`: tạo bản collection loại bỏ các case đã biết fail do lỗi của SUT (danh sách ở `ci/known_bug_cases.txt`) |
| 7 | `newman run` với environment `postman/HW06_local.postman_environment.json`, xuất báo cáo |
| 8 | Tải báo cáo và `sut.log` lên artifact (chạy cả khi test lỗi) |

Newman thoát với mã khác 0 khi có bất kỳ assertion nào fail, nên job chuyển đỏ.

### Vì sao phải loại các case lỗi đã biết

SUT có 19 bug (xem `BUG_LIST.md`), tương ứng 109 trên tổng số 238 case fail trong lần kiểm thử HW06. Nếu chạy tất cả, pipeline luôn đỏ và không còn phân biệt được "lỗi cũ đã biết" với "lỗi mới vừa gây ra". Vì vậy pipeline chạy **bộ hồi quy gồm 129 case đang đạt** (API 1: 44, API 2: 43, API 3: 42). Các case thuộc lỗi đã biết nằm trong `ci/known_bug_cases.txt`. Khi một bug được sửa, xóa dòng tương ứng để case đó quay lại bộ hồi quy.

## 3. Run 1 — tất cả case đạt (pipeline xanh)

- Commit: `2635441` — https://github.com/faker26052005-lgtm/SUT-EShop/commit/2635441951e3fe331da708b527f1170261fc1bd7
- Nội dung commit: thêm pipeline và danh sách case loại trừ.
- Link lần chạy: https://github.com/faker26052005-lgtm/SUT-EShop/actions/runs/48237064903
- Kết quả mong đợi: cả 3 job thành công, 129 case đạt, 0 lỗi.

![Run 1 - tổng quan 3 job xanh](images/run1-overview.png)

![Run 1 - kết quả Newman trong log](images/run1-newman-log.png)

| Job | Số case chạy | Case đạt | Case fail |
| :--- | :-: | :-: | :-: |
| API1 | 44 | 44 | 0 |
| API2 | 43 | 43 | 0 |
| API3 | 42 | 41 | 1 (`TC-PC-304` dính bug `id` chẵn ở `server.js#L168`) |

## 4. Run 2 — một case fail (pipeline đỏ)

- Commit: `2637550` — https://github.com/faker26052005-lgtm/SUT-EShop/commit/26375509180ddaf1fa8335dd7c574d63efd3b8bf
- Nội dung commit: xóa dòng `TC-PC-002` khỏi `ci/known_bug_cases.txt`, tức là đưa lại vào bộ hồi quy một case mà SUT đang làm sai.
- Link lần chạy: https://github.com/faker26052005-lgtm/SUT-EShop/actions/runs/48237377264
- Case lỗi: `TC-PC-002` (POST `/api/products` không gửi header Authorization). Mong đợi 401 hoặc 403, thực tế SUT trả 200 và vẫn tạo sản phẩm. Đây chính là **BUG-PC-01** (issue #220).
- Kết quả mong đợi: job API3 đỏ với đúng 1 case fail, job API1 và API2 vẫn xanh.

![Run 2 - tổng quan, job API3 đỏ](images/run2-overview.png)

![Run 2 - assertion fail của TC-PC-002 trong log](images/run2-newman-fail.png)

## 5. Nhận xét

- Pipeline phát hiện lỗi tự động và chỉ ra đúng case và job gây lỗi nhờ ma trận theo API.
- Run 2 cho thấy một bug thật của SUT bị bắt bởi pipeline. Khi bug được sửa, chỉ cần để dòng `TC-PC-002` đã được xóa trong `known_bug_cases.txt` và pipeline sẽ xanh trở lại.
- Hạn chế: bộ hồi quy bỏ qua 109 case lỗi đã biết nên pipeline xanh không có nghĩa SUT không còn bug. Race condition (TC-OC-036) cần bộ chạy đồng thời thật, Newman chạy tuần tự nên kết quả chỉ mang tính tham khảo.
