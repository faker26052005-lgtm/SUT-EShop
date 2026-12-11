# DOM Survey & Strategy: FR-03 Customer Login (`/login`)

## 1. Source & Component Inspection
- **Route:** `http://localhost:5173/login`
- **Component File:** `frontend-web/src/pages/Login.jsx`
- **Backend Handler:** `backend/server.js:POST /api/login` (`email`, `password`)

## 2. DOM Selectors & Identified Attributes
- **Email/Username Field:** `form div:has(> label:text-is("Username")) input`
  - Attributes: `type="text"`, `required`, value bound to `email` state.
- **Password Field:** `form div:has(> label:text-is("Mật khẩu")) input`
  - Attributes: `type="text"` (⚠️ Defect: Should be `type="password"` to mask sensitive credentials), `required`.
- **Submit Button:** `getByRole('button', { name: 'Sign In' })`
- **Error Box:** `div.bg-red-100.text-red-700` with text "Đăng nhập thất bại. Vui lòng kiểm tra lại."
- **Authenticated Header Indicator:** `getByRole('button', { name: 'Thoát' })` on redirect to `/`.

## 3. Test Generation Strategy (Branch B — Domain & Boundary Analysis)
- **Positive Equivalence Classes:**
  - Standard customer account (`test@eshop.com` / `Test1234!`)
  - Admin account (`admin@eshop.com` / `Admin123!`)
- **Negative Equivalence Classes:**
  - Non-existent username
  - Incorrect password
  - Whitespace-only username
  - Empty username (HTML5 `required` constraint)
  - Empty password (HTML5 `required` constraint)
  - Both fields empty
- **Boundary / Edge / Security Scenarios:**
  - SQL Injection probe (`' OR '1'='1' --`)
  - Stored XSS payload in email field
  - Email case normalization (`TEST@ESHOP.COM`)
  - Security attribute assertion: Password input must mask characters (`type="password"`).
