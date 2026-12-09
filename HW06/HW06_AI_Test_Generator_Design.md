# Thiết kế bộ sinh test API tự động bằng AI cho EShop

**Yêu cầu:** thiết kế một bộ sinh test API điều khiển bằng AI. Đầu vào là đặc tả API của hệ thống kiểm thử (SUT), đầu ra là các test case chạy được. Báo cáo gồm sơ đồ kiến trúc (Mermaid) và pseudocode.

## 1. Mục tiêu và phạm vi

| Mục | Nội dung |
| :--- | :--- |
| Đầu vào | `api_specification.md` (bắt buộc), `system_requirements_specification.md` (tùy chọn, bổ sung quy tắc nghiệp vụ và yêu cầu bảo mật), file cấu hình SUT |
| Đầu ra | Bộ test case có cấu trúc (JSON và CSV), Postman collection chạy được bằng Newman, báo cáo độ phủ, danh sách giả định cần người duyệt |
| Phạm vi | REST API dạng JSON có xác thực Bearer JWT, như EShop. Mở rộng cho API khác bằng cách đổi file cấu hình |
| Nguyên tắc chính | AI chỉ làm những việc cần hiểu ngôn ngữ và sáng tạo. Mọi việc có quy tắc rõ ràng (khai triển phân vùng, đặt ID, loại trùng, tính độ phủ, sinh script) do code xác định làm |

## 2. Bài học từ HW06 dẫn tới thiết kế

Khi audit 213 test case do Gemini sinh, các lỗi lặp lại là cơ sở để chọn kiến trúc. Mỗi lỗi có một biện pháp thiết kế đi kèm.

| Lỗi quan sát | Mã | Biện pháp trong thiết kế |
| :--- | :-: | :--- |
| Expected status ghi một mã nhưng phần body cho phép mã khác | S1 | Oracle builder luôn sinh tập mã chấp nhận và điều kiện FAIL, không sinh mã đơn lẻ |
| Gộp nhiều lớp không hợp lệ vào một case | S2 | Bộ khai triển phân vùng bằng code, mỗi case đúng một lỗi, kiểm bằng cổng single-fault |
| `FAIL_if` không khớp hiệu ứng mong đợi | S3 | `FAIL_if` được suy ra từ tập chấp nhận và hiệu ứng, không do AI viết tay |
| Bảng độ phủ trích sai ID hoặc vỡ dòng | S4 | Độ phủ tính bằng chương trình từ danh sách case, AI không tự báo cáo |
| Case trùng do prompt chồng lấn giữa các bước | S5 | Cổng loại trùng theo chữ ký (signature) trước khi nhận case |
| Ký tự `\|\|` hoặc `//` làm vỡ bảng markdown | S6 | AI trả JSON thuần, không trả bảng markdown. Bảng chỉ được sinh từ JSON ở bước cuối |
| Payload bị chèn markdown link | S7 | Cổng kiểm tra payload: so khớp với danh mục payload gốc, cấm cú pháp link |
| Script Postman sai môi trường (tv4 chỉ draft-04, `{{biến}}` trong script, gắn assertion sai request) | S8 | Script do bộ render có template cố định sinh ra, AI không viết script |
| Id cứng, token hết hạn không sinh được, giới hạn số do AI tự đặt | — | Bộ dựng dữ liệu và tiền điều kiện (biến sinh tự động, ký JWT bằng secret cấu hình). Giới hạn không có trong spec chỉ được là case thăm dò |
| Spec mơ hồ nên AI tự chốt oracle | — | Mỗi điểm mơ hồ thành một ASSUMPTION có cờ, người duyệt quyết định trước khi chạy |

## 3. Kiến trúc tổng thể

