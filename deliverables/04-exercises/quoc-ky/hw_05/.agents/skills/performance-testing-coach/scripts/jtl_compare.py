#!/usr/bin/env python3
"""Công cụ đối chiếu phát biểu có số của AI với số liệu thực tế trong file log .jtl.

Phục vụ Task 2: AI Misinterpretation Hunt.

Cách dùng:
  python jtl_compare.py <file.jtl> <claims.json> [--tol 0.05]

Định dạng file claims.json:
[
  {
    "label": "ALL",
    "metric": "p95_ms",
    "claimed": 850,
    "source": "AI nhận xét đoạn 2",
    "note": "AI cho rằng p95 đạt 850ms"
  },
  {
    "label": "POST /api/login",
    "metric": "error_pct",
    "claimed": 0.0,
    "source": "AI bảng tóm tắt",
    "note": "AI bỏ qua các lỗi 403"
  }
]
"""

import argparse
import json
import sys
from pathlib import Path
from jtl_stats import load_jtl, summarize_metrics


def main():
    ap = argparse.ArgumentParser(description="Đối chất phát biểu của AI với số liệu log .jtl")
    ap.add_argument("jtl", help="Đường dẫn file .jtl thô")
    ap.add_argument("claims", help="Đường dẫn file JSON chứa các phát biểu cần kiểm tra của AI")
    ap.add_argument("--tol", type=float, default=0.05, help="Sai số tương đối cho phép (mặc định 0.05 = 5%%)")
    args = ap.parse_args()

    rows = load_jtl(args.jtl)
    if not rows:
        sys.exit(f"LỖI: Không có dữ liệu trong file {args.jtl}")

    claims_path = Path(args.claims)
    if not claims_path.exists():
        sys.exit(f"LỖI: Không tìm thấy file claims: {args.claims}")

    with open(claims_path, encoding="utf-8") as f:
        claims = json.load(f)

    print("\n" + "=" * 90)
    print(" BẢNG ĐỐI CHẤT PHÁT BIỂU CỦA AI VS SỐ LIỆU LOG .JTL THỰC TẾ (TASK 2 HUNT)")
    print("=" * 90)
    print("| Mục tiêu (Label / Metric) | Nguồn phát biểu | Giá trị AI | Giá trị thật (JTL) | Kết luận đối chất |")
    print("| :--- | :--- | :---: | :---: | :--- |")

    mismatches = 0
    for c in claims:
        target_label = c.get("label", "ALL")
        metric_name = c.get("metric", "")
        claimed_val = float(c.get("claimed", 0.0))
        source = c.get("source", "AI output")

        target_rows = rows if target_label == "ALL" else [r for r in rows if r["label"] == target_label]
        if not target_rows:
            status = "❌ ẢO GIÁC (Label không hề tồn tại trong log)"
            actual_val = "N/A"
            mismatches += 1
        else:
            stats = summarize_metrics(target_rows)
            if metric_name not in stats:
                status = "❌ ẢO GIÁC (Metric không hợp lệ)"
                actual_val = "N/A"
                mismatches += 1
            else:
                actual_val = stats[metric_name]
                base = abs(actual_val) if actual_val != 0 else 1.0
                diff = abs(claimed_val - actual_val) / base
                if diff <= args.tol:
                    status = "✅ KHỚP (Chấp nhận sai số nhỏ)"
                else:
                    status = "❌ LỆCH (Bắt được lỗi hiểu sai của AI!)"
                    mismatches += 1

        print(f"| `{target_label}` - `{metric_name}` | {source} | {claimed_val} | **{actual_val}** | {status} |")

    print("=" * 90)
    print(f"Tổng số phát biểu kiểm tra : {len(claims)}")
    print(f"Số lỗi sai lệch bắt được   : {mismatches}")
    if mismatches >= 2:
        print("[ĐẠT YÊU CẦU] Đã săn được ít nhất 2–3 lỗi hiểu sai của AI theo đúng quy định đề bài Task 2!")
    else:
        print("[CHÚ Ý] Cần bổ sung thêm các phát biểu sai của AI để đạt tối thiểu 2–3 lỗi theo yêu cầu.")


if __name__ == "__main__":
    main()
