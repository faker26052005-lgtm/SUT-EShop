#!/usr/bin/env python3
"""Công cụ rà soát và kiểm tra hợp lệ file kịch bản Apache JMeter (.jmx).

Tuân thủ nghiêm ngặt các quy định và ràng buộc của HW05:
- Tên file bắt buộc: <MSSV>_{Load|Stress|Spike|Endurance}_{YYYYMMDD}.jmx (MSSV = 23120138).
- Có cấu hình CSV Data Set Config (kiểm thử hướng dữ liệu).
- Có Timer (Think-time thực tế) giữa các thao tác.
- Có JSON PostProcessor trích xuất token, không hardcode token Bearer.
- Có Response Assertion / JSON Assertion cho các sampler.
- 3 kịch bản chính (Load, Stress, Spike) bắt buộc dùng 3 loại Listener khác nhau.
- Bao phủ đủ 3 nhóm Endpoint: Auth-heavy, Read-heavy, Transactional.

Cách dùng:
  python validate_jmx.py test-plans/*.jmx
"""

import re
import sys
import xml.etree.ElementTree as ET
from datetime import datetime
from itertools import combinations
from pathlib import Path

STUDENT_ID = "23120138"
FILENAME_REGEX = re.compile(rf"^{STUDENT_ID}_(Load|Stress|Spike|Endurance)_(\d{{8}})\.jmx$")

# Danh mục các loại Listener phổ biến trong JMeter
LISTENERS_MAP = {
    "ViewResultsFullVisualizer": "View Results Tree",
    "SummaryReport": "Summary Report",
    "StatVisualizer": "Aggregate Report",
    "TableVisualizer": "View Results in Table",
    "GraphVisualizer": "Graph Results",
    "RespTimeGraphVisualizer": "Response Time Graph",
    "SimpleDataWriter": "Simple Data Writer",
}

VALID_TIMERS = {
    "ConstantTimer", "UniformRandomTimer", "GaussianRandomTimer",
    "PoissonRandomTimer", "ConstantThroughputTimer"
}

VALID_ASSERTIONS = {
    "ResponseAssertion", "JSONPathAssertion", "DurationAssertion", "SizeAssertion"
}

VALID_EXTRACTORS = {
    "JSONPostProcessor", "RegexExtractor", "BoundaryExtractor", "XPath2Extractor"
}


def validate_single_jmx(path):
    p = Path(path)
    errors, warnings, info = [], [], {}

    # 1. Kiểm tra quy ước đặt tên file
    match = FILENAME_REGEX.match(p.name)
    if not match:
        errors.append(f"Tên file sai quy ước: '{p.name}'. Cần: {STUDENT_ID}_{{Load|Stress|Spike|Endurance}}_{{YYYYMMDD}}.jmx")
        scenario = None
    else:
        scenario = match.group(1)
        date_str = match.group(2)
        try:
            datetime.strptime(date_str, "%Y%m%d")
        except ValueError:
            errors.append(f"Ngày không hợp lệ trong tên file: '{date_str}'")
    info["scenario"] = scenario

    # 2. Đọc và phân tích cây XML của JMX
    try:
        content = p.read_text(encoding="utf-8", errors="ignore")
        root = ET.fromstring(content)
    except Exception as e:
        errors.append(f"Không thể phân tích cú pháp XML của file: {e}")
        return errors, warnings, info

    def get_testclass(elem):
        return elem.get("testclass", "")

    samplers = [e for e in root.iter() if get_testclass(e) == "HTTPSamplerProxy"]
    csv_sets = [e for e in root.iter() if get_testclass(e) == "CSVDataSet"]
    assertions = [e for e in root.iter() if get_testclass(e) in VALID_ASSERTIONS]
    timers = [e for e in root.iter() if get_testclass(e) in VALID_TIMERS]
    extractors = [e for e in root.iter() if get_testclass(e) in VALID_EXTRACTORS]

    listeners = {
        LISTENERS_MAP[e.get("guiclass")]
        for e in root.iter()
        if get_testclass(e) == "ResultCollector" and e.get("guiclass") in LISTENERS_MAP
    }
    info["listeners"] = listeners

    # 3. Kiểm tra các thành phần cấu hình bắt buộc
    if not samplers:
        errors.append("Không có HTTP Sampler nào trong kịch bản!")
    if not csv_sets:
        errors.append("Thiếu CSV Data Set Config (Đề bài yêu cầu kiểm thử hướng dữ liệu từ file CSV).")
    if not listeners:
        errors.append("Không tìm thấy Listener báo cáo nào (cần Summary Report, Aggregate Report hoặc Table).")

    if samplers and len(assertions) < len(samplers):
        warnings.append(f"Số lượng Assertion ({len(assertions)}) ít hơn số Sampler ({len(samplers)}). Cần assert đầy đủ kết quả.")

    if not timers:
        warnings.append("Thiếu Timer (Think-time)! Virtual Users sẽ gửi request liên tục không giống người dùng thật.")

    if not extractors:
        warnings.append("Không có Extractor (JSONPostProcessor)! Kiểm tra xem token hoặc ID có bị hardcode không.")

    # 4. Kiểm tra hardcode Bearer token
    if re.search(r"Bearer\s+ey[A-Za-z0-9_\-.]+", content):
        errors.append("PHÁT HIỆN HARDCODE BEARER TOKEN! Phải dùng biến trích xuất từ login response (ví dụ: ${token}).")

    # 5. Phân tích Thread Group và Ramp-up
    for e in root.iter():
        if "ThreadGroup" in get_testclass(e):
            props = {x.get("name", ""): (x.text or "") for x in e if x.tag.endswith("Prop")}
            threads = props.get("ThreadGroup.num_threads", "?")
            ramp = props.get("ThreadGroup.ramp_time", "?")
            info.setdefault("thread_groups", []).append((e.get("testname", "ThreadGroup"), threads, ramp))

            # Spike test cho phép ramp = 0 hoặc 1s; còn Load/Stress bắt buộc có ramp-up hợp lý
            if scenario in ("Load", "Stress"):
                try:
                    if int(ramp) <= 1 and int(threads) > 10:
                        warnings.append(f"Kịch bản {scenario} có {threads} threads nhưng ramp-up chỉ {ramp}s (gây sốc server ảo).")
                except ValueError:
                    pass

    # 6. Kiểm tra đường dẫn endpoint API
    paths = [x.text for x in root.iter() if x.tag == "stringProp" and x.get("name") == "HTTPSampler.path" and x.text]
    info["paths"] = paths

    has_auth = any("/api/login" in p for p in paths)
    has_read = any("/api/products" in p for p in paths)
    has_trans = any(("/api/cart" in p or "/api/checkout" in p) for p in paths)

    if not has_auth:
        warnings.append("Kịch bản có thể thiếu nhóm Auth-heavy (/api/login)")
    if not has_read:
        warnings.append("Kịch bản có thể thiếu nhóm Read-heavy (/api/products)")
    if not has_trans:
        warnings.append("Kịch bản có thể thiếu nhóm Transactional (/api/cart hoặc /api/checkout)")

    return errors, warnings, info