```mermaid
flowchart TD
    A["API spec và SRS"] --> B["1. Spec Parser"]
    B --> C["2. Trích xuất yêu cầu và giả định - LLM"]
    C --> D["Mô hình spec JSON: tham số, ràng buộc, máy trạng thái, cờ ASSUMPTION"]
    D --> R1{"Người duyệt giả định"}
    R1 -->|"chốt hoặc sửa"| D2["Mô hình spec đã chốt"]
    D2 --> E1["3a. Bộ khai triển theo quy tắc: EP, BVA, state transition"]
    D2 --> E2["3b. Bộ gợi ý case bảo mật và thăm dò - LLM"]
    D2 --> E3["3c. Bộ dựng dữ liệu và tiền điều kiện"]
    E1 --> F["4. Kho case ứng viên"]
    E2 --> F
    E3 --> F
    F --> G["5. Các cổng kiểm tra chất lượng"]
    G -->|"không đạt, kèm lý do"| H["Vòng sửa: yêu cầu LLM chỉ sửa case lỗi"]
    H --> G
    G -->|"đạt"| I["6. Oracle builder: tập mã chấp nhận, FAIL_if, bước xác minh"]
    I --> J["7. Bộ render: Postman collection và CSV"]
    J --> K["8. Chạy Newman trên SUT"]
    K --> L["9. Phân tích kết quả và gom bug"]
    L --> R2{"Người duyệt bug"}
    R2 -->|"xác nhận"| M["Bộ test cuối và báo cáo"]
    R2 -->|"phản hồi: oracle sai, case thiếu"| C
```

Hai điểm có người tham gia (hình thoi) là chủ ý. Người duyệt giả định trước khi sinh case để tránh việc AI tự chốt oracle. Người duyệt bug sau khi chạy để tránh báo lỗi do chính test sai.

### Các cổng kiểm tra chất lượng (bước 5)

```mermaid
flowchart LR
    G1["G1. Đúng JSON schema"] --> G2["G2. Một lỗi mỗi case"]
    G2 --> G3["G3. Không placeholder, không id cứng"]
    G3 --> G4["G4. Nguồn: spec hoặc ASSUMPTION"]
    G4 --> G5["G5. Không trùng chữ ký"]
    G5 --> G6["G6. Có bước xác minh hiệu ứng"]
    G6 --> G7["G7. Payload thuộc danh mục gốc"]
    G7 --> OK["Nhận vào kho case"]
```

## 4. Mô tả các module

| Module | Do ai làm | Việc chính |
| :--- | :-: | :--- |
| 1. Spec Parser | Code | Tách endpoint, method, header, body mẫu, đường dẫn, đoạn mô tả từ markdown |
| 2. Trích xuất yêu cầu và giả định | LLM (đầu ra ép theo JSON schema) | Với mỗi endpoint: tham số, kiểu, ràng buộc kèm nguồn (file và mục), điểm spec không nêu, mâu thuẫn giữa hai tài liệu, giả định đề xuất kèm cờ ASSUMPTION |
| Duyệt giả định | Người | Chốt, sửa hoặc bỏ từng giả định. Mỗi quyết định được lưu lại |
| 3a. Bộ khai triển theo quy tắc | Code | Sinh case theo EP (một lớp không hợp lệ mỗi case), BVA (min-1, min, min+1, max-1, max, max+1, chỉ khi ràng buộc có trong spec), state transition 0-switch và 1-switch |
| 3b. Bộ gợi ý bảo mật và thăm dò | LLM | Đề xuất ý tưởng ngoài khuôn phân vùng: Content-Type sai, scheme Authorization, idempotency, race, hiệu ứng phụ. Nhận danh sách case đã có để không đề xuất trùng |
| 3c. Bộ dựng dữ liệu | Code | Sinh biến thay cho id cứng, dựng chuỗi dài, ký JWT hết hạn hoặc `alg none`, tạo user A, user B, admin, đơn ở từng trạng thái |
| 5. Cổng chất lượng | Code | Kiểm 7 cổng ở trên, trả lý do từ chối cụ thể |
| 6. Oracle builder | Code theo bảng chính sách | Gắn tập mã chấp nhận, `FAIL_if`, bước GET xác minh |
| 7. Bộ render | Code theo template | Sinh Postman collection, CSV và bảng markdown từ JSON |
| 8. Thực thi | Newman | Chạy theo thứ tự có tiền điều kiện, ghi kết quả JSON |
| 9. Phân tích kết quả | Code, LLM chỉ soạn nháp | Gom case fail thành nhóm lỗi theo chữ ký (endpoint, mã thực tế, khác biệt hiệu ứng). LLM soạn tiêu đề và bước tái hiện, người xác nhận |

## 5. Cấu trúc dữ liệu

