# Human Review Checklist for AI-Generated Playwright Tests

Use this checklist after the first multi-browser test run to catch common AI-generated defects:

1. **Async Network Synchronization**
   - Never assert UI success/failure immediately after clicking Submit if an API call is triggered.
   - Wrap the click in `Promise.all([page.waitForResponse(...), button.click()])` and verify HTTP status codes (`< 400` vs `>= 400`).

2. **React State / DOM Commit Timing (Prevent False Positives)**
   - `expect(locator).toHaveText(oldValue)` passes immediately if React has not committed a pending re-render yet (especially after `window.alert()`).
   - First assert a DOM change caused by the same state update (e.g., row 0 shows the new name) before asserting that another element (e.g., row 1) remained unchanged.

3. **SPA Auth Hydration Race (WebKit)**
   - Never call `page.goto('/')` unnecessarily after login if the app already redirected to `/`; reloading resets React `AuthContext` `user` to `null` until `/api/users/me` resolves.
   - Always await a visible authenticated header element (e.g., `Thoát` / `Logout`) before interacting with protected flows.

4. **HTML5 Constraint Validation**
   - Checking `el.checkValidity() === false` alone is insufficient. Also assert `el.validationMessage.length > 0` and verify via `page.on('request', ...)` that no submit API request was fired.

5. **Whitespace / Exact Text Matching**
   - Avoid `locator.filter({ hasText: '   ' })` because substring matching matches normal multi-word text. Assert HTTP `>= 400` and verify exact row count unchanged instead.
