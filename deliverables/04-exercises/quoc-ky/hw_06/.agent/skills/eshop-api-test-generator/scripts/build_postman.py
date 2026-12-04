#!/usr/bin/env python3
"""Sinh Postman collection v2.1 + environment + data CSV từ testcases.json.
Dùng: python build_postman.py work/<api_id>/testcases.json <api_id> <student_id> <base_url> <outdir>
"""
import json, sys, csv, os, uuid
from collections import defaultdict

PRE_REQUEST = """
// Gắn X-Student-Id cho mọi request (bằng chứng cho Anti-AI-Cheat)
const sid = pm.environment.get('student_id');
pm.request.headers.upsert({ key: 'X-Student-Id', value: sid });
console.log('X-Student-Id =', pm.request.headers.get('X-Student-Id'));
console.log('Host =', pm.request.url.getHost());
""".strip()

def test_script(tc):
    exp_status = tc.get("expected_status")
    status_str = str(exp_status).strip() if exp_status is not None else ""
    if status_str.isdigit():
        status_lines = [
            f"pm.test('[{tc['id']}] status {status_str}', function () {{",
            f"  pm.response.to.have.status({int(status_str)});",
            "});",
        ]
    else:
        label = status_str or "SPEC-UNCLEAR"
        status_lines = [
            f"pm.test('[{tc['id']}] TODO: verify expected_status ({label})', function () {{",
            "  pm.expect(pm.response.code).to.be.below(500);",
            "});",
        ]
    lines = status_lines + [
        "pm.test('Content-Type là application/json', function () {",
        "  pm.expect(pm.response.headers.get('Content-Type') || '').to.include('application/json');",
        "});",
        "pm.test('latency < 2000ms', function () { pm.expect(pm.response.responseTime).to.be.below(2000); });",
    ]
    exp_body = tc.get("expected_body")
    if isinstance(exp_body, dict) and exp_body:
        lines += [
            f"const expectedBody = {json.dumps(exp_body, ensure_ascii=False)};",
            "pm.test('body values khớp spec', function () {",
            "  const json = pm.response.json();",
            "  Object.entries(expectedBody).forEach(([k, v]) => pm.expect(json).to.have.property(k, v));",
            "});",
        ]
    elif isinstance(exp_body, str) and exp_body.strip():
        lines += [
            f"// Expected: {exp_body.strip()}",
            "pm.test('response body là JSON hợp lệ (không rỗng)', function () {",
            "  pm.expect(pm.response.text()).to.not.be.empty;",
            "  pm.response.json();",
            "});",
        ]
    schema = tc.get("expected_schema")
    if schema:
        lines += [
            f"const schema = {json.dumps(schema, ensure_ascii=False)};",
            "pm.test('schema hợp lệ', function () {",
            "  const ok = tv4.validate(pm.response.json(), schema);",
            "  pm.expect(ok, tv4.error && tv4.error.message).to.be.true;",
            "});",
        ]
    return "\n".join(lines)

def request_item(tc, base_var="{{base_url}}"):
    headers = [{"key": k, "value": str(v)} for k, v in (tc.get("headers") or {}).items()
               if k.lower() != "x-student-id"]
    raw_path = tc["path"]
    path_only, _, query_str = raw_path.partition("?")
    url_obj = {
        "raw": base_var + raw_path,
        "host": [base_var],
        "path": [p for p in path_only.split("/") if p],
    }
    if query_str:
        url_obj["query"] = [
            {"key": part.partition("=")[0], "value": part.partition("=")[2]}
            for part in query_str.split("&") if part
        ]
    req = {
        "method": tc["method"],
        "header": headers,
        "url": url_obj,
    }
    if tc.get("body") not in (None, "", {}):
        raw_body = tc["body"] if isinstance(tc["body"], str) else json.dumps(tc["body"], ensure_ascii=False)
        req["body"] = {"mode": "raw",
                       "raw": raw_body,
                       "options": {"raw": {"language": "json"}}}
    return {
        "name": f"{tc['id']} – {tc['title']}",
        "event": [{"listen": "test",
                   "script": {"type": "text/javascript",
                              "exec": test_script(tc).split("\n")}}],
        "request": req,
    }

def main(src, api_id, student_id, base_url, outdir):
    os.makedirs(outdir, exist_ok=True)
    cases = json.load(open(src, encoding="utf-8"))
    folders = defaultdict(list)
    for tc in cases:
        folders[tc["group"]].append(request_item(tc))

    collection = {
        "info": {"name": f"HW06 – {api_id}",
                 "_postman_id": str(uuid.uuid4()),
                 "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"},
        "event": [{"listen": "prerequest",
                   "script": {"type": "text/javascript", "exec": PRE_REQUEST.split("\n")}}],
        "item": [{"name": g, "item": items} for g, items in folders.items()],
    }
    env = {
        "id": str(uuid.uuid4()), "name": f"{api_id}-env", "_postman_variable_scope": "environment",
        "values": [
            {"key": "base_url", "value": base_url, "enabled": True},
            {"key": "student_id", "value": student_id, "enabled": True},
            {"key": "token", "value": "", "enabled": True},
            {"key": "admin_token", "value": "", "enabled": True},
        ],
    }
    json.dump(collection, open(f"{outdir}/{api_id}.postman_collection.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)
    json.dump(env, open(f"{outdir}/{api_id}.postman_environment.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)
    with open(f"{outdir}/{api_id}_data.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "expected_status"])
        for tc in cases:
            w.writerow([tc["id"], tc["expected_status"]])

if __name__ == "__main__":
    main(*sys.argv[1:6])