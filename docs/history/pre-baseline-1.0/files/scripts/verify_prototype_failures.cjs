const path = require('node:path');
const fs = require('node:fs/promises');
const crypto = require('node:crypto');
const { chromium } = require('C:/Users/kimcu/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');

const ROOT = path.resolve(__dirname, '..');
const URL = 'file:///' + path.join(ROOT, 'design/prototype.html').replaceAll('\\', '/');
const REPORT = path.join(ROOT, 'design/prototype-failure-qa.json');
const KEY = 'ngoi-loi-prototype-v1';
const fingerprint = async () => crypto.createHash('sha256').update(await fs.readFile(path.join(ROOT, 'design/prototype.html'))).digest('hex');
const must = (value, message) => { if (!value) throw new Error(message); };

(async () => {
  const browser = await chromium.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: true });
  const context = await browser.newContext({ viewport: { width: 736, height: 1100 }, colorScheme: 'light' });
  // Fault injection is confined to this fresh headless browser context.
  // Production code has no test switch and the user's open browser is untouched.
  await context.addInitScript(() => {
    const original = Storage.prototype.setItem;
    window.__storageBlocked = false;
    Storage.prototype.setItem = function(key, value) {
      if (window.__storageBlocked && key === 'ngoi-loi-prototype-v1') {
        throw new DOMException('Storage disabled by isolated failure test', 'QuotaExceededError');
      }
      return original.call(this, key, value);
    };
  });
  const page = await context.newPage();
  const errors = [], checks = [];
  const prototypeSha256 = await fingerprint();
  let activeCheck = 'initialization';
  page.on('pageerror', error => errors.push(error.message));
  const block = enabled => page.evaluate(enabled => { window.__storageBlocked = enabled; }, enabled);
  const disk = () => page.evaluate(key => JSON.parse(localStorage.getItem(key) || '{}'), KEY);
  const memorySaved = () => page.evaluate(() => [...document.querySelector('#nl-mockup').NGOI_LOI_PROTOTYPE.state.saved]);
  const alert = () => page.locator('.nl-storage-alert[role=alert]');
  const test = async (name, run) => { activeCheck = name; await run(); checks.push(name); console.log('PASS', name); };
  const noFalseSuccess = async () => {
    const visibleToast = page.locator('#nl-toast:visible');
    if (await visibleToast.count()) must(!/Đã lưu dấu trang|Đã bỏ dấu trang|Đã xóa dấu trang|Đã xóa dữ liệu/i.test(await visibleToast.innerText()), 'False success was announced while storage was blocked');
  };
  try {
    await page.goto(URL);
    await page.locator('[data-tab=saved]').click();
    await page.locator('[data-tab=reader]').click();
    const original = await disk();
    must(Array.isArray(original.saved) && original.saved.length === 2, 'Fixture baseline was not persisted');

    await test('failed bookmark save keeps memory and disk unchanged and announces failure', async () => {
      await page.locator('[data-action=verse][data-number="1"]').click();
      await block(true);
      await page.locator('[data-action=toggle-save]').click();
      must(await alert().isVisible(), 'Storage failure is not visible');
      must((await memorySaved()).length === 2, 'Failed save changed in-memory bookmarks');
      must(JSON.stringify((await disk()).saved) === JSON.stringify(original.saved), 'Failed save changed durable bookmarks');
      must(await page.locator('[data-action=retry-save]').isVisible(), 'Retry action is missing');
      await noFalseSuccess();
    });

    await test('retry commits the exact pending bookmark after storage becomes available', async () => {
      await block(false);
      await page.locator('[data-action=retry-save]').click();
      must(await alert().count() === 0 || !await alert().isVisible(), 'Failure alert did not clear after successful retry');
      must((await memorySaved()).includes('source-book-001:1:1'), 'Retry lost the intended bookmark');
      must((await disk()).saved.includes('source-book-001:1:1'), 'Retry did not persist the intended bookmark');
      await page.locator('[data-tab=saved]').click();
      must(await page.locator('.nl-saved-item').count() === 3, 'Retried bookmark is not in the visible list');
      await page.reload();
      await page.locator('[data-tab=saved]').click();
      must(await page.locator('.nl-saved-item').count() === 3, 'Retried bookmark did not survive reload');
    });

    await test('failed bookmark removal preserves the item until retry succeeds', async () => {
      await page.waitForTimeout(100);
      await block(true);
      await page.locator('[data-action=remove-save][data-key="source-book-001:1:1"]').click();
      must(await alert().isVisible(), 'Removal failure did not surface');
      must((await memorySaved()).includes('source-book-001:1:1'), 'Failed removal changed memory');
      must((await disk()).saved.includes('source-book-001:1:1'), 'Failed removal changed durable data');
      must(await page.locator('.nl-saved-item').count() === 3, 'Failed removal hid the existing bookmark');
      await noFalseSuccess();
      await block(false);
      await page.locator('[data-action=retry-save]').click();
      must(!(await memorySaved()).includes('source-book-001:1:1'), 'Retry removal did not update memory');
      must(!(await disk()).saved.includes('source-book-001:1:1'), 'Retry removal did not update storage');
    });

    await test('failed data deletion does not announce success or lose existing bookmarks', async () => {
      await page.locator('[data-tab=settings]').click();
      await page.locator('[data-action=delete]').click();
      const before = await disk();
      await block(true);
      await page.locator('[data-action=confirm-delete]').click();
      must(await alert().isVisible(), 'Deletion failure did not surface');
      must((await memorySaved()).length === 2, 'Failed deletion changed memory');
      must(JSON.stringify((await disk()).saved) === JSON.stringify(before.saved), 'Failed deletion changed storage');
      await noFalseSuccess();
      await block(false);
      await page.locator('[data-action=retry-save]').click();
      must((await memorySaved()).length === 0, 'Retry deletion did not clear memory');
      must((await disk()).saved.length === 0, 'Retry deletion did not clear durable data');
      await page.locator('[data-tab=saved]').click();
      must(await page.locator('.nl-saved-item').count() === 0, 'Successful retry did not show empty saved state');
    });

    must(errors.length === 0, 'Runtime errors: ' + errors.join('; '));
    must(await fingerprint() === prototypeSha256, 'Prototype source changed during the run; rerun against the final build.');
    await fs.writeFile(REPORT, JSON.stringify({ status: 'passed', generatedAt: new Date().toISOString(), prototypeSha256, checks: checks.length, checkNames: checks, runtimeErrors: errors, isolation: 'Fresh headless browser context with temporary Storage.prototype fault injection; user browser and production source unchanged.', limitations: ['These tests model browser storage write failure, not native device database durability.', 'Source content remains prototype-only and unreviewed.'] }, null, 2));
  } catch (error) {
    await fs.writeFile(REPORT, JSON.stringify({ status: 'failed', generatedAt: new Date().toISOString(), prototypeSha256, failedCheck: activeCheck, completedChecks: checks, runtimeErrors: errors, error: error.message }, null, 2));
    throw error;
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
