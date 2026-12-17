const { test, expect, visit } = require('./store');

test('CART01 @smoke Giỏ khách mới', async ({ page }) => {
  await visit(page, '/cart');
  await expect(page.getByText('Giỏ hàng của bạn đang trống.', { exact: true })).toBeVisible();
});

for (const [id, path] of [['ACC01', '/account/login'], ['ACC02', '/account/register']]) {
  test(id + ' Kiểm tra email trên ' + path, async ({ page }) => {
    await visit(page, path);
    const email = page.locator('input[name="customer[email]"]');
    await expect(page.locator('input[name="customer[password]"]')).toHaveAttribute('type', 'password');
    for (const [value, state] of [['', 'valueMissing'], ['abc', 'typeMismatch'], ['qa@example.org', 'valid']]) {
      await email.fill(value);
      expect(await email.evaluate((el, key) => el.validity[key], state), value || 'rỗng').toBe(true);
    }
  });
}
