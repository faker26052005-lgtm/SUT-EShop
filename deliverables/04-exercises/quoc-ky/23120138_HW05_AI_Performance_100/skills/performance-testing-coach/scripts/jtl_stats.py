#!/usr/bin/env python3
"""Công cụ tính toán số liệu hiệu năng chuẩn từ file log .jtl (CSV) của Apache JMeter.

Chức năng:
- Đọc file .jtl thô (hỗ trợ cả header mặc định của JMeter).
- Tính toán chính xác các chỉ số: Elapsed (Response Time), Latency (TTFB), Connect Time, Throughput, Error Rate.
- Tính toán các giá trị Percentile: Min, Median (p50), p90, p95, p99, Max.
- Phân tích chi tiết theo từng Endpoint Label và phân tích theo Cửa sổ thời gian trượt (Time Windows).
- Xuất dữ liệu ra màn hình bảng biểu và lưu ra file JSON để làm Ground Truth.

Cách dùng:
  python jtl_stats.py <file.jtl> [--window 60] [--json out.json]
"""

import argparse
import csv
import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path


def calculate_percentile(sorted_vals, p):
    """Tính giá trị Percentile p% từ danh sách đã sắp xếp."""
    if not sorted_vals:
        return 0
    k = max(0, math.ceil(p / 100 * len(sorted_vals)) - 1)
    return sorted_vals[k]


def load_jtl(path):
    """Đọc và trích xuất các cột dữ liệu quan trọng từ file log .jtl."""
    rows = []
    p = Path(path)
    if not p.exists() or p.stat().st_size == 0:
        return rows

    with open(p, newline="", encoding="utf-8", errors="ignore") as f:
        reader = csv.DictReader(f)
        for r in reader:
            try:
                # Trích xuất các trường dữ liệu tiêu chuẩn
                ts = int(r.get("timeStamp", 0))
                elapsed = int(r.get("elapsed", 0))
                latency = int(r.get("Latency", 0)) if "Latency" in r else 0
                connect = int(r.get("Connect", 0)) if "Connect" in r else 0
                bytes_sent = int(r.get("bytes", 0)) if "bytes" in r else 0
                label = r.get("label", "unknown").strip()
                code = str(r.get("responseCode", "0")).strip()
                success_str = str(r.get("success", "true")).strip().lower()
                ok = success_str in ("true", "1")

                rows.append({
                    "ts": ts,
                    "elapsed": elapsed,
                    "latency": latency,
                    "connect": connect,
                    "bytes": bytes_sent,
                    "label": label,
                    "code": code,
                    "ok": ok,
                })
            except (ValueError, KeyError):
                continue
    return rows


def summarize_metrics(rows):
    """Tổng hợp toàn bộ chỉ số thống kê từ danh sách request rows."""
    if not rows:
        return {}

    n = len(rows)
    el = sorted(r["elapsed"] for r in rows)
    lat = sorted(r["latency"] for r in rows)
    con = sorted(r["connect"] for r in rows)

    start_ts = min(r["ts"] for r in rows)
    end_ts = max(r["ts"] + r["elapsed"] for r in rows)
    dur_sec = max((end_ts - start_ts) / 1000.0, 0.001)

    errors = sum(1 for r in rows if not r["ok"])
    err_pct = round(100.0 * errors / n, 2)
    codes = dict(Counter(r["code"] for r in rows).most_common())

    return {
        "samples": n,
        "errors": errors,
        "error_pct": err_pct,
        "duration_s": round(dur_sec, 2),
        "throughput_rps": round(n / dur_sec, 2),
        "avg_ms": round(sum(el) / n, 1),
        "min_ms": el[0],
        "median_ms": calculate_percentile(el, 50),
        "p90_ms": calculate_percentile(el, 90),
        "p95_ms": calculate_percentile(el, 95),
        "p99_ms": calculate_percentile(el, 99),
        "max_ms": el[-1],
        "avg_latency_ms": round(sum(lat) / n, 1),
        "p95_latency_ms": calculate_percentile(lat, 95),
        "avg_connect_ms": round(sum(con) / n, 1),
        "max_connect_ms": con[-1] if con else 0,
        "codes": codes,
    }


def analyze_by_window(rows, size_s):
    """Chia nhỏ dữ liệu thành các cửa sổ thời gian trượt (Sliding Windows) size_s giây."""
    if not rows:
        return []
    t0 = min(r["ts"] for r in rows)
    buckets = defaultdict(list)
    for r in rows:
        idx = (r["ts"] - t0) // (size_s * 1000)
        buckets[idx].append(r)

    out = []
    for k in sorted(buckets.keys()):
        b_rows = buckets[k]
        s = summarize_metrics(b_rows)
        out.append({
            "window_idx": k,
            "window_start_s": k * size_s,
            "samples": s["samples"],
            "rps": round(s["samples"] / size_s, 2),
            "avg_ms": s["avg_ms"],
            "p95_ms": s["p95_ms"],
            "error_pct": s["error_pct"],
        })
    return out


