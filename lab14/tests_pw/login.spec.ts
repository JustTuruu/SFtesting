import { test, expect } from '@playwright/test';
import { pathToFileURL } from 'url';
import path from 'path';

// demo файлыг file:// URL болгоно (зам дахь зай, кирилл үсгийг зөв кодлоно)
const pageUrl = (name: string) => pathToFileURL(path.resolve(__dirname, '..', name)).href;

// Аль хуудсыг шалгахаа орчны хувьсагчаар сольно:
//   DEMO=demo-v2.html npx playwright test
const DEMO = process.env.DEMO ?? 'demo-v1.html';

test(`id локатор — ${DEMO}`, async ({ page }) => {
  await page.goto(pageUrl(DEMO));
  await page.locator('#loginBtn').click();
});

// Ажил 3: AI-ийн санал болгосон (self-healing) локатор — v2-ийн DOM-оос гаргасан.
// AI-ийн 1-р санал нь getByRole байсан (доорх семантик тесттэй ижил) тул энд
// self-healing хэрэгслийн ердийн гаралт болох DOM бүтэц/атрибут дээрх 2-р саналыг (~75%) авав.
// Засвар нь v2-ийн DOM-д зориулагдсан тул анхдагчаар v2 дээр ажиллана
// (HEALED_DEMO=demo-v1.html-ээр хуучин хуудсан дээр туршиж болно).
const HEALED_DEMO = process.env.HEALED_DEMO ?? 'demo-v2.html';
test(`self-healing локатор — ${HEALED_DEMO}`, async ({ page }) => {
  await page.goto(pageUrl(HEALED_DEMO));
  await page.locator('form.auth-form button[type="submit"]').click();
});

// Ажил 3: семантик локатор — хэрэглэгчийн хардаг role + нэрээр
test(`семантик локатор — ${DEMO}`, async ({ page }) => {
  await page.goto(pageUrl(DEMO));
  await page.getByRole('button', { name: 'Нэвтрэх' }).click();
});
