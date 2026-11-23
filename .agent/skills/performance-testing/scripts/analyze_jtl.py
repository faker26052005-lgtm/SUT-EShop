#!/usr/bin/env python3
"""Analyze JMeter raw .jtl logs accurately, separating HTTP samplers from TransactionControllers."""

import argparse
import collections
import csv
import math
from pathlib import Path


def percentile(sorted_vals: list[int], p: float) -> float:
    if not sorted_vals:
        return 0.0
    k = (len(sorted_vals) - 1) * p
    f, c = math.floor(k), math.ceil(k)
    return float(sorted_vals[int(k)]) if f == c else sorted_vals[f] * (c - k) + sorted_vals[c] * (k - f)


def analyze_file(jtl_path: Path, tx_prefix: str = "E2E") -> str:
    with jtl_path.open(encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    if not rows:
        return f"## {jtl_path.name}\n_Empty JTL file._\n"

    by_label = collections.defaultdict(list)
    http_rows = []
    codes = collections.Counter()
    failures = collections.Counter()
    ts_min, ts_max = None, None

    for r in rows:
        ts, el = int(r["timeStamp"]), int(r["elapsed"])
        ok = r["success"] == "true"
        lbl = r["label"]
        by_label[lbl].append((el, ok))
        is_tx = r.get("responseMessage", "").startswith("Number of samples in transaction") or lbl.startswith(tx_prefix)
        if not is_tx:
            http_rows.append((el, ok))
            codes[r["responseCode"] or "NONE"] += 1
            ts_min = ts if ts_min is None else min(ts_min, ts)
            ts_max = ts + el if ts_max is None else max(ts_max, ts + el)
        if not ok:
            failures[(lbl, r["responseCode"], r["failureMessage"][:120])] += 1

    dur_s = max(((ts_max or 0) - (ts_min or 0)) / 1000.0, 0.001)
    http_times = sorted(x[0] for x in http_rows)
    http_errs = sum(1 for x in http_rows if not x[1])
    lines = [
        f"## {jtl_path.name}",
        f"- **Duration**: `{dur_s:.1f}s` | **HTTP Samples**: `{len(http_rows)}` | **RPS**: `{len(http_rows) / dur_s:.2f} req/s`",
        f"- **HTTP Summary**: `Avg={sum(http_times)/len(http_times):.1f} ms` | `p95={percentile(http_times, 0.95):.1f} ms` | `p99={percentile(http_times, 0.99):.1f} ms` | `Max={http_times[-1]} ms` | `Errors={http_errs} ({http_errs*100/len(http_rows):.2f}%)`",
        f"- **Status Codes**: `{dict(codes)}`",
        "",
        "| Label | Samples | Err (%) | Avg (ms) | p50 (ms) | p95 (ms) | p99 (ms) | Max (ms) |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for lbl in sorted(by_label):
        items = by_label[lbl]
        t = sorted(x[0] for x in items)
        e = sum(1 for x in items if not x[1])
        lines.append(
            f"| `{lbl}` | {len(items)} | {e} ({e*100/len(items):.2f}%) | {sum(t)/len(t):.1f} | {percentile(t,0.5):.1f} | {percentile(t,0.95):.1f} | {percentile(t,0.99):.1f} | {t[-1]} |"
        )
    if failures:
        lines.extend(["", "**Top Failure Reasons:**"])
        for (lbl, code, msg), cnt in failures.most_common(5):
            lines.append(f"- `{cnt}x` `{lbl}` (code=`{code}`): {msg}")
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze raw JMeter .jtl files into a verified Markdown report.")
    parser.add_argument("jtl_files", nargs="+", help="One or more .jtl files")
    parser.add_argument("--out", help="Optional Markdown output path")
    args = parser.parse_args()

    sections = ["# Automated JTL Performance Analysis Report", ""]
    for f in args.jtl_files:
        sections.append(analyze_file(Path(f)))
    report = "\n".join(sections)
    if args.out:
        out_path = Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(report, encoding="utf-8")
        print(f"Wrote report to {out_path}")
    else:
        print(report)


if __name__ == "__main__":
    main()
