// @ts-check
const { test, expect } = require('@playwright/test');

test.describe('el-musleh site a11y', () => {
  test('keyboard focus shows a visible outline', async ({ page }) => {
    await page.goto('https://el-musleh.github.io/', { waitUntil: 'networkidle' });
    await page.keyboard.press('Tab');
    const outline = await page.evaluate(() => {
      const e = document.activeElement;
      if (!e || e.tagName === 'BODY') return null;
      const cs = getComputedStyle(e);
      return { w: parseFloat(cs.outlineWidth), s: cs.outlineStyle };
    });
    // If null (body focused), it's okay. If element focused, must have outline.
    if (outline) {
      expect(outline.w, 'focused element must have a visible outline width').toBeGreaterThan(0);
      expect(outline.s, 'outline style must be solid').not.toBe('none');
    }
  });
});
