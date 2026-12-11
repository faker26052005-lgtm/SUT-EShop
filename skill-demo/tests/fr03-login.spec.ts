import { test, expect } from '@playwright/test';
import { LoginPage } from '../pages/LoginPage';
import { loadJsonData } from '../utils/dataLoader';

interface LoginTestCase {
  id: string;
  category: string;
  title: string;
  username: string;
  password: string;
  expected: {
    outcome: 'success' | 'error' | 'html5_invalid' | 'masking_check';
    redirectPath?: string;
    headerIndicator?: string;
    errorText?: string;
    invalidField?: 'username' | 'password';
    expectedInputType?: string;
  };
}

const testCases = loadJsonData<LoginTestCase>('fr03-login.json');

test.describe('FR-03: Customer Login (Data-Driven)', () => {
  for (const tc of testCases) {
    test(`[${tc.id}] (${tc.category}) ${tc.title}`, async ({ page }) => {
      const loginPage = new LoginPage(page);
      let loginApiCalled = false;
      page.on('request', (req) => {
        if (req.url().includes('/api/login') && req.method() === 'POST') {
          loginApiCalled = true;
        }
      });

      await loginPage.goto();

      // Assertion Pattern 1: URL & Form Element Visibility
      await expect(page).toHaveURL(/\/login$/);
      await expect(loginPage.usernameInput).toBeVisible();
      await expect(loginPage.passwordInput).toBeVisible();
      await expect(loginPage.signInButton).toBeVisible();

      if (tc.expected.outcome === 'masking_check') {
        // Assertion Pattern 2: Input Attribute Verification
        await expect(
          loginPage.passwordInput,
          'Password input must mask characters with type="password"'
        ).toHaveAttribute('type', tc.expected.expectedInputType ?? 'password');
        return;
      }

      await loginPage.fillCredentials(tc.username, tc.password);

      if (tc.expected.outcome === 'html5_invalid') {
        const targetInput =
          tc.expected.invalidField === 'username'
            ? loginPage.usernameInput
            : loginPage.passwordInput;

        // Assertion Pattern 2 & 3: HTML5 Constraint Validation + Zero Network Trigger
        const isInvalid = await targetInput.evaluate((el: HTMLInputElement) => !el.checkValidity());
        const valMsg = await targetInput.evaluate((el: HTMLInputElement) => el.validationMessage);

        expect(isInvalid).toBe(true);
        expect(valMsg.length).toBeGreaterThan(0);

        await loginPage.submit();
        expect(loginApiCalled).toBe(false);
        await expect(page).toHaveURL(/\/login$/);
        return;
      }

      // Submit credentials and synchronize with backend API response
      const [response] = await Promise.all([
        page.waitForResponse(
          (res) => res.url().includes('/api/login') && res.request().method() === 'POST'
        ),
        loginPage.submit(),
      ]);

      if (tc.expected.outcome === 'success') {
        // Assertion Pattern 3: HTTP status, SPA Redirect & Authenticated Header State
        expect(response.status()).toBe(200);
        await expect(page).toHaveURL(/\/$/);
        await expect(loginPage.logoutButton).toBeVisible();
      } else {
        // Assertion Pattern 3: Negative HTTP rejection & Error Alert Text
        expect(response.status()).toBeGreaterThanOrEqual(400);
        await expect(page).toHaveURL(/\/login$/);
        await expect(loginPage.errorBox).toBeVisible();
        await expect(loginPage.errorBox).toContainText(tc.expected.errorText ?? '');
      }
    });
  }
});
