// Export semua SVG di logo/ ke PNG transparan (lebar 2000 px, profil 1080). node tools/logo-png.js <out-dir>
const fs = require('fs'); const path = require('path'); const { chromium } = require('playwright');
const out = path.resolve(process.argv[2]); fs.mkdirSync(out, { recursive: true });
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  for (const f of fs.readdirSync(path.join(__dirname, '../logo')).filter((x) => x.endsWith('.svg'))) {
    const s = fs.readFileSync(path.join(__dirname, '../logo', f), 'utf8');
    const [, vw, vh] = s.match(/viewBox="0 0 ([\d.]+) ([\d.]+)"/).map(Number);
    const W = f.startsWith('profil') ? 1080 : 2000, H = Math.round(W * vh / vw);
    await p.setViewportSize({ width: W, height: H });
    await p.setContent(`<body style="margin:0;background:transparent">${s.replace(/ width="[\d.]+" height="[\d.]+"/, ` width="${W}" height="${H}"`)}</body>`);
    await p.screenshot({ path: path.join(out, f.replace('.svg', '.png')), omitBackground: true });
  }
  await b.close();
})();
