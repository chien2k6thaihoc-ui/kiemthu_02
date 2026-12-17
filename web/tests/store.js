const { test, expect } = require('@playwright/test');

test.beforeEach(async ({ context }) => {
  // Chỉ đọc, chặn gửi biểu mẫu, theo dõi quảng cáo và video nặng.
  await context.route('**/*', route => {
    const req = route.request();
    const url = new URL(req.url());
    if (!['GET', 'HEAD'].includes(req.method()) || req.resourceType() === 'media'
        || /facebook|google-analytics|googletagmanager|doubleclick/.test(url.hostname)
        || (req.isNavigationRequest() && req.frame() === req.frame().page().mainFrame()
            && url.origin !== 'https://www.mulgati.com')) return route.abort();
    return route.continue();
  });
});

async function visit(page, path) {
  const response = await page.goto(path, { waitUntil: 'domcontentloaded' });
  console.log(response.status(), page.url());
  expect(response.ok()).toBeTruthy();
  expect(new URL(page.url()).pathname).toBe(new URL(path, page.url()).pathname);
}

const category = '/collections/giay-da-nam';
const cards = page => page.locator('a[href^="/products/"][aria-label]:visible');
module.exports = { test, expect, visit, category, cards };