def main(file_paths):
    if not file_paths:
        sys.exit("Cách dùng: python validate_jmx.py test-plans/*.jmx")

    has_fatal_error = False
    all_results = {}

    for f in file_paths:
        errors, warnings, info = validate_single_jmx(f)
        all_results[f] = info
        p = Path(f)

        print("\n" + "=" * 70)
        print(f" KIỂM TRA FILE: {p.name}")
        print("=" * 70)
        print(f"  Loại kịch bản     : {info.get('scenario')}")
        print(f"  Listeners tìm thấy: {list(info.get('listeners', []))}")
        print("  Cấu hình ThreadGroups:")
        for name, th, r in info.get("thread_groups", []):
            print(f"    - '{name}': {th} threads, ramp-up: {r}s")
        print("  Endpoints thực thi:")
        for path in info.get("paths", []):
            print(f"    - {path}")

        for w in warnings:
            print(f"  ⚠️  [CẢNH BÁO] {w}")
        for e in errors:
            print(f"  ❌ [LỖI]     {e}")
            has_fatal_error = True

    # Kiểm tra phân bổ 3 Listener khác nhau giữa 3 kịch bản chính
    core_scenarios = {k: v for k, v in all_results.items() if v.get("scenario") in ("Load", "Stress", "Spike")}
    if len(core_scenarios) >= 2:
        print("\n" + "-" * 70)
        print(" KIỂM TRA TÍNH ĐỘC LẬP CỦA 3 LISTENER BÁO CÁO (TASK 1)")
        print("-" * 70)
        for (f1, i1), (f2, i2) in combinations(core_scenarios.items(), 2):
            overlap = i1.get("listeners", set()) & i2.get("listeners", set())
            if overlap:
                print(f"  ❌ [LỖI TRÙNG LẶP] Listener {overlap} bị dùng chung giữa '{Path(f1).name}' và '{Path(f2).name}'!")
                has_fatal_error = True
            else:
                print(f"  ✅ Không trùng Listener giữa '{Path(f1).name}' và '{Path(f2).name}'")

    print("\n" + "=" * 70)
    if has_fatal_error:
        print(" KẾT QUẢ: CÓ LỖI VI PHẠM RÀNG BUỘC! Cần sửa trước khi chạy kiểm thử thật.")
        sys.exit(1)
    else:
        print(" KẾT QUẢ: HỢP LỆ VÀ SẴN SÀNG THỰC THI (PASS 100%)")
        sys.exit(0)


if __name__ == "__main__":
    main(sys.argv[1:])