def main():
    ap = argparse.ArgumentParser(description="Tính toán số liệu hiệu năng chuẩn từ file log .jtl")
    ap.add_argument("jtl", help="Đường dẫn tới file log .jtl")
    ap.add_argument("--window", type=int, default=0, help="Kích thước cửa sổ trượt (tính bằng giây)")
    ap.add_argument("--json", help="Đường dẫn file JSON để ghi kết quả Ground Truth")
    args = ap.parse_args()

    rows = load_jtl(args.jtl)
    if not rows:
        sys.exit(f"LỖI: Không đọc được dữ liệu hợp lệ nào từ {args.jtl}. Hãy kiểm tra định dạng file.")

    overall = summarize_metrics(rows)
    labels = sorted({r["label"] for r in rows})
    by_label = {lb: summarize_metrics([r for r in rows if r["label"] == lb]) for lb in labels}
    windows = analyze_by_window(rows, args.window) if args.window > 0 else []

    # In kết quả tổng quan
    print("\n" + "=" * 65)
    print(" BÁO CÁO THỐNG KÊ HIỆU NĂNG TỔNG QUAN (GROUND TRUTH)")
    print("=" * 65)
    print(f"Tổng số Requests (Samples) : {overall['samples']}")
    print(f"Tổng số Lỗi (Errors)       : {overall['errors']} ({overall['error_pct']}%)")
    print(f"Thời gian chạy (Duration)  : {overall['duration_s']} giây")
    print(f"Thông lượng (Throughput)   : {overall['throughput_rps']} req/sec (RPS)")
    print("-" * 65)
    print(f"Response Time Avg          : {overall['avg_ms']} ms")
    print(f"Response Time Median (P50) : {overall['median_ms']} ms")
    print(f"Response Time P90          : {overall['p90_ms']} ms")
    print(f"Response Time P95 (SLA)    : {overall['p95_ms']} ms")
    print(f"Response Time P99          : {overall['p99_ms']} ms")
    print(f"Response Time Min / Max    : {overall['min_ms']} ms / {overall['max_ms']} ms")
    print("-" * 65)
    print(f"Latency TTFB (Avg / P95)   : {overall['avg_latency_ms']} ms / {overall['p95_latency_ms']} ms")
    print(f"Connect Time (Avg / Max)   : {overall['avg_connect_ms']} ms / {overall['max_connect_ms']} ms")
    print(f"Mã phản hồi (HTTP Codes)   : {overall['codes']}")

    # In chi tiết theo từng Endpoint
    print("\n" + "=" * 88)
    print(f"{'Endpoint Label':<30} {'Samples':>8} {'Err%':>7} {'Avg(ms)':>8} {'P95(ms)':>8} {'P99(ms)':>8} {'RPS':>8}")
    print("=" * 88)
    for lb, s in by_label.items():
        print(f"{lb[:30]:<30} {s['samples']:>8} {s['error_pct']:>7} {s['avg_ms']:>8} {s['p95_ms']:>8} {s['p99_ms']:>8} {s['throughput_rps']:>8}")

    # In theo cửa sổ thời gian (nếu có yêu cầu)
    if windows:
        print("\n" + "=" * 65)
        print(f" PHÂN TÍCH THEO CỬA SỔ THỜI GIAN TRƯỢT ({args.window}s)")
        print("=" * 65)
        print(f"{'Thời điểm(s)':>12} {'Samples':>10} {'RPS':>10} {'Avg(ms)':>10} {'P95(ms)':>10} {'Err%':>8}")
        for w in windows:
            print(f"{w['window_start_s']:>12} {w['samples']:>10} {w['rps']:>10} {w['avg_ms']:>10} {w['p95_ms']:>10} {w['error_pct']:>8}")

    # Ghi file JSON nếu có tham số --json
    if args.json:
        export_data = {
            "source_file": args.jtl,
            "overall": overall,
            "labels": by_label,
            "windows": windows,
        }
        with open(args.json, "w", encoding="utf-8") as f:
            json.dump(export_data, f, ensure_ascii=False, indent=2)
        print(f"\n[OK] Đã ghi dữ liệu Ground Truth đầy đủ vào: {args.json}")


if __name__ == "__main__":
    main()
