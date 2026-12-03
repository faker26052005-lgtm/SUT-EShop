# Thiết Kế & Pseudocode: AI-Driven API Test Generator (HW06 – G9.5)

- **Agent Skill hiện thực hóa:** [`.agent/skills/eshop-api-test-generator/SKILL.md`](../.agent/skills/eshop-api-test-generator/SKILL.md)
- **Sơ đồ kiến trúc tự vẽ:** [`generator/architecture_diagram.png`](./architecture_diagram.png)
- **Mục tiêu:** Thiết kế bộ sinh test API dựa trên AI có kỷ luật (**Human-in-the-Loop**), nhận đặc tả API làm đầu vào và sinh bộ test case có cấu trúc phủ đủ 4 trụ cột (**EP/BVA & FUNC**, **STATE**, **SEC-01..07**, **SCHEMA**), xuất đồng bộ sang Excel, Postman Collection v2.1, CI/CD workflow và ghi nhận tương tác qua `hw-ai-audit`.

---

## 1. Bảng Ánh Xạ Kiến Trúc (Sơ Đồ ↔ `SKILL.md` ↔ Pseudocode)

Để thống nhất thuật ngữ giữa sơ đồ tổng quan và quy trình chi tiết:
- **Phase 0–4** là 5 khối lớn trên [`architecture_diagram.png`](./architecture_diagram.png).
- **Step 0–7** là 8 bước chi tiết có `CHECKPOINT` trong [`SKILL.md`](../.agent/skills/eshop-api-test-generator/SKILL.md).

| Khối trên Sơ đồ (`Phase`) | Bước chi tiết (`SKILL.md`) | Đầu ra / Lưu trữ | Điểm kiểm soát con người |
| :--- | :--- | :--- | :--- |
| **Phase 0 – Intake** | **Step 0:** Intake & Contract Summary | `work/<api_id>/state.json` (`contract`, `spec_unclear`) | `CHECKPOINT 0` |
| **Phase 1 – Test Design** | **Step 1:** EP/BVA Model<br>**Step 2:** FUNC<br>**Step 3:** STATE<br>**Step 4:** SEC-01..07<br>**Step 5:** SCHEMA | `work/<api_id>/state.json` (bảng EP/BVA, ghi chú bỏ qua)<br>`work/<api_id>/testcases.json` (chỉ cập nhật khi đã duyệt) | Vòng lặp `User Review & Approval` (`CHECKPOINT 1..5`: `Request` $\to$ sửa/thêm, `Approved` $\to$ lưu & đi tiếp) |
| **Phase 2 – Coverage Validation** | **Step 6:** Coverage Check & Gap Report | `GapReport` (đếm $\ge 35$ TC, kiểm tra thiếu/trùng/mâu thuẫn) | Vòng lặp `Coverage Accepted?` (`CHECKPOINT 6`: `Need more` $\to$ quay lại Phase 1, `Approved` $\to$ Phase 3) |
| **Phase 3 – Export** | **Step 7:** Export Artifacts | `.xlsx`, Postman Collection/Env, `_data.csv`, CI & Bug templates | `CHECKPOINT 7` (xác nhận đầu ra & nhắc việc tự làm) |
| **Phase 4 – Audit & Execution** | *Con người tự thực hiện ngoài Skill* | Điền `verdict` / `reviewer_note`, thêm $\ge 5$ test `Manual`, chạy Newman, mở GitHub Issues | Toàn quyền quyết định & chịu trách nhiệm bởi sinh viên |

> **Thành phần xuyên suốt (Cross-cutting):** `HwAiAuditLogger` (kết nối skill `hw-ai-audit`) ghi nhận tự động sau mỗi checkpoint gồm: `Tool`, `Timestamp`, `Step`, `Prompt / Feedback`, và `AI Output` để tổng hợp vào `ai-audit/AI_Audit_Report.md`. Thành phần này hoạt động ở mọi bước nên không vẽ thành hộp riêng trên sơ đồ luồng chính.

