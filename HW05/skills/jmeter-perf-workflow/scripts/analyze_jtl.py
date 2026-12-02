#!/usr/bin/env python3
"""Phan tich file .jtl (CSV) cua JMeter bang thu vien chuan cua Python.

Dung module csv nen doc dung ca dong loi co truong failureMessage nhieu dong (loi hay gap
khi tu viet script cat dong).

Cach dung:
  python analyze_jtl.py run.jtl --bucket 10 --out-prefix results/run
  python analyze_jtl.py run.jtl --bucket 5 --from-sec 120 --to-sec 810 --out-prefix results/endurance

Tao: <prefix>_timeline.csv (theo khoang thoi gian), <prefix>_endpoints.csv (theo endpoint),
va in ra: tong ket, loi theo loai va theo giay, uoc luong diem bao hoa.
Percentile tinh chinh xac tu cot elapsed (don vi ms, do phan giai 1 ms).
"""
import argparse
import csv
import statistics
import sys
from collections import Counter, defaultdict


def percentile(hist, n, p):
    need, c = -(-n * p // 1), 0
    for v in sorted(hist):
        c += hist[v]
        if c >= need:
            return v
    return 0


class Acc:
    def __init__(self):
        self.n = self.err = self.sum = self.max = self.thr = 0
        self.hist = Counter()

    def add(self, elapsed, ok, threads):
        self.n += 1
        self.sum += elapsed
        self.thr += threads
        self.err += 0 if ok else 1
        self.max = max(self.max, elapsed)
        self.hist[elapsed] += 1

    def row(self, width=None):
        r = {
            "samples": self.n, "errors": self.err,
            "avg_ms": round(self.sum / self.n, 1),
            "p90_ms": percentile(self.hist, self.n, 0.90),
            "p95_ms": percentile(self.hist, self.n, 0.95),
            "p99_ms": percentile(self.hist, self.n, 0.99),
            "max_ms": self.max,
        }
        if width:
            r["rps"] = round(self.n / width, 1)
            r["avg_threads"] = round(self.thr / self.n)
        return r


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("jtl")
    ap.add_argument("--bucket", type=int, default=10, help="do rong khoang thoi gian (giay)")
    ap.add_argument("--out-prefix", default=None, help="tien to file ket qua (mac dinh: ten file .jtl)")
    ap.add_argument("--from-sec", type=int, default=None, help="chi tinh thong ke tong ket tu giay nay")
    ap.add_argument("--to-sec", type=int, default=None, help="... den giay nay")
    a = ap.parse_args()
    prefix = a.out_prefix or a.jtl.rsplit(".", 1)[0]

    buckets, endpoints, summary = defaultdict(Acc), defaultdict(Acc), Acc()
    err_types, err_secs = Counter(), Counter()
    t0 = None
    with open(a.jtl, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            try:
                ts, el = int(r["timeStamp"]), int(r["elapsed"])
            except (KeyError, ValueError):
                continue
            if t0 is None:
                t0 = ts
            sec = (ts - t0) // 1000
            ok = r.get("success", "true") == "true"
            thr = int(r.get("allThreads") or 0)
            k = (sec // a.bucket) * a.bucket
            buckets[k].add(el, ok, thr)
            in_range = (a.from_sec is None or sec >= a.from_sec) and (a.to_sec is None or sec <= a.to_sec)
            if in_range:
                endpoints[r["label"]].add(el, ok, thr)
                summary.add(el, ok, thr)
            if not ok:
                err_types[(r.get("responseCode", ""), (r.get("responseMessage", "") or "")[:80])] += 1
                err_secs[sec] += 1

    if not summary.n:
        sys.exit("Khong co mau nao trong khoang da chon.")

    cols = ["sec", "samples", "rps", "avg_ms", "p90_ms", "p95_ms", "p99_ms", "max_ms", "errors", "avg_threads"]
    keys = sorted(buckets)
    with open(prefix + "_timeline.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, cols)
        w.writeheader()
        for k in keys:
            w.writerow({"sec": k, **buckets[k].row(a.bucket)})
    with open(prefix + "_endpoints.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, ["label", "samples", "errors", "avg_ms", "p90_ms", "p95_ms", "p99_ms", "max_ms"])
        w.writeheader()
        for lbl in sorted(endpoints):
            w.writerow({"label": lbl, **endpoints[lbl].row()})

    span = (a.to_sec if a.to_sec is not None else keys[-1] + a.bucket) - (a.from_sec or 0)
    s = summary.row()
    print("== Tong ket (%s) ==" % ("toan bo" if a.from_sec is None and a.to_sec is None else "giay %s-%s" % (a.from_sec, a.to_sec)))
    print("mau=%d loi=%d (%.2f%%) avg=%.1f ms p90=%d p95=%d p99=%d max=%d" % (
        s["samples"], s["errors"], 100.0 * s["errors"] / s["samples"], s["avg_ms"], s["p90_ms"], s["p95_ms"], s["p99_ms"], s["max_ms"]))
    print("Luu y: percentile tren mau thanh cong lan loi; mau loi (vi du bi tu choi ket noi) thuong rat nhanh va keo avg xuong.")
    if err_types:
        print("\n== Loi theo loai ==")
        for (code, msg), c in err_types.most_common(5):
            print("%6d  %s | %s" % (c, code, msg))
        print("Loi theo giay (top 10):", ", ".join("%ss:%d" % (k, v) for k, v in sorted(err_secs.items())[:10]))

    # Uoc luong diem bao hoa: khoang dau tien dat >= 95% throughput cao (trung vi cua 25% khoang cao nhat).
    mids = [(k, buckets[k].n / a.bucket, buckets[k].row(a.bucket)["avg_threads"]) for k in keys[1:-1]]
    if len(mids) >= 8:
        top = sorted((r for _, r, _ in mids), reverse=True)[: max(2, len(mids) // 4)]
        plateau = statistics.median(top)
        for k, r, thr in mids:
            if r >= 0.95 * plateau:
                print("\n== Diem bao hoa (uoc luong) ==\nThroughput cao nguyen ~%.0f req/s; dat >=95%% lan dau o giay %d (~%d VU, %.0f req/s)." % (plateau, k, thr, r))
                break
    print("\nDa ghi: %s_timeline.csv, %s_endpoints.csv" % (prefix, prefix))


if __name__ == "__main__":
    main()
