// node tools/raster.js in.svg out.png [width]  — rasterize SVG/HTML via Chromium
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const pairs = []; const a = process.argv.slice(2);
  for (let i = 0; i < a.length; i += 2) pairs.push([a[i], a[i + 1]]);
  const b = await chromium.launch(); const p = await b.newPage();
  for (const [inp, out] of pairs) {
    const s = fs.readFileSync(inp, 'utf8');
    const m = s.match(/width="([\d.]+)" height="([\d.]+)"/);
    const w = Math.ceil(+m[1]), h = Math.ceil(+m[2]);
    await p.setViewportSize({ width: w, height: h });
    await p.setContent(`<html><body style="margin:0;background:#fff">${s}</body></html>`);
    await p.screenshot({ path: out, clip: { x: 0, y: 0, width: w, height: h } });
  }
  await b.close();
})();
