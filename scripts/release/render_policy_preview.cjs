// Local document preview. Requires playwright and Chrome (CHROME_PATH), no app dependencies.
const path = require('node:path');
const fs = require('node:fs');
const { pathToFileURL } = require('node:url');
const { chromium } = require('playwright');

(async () => {
  const root = path.resolve(__dirname, '../..');
  const out = path.join(root, 'reports/releases/20261029-preparation');
  const browser = await chromium.launch({ headless: true, ...(process.env.CHROME_PATH ? { executablePath: process.env.CHROME_PATH } : {}) });
  const page = await browser.newPage();
  const checks = [];
  let externalRequests = 0;
  page.on('request', r => { if (/^https?:/.test(r.url())) externalRequests++; });
  try {
    for (const [name, width, height] of [['phone', 390, 844], ['desktop', 1280, 900]]) {
      await page.setViewportSize({ width, height });
      await page.goto(pathToFileURL(path.join(root, 'release/privacy-policy.html')).href);
      await page.screenshot({ path: path.join(out, `privacy-${name}.png`), fullPage: true });
      checks.push(await page.evaluate(() => ({ viewport: innerWidth, scroll: document.documentElement.scrollWidth,
        headings: document.querySelectorAll('h2').length, draft: document.body.innerText.includes('BẢN DỰ THẢO'),
        hasInputs: !!document.querySelector('input,form,script') })));
    }
  } finally { await browser.close(); }
  fs.writeFileSync(path.join(out, 'privacy-render.json'), JSON.stringify({ checks, externalRequests,
    scope: 'Local draft visual/layout verification; no hosting or public URL' }, null, 2) + '\n');
  console.log(JSON.stringify({ checks, externalRequests }));
})().catch(error => { console.error(error.message); process.exit(1); });