```text
Param:
    name, location          # body, path, header, query
    type, required
    constraints[]           # mỗi ràng buộc có: value, source_ref, kind
                            # kind = SPEC hoặc ASSUMPTION
    classes[]               # lớp hợp lệ và không hợp lệ, mỗi lớp có mã và giá trị đại diện

SpecModel:
    endpoint (method, path_template)
    params[], auth_roles[]
    state_machine           # trạng thái, tác nhân, sự kiện, kết quả mong đợi, nguồn
    assumptions[]           # id, nội dung, nguồn, quyết định của người duyệt

TestCase:
    id, class_codes[]       # lớp phân vùng hoặc ô chuyển trạng thái được phủ
    kind                    # valid, invalid, exploratory, security, schema
    precondition_id         # tham chiếu tới bộ dựng dữ liệu, không viết tay
    request                 # method, path với biến, headers, body
    accept_set              # ví dụ {401, 403}
    effect_checks[]         # GET xác minh, so sánh trước và sau
    fail_if[]               # suy ra từ accept_set và effect_checks
    source                  # SPEC:<file+mục> hoặc ASSUMPTION:<id>
    risk                    # Critical, High, Medium, Low
```

## 6. Pseudocode

### 6.1 Luồng chính

```text
FUNCTION generate_suite(spec_files, config):
    raw     = parse_spec(spec_files)                    # module 1, code
    model   = llm_extract_model(raw, schema=SpecModel)  # module 2, LLM
    model   = human_review_assumptions(model)           # người duyệt

    suite = []
    FOR EACH endpoint IN model.endpoints:
        pool = []
        pool += expand_partitions(endpoint)             # 3a
        pool += expand_boundaries(endpoint)             # 3a
        pool += expand_state_transitions(endpoint)      # 3a
        pool += expand_security_catalog(endpoint)       # 3a, danh mục cố định
        pool += llm_suggest_cases(endpoint, covered=pool, schema=TestCase)  # 3b
        pool  = attach_fixtures(pool, config)           # 3c

        accepted = []
        FOR EACH case IN pool:
            result = run_gates(case, accepted)          # bước 5
            IF result.ok:
                accepted.append(case)
            ELSE:
                repaired = llm_repair(case, result.reasons)   # tối đa 2 lần
                IF repaired AND run_gates(repaired, accepted).ok:
                    accepted.append(repaired)
                ELSE:
                    log_rejected(case, result.reasons)

        accepted = [build_oracle(c, endpoint) FOR c IN accepted]    # bước 6
        report_coverage(endpoint, accepted)             # tính bằng chương trình
        suite += accepted

    collection = render_postman(suite, config)          # bước 7
    results    = run_newman(collection, config.base_url)  # bước 8
    bugs       = cluster_failures(results)              # bước 9
    RETURN suite, collection, human_review_bugs(bugs)
```

### 6.2 Khai triển phân vùng và biên (mỗi case một lỗi)

```text
FUNCTION expand_partitions(endpoint):
    base = build_valid_baseline(endpoint)               # giá trị đại diện của mọi lớp hợp lệ
    cases = [make_case(base, kind="valid", classes=all_valid_classes(endpoint))]

    FOR EACH param IN endpoint.params:
        FOR EACH cls IN param.classes WHERE cls.valid == FALSE:
            body = copy(base.body)
            body[param.name] = cls.representative        # chỉ đổi đúng một tham số
            cases.append(make_case(body, kind="invalid", classes=[cls.code]))

        # mỗi kiểu sai là một case riêng
        FOR EACH t IN [number, boolean, array, object, null]
                 WHERE t != param.type:
            body = copy(base.body)
            body[param.name] = sample_of_type(t)
            cases.append(make_case(body, kind="invalid", classes=[param.name + "-type-" + t]))
    RETURN cases

FUNCTION expand_boundaries(endpoint):
    cases = []
    FOR EACH param IN endpoint.params:
        FOR EACH c IN param.constraints WHERE c.kind IN [MIN_LEN, MAX_LEN, MIN, MAX]:
            FOR EACH v IN [c.value - 1, c.value, c.value + 1]:
                case = make_case_with_value(endpoint, param, v)
                IF c.source == SPEC:
                    case.kind = IF is_inside_range(v, c) THEN "valid" ELSE "invalid"
                ELSE:
                    case.kind = "exploratory"            # giới hạn không có trong spec
                    case.source = "ASSUMPTION:" + c.assumption_id
                cases.append(case)
    RETURN cases
```

### 6.3 State transition (0-switch và 1-switch)

