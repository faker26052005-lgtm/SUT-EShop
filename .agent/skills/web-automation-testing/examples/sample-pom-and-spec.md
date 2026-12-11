# Reference Example: POM + JSON Data-Driven + Multi-Assertion Spec

## 1. Data File (`test-data/sample-login.json`)
```json
[
  {
    "id": "TC-LOGIN-01",
    "category": "Positive",
    "title": "Valid customer login redirects to Home",
    "email": "test@eshop.com",
    "password": "Test1234!",
    "expected": { "outcome": "success", "redirectPath": "/", "headerText": "Thoát" }
  },
  {
    "id": "TC-LOGIN-02",
    "category": "Negative",
    "title": "Wrong password shows error message and stays on /login",
    "email": "test@eshop.com",
    "password": "WrongPassword!",
    "expected": { "outcome": "error", "errorText": "Sai" }
  }
]
```

## 2. Page Object (`pages/LoginPage.ts`)
```ts
import { Locator, Page } from '@playwright/test';

export class LoginPage {
  readonly page: Page;
  readonly emailInput: Locator;
  readonly passwordInput: Locator;
  readonly submitButton: Locator;
  readonly errorAlert: Locator;
  readonly logoutButton: Locator;

  constructor(page: Page) {
    this.page = page;
    this.emailInput = page.locator('form div:has(> label:text-is("Username")) input');
    this.passwordInput = page.locator('form div:has(> label:text-is("Mật khẩu")) input');
    this.submitButton = page.getByRole('button', { name: 'Sign In' });
    this.errorAlert = page.locator('p.text-red-500, div.text-red-600');
    this.logoutButton = page.getByRole('button', { name: 'Thoát' });
  }

  async goto(): Promise<void> {
    await this.page.goto('/login');
  }

  async login(email: string, password: string): Promise<void> {
    await this.emailInput.fill(email);
    await this.passwordInput.fill(password);
    await this.submitButton.click();
  }
}
```

## 3. Data-Driven Spec (`tests/sample-login.spec.ts`)
```ts
import { test, expect } from '@playwright/test';
import { LoginPage } from '../pages/LoginPage';
import { loadJsonData } from '../utils/dataLoader';

interface LoginCase {
  id: string;
  category: string;
  title: string;
  email: string;
  password: string;
  expected: { outcome: 'success' | 'error'; redirectPath?: string; headerText?: string; errorText?: string };
}

const cases = loadJsonData<LoginCase>('sample-login.json');

test.describe('Sample Login (Data-Driven)', () => {
  for (const tc of cases) {
    test(`[${tc.id}] (${tc.category}) ${tc.title}`, async ({ page }) => {
      const loginPage = new LoginPage(page);
      await loginPage.goto();

      const [res] = await Promise.all([
        page.waitForResponse((r) => r.url().includes('/api/login') && r.request().method() === 'POST'),
        loginPage.login(tc.email, tc.password),
      ]);

      if (tc.expected.outcome === 'success') {
        expect(res.status()).toBe(200);
        await expect(page).toHaveURL(/\/$/);
        await expect(loginPage.logoutButton).toBeVisible();
      } else {
        expect(res.status()).toBeGreaterThanOrEqual(400);
        await expect(page).toHaveURL(/\/login/);
        await expect(loginPage.errorAlert).toContainText(tc.expected.errorText ?? '');
      }
    });
  }
});
```
