const { test, expect, visit, cards } = require('./store');

for (const [id, term, width] of [['SEA01', 'loafer', 390], ['SEA02', 'zzqa849123', 1440]]) {
  test(id + ' Tìm ' + term + ' ở ' + width + 'px', async ({ page }) => {
    await page.setViewportSize({ width, height: 844 });
    await visit(page, '/');
    expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(width);
    await page.waitForLoadState('load');
    const limited = await page.evaluate(() => window.noPS === false && navigator.webdriver);
    console.log('Limited initialization:', limited);
    test.skip(limited, 'Blocked: Mulgati disables Wanda.init in this automated session');
    await page.locator('button.js-open-search-drawer:visible').first().click();
    const input = page.locator('form[action="/search"] input[name=q]');
    await expect(page.locator("#search-drawer")).toHaveAttribute("aria-hidden", "false");
    await input.fill(term);
    await input.press('Enter');
    await expect(page).toHaveURL(url => url.pathname === '/search' && url.searchParams.get('q') === term);
  });

  test(id.replace("SEA", "RES") + " Kết quả " + term, async ({ page }) => {
    await page.setViewportSize({ width, height: 844 });
    await visit(page, "/search?type=product&q=" + encodeURIComponent(term));
    expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(width);
    await expect(page).toHaveTitle(new RegExp(term, "i"));
    if (id === 'SEA01') {
      await expect(cards(page).first()).toHaveAttribute('aria-label', /loafer/i);
    } else {
      await expect(page.getByText('Không tìm thấy nội dung bạn yêu cầu', { exact: true })).toBeVisible();
      await expect(cards(page)).toHaveCount(0);
    }
  });
}
