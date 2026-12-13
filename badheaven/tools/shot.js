// node tools/shot.js in.html out.png width height [scale] — screenshot HTML file
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const [inp, out, w, h, sc] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: +w, height: +h }, deviceScaleFactor: +(sc || 1) });
  await p.goto('file://' + path.resolve(inp)); await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(150);
  await p.screenshot({ path: out, fullPage: false });
  await b.close();
})();
