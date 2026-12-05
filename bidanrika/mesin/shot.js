// Renderer Playwright: HTML → PNG (kanvas ukuran tetap atau elemen auto-size)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const { doc } = require('./brand');

let browser, pages = {};
async function pg(scale = 1) {
  if (!browser) browser = await chromium.launch();
  if (!pages[scale]) pages[scale] = await (await browser.newContext({ deviceScaleFactor: scale, viewport: { width: 1080, height: 1350 } })).newPage();
  return pages[scale];
}
const ensure = f => fs.mkdirSync(path.dirname(f), { recursive: true });

// kanvas ukuran tetap (1080x1350, 1080x1920, dst.)
async function canvas(out, w, h, html, { scale = 1, transparent = false, css = '' } = {}) {
  const p = await pg(scale);
  await p.setViewportSize({ width: w, height: h });
  await p.setContent(doc(`<div id="art" style="width:${w}px;height:${h}px">${html}</div>`, css));
  await p.evaluate(() => document.fonts.ready);
  ensure(out);
  await p.screenshot({ path: out, omitBackground: transparent, clip: { x: 0, y: 0, width: w, height: h } });
  return out;
}
// elemen auto-size (logo, ikon): ukurannya mengikuti isi
async function element(out, inner, { scale = 2, pad = 0, bg = 'transparent', css = '' } = {}) {
  const p = await pg(scale);
  await p.setViewportSize({ width: 3000, height: 2400 });
  await p.setContent(doc(`<div id="art" style="display:inline-block;padding:${pad}px;background:${bg}">${inner}</div>`, css));
  await p.evaluate(() => document.fonts.ready);
  ensure(out);
  await (await p.$('#art')).screenshot({ path: out, omitBackground: bg === 'transparent' });
  return out;
}
// halaman panjang (guideline): lebar tetap, tinggi mengikuti isi
async function longpage(out, w, html, { scale = 1, css = '' } = {}) {
  const p = await pg(scale);
  await p.setViewportSize({ width: w, height: 1000 });
  await p.setContent(doc(`<div id="art" style="width:${w}px">${html}</div>`, css));
  await p.evaluate(() => document.fonts.ready);
  ensure(out);
  await (await p.$('#art')).screenshot({ path: out });
  return out;
}
const close = async () => { if (browser) await browser.close(); browser = null; pages = {}; };
module.exports = { canvas, element, longpage, close };