```text
FUNCTION expand_state_transitions(endpoint):
    sm = endpoint.state_machine
    IF sm IS NULL:
        RETURN []                                       # ví dụ POST /api/products

    cases = []
    FOR EACH state IN sm.states:
        FOR EACH actor IN sm.actors:
            expected = sm.lookup(state, actor, endpoint.event)   # hợp lệ, không hợp lệ, hoặc AMBIGUOUS
            c = make_case(
                    precondition = fixture_for_state(state, actor),
                    accept_set   = IF expected == AMBIGUOUS
                                   THEN union_of_branches(sm, state, actor)
                                   ELSE accept_for(expected),
                    kind         = IF expected == AMBIGUOUS THEN "exploratory" ELSE "invalid_or_valid")
            cases.append(c)

    # 1-switch: hai sự kiện liên tiếp, gồm cả thao tác trên trạng thái kết thúc
    FOR EACH (s1, e1, s2) IN sm.valid_edges:
        FOR EACH e2 IN sm.events:
            cases.append(make_sequence_case([e1, e2], start=s1))
    RETURN cases
```

### 6.4 Gợi ý case bằng LLM (có ràng buộc)

```text
FUNCTION llm_suggest_cases(endpoint, covered, schema):
    prompt = [
        "Chỉ dùng thông tin trong spec model đã chốt.",
        "Chỉ đề xuất case KHÁC các chữ ký sau: " + signatures(covered),
        "Mỗi case phải ghi căn cứ: mục spec, RFC, hoặc ASSUMPTION.",
        "Không tự đặt giới hạn số. Không viết script. Không dùng markdown.",
        "Trả về MẢNG JSON đúng schema, không có văn bản khác."
    ]
    raw = llm_call(prompt, model_spec(endpoint), temperature=0, response_schema=schema)
    candidates = parse_json_or_retry(raw, max_retry=2)
    RETURN [c FOR c IN candidates IF c.basis IS NOT EMPTY]
```

### 6.5 Các cổng chất lượng

```text
FUNCTION run_gates(case, accepted):
    reasons = []
    IF NOT matches_schema(case, TestCase):                  reasons += "G1"
    IF count_changed_params(case, baseline) > 1
       AND case.kind == "invalid":                          reasons += "G2"
    IF has_placeholder(case) OR has_hardcoded_id(case):     reasons += "G3"
    IF case.source IS EMPTY:                                reasons += "G4"
    IF signature(case) IN { signature(a) FOR a IN accepted }: reasons += "G5"
    IF changes_state(case) AND case.effect_checks IS EMPTY: reasons += "G6"
    IF NOT payload_in_catalog(case) AND case.kind == "security": reasons += "G7"
    RETURN { ok: reasons IS EMPTY, reasons: reasons }

FUNCTION signature(case):
    RETURN hash(case.request.method,
                normalize_path(case.request.path),
                normalize_headers(case.request.headers),
                body_diff_from_baseline(case),
                case.precondition_id)
```

### 6.6 Oracle builder

```text
POLICY accept_sets:
    auth_failure       = {401, 403}
    validation_failure = {400, 422}
    wrong_method       = {404, 405}
    wrong_media_type   = {400, 415}
    success_create     = {200, 201}
    success_update     = {200, 204}
    server_error       = {500, 502, 503}                    # luôn FAIL

FUNCTION build_oracle(case, endpoint):
    case.accept_set = policy_lookup(case.class_kind)
    IF case.kind == "exploratory":
        case.accept_set = widen(case.accept_set, endpoint.assumption_branches)
    case.effect_checks = default_effect_checks(case, endpoint)
        # từ chối thì dữ liệu không đổi (GET trước và sau)
        # chấp nhận thì dữ liệu đúng như đã gửi (GET sau)
    case.fail_if = [ "status IN server_error",
                     "status NOT IN accept_set" ]
                   + [ negate(e) FOR e IN case.effect_checks ]
    RETURN case
```

### 6.7 Render và chạy

```text
FUNCTION render_postman(suite, config):
    collection = new_collection()
    collection.add(fixture_folder(config))                  # tạo user A, B, admin, đơn ở từng trạng thái
    FOR EACH case IN suite:
        req = new_request(case.request)
        req.prerequest = template("prerequest",
                                  data_generators(case))    # chuỗi dài, JWT hết hạn, alg none
        req.tests      = template("assertions",
                                  accept_set  = case.accept_set,
                                  effects     = case.effect_checks,
                                  schema_lib  = "ajv")      # không dùng tv4 vì chỉ hỗ trợ draft-04
        collection.add(req)
    # biến luôn lấy bằng pm.variables.get trong script, không chèn {{biến}} vào code
    RETURN collection

FUNCTION cluster_failures(results):
    groups = group_by(results.failed, key = (endpoint, actual_status, effect_diff_signature))
    RETURN [ draft_bug(g) FOR g IN groups ]                 # LLM soạn nháp, người xác nhận
```

