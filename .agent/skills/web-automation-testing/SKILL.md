---
name: web-automation-testing
description: Reusable end-to-end Playwright web automation workflow. Guides the agent through DOM inspection, Page Object Model design, external Data-Driven test cases, multi-browser spec generation (Chromium/Firefox/WebKit), and Human Review stabilization.
---

# Web Automation Testing Skill (Playwright + POM + Data-Driven)

Use this skill whenever asked to automate end-to-end testing for a web feature from scratch or extend an existing Playwright suite.

## Output & Artifact Locations
All generated artifacts MUST be saved strictly inside `./skill-demo/` relative to the current workspace root, completely isolated from existing test suites:
- **Project Config:** `./skill-demo/playwright.config.ts`
- **Data Loader Helper:** `./skill-demo/utils/dataLoader.ts`
- **Page Objects:** `./skill-demo/pages/<Feature>Page.ts`
- **External Test Data:** `./skill-demo/test-data/<feature>.json` (or `.csv`)
- **Test Specs:** `./skill-demo/tests/<feature>.spec.ts`
- **DOM Survey & Audit Notes:** `./skill-demo/docs/DOM_Survey.md`
- **HTML Execution Report:** `./skill-demo/playwright-report/index.html`
- **Failure Screenshots & Traces:** `./skill-demo/test-results/`

## Mandatory Workflow (Aligned with CSC13003 `S12_Automation testing.pdf`)

### Step 0 — Automation Triage & Strategy
Before writing code, evaluate suitability against [references/S12_Automation testing.pdf](references/S12_Automation%20testing.pdf):
1. **Select suitable candidates:** Prioritize repetitive flows, multi-dataset (Data-Driven) tests, high-risk business logic, and multi-browser matrix scenarios.
2. **Exclude unsuitable cases:** Document and skip ad-hoc exploratory tests or unstable/frequently changing UI requirements instead of forcing brittle scripts.
3. **Read SRS & Specifications first:** Understand expected business rules and boundaries before inspecting the UI.

### Step 1 — Survey Real Source & DOM Selectors (Never Guess)
1. Locate and read the actual frontend component (`.jsx`/`.tsx`/`.html`) and backend endpoint (`server.js`/API routes) for the target feature.
2. Record exact DOM attributes (`id`, `name`, `type`, `placeholder`, `role`, `label` text, `htmlFor` presence, `table` headers) before writing any locator.
3. Prefer resilient locators in priority order: `getByRole()` -> `getByPlaceholder()` -> `getByLabel()` (only if `htmlFor` or `aria-label` exists) -> scoped CSS (`form div:has(> label:text-is("...")) input`).

### Step 2 — Design Page Object Model (`pages/<Feature>Page.ts`)
1. Encapsulate all locators and user flows (`goto()`, `fillForm()`, `submit()`) inside a dedicated Page Object class.
2. **Auth Hydration Guard:** If the app stores a JWT in `localStorage` and hydrates `user` asynchronously via `/api/users/me`, wait for an authenticated UI indicator (e.g., Logout button) after login and avoid redundant `page.goto()` reloads that reset SPA state.
3. **WebKit Navigation Guard:** Wait for `domcontentloaded` and `Promise.race([loginButton, dashboardMarker])` when handling client-side redirects.

### Step 3 — Prepare & Externalize Test Data (`./skill-demo/test-data/<feature>.json` or `.csv`)
Choose one of two branches depending on whether test cases already exist:
- **Branch A — Existing Test Data Provided:** If the user supplies `.csv`/`.json` test cases (e.g. from prior manual test design), map and normalize them directly into `./skill-demo/test-data/<feature>.json` (preserving IDs, inputs, and expected assertions).
- **Branch B — No Test Data Provided:** Apply the **`domain-testing`** and **`boundary-evaluation`** skills (Equivalence Partitioning + Boundary Value Analysis: `min-1`, `min`, `min+1`, `max-1`, `max`, `max+1`) against the SRS and source code to systematically generate **at least 12 test cases** covering **Positive**, **Negative**, **Boundary/Edge**, and **Security (e.g., XSS)** scenarios, and save them to `./skill-demo/test-data/<feature>.json`.

In both branches:
1. Store all inputs and expected outcomes in external `.json` or `.csv` files loaded via `./skill-demo/utils/dataLoader.ts`. **Zero hardcoded test data arrays** inside `.spec.ts`.
2. Include `browserName` in dynamic unique identifiers (e.g., `user_${browserName}_${Date.now()}@test.com`) to avoid cross-browser collisions.

### Step 4 — Generate Data-Driven Spec (`tests/<feature>.spec.ts`)
1. Loop over the loaded dataset (`for (const tc of testCases)`) and register one `test(...)` per case.
2. Attach traceability and student/author metadata via `test.info().annotations` (and custom HTML banner if required).
3. Use **at least 3 distinct assertion patterns**:
   - **URL / Navigation:** `expect(page).toHaveURL(...)`
   - **Visibility / State / Attribute:** `toBeVisible()`, `toBeDisabled()`, `toHaveAttribute(...)`, `toHaveValue(...)`
   - **Text / Count / Network / DOM Validity:** `toHaveText()`, `toContainText()`, `toHaveCount()`, `page.waitForResponse(...)` HTTP status checks, `el.checkValidity()` + `el.validationMessage`.
4. Clean up any created DB records in `afterEach` or at the end of positive tests so sequential runs remain isolated.

### Step 5 — Multi-Browser Execution
1. Run sequentially (`workers: 1` when sharing a local SQLite DB) across **Chromium, Firefox, and WebKit**.
2. Verify that every failure is a **real SUT defect** (reproducible across all 3 engines), not a browser-specific timing error.

### Step 6 — Human Review & Stabilization
Apply [references/human-review-checklist.md](references/human-review-checklist.md) to eliminate:
- False positives from unawaited `POST`/`PUT`/`DELETE` requests or React state updates (`TC` passes before DOM commits).
- WebKit-only hydration or navigation races.
- Weak negative assertions (always pair HTML5 `checkValidity() === false` with `validationMessage.length > 0` and `apiCalled === false`).
