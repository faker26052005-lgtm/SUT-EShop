# Human Review Checklist for JMeter Test Plans & AI Log Analysis

1. **Spike Test Structure**: Must include **Baseline** (pre-spike), **Spike Burst**, and **Recovery** (post-spike) phases using `delay` + `duration` ThreadGroups, not a single isolated `loops=N` burst.
2. **Stepped Stress Load**: Must ramp up in steps (e.g., `100 → 200 → 400 → 600` users) to isolate the exact knee/breaking point.
3. **Once Only Auth**: Place login inside `OnceOnlyController` so repeated logins do not create an artificial DB bottleneck.
4. **No Cascading Failures**: Never use valid IDs (like `1`) as extractor defaults; use `NOT_FOUND` / `INVALID_ID` guarded by `IfController` (`__jexl3`).
5. **No Zero-Sampler Busy-Loop**: When `OnceOnlyController` fails, add a fallback `TestAction` (`Pause 1000ms`) in an `IfController` so threads do not spin at 100% CPU without timers.
6. **Clean & Quoted Data**: Quote CSV fields (`quotedData=true`), use `${__UUID}` for unique names, and add `DELETE` cleanup steps (or DB reset) to prevent database bloat.
7. **Strong Assertions**: Combine HTTP `200` checks with `Substring` (`test_type=16`, not Regex `2`) body checks, `DurationAssertion` SLAs, and a `TransactionController` (`includeTimers=false`, `parent=false`).
8. **Non-Appending Logs**: Append `${__time(yyyyMMdd_HHmmss)}` to Listener `.jtl` filenames so re-runs never mix old and new metrics.