## 7. Ví dụ áp dụng cho `PUT /api/users/me`

Mô hình spec (rút gọn) sau bước 2 và 3:

| Tham số | Ràng buộc | Nguồn | Kind |
| :--- | :--- | :--- | :-: |
| `phone` | bắt đầu bằng 0, 10 đến 11 chữ số | SRS FR-04 | SPEC |
| `name` | độ dài tối đa 255 | không có trong spec | ASSUMPTION |
| `role` | không được đổi từ client | SRS FR-04, SEC-06 | SPEC |

Từ mô hình này bộ sinh tạo ra, ví dụ:

| Case | Cách sinh | Kết quả sinh ra |
| :--- | :--- | :--- |
| phone 9 chữ số | 3a, BVA, ràng buộc SPEC | invalid, chấp nhận `{400, 422}`, GET xác minh phone không đổi |
| phone 12 chữ số | 3a, BVA, ràng buộc SPEC | invalid, chấp nhận `{400, 422}` |
| name 256 ký tự | 3a, BVA, ràng buộc ASSUMPTION | exploratory, chỉ yêu cầu không 500 và không treo |
| phone là boolean, array, object (3 case riêng) | 3a, kiểu sai | invalid, mỗi kiểu một case |
| body gửi `role: "admin"` | 3a, danh mục bảo mật | security, GET xác minh `role` vẫn là `user` |
| Content-Type `text/plain` | 3b, LLM | exploratory, chấp nhận `{400, 415}`, FAIL nếu 500 hoặc dữ liệu bị ghi đè |

Với các bug HW06, thiết kế này sẽ bắt được những lỗi như BUG-UM-01 (phone không kiểm tra), BUG-UM-04 (leo thang quyền) nhờ danh mục phân vùng và bảo mật cố định, còn lỗi như BUG-UM-06 (Content-Type) phụ thuộc vào bộ gợi ý LLM.

## 8. Cách đánh giá bộ sinh

Dùng chính số liệu HW06 làm mốc so sánh.

| Chỉ số | Cách đo | Mốc HW06 (Gemini, không có cổng) |
| :--- | :--- | :--- |
| Tỉ lệ case dùng được ngay | Case qua đủ cổng và không cần sửa tay | VALID 52,6% |
| Tỉ lệ case trùng | Số case bị cổng G5 loại trên tổng đề xuất | INVALID 8,5% (toàn bộ là case trùng) |
| Độ phủ lớp | Số lớp phân vùng và ô trạng thái có case, tính bằng code | Bảng độ phủ của AI từng trích sai ID |
| Số bug phát hiện | Bug xác nhận bởi người duyệt | 19 bug |
| Thời gian người rà soát | Giờ sửa tay mỗi 100 case | Tùy thuộc tốc độ của người rà soát |

## 9. Giới hạn và rủi ro

- **Hiểu sai spec:** LLM có thể trích sai ràng buộc. Giảm thiểu bằng bước duyệt giả định bắt buộc trước khi sinh case, và mọi ràng buộc đều phải kèm nguồn.
- **Cần thông tin riêng của SUT:** token hết hạn cần secret ký JWT, thiết lập user và đơn ở từng trạng thái cần các API tạo dữ liệu. Những thứ này khai báo trong file cấu hình, không suy ra từ spec.
- **Không xác định hoàn toàn:** LLM có thể cho kết quả khác giữa các lần chạy. Giảm thiểu bằng `temperature = 0`, lưu bộ nhớ đệm đầu ra và so sánh kết quả giữa các lần.
- **Race condition:** Postman không gửi song song thật. Các case loại này cần bộ chạy song song riêng (ví dụ script gọi nhiều request đồng thời), nên bản thiết kế này chỉ sinh case và đánh dấu cần bộ chạy đặc biệt.
- **Oracle vẫn cần người:** khi spec mơ hồ, bộ sinh chỉ đưa ra tập nhánh chấp nhận và gắn cờ exploratory, không thay người quyết định đúng hay sai.