---

## 2. Pseudocode Hành Vi (Behavioral Pseudocode)

> **Lưu ý về định dạng:** Phần dưới đây là **pseudocode mô tả thuật toán và hành vi** ở mức thiết kế — các hàm helper như `parse_contract`, `generate_*`, `merge_and_save`, `present_checkpoint` chỉ mô tả hành vi trừu tượng (không phải mã thực thi). Các phần thực thi thật được cài đặt tại [`SKILL.md`](../.agent/skills/eshop-api-test-generator/SKILL.md), [`scripts/export_excel.py`](../.agent/skills/eshop-api-test-generator/scripts/export_excel.py) và [`scripts/build_postman.py`](../.agent/skills/eshop-api-test-generator/scripts/build_postman.py).

```text
================================================================================
STRUCTURES (Khớp 20 cột chuẩn trong templates/testcase-columns.md)
================================================================================
RECORD SessionState:
    api_id, student_id, base_url, current_step
    contract            # EndpointContract trích từ api_specification.md (+ SRS nếu có)
    ep_bva_table        # Bảng phân vùng & biên ở Step 1
    skipped_steps       # Ghi chú lý do nếu người dùng bỏ qua Step 3 (STATE) hoặc bước khác
    spec_unclear        # Danh sách điểm spec không nêu rõ (Guardrail #2: không đoán)

RECORD TestCase:
    id, api, fr, group (FUNC|STATE|SEC|SCHEMA), technique (EP|BVA|NEG|STATE|SEC|SCHEMA),
    sec_id, title, precondition, method, path, headers, body,
    expected_status, expected_body, expected_schema, spec_ref, priority,
    source ("AI" | "Manual"),
    verdict (""),       # Guardrail #5: luôn để trống, người dùng tự điền khi Audit
    reviewer_note ("")  # Guardrail #5: luôn để trống, người dùng tự điền khi Audit

COMPONENT HwAiAuditLogger (cross-cutting — ủy quyền cho skill `hw-ai-audit`):
    METHOD log(step, decision, prompt_or_feedback, ai_output):
        Ghi nhận {tool_name, timestamp, step, prompt_or_feedback, ai_output}
        vào nhật ký audit của bài làm.

================================================================================
HELPER: CHECKPOINT / HUMAN-IN-THE-LOOP APPROVAL LOOP
================================================================================
FUNCTION run_checkpoint(step_name, state, cases, draft, revise_fn, audit_logger):
    LOOP:
        SHOW_CHECKPOINT(step_name, summary(draft), state.spec_unclear)
        decision, feedback <- READ_USER_INPUT()   # "duyệt" | "sửa: ..." | "thêm: ..." | "dừng"
        audit_logger.log(step_name, decision, feedback, draft)

        IF decision == "duyệt":
            RETURN draft
        ELSE IF decision IN ("sửa", "thêm"):
            # Nhánh "Request" trên sơ đồ: chỉnh sửa tại chỗ rồi dừng ở checkpoint mới
            draft <- revise_fn(draft, feedback)
        ELSE IF decision == "dừng":
            # Guardrail SKILL.md: lưu toàn bộ trạng thái hiện tại trước khi kết thúc
            SAVE_JSON("work/" + state.api_id + "/state.json", state)
            SAVE_JSON("work/" + state.api_id + "/testcases.json", cases)
            STOP_SESSION("Đã lưu trạng thái tại " + step_name)

================================================================================
PHASE 0 – INTAKE (Step 0)
================================================================================
FUNCTION phase_0_intake(api_id, student_id, base_url, api_spec_path, srs_path_optional, audit_logger):
    # Nếu phiên trước đã "dừng" và lưu state.json, nạp lại để không phải Intake lại từ đầu
    IF EXISTS("work/" + api_id + "/state.json"):
        RETURN LOAD_JSON("work/" + api_id + "/state.json")

    api_spec <- READ_FILE(api_spec_path)                      # Bắt buộc
    srs_doc  <- READ_FILE(srs_path_optional) IF PROVIDED ELSE NULL  # Tùy chọn bổ sung

    draft_contract <- PARSE_CONTRACT(api_spec, srs_doc, api_id)
    draft_contract.spec_unclear <- FIND_AMBIGUITIES(draft_contract, api_spec)

    state <- NEW SessionState(api_id, student_id, base_url, current_step="Step 0", contract=draft_contract)
    approved_contract <- run_checkpoint(
        "Step 0 – Intake", state, cases=[], draft=draft_contract,
        revise_fn=REFINE_CONTRACT, audit_logger=audit_logger
    )
    state.contract <- approved_contract
    state.current_step <- "Step 1"
    SAVE_JSON("work/" + api_id + "/state.json", state)        # Lưu Contract ngay sau khi duyệt
    RETURN state

================================================================================
PHASE 1 – TEST DESIGN (Steps 1..5, tuần tự từng bước, không gộp prompt)
================================================================================
FUNCTION phase_1_test_design(state, cases, focus_gaps, audit_logger):
    store_json <- "work/" + state.api_id + "/testcases.json"
    state_json <- "work/" + state.api_id + "/state.json"

    # Step 1: Mô hình tham số EP/BVA (chưa sinh test)
    ep_bva <- run_checkpoint(
        "Step 1 – EP/BVA Model", state, cases,
        draft=BUILD_EP_BVA(state.contract, ref="references/partition-boundary.md", gaps=focus_gaps),
        revise_fn=REVISE_ARTIFACT, audit_logger=audit_logger
    )
    state.ep_bva_table <- ep_bva
    state.current_step <- "Step 2"
    SAVE_JSON(state_json, state)

    # Step 2: Test chức năng (FUNC)
    func_cases <- run_checkpoint(
        "Step 2 – FUNC", state, cases,
        draft=GENERATE_FUNC(state.contract, ep_bva, gaps=focus_gaps),
        revise_fn=REVISE_CASES, audit_logger=audit_logger
    )
    cases <- MERGE_AND_SAVE(cases, func_cases, store_json)
    state.current_step <- "Step 3"

    # Step 3: State Transition (STATE)
    IF state.contract.has_state_machine:
        state_cases <- run_checkpoint(
            "Step 3 – STATE", state, cases,
            draft=GENERATE_STATE(state.contract, ref="references/state-transition.md", gaps=focus_gaps),
            revise_fn=REVISE_CASES, audit_logger=audit_logger
        )
        cases <- MERGE_AND_SAVE(cases, state_cases, store_json)
    ELSE:
        # Khớp SKILL.md: nêu rõ lý do bỏ qua & hỏi người dùng có xét trạng thái khác không
        INFORM_USER("API không có state machine chính (FR-10). Bạn có muốn xét trạng thái khác (vd: lockout FR-02, giỏ hàng/tồn kho)?")
        IF USER_CONFIRMS_ALT_STATE():
            alt_cases <- run_checkpoint(
                "Step 3 – STATE (Alternative)", state, cases,
                draft=GENERATE_ALT_STATE(state.contract, USER_ALT_SCOPE(), gaps=focus_gaps),
                revise_fn=REVISE_CASES, audit_logger=audit_logger
            )
            cases <- MERGE_AND_SAVE(cases, alt_cases, store_json)
        ELSE:
            state.skipped_steps.APPEND("Step 3 – STATE: không áp dụng theo xác nhận người dùng")
            SAVE_JSON(state_json, state)

    state.current_step <- "Step 4"

    # Step 4: Bảo mật (SEC-01..07) — ánh xạ từng SEC-xx, chỉ dùng payload vô hại
    sec_cases <- run_checkpoint(
        "Step 4 – SEC-01..07", state, cases,
        draft=GENERATE_SEC(state.contract, ref="references/security-sec01-07.md", gaps=focus_gaps),
        revise_fn=REVISE_CASES, audit_logger=audit_logger
    )
    cases <- MERGE_AND_SAVE(cases, sec_cases, store_json)
    state.current_step <- "Step 5"

    # Step 5: Schema Validation (SCHEMA)
    schema_cases <- run_checkpoint(
        "Step 5 – SCHEMA", state, cases,
        draft=GENERATE_SCHEMA(state.contract, ref="references/schema-validation.md", gaps=focus_gaps),
        revise_fn=REVISE_CASES, audit_logger=audit_logger
    )
    cases <- MERGE_AND_SAVE(cases, schema_cases, store_json)

    # Guardrail #5 & #6: ép chuẩn nguồn & khóa các cột thuộc quyền người dùng
    FOR EACH tc IN cases:
        tc.source        <- "AI"
        tc.verdict       <- ""
        tc.reviewer_note <- ""

    SAVE_JSON(store_json, cases)
    state.current_step <- "Step 6"
    SAVE_JSON(state_json, state)
    RETURN cases

================================================================================
PHASE 2 – COVERAGE VALIDATION (Step 6)
================================================================================
FUNCTION phase_2_coverage_validation(state, cases, min_count=35):
    RETURN GapReport(
        total_count             = LENGTH(cases),
        counts_by_group         = COUNT_BY(cases, "group"),
        counts_by_technique     = COUNT_BY(cases, "technique"),
        missing_params          = FIND_UNCOVERED_PARAMS(cases, state.contract.params),
        missing_sec_rules       = FIND_UNCOVERED_SEC(cases, state.contract.sec_rules),
        missing_transitions     = FIND_UNCOVERED_TRANSITIONS(cases, state.contract.state_machine),
        duplicates_or_conflicts = FIND_DUPLICATES_OR_CONFLICTS(cases),
        meets_minimum_35        = (LENGTH(cases) >= min_count)
    )

================================================================================
PHASE 3 – EXPORT (Step 7)
================================================================================
FUNCTION phase_3_export(state, cases, audit_logger):
    store_json <- "work/" + state.api_id + "/testcases.json"

    # Guardrail #3 (Anti-AI-Cheat): KHÔNG bịa kết quả chạy thực tế
    ASSERT NO_FIELD_FILLED(cases, ["actual_status", "pass_fail", "newman_log", "screenshot"])

    # Xuất các artifact bằng script thực thi trong skill
    RUN scripts/export_excel.py(store_json, "testcases/" + state.api_id + "_testcases.xlsx")
    RUN scripts/build_postman.py(store_json, state.api_id, state.student_id, state.base_url, "postman/")
    PROVIDE_TEMPLATES(["templates/github-actions.yml", "templates/bug-report.md"])
    newman_cmd <- "newman run postman/" + state.api_id + ".postman_collection.json " +
                  "-e postman/" + state.api_id + ".postman_environment.json " +
                  "-r cli,htmlextra --reporter-htmlextra-export newman-reports/" + state.api_id + ".html"

    # CHECKPOINT 7 (đồng nhất với SKILL.md)
    export_summary <- {files_exported, newman_cmd, human_checklist: "references/blind-spots.md"}
    run_checkpoint(
        "Step 7 – Export", state, cases, draft=export_summary,
        revise_fn=REVISE_EXPORT_CONFIG, audit_logger=audit_logger
    )

================================================================================
MAIN ORCHESTRATOR (Bắt buộc truyền student_id — không hardcode để tái sử dụng)
================================================================================
FUNCTION main(api_id, student_id, base_url, api_spec_path, srs_path_optional=NULL):
    REQUIRE student_id IS NOT EMPTY
    audit_logger <- NEW HwAiAuditLogger(skill="hw-ai-audit")

    # Phase 0: Intake (Step 0)
    state <- phase_0_intake(api_id, student_id, base_url, api_spec_path, srs_path_optional, audit_logger)
    cases <- LOAD_JSON_IF_EXISTS("work/" + api_id + "/testcases.json") OR []
    gap_report <- NULL

    # Vòng lặp Phase 1 (Steps 1..5) <-> Phase 2 (Step 6: Coverage Accepted?)
    LOOP:
        cases      <- phase_1_test_design(state, cases, focus_gaps=gap_report, audit_logger=audit_logger)
        gap_report <- phase_2_coverage_validation(state, cases, min_count=35)

        SHOW_CHECKPOINT("Step 6 – Coverage Check", gap_report)
        decision, feedback <- READ_USER_INPUT()   # "duyệt" (Approved) | "thêm: ..." (Need more)
        audit_logger.log("Step 6 – Coverage Check", decision, feedback, gap_report)

        IF decision == "duyệt" AND gap_report.meets_minimum_35:
            BREAK
        # Nhánh "Need more" trên sơ đồ: quay lại Phase 1 chỉ tập trung bổ sung phần thiếu

    # Phase 3: Export (Step 7)
    phase_3_export(state, cases, audit_logger)

    # Phase 4: Audit + Manual Tests + Execute Newman (Con người tự thực hiện)
    REMIND_HUMAN_TASKS([
        "1. Tự Audit từng TC: điền verdict (VALID/INVALID/INCOMPLETE) + reviewer_note.",
        "2. Tự thêm >= 5 TC (source='Manual'), ưu tiên Security & State Transitions (xem references/blind-spots.md).",
        "3. Chạy Newman local trên SUT thật, chụp Postman Console có X-Student-Id & Host.",
        "4. Báo bug thật lên GitHub Issues (kèm ảnh chụp) và hoàn thiện AI Audit / AI Critique."
    ])
```

