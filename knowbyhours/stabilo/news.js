// KnowByHours "news photo" layout: photo on top, yellow headline band below (Stabilo brand)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const { FONTCSS, BASE, S, Y, K, W, sym, lockup, chev } = require('./gen.js');
function newsPost(w, h, c) {
  const u = w / 1080, tall = h / w > 1.6, band = Math.round(h * (tall ? 0.42 : 0.34)), ph = h - band;
  const img = 'data:image/jpeg;base64,' + fs.readFileSync(c.photo).toString('base64');
  const inset = c.inset ? `<div style="position:absolute;left:${48 * u}px;top:${ph - 300 * u}px;width:${260 * u}px;height:${260 * u}px;border-radius:50%;border:${8 * u}px solid ${Y};background:url(data:image/jpeg;base64,${fs.readFileSync(c.inset).toString('base64')}) center/cover"></div>` : '';
  const photo = c.fit ? `<div style="position:absolute;left:0;top:0;right:0;height:${ph + 40 * u}px;overflow:hidden"><div style="position:absolute;inset:-40px;background:url(${img}) center/cover;filter:blur(28px) brightness(.8)"></div><div style="position:absolute;left:0;right:0;top:${(c.fitTop || 120) * u}px;height:${ph - (c.fitTop || 120) * u}px;background:url(${img}) center ${c.fitY || 'top'}/100% auto no-repeat"></div></div>`
    : `<div style="position:absolute;left:0;top:0;right:0;height:${ph + 40 * u}px;background:url(${img}) ${c.pos || 'center'}/cover"></div>`;
  return `${photo}
  <div style="position:absolute;left:0;top:0;right:0;height:${220 * u}px;background:linear-gradient(rgba(0,0,0,.45),rgba(0,0,0,0))"></div>
  <div style="position:absolute;left:${36 * u}px;top:${36 * u}px;display:flex;align-items:center;gap:${10 * u}px;background:${K};padding:${8 * u}px ${12 * u}px">${sym(30 * u)}<span class="anton" style="font-size:${22 * u}px;color:${W};--hlb:${Y};--hlt:${K}"><span class="hl">KNOW</span>BYHOURS</span></div>
  <div style="position:absolute;right:${36 * u}px;top:${42 * u}px;max-width:${520 * u}px;text-align:right;font:600 ${15 * u}px/1.3 Archivo;letter-spacing:.08em;color:rgba(255,255,255,.9);text-transform:uppercase">${c.credit}</div>
  ${inset}
  <div style="position:absolute;left:0;right:0;bottom:0;height:${band + 30 * u}px;background:${Y};clip-path:polygon(0 ${30 * u}px,100% 0,100% 100%,0 100%)"></div>
  <div style="position:absolute;left:${48 * u}px;right:${48 * u}px;bottom:${(tall ? 330 : 56) * u}px;top:${ph + 40 * u}px;display:flex;flex-direction:column;justify-content:center;gap:${14 * u}px">
    <p class="anton" style="font-size:${(c.hs || 96) * u * (tall ? 1.18 : 1)}px;line-height:1.1;color:${K};--hlb:${K};--hlt:${Y}">${c.title}</p>
    <p style="font:800 ${30 * u * (tall ? 1.15 : 1)}px/1.25 Archivo;color:${K};text-transform:uppercase;letter-spacing:.01em">${c.sub}</p>
  </div>
  ${c.swipe ? `<div style="position:absolute;right:${48 * u}px;bottom:${(tall ? 300 : 26) * u}px">${chev(22 * u, K)}</div>` : ''}
  ${c.src ? `<div style="position:absolute;left:${48 * u}px;right:${48 * u}px;bottom:${(tall ? 300 : 26) * u}px;font:600 ${16 * u}px/1.3 Archivo;letter-spacing:.06em;color:rgba(11,11,12,.65);text-transform:uppercase">Sumber: ${c.src}</div>` : ''}`;
}
module.exports = { newsPost };
if (require.main === module) (async () => {
  const [cfgFile, out] = process.argv.slice(2);
  const posts = require(path.resolve(cfgFile));
  const b = await chromium.launch(); const p = await b.newPage();
  for (const c of posts) for (const [tag, w, h] of [['IG-FB', 1080, 1350], ['TikTok', 1080, 1920]]) {
    await p.setViewportSize({ width: w, height: h });
    await p.setContent(`<!doctype html><html><head><meta charset="utf-8"><style>${FONTCSS}${BASE}</style></head><body><div id="art" style="position:relative;width:${w}px;height:${h}px;overflow:hidden">${newsPost(w, h, c)}</div></body></html>`);
    await p.evaluate(() => document.fonts.ready);
    fs.mkdirSync(out, { recursive: true });
    await p.screenshot({ path: path.join(out, `${tag}_${c.slug}.png`) });
  }
  await b.close(); console.log('ok');
})();
