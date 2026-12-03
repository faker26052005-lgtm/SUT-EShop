| Cột | Ý nghĩa |
|---|---|
| id | `<API>-<GROUP>-<NNN>` |
| api, fr | Tên API, mã FR |
| group | FUNC / STATE / SEC / SCHEMA |
| technique | EP / BVA / NEG / STATE / SEC / SCHEMA |
| sec_id | SEC-01..07 (chỉ nhóm SEC) |
| title | Mô tả ngắn, nêu rõ điều kiện kiểm |
| precondition | Dữ liệu/setup cần có (tài khoản, token, đơn ở trạng thái X) |
| method, path | VD `POST`, `/api/orders` |
| headers | Gồm `X-Student-Id`, auth nếu cần |
| body | JSON gửi đi |
| expected_status | Mã HTTP mong đợi |
| expected_body | Giá trị/thông điệp mong đợi (từ spec) |
| expected_schema | JSON Schema (nếu có) |
| spec_ref | Mục tham chiếu trong spec hoặc `SPEC-UNCLEAR` |
| priority | High / Medium / Low |
| source | AI / Manual |
| verdict | (người dùng điền) VALID / INVALID / INCOMPLETE |
| reviewer_note | (người dùng điền) lý do + bản sửa |