---

## 3. Quyết Định Thiết Kế Chính (Design Decisions)

1. **Vì sao tách thành Phase 0–3 (và tách riêng Phase 4 cho con người)?**
   - Tách **Intake (Phase 0)** khỏi **Test Design (Phase 1)** buộc AI phải hiểu đúng hợp đồng API và phơi bày các điểm `SPEC-UNCLEAR` trước khi sinh test, hạn chế hallucination.
   - Tách **Coverage Validation (Phase 2)** thành cổng kiểm tra độc lập trước **Export (Phase 3)** đảm bảo bộ test đạt ngưỡng $\ge 35$ TC, không trùng lặp/mâu thuẫn rồi mới xuất sang Excel/Postman.
   - Tách **Phase 4** hoàn toàn khỏi phạm vi tự động của Skill để bảo đảm kỷ luật **Human-in-the-Loop** và các quy tắc **Anti-AI-Cheat** (không bịa kết quả chạy, không tự đánh giá `verdict`, không tự viết 5 ca Extend).
2. **Vì sao đặt 2 vòng lặp phản hồi (`User Review & Approval` và `Coverage Accepted?`)?**
   - Vòng lặp 1 (sau từng Step 1..5) kiểm soát chất lượng **cục bộ** từng kỹ thuật (EP/BVA, FUNC, STATE, SEC, SCHEMA) ngay khi vừa sinh, tránh lỗi dây chuyền.
   - Vòng lặp 2 (ở Step 6) kiểm soát chất lượng **tổng thể** toàn bộ suite (độ phủ chéo, trùng lặp, mâu thuẫn expected giữa các nhóm).
3. **Nếu người dùng yêu cầu sửa ở Step 3 (STATE), các bước sau xử lý thế nào?**
   - Vòng lặp `run_checkpoint` chỉ ghi đè vào `work/<api_id>/testcases.json` **sau khi bản sửa Step 3 được duyệt**.
   - Các bước sau (Step 4 SEC, Step 5 SCHEMA) đọc trên tập `cases` đã cập nhật; và ở **Step 6 (Coverage Validation)**, hàm `FIND_DUPLICATES_OR_CONFLICTS` sẽ rà soát lại toàn bộ `cases` (bao gồm các ca vừa sửa ở Step 3) để phát hiện mâu thuẫn `expected_status` hoặc trùng lặp trước khi sang Export.
