#!/usr/bin/env node
// Print the visible text and lot links of a web page, for the /source scan.
// Usage: node buy-check/page_text.js <url> [max_chars]
// Only for sites whose robots.txt allows it (see sources.json). Never eBay,
// Gumtree or Facebook: they refuse automated access.
const { chromium } = require('playwright');

const BLOCKED = /(^|\.)(ebay\.[a-z.]+|gumtree\.com\.au|facebook\.com|fb\.com)$/i;

(async () => {
  const url = process.argv[2];
  const max = parseInt(process.argv[3] || '30000', 10);
  if (!url) { console.error('usage: page_text.js <url> [max_chars]'); process.exit(2); }
  let host;
  try { host = new URL(url).hostname; } catch (e) { console.error('bad url'); process.exit(2); }
  if (BLOCKED.test(host)) { console.error('refused: ' + host + ' does not allow automated access'); process.exit(3); }
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage({ viewport: { width: 1280, height: 2400 } });
    await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 45000 });
    await page.waitForLoadState('networkidle', { timeout: 15000 }).catch(() => {});
    for (let i = 0; i < 6; i++) { await page.mouse.wheel(0, 2400); await page.waitForTimeout(400); }
    const out = await page.evaluate(() => {
      const text = document.body.innerText.replace(/\n{3,}/g, '\n\n');
      const links = [];
      const seen = new Set();
      for (const a of document.querySelectorAll('a[href]')) {
        const t = (a.innerText || '').trim().replace(/\s+/g, ' ');
        if (t.length < 12 || t.length > 160 || seen.has(a.href)) continue;
        seen.add(a.href);
        links.push(t + ' | ' + a.href);
      }
      return { title: document.title, text, links };
    });
    console.log('TITLE: ' + out.title + '\n\nTEXT:\n' + out.text.slice(0, max) +
      '\n\nLINKS:\n' + out.links.slice(0, 250).join('\n'));
  } catch (e) {
    console.error('failed: ' + e.message.split('\n')[0]);
    process.exitCode = 1;
  } finally {
    await browser.close();
  }
})();
