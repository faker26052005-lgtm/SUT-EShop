import { Locator, Page } from '@playwright/test';

export class LoginPage {
  readonly page: Page;
  readonly usernameInput: Locator;
  readonly passwordInput: Locator;
  readonly signInButton: Locator;
  readonly errorBox: Locator;
  readonly logoutButton: Locator;

  constructor(page: Page) {
    this.page = page;
    this.usernameInput = page.locator('form div:has(> label:text-is("Username")) input');
    this.passwordInput = page.locator('form div:has(> label:text-is("Mật khẩu")) input');
    this.signInButton = page.getByRole('button', { name: 'Sign In' });
    this.errorBox = page.locator('div.bg-red-100.text-red-700');
    this.logoutButton = page.getByRole('button', { name: 'Thoát' });
  }

  async goto(): Promise<void> {
    await this.page.goto('/login');
  }

  async fillCredentials(username: string, password: string): Promise<void> {
    await this.usernameInput.fill(username);
    await this.passwordInput.fill(password);
  }

  async submit(): Promise<void> {
    await this.signInButton.click();
  }
}
