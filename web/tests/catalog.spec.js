const { test, expect, visit, category, cards } = require('./store');

test('NAV01 @smoke Trang chủ → Giày da nam', async ({ page }) => {
  await visit(page, '/');
  await expect(page).toHaveTitle(/Mulgati/i);
  await page.locator('a[href="' + category + '"]:visible').first().click();
  await expect(page).toHaveURL(category);
  await expect(page.locator('h1')).toHaveText(/giày da nam/i);
  await expect(cards(page).first()).toBeVisible();
});

test('PDP01 Đúng tên, giá và ảnh sản phẩm', async ({ page }) => {
  await visit(page, category);
  const link = cards(page).first();
  const name = await link.getAttribute('aria-label');
  const path = await link.getAttribute('href');
  expect(name.trim()).toBeTruthy();
  await link.click();
  await expect(page).toHaveURL(path);
  await expect(page.locator('h1')).toHaveText(name);
  await expect(page.locator('.current-price:visible').first()).toHaveText(/[1-9][\d.,]+\s*[₫đ]/i);
  const image = page.locator('img:visible').filter({ visible: true });
  await expect.poll(() => image.evaluateAll((images, title) =>
    images.some(img => img.alt.includes(title) && img.naturalWidth > 0), name)).toBe(true);
});

test('CAT01 Giá thấp đến cao', async ({ page }) => {
  await visit(page, category);
  const sort = page.locator('#collection-sort-by');
  const sorted = page.waitForResponse(r => r.url().includes('sortby=(price:product=asc)'));
  await sort.selectOption('price-ascending');
  expect((await sorted).ok()).toBeTruthy();
  await expect(sort).toHaveValue('price-ascending');
  const amounts = page.locator('.mulgati-product-card__price-current:visible');
  await expect(amounts.nth(2)).toBeVisible();
  await expect.poll(async () => {
    const prices = (await amounts.allTextContents()).map(s => Number(s.replace(/\D/g, '')));
    return prices.length >= 3 && prices.every((p, i) => p > 0 && (!i || p >= prices[i - 1]));
  }).toBe(true);
});

