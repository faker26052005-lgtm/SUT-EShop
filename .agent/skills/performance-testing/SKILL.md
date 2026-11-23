---
name: performance-testing
description: >-
  End-to-end JMeter performance testing and raw .jtl log analysis workflow.
  Use when designing, generating, validating, executing, and analyzing Load,
  Stepped Stress, Spike (Baseline-Burst-Recovery), and Endurance test plans
  for REST API endpoint groups without overwriting existing test suites.
---

# Performance Testing & JTL Analysis Skill

## Overview
This skill standardizes the 6-step AI-assisted performance testing workflow so it can be reused on any REST API endpoint group with built-in Human Review guards and anti-hallucination `.jtl` verification.

All generated artifacts are isolated per suite under `tests/performance/skill-runs/<suite>/` (`data/`, `plans/`, `results/`) so existing suites are never overwritten.

## Quick One-Command End-to-End Execution
To generate CSVs + 4 `.jmx` plans, validate XML, run JMeter CLI, and produce the Markdown `.jtl` analysis report in **one single command**:

```powershell
python .agent/skills/performance-testing/scripts/run_skill_e2e.py `
  --spec .agent/skills/performance-testing/examples/admin-catalog-crud.json `
  --suite admin-catalog-crud `
  --student-id 23120183 `
  --profile quick `
  --scenarios Load Stress Spike Endurance
```

## Workflow (Step-by-Step)

### Step 1: Define the Endpoint Group Spec
Inspect the SUT source code to confirm exact routes, ports, HTTP methods, auth requirements, response fields, and lockout rules. Create a JSON spec following [examples/read-heavy-catalog.json](./examples/read-heavy-catalog.json).

### Step 2: Generate CSV Data & 4 JMeter Plans
Run `scripts/generate_plans.py` to generate quoted CSV data and all 4 `.jmx` plans (`Load`, `Stress`, `Spike`, `Endurance`):
- `--profile standard`: `Load` (80u/120s), `Stress` (100→200→400→600u/120s), `Spike` (40u base + 560u burst/120s), `Endurance` (320u/600s).
- `--profile quick`: Fast 20–40s versions of all 4 scenarios for rapid verification or live demos.

```powershell
python .agent/skills/performance-testing/scripts/generate_plans.py `
  --spec .agent/skills/performance-testing/examples/read-heavy-catalog.json `
  --suite read-heavy-catalog `
  --student-id 23120183 `
  --profile quick
```

### Step 3: Validate XML & Human Review
Run `scripts/inspect_jmx.py` to verify XML well-formedness and review the test tree against [references/human-review-checklist.md](./references/human-review-checklist.md):

```powershell
python .agent/skills/performance-testing/scripts/inspect_jmx.py tests/performance/skill-runs/read-heavy-catalog/plans
```

### Step 4: Execute JMeter CLI Against Clean SUT
Ensure the SUT is running on a clean database, then run JMeter in non-GUI mode (`-n`) and generate the HTML Dashboard Report (`-e -o`):

```powershell
Push-Location tests/performance/skill-runs/read-heavy-catalog/plans
jmeter -n -t 23120183_Load_<YYYYMMDD>.jmx -l ../results/Load.jtl -e -o ../results/Load_html
Pop-Location
```

### Step 5: Analyze Raw `.jtl` Logs (Anti-Hallucination)
Run `scripts/analyze_jtl.py` to compute exact `RPS`, `Avg`, `p50`, `p90`, `p95`, `p99`, `Max`, HTTP status breakdown, and SLA `failureMessage` counts (separating HTTP samplers from `TransactionController` summary rows):

```powershell
python .agent/skills/performance-testing/scripts/analyze_jtl.py `
  tests/performance/skill-runs/read-heavy-catalog/results/*.jtl `
  --out tests/performance/skill-runs/read-heavy-catalog/results/analysis_report.md
```

### Step 6: Human Critique & Optimization Audit
Before finalizing any report:
1. Verify every claimed error rate against `responseCode` vs `failureMessage` (never confuse `DurationAssertion` SLA breaches with HTTP 5xx/403).
2. Check tail percentiles (`p95`, `p99`) and `TransactionController` E2E totals rather than relying on `Avg`.
3. Cross-check every proposed optimization against actual SUT code (`server.js` / `database.js`) to classify each as **feasible** or **hallucinated**.
