const path = require('node:path');
const fs = require('node:fs/promises');
const crypto = require('node:crypto');
const { chromium } = require('C:/Users/kimcu/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');

const ROOT = path.resolve(__dirname, '..');
const OUTPUT = path.join(ROOT, 'design/screens');
const REPORT = path.join(ROOT, 'design/prototype-qa.json');
const URL = 'file:///' + path.join(ROOT, 'design/prototype.html').replaceAll('\\', '/');
const KEY = 'ngoi-loi-prototype-v1';
const fingerprint = async () => crypto.createHash('sha256').update(await fs.readFile(path.join(ROOT, 'design/prototype.html'))).digest('hex');
const must = (value, message) => { if (!value) throw new Error(message); };

(async () => {
  await fs.mkdir(OUTPUT, { recursive: true });
  const browser = await chromium.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: true });
  const page = await browser.newPage({ viewport: { width: 736, height: 1100 }, colorScheme: 'light' });
  const errors = [], checks = [], bounds = [];
  const prototypeSha256 = await fingerprint();
  let activeCheck = 'initialization';
  page.on('pageerror', error => errors.push(error.message));
  const test = async (name, run) => {
    activeCheck = name;
    await run();
    checks.push(name);
    console.log('PASS', name);
  };
  const pauseForLayout = () => page.waitForTimeout(70);
  const saved = () => page.evaluate(key => JSON.parse(localStorage.getItem(key) || '{}').saved || [], KEY);
  try {
    await page.goto(URL);
    await page.evaluate(key => localStorage.removeItem(key), KEY);
    await page.reload();

    await test('reading starts directly with semantic text and navigation icons', async () => {
      must(await page.locator('p.nl-verse').count() === 31, 'Expected 31 semantic verse paragraphs');
      must(await page.locator('button.nl-verse').count() === 0, 'Reading still exposes every verse as a button');
      must(await page.getByRole('button', { name: 'Lưu câu', exact: true }).isVisible(), 'Explicit verse action is missing');
      must(await page.locator('.nl-bottom-nav svg').count() === 4, 'Missing navigation icons');
      must(await page.locator('.nl-reading-hint').isVisible(), 'First-use bookmark hint is missing');
    });

    await test('book chapter verse picker opens the exact passage', async () => {
      await page.locator('[data-action=picker]').click();
      await page.locator('[data-action=pick-book][data-book=source-book-001]').click();
      await page.locator('[data-action=pick-chapter][data-number="2"]').click();
      await page.locator('[data-action=pick-verse][data-number="4"]').click();
      must((await page.locator('.nl-location').innerText()).includes('Sáng Thế Ký 2'), 'Wrong chapter');
      must(await page.locator('[data-verse-id="4"]').isVisible(), 'Target verse is not visible');
    });

    await test('keyboard accessible verse action saves and reopens the exact verse', async () => {
      await page.getByRole('button', { name: 'Lưu câu', exact: true }).click();
      await page.locator('[data-action=pick-save-verse][data-number="4"]').click();
      must(await page.locator('.nl-action-meta').count() === 0, 'Selected verse still has the removed source-status line');
      must(!/Kinh Thánh tiếng Việt · Bản nội dung đang thẩm định/.test(await page.getByRole('dialog').innerText()), 'Selected verse still shows the removed status text');
      await page.locator('[data-action=toggle-save]').click();
      await page.locator('[data-tab=saved]').click();
      must(await page.locator('.nl-saved-item').count() === 3, 'Bookmark did not appear');
      must((await saved()).includes('source-book-001:2:4'), 'Bookmark was not written to storage');
      await page.locator('[data-action=open-result][data-key="source-book-001:2:4"]').click();
      must(await page.locator('.nl-verse.nl-highlighted').getAttribute('data-number') === '4', 'Wrong bookmarked verse');
    });

    await test('preview switching preserves reviewer-created bookmarks', async () => {
      const before = await saved();
      await page.locator('#nl-preview').selectOption('saved');
      must(await page.locator('.nl-saved-item').count() === before.length, 'Preview replaced saved items with demo seed');
      await page.locator('[data-tab=reader]').click();
      must(JSON.stringify(await saved()) === JSON.stringify(before), 'Preview switching overwrote durable bookmarks');
    });

    await test('accent free search returns whole word matches and highlights them', async () => {
      await page.locator('[data-tab=search]').click();
      await page.locator('#nl-query').fill('ban dau');
      must(await page.locator('.nl-result').count() >= 2, 'Accent-free search failed');
      must(await page.locator('.nl-result mark, .nl-result .nl-highlight').count() >= 2, 'Matched words are not highlighted');
    });

    await test('reference alias STK resolves without replacing the requested passage', async () => {
      await page.locator('#nl-query').fill('STK 1:1');
      must(await page.locator('.nl-result').count() === 1, 'STK alias is not resolved');
      must((await page.locator('.nl-result').innerText()).includes('Sáng Thế Ký 1:1'), 'Alias points to the wrong book');
      await page.locator('#nl-query').fill('Giăng 1:1');
      must(await page.locator('.nl-result').count() === 1, 'Full reference search failed');
      await page.locator('.nl-result').click();
      must((await page.locator('.nl-location').innerText()).includes('Giăng 1'), 'Result opened wrong chapter');
    });

    await test('ambiguous book alias requires an explicit selection', async () => {
      await page.locator('[data-tab=search]').click();
      await page.locator('#nl-query').fill('G 1:1');
      must(await page.locator('.nl-result').count() === 0, 'Ambiguous book alias was silently resolved');
      const choices = page.locator('[data-action=resolve-reference]');
      if (await choices.count()) must(await choices.count() >= 2, 'Ambiguous alias did not expose alternatives');
      else must(await page.getByRole('button', { name: /^(Giăng|Gióp|Giô-Suê)/ }).count() >= 2, 'Ambiguous alias did not expose alternatives');
      await page.getByRole('button', { name: /^Giăng(?:\b|\s)/ }).click();
      must(await page.locator('.nl-result').count() === 1, 'Selected book did not resolve reference');
      must((await page.locator('.nl-result').innerText()).includes('Giăng 1:1'), 'Alias choice opened wrong book');
    });

    await test('invalid reference does not navigate or erase the query', async () => {
      await page.locator('[data-tab=search]').click();
      await page.locator('#nl-query').fill('Sáng Thế Ký 999:1');
      must((await page.locator('#nl-search-results [role=alert]').innerText()).includes('không hợp lệ'), 'Missing invalid-reference feedback');
      must(await page.locator('#nl-query').inputValue() === 'Sáng Thế Ký 999:1', 'Invalid query disappeared');
    });

    await test('edit search preserves text while clear search is a separate action', async () => {
      await page.locator('#nl-query').fill('hoa hướng dương');
      await page.getByRole('button', { name: 'Sửa tìm kiếm', exact: true }).click();
      must(await page.locator('#nl-query').inputValue() === 'hoa hướng dương', 'Edit action erased the query');
      must(await page.locator('#nl-query').evaluate(el => document.activeElement === el), 'Edit action did not focus the input');
      await page.locator('[data-action=clear-search]').click();
      must(await page.locator('#nl-query').inputValue() === '', 'Clear action did not clear query');
    });

    await test('empty search guidance reflects the accent setting', async () => {
      await page.locator('#nl-query').fill('hoa hướng dương');
      await page.locator('#nl-fold').check();
      const enabled = await page.locator('.nl-empty').innerText();
      must(!/bật tìm không dấu/i.test(enabled), 'Already-enabled accent search is suggested again');
      await page.locator('#nl-fold').uncheck();
      const disabled = await page.locator('.nl-empty').innerText();
      must(/không dấu/i.test(disabled), 'Disabled accent-search hint is absent');
      await page.locator('#nl-fold').check();
    });

    await test('search exposes one custom clear control and suppresses the browser duplicate', async () => {
      must(await page.locator('[data-action=clear-search]').count() === 1, 'Duplicate custom clear controls');
      const suppressed = await page.locator('#nl-query').evaluate(input => {
        const cs = getComputedStyle(input, '::-webkit-search-cancel-button');
        const nativeHidden = cs.display === 'none' || cs.getPropertyValue('-webkit-appearance') === 'none';
        const hasRule = [...document.styleSheets].some(sheet => {
          try { return [...sheet.cssRules].some(rule => rule.cssText.includes('::-webkit-search-cancel-button') && /display:\s*none|appearance:\s*none/.test(rule.cssText)); }
          catch { return false; }
        });
        return nativeHidden || hasRule;
      });
      must(suppressed, 'Native search cancel-button is not suppressed');
    });

    await test('modal makes background inert and restores keyboard focus', async () => {
      await page.locator('[data-tab=reader]').click();
      const opener = page.locator('[data-action=appearance]');
      await opener.focus();
      await opener.press('Enter');
      must(await page.getByRole('dialog').isVisible(), 'Appearance dialog did not open');
      const inert = await page.evaluate(() => ['#nl-body', '.nl-bottom-nav', '.nl-header'].every(s => document.querySelector(s).inert));
      must(inert, 'App background is not inert while modal is open');
      const close = page.getByRole('dialog').getByRole('button', { name: 'Đóng', exact: true });
      await close.focus();
      await page.keyboard.press('Shift+Tab');
      must(await page.locator('[data-action=done-appearance]').evaluate(el => document.activeElement === el), 'Reverse Tab escaped modal');
      await page.keyboard.press('Tab');
      must(await close.evaluate(el => document.activeElement === el), 'Tab did not loop to first control');
      await page.keyboard.press('Escape');
      must(await opener.evaluate(el => document.activeElement === el), 'Focus was not restored to opener');
      must(await page.locator('#nl-body').evaluate(el => !el.inert), 'Background remained inert');
    });

    await test('font and theme changes persist through reload', async () => {
      await page.locator('[data-action=appearance]').click();
      await page.locator('[data-action=font-plus]').click();
      await page.locator('[data-action=theme][data-theme=dark]').click();
      await page.locator('[data-action=done-appearance]').click();
      await page.reload();
      must(await page.locator('#nl-device').getAttribute('data-theme') === 'dark', 'Theme was lost');
      must((await page.locator('#nl-device').getAttribute('style')).includes('21px'), 'Font size was lost');
    });

    await test('delete confirmation can cancel without changing bookmarks', async () => {
      await page.locator('[data-tab=settings]').click();
      await page.locator('[data-action=delete]').click();
      await page.getByRole('dialog').getByRole('button', { name: 'Giữ lại', exact: true }).click();
      must((await saved()).length === 3, 'Cancel changed saved bookmarks');
      await page.locator('[data-action=delete]').click();
      await page.locator('[data-action=confirm-delete]').click();
      await page.locator('[data-tab=saved]').click();
      must(await page.locator('.nl-saved-item').count() === 0, 'Bookmarks were not deleted');
      await page.locator('[data-action=start-reading]').click();
      must((await page.locator('.nl-location').innerText()).includes('Sáng Thế Ký 1'), 'Empty-state action failed');
    });

    await test('returning from another tab restores the same reading passage', async () => {
      await page.locator('#nl-reader-scroll').evaluate(el => el.scrollTop = 1200);
      await pauseForLayout();
      const before = await page.locator('#nl-reader-scroll').evaluate(el => el.scrollTop);
      await page.locator('[data-tab=settings]').click();
      await page.locator('[data-tab=reader]').click();
      await pauseForLayout();
      const after = await page.locator('#nl-reader-scroll').evaluate(el => el.scrollTop);
      must(Math.abs(after - before) < 3, `Reading position changed: ${before} to ${after}`);
    });

    await test('returning from a result restores the search-list position', async () => {
      await page.locator('[data-tab=search]').click();
      await page.locator('#nl-query').fill('Đức');
      await page.locator('#nl-search-results').evaluate(el => el.scrollTop = 800);
      await pauseForLayout();
      const before = await page.locator('#nl-search-results').evaluate(el => el.scrollTop);
      const target = await page.locator('#nl-search-results').evaluate(el => {
        const viewport = el.getBoundingClientRect();
        return [...el.querySelectorAll('[data-action=open-result]')].find(button => {
          const r = button.getBoundingClientRect();
          return r.top >= viewport.top && r.bottom <= viewport.bottom;
        })?.dataset.key;
      });
      must(target, 'No result fully visible for navigation test');
      await page.locator(`[data-action=open-result][data-key="${target}"]`).click();
      await page.locator('[data-tab=search]').click();
      await pauseForLayout();
      const after = await page.locator('#nl-search-results').evaluate(el => el.scrollTop);
      must(Math.abs(after - before) < 3, `Search position changed: ${before} to ${after}`);
    });

    await test('settings removes the source row and exposes feedback', async () => {
      await page.locator('[data-tab=settings]').click();
      must(await page.locator('[data-action=source]').count() === 0, 'Removed source row is still present');
      must(!/Nguồn Kinh Thánh/.test(await page.locator('.nl-settings-content').innerText()), 'Removed source label is still shown');
      must(await page.locator('[data-action=feedback]').isVisible(), 'Feedback entry is missing');
    });

    await test('settings footer quotes a real full verse with a stable matching reference', async () => {
      const quote = page.locator('.nl-settings-verse');
      must(await quote.count() === 1, 'Expected one Bible verse footer');
      const before = await quote.innerText();
      const coherent = await quote.evaluate(el => {
        const ref = el.querySelector('cite')?.textContent.trim();
        const text = el.textContent;
        return window.NGOI_LOI_DATA.chapters.some(chapter => chapter.verses.some(verse => ref === `${chapter.bookName} ${chapter.chapter}:${verse.number}` && text.includes(verse.text)));
      });
      must(coherent, 'Footer verse text and book/chapter/verse reference do not match the source');
      await page.locator('[data-tab=reader]').click();
      await page.locator('[data-tab=settings]').click();
      must(await page.locator('.nl-settings-verse').innerText() === before, 'Footer unexpectedly reshuffles while returning to Settings');
    });

    await test('random footer can select different source verses across app sessions', async () => {
      const quotes = [];
      for (const draw of [0, 0.999999]) {
        const sample = await browser.newPage({ viewport: { width: 390, height: 844 } });
        sample.on('pageerror', error => errors.push(error.message));
        try {
          await sample.addInitScript(value => { Math.random = () => value; }, draw);
          await sample.goto(URL);
          await sample.locator('[data-tab=settings]').click();
          quotes.push(await sample.locator('.nl-settings-verse').innerText());
        } finally { await sample.close(); }
      }
      must(quotes[0] !== quotes[1], 'Footer always picks the same verse regardless of its random draw');
    });

    await test('feedback form validates input and keeps the draft when reopened', async () => {
      await page.locator('[data-action=feedback]').click();
      const form = page.locator('#nl-feedback-form');
      const message = page.locator('#nl-feedback-message');
      const email = page.locator('#nl-feedback-email');
      must(await form.isVisible(), 'Feedback form did not open');
      must(await page.locator('#nl-feedback-type option').count() >= 3, 'Feedback categories are missing');
      await message.fill('Ngắn');
      must(!await form.evaluate(el => el.checkValidity()), 'Too-short feedback is accepted');
      await page.locator('[data-action=feedback-submit]').click();
      must(await form.isVisible(), 'Invalid submission closed the draft');
      const draft = 'Tôi muốn chỉnh cỡ chữ thuận tiện hơn khi đọc Kinh Thánh.';
      await message.fill(draft);
      await email.fill('khong-phai-email');
      must(!await form.evaluate(el => el.checkValidity()), 'Invalid optional email is accepted');
      await email.fill('');
      must(await form.evaluate(el => el.checkValidity()), 'Valid feedback incorrectly requires an email');
      await page.getByRole('dialog').getByRole('button', { name: 'Đóng', exact: true }).click();
      await page.locator('[data-action=feedback]').click();
      must(await page.locator('#nl-feedback-message').inputValue() === draft, 'Closing the form discarded the draft');
    });

    await test('feedback submit shows an honest local preview without discarding the draft', async () => {
      const draft = 'Đề nghị tăng cỡ chữ cho mục <b>góp ý</b> để dễ đọc hơn.';
      await page.locator('#nl-feedback-message').fill(draft);
      await page.locator('#nl-feedback-email').fill('reader@example.com');
      await page.locator('[data-action=feedback-submit]').click();
      const dialog = page.getByRole('dialog');
      must((await dialog.innerText()).includes('Bản mẫu: góp ý chưa được gửi.'), 'Prototype implies that feedback was actually submitted');
      must(!(await dialog.innerText()).includes('Đã gửi thành công'), 'False submission success is shown');
      must((await dialog.innerText()).includes(draft), 'Feedback preview does not preserve the submitted content');
      must(await dialog.locator('b').count() === 0, 'Feedback content is interpreted as HTML');
      await page.getByRole('dialog').locator('.nl-sheet-heading [data-action=close]').click();
      await page.locator('[data-action=feedback]').click();
      must(await page.locator('#nl-feedback-message').inputValue() === draft, 'Prototype submission discarded the draft');
      must(await page.locator('#nl-feedback-email').inputValue() === 'reader@example.com', 'Feedback contact was lost in this session');
      await page.getByRole('dialog').getByRole('button', { name: 'Đóng', exact: true }).click();
    });

    await test('feedback form keeps its submit control reachable on short narrow screens', async () => {
      for (const [width, height] of [[320, 640], [390, 844]]) {
        await page.setViewportSize({ width, height });
        await page.locator('#nl-preview').selectOption('feedback');
        const result = await page.locator('[data-action=feedback-submit]').evaluate(button => {
          const submit = button.getBoundingClientRect();
          const dialog = button.closest('[role=dialog]').getBoundingClientRect();
          return { pageWidth: document.documentElement.scrollWidth, viewportWidth: innerWidth, viewportHeight: innerHeight, submitTop: submit.top, submitBottom: submit.bottom, submitHeight: submit.height, dialogBottom: dialog.bottom };
        });
        must(result.pageWidth <= result.viewportWidth, 'Feedback form overflows horizontally at ' + width);
        must(result.submitTop >= 0 && result.submitBottom <= result.viewportHeight + 1, 'Feedback submit is outside the visible viewport at ' + width + 'x' + height);
        must(result.submitBottom <= result.dialogBottom + 1 && result.submitHeight >= 48, 'Feedback submit is clipped or undersized');
        await page.getByRole('dialog').locator('.nl-sheet-heading [data-action=close]').click();
      }
    });

    await test('controls remain visible at narrow and short viewports', async () => {
      for (const [width, height] of [[320, 640], [360, 640], [390, 844], [736, 1100]]) {
        await page.setViewportSize({ width, height });
        await page.evaluate(() => document.querySelector('#nl-mockup').NGOI_LOI_PROTOTYPE.preview('reader'));
        await pauseForLayout();
        const result = await page.evaluate(() => {
          const device = document.querySelector('#nl-device').getBoundingClientRect();
          const nav = document.querySelector('.nl-bottom-nav').getBoundingClientRect();
          const size = selector => { const el=document.querySelector(selector); return el&&el.getClientRects().length ? Number.parseFloat(getComputedStyle(el).fontSize) : null; };
          return { width: innerWidth, height: innerHeight, scrollWidth: document.documentElement.scrollWidth, deviceWidth: device.width, deviceHeight: device.height, navTop: nav.top, navBottom: nav.bottom, navLabelFont: size('.nl-bottom-nav button'), editionFont: size('.nl-edition') };
        });
        must(result.scrollWidth <= width, 'Horizontal page overflow at ' + width);
        must(result.navTop >= 0 && result.navBottom <= height + 1, 'Bottom navigation is outside viewport at ' + width + 'x' + height);
        must(result.navLabelFont >= 12, 'Navigation labels remain undersized');
        must(result.editionFont === null || result.editionFont >= 12, 'Edition label remains undersized');
        bounds.push(result);
      }
    });

    await test('primary reading controls and number cells have roomy touch targets', async () => {
      for (const width of [320, 390]) {
        await page.setViewportSize({ width, height: 844 });
        await page.evaluate(() => document.querySelector('#nl-mockup').NGOI_LOI_PROTOTYPE.preview('reader'));
        const targets = await page.locator('[data-action=appearance], [data-action=verse-actions]').evaluateAll(nodes => nodes.map(node => { const r=node.getBoundingClientRect(); return {label:node.getAttribute('aria-label')||node.textContent, width:r.width, height:r.height}; }));
        must(targets.length === 2, 'Expected display and save-verse controls');
        must(targets.every(t => t.width >= 48 && t.height >= 48), 'Reading action touch targets are too small at ' + width + ': ' + JSON.stringify(targets));
        await page.locator('[data-action=picker]').click();
        await page.locator('[data-action=pick-book][data-book=source-book-001]').click();
        const cells = await page.locator('.nl-number-button').evaluateAll(nodes => nodes.map(node => { const r=node.getBoundingClientRect(); return {width:r.width,height:r.height}; }));
        must(cells.length > 0 && cells.every(t => t.width >= 48 && t.height >= 48), 'Chapter cells are too small at ' + width);
        await page.getByRole('dialog').getByRole('button', { name: 'Đóng', exact: true }).click();
      }
    });

    await test('large reading font does not hide controls or create horizontal overflow', async () => {
      await page.setViewportSize({ width: 320, height: 640 });
      await page.locator('[data-action=appearance]').click();
      await page.locator('#nl-font').focus();
      await page.locator('#nl-font').press('End');
      must(await page.locator('#nl-font').inputValue() === '40', 'Reading font does not offer 40px sample');
      await page.locator('[data-action=done-appearance]').click();
      const result = await page.evaluate(() => {
        const nav = document.querySelector('.nl-bottom-nav').getBoundingClientRect();
        return { scrollWidth: document.documentElement.scrollWidth, width: innerWidth, navBottom: nav.bottom, height: innerHeight, font: getComputedStyle(document.querySelector('.nl-verse')).fontSize };
      });
      must(result.scrollWidth <= result.width, 'Large text caused horizontal page overflow');
      must(result.navBottom <= result.height + 1, 'Large text hid navigation');
      must(result.font === '40px', 'Large text did not apply');
    });

    await page.setViewportSize({ width: 736, height: 1100 });
    const screens = [['01-reader', 'reader'], ['02-picker', 'picker'], ['03-search', 'search'], ['04-saved', 'saved'], ['05-appearance', 'appearance'], ['06-reader-dark', 'dark'], ['07-search-empty', 'empty'], ['08-settings', 'settings'], ['09-feedback', 'feedback'], ['10-feedback-preview', 'feedback-preview']];
    for (const [name, id] of screens) {
      await page.evaluate(id => {
        const p = document.querySelector('#nl-mockup').NGOI_LOI_PROTOTYPE;
        Object.assign(p.state, { bookId: 'source-book-001', chapter: 1, verse: 1, font: 20 });
        p.preview(id);
      }, id === 'feedback-preview' ? 'feedback' : id);
      if (id === 'feedback' || id === 'feedback-preview') {
        await page.locator('#nl-feedback-message').fill('Tôi mong có thêm tùy chọn khoảng cách dòng để đọc thoải mái hơn.');
        await page.locator('#nl-feedback-email').fill('');
        if (id === 'feedback-preview') await page.locator('[data-action=feedback-submit]').click();
      }
      await pauseForLayout();
      await page.locator('#nl-device').screenshot({ path: path.join(OUTPUT, name + '.png') });
    }
    must(errors.length === 0, 'Runtime errors: ' + errors.join('; '));
    must(await fingerprint() === prototypeSha256, 'Prototype source changed during the run; rerun against the final build.');
    await fs.writeFile(REPORT, JSON.stringify({ status: 'passed', generatedAt: new Date().toISOString(), prototypeSha256, runtimeErrors: errors, checks: checks.length, checkNames: checks, viewportChecks: bounds, screens: screens.map(x => x[0] + '.png'), limitations: ['Local presentation prototype, not a native mobile build.', 'Four sample chapters; source content remains unreviewed.', 'A 40px reading sample does not certify native system-font scaling or TalkBack/VoiceOver.'] }, null, 2));
    console.log('PASS responsive layout and ten screenshot states');
  } catch (error) {
    await fs.writeFile(REPORT, JSON.stringify({ status: 'failed', generatedAt: new Date().toISOString(), prototypeSha256, failedCheck: activeCheck, completedChecks: checks, runtimeErrors: errors, error: error.message, viewportChecks: bounds }, null, 2));
    throw error;
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
