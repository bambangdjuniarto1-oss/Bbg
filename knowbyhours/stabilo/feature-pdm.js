// KnowByHours "feature" layout — special edition for PDM banana-leaf pants. node feature-pdm.js <outDir>
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const { FONTCSS, BASE, S, Y, K, W, lockup, frameCTA } = require('./gen.js');
const H = path.resolve('bahan/photos/hd') + '/';
const img = f => 'data:image/jpeg;base64,' + fs.readFileSync(H + f).toString('base64');
const OUT = process.argv[2];
const GREEN = '#173a17', GREEN2 = '#2c5a22', LEAF = '#7fae3f';

// banana-leaf background: gradient + parallel veins + soft midrib glow
const leafBg = (w, h, angle = 78) => `
<div style="position:absolute;inset:0;background:radial-gradient(120% 90% at 30% 20%,${GREEN2} 0%,${GREEN} 55%,#0d220d 100%)"></div>
<div style="position:absolute;inset:-20%;background:repeating-linear-gradient(${angle}deg,rgba(190,230,120,.07) 0 3px,transparent 3px 26px),repeating-linear-gradient(${angle}deg,rgba(0,0,0,.10) 0 1px,transparent 1px 9px);transform:rotate(-4deg)"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 55%,rgba(0,0,0,.45) 100%)"></div>`;

// leaf-shaped photo frame (lens), with yellow midrib
function leafFrame(x, y, s, photo, pos = 'center', rot = -8) {
  return `<div style="position:absolute;left:${x}px;top:${y}px;width:${s}px;height:${s}px;transform:rotate(${45 + rot}deg);border-radius:0 100% 0 100%;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.55);outline:10px solid ${Y};outline-offset:-1px">
    <div style="position:absolute;left:-30%;top:-30%;width:160%;height:160%;transform:rotate(${-45 - rot}deg);background:url(${photo}) ${pos}/cover"></div>
  </div>
  <div style="position:absolute;left:${x + s / 2 - 4}px;top:${y - s * 0.16}px;width:8px;height:${s * 1.32}px;background:linear-gradient(${Y},rgba(255,225,77,0));transform:rotate(${rot}deg);transform-origin:50% 50%;border-radius:4px;opacity:.9"></div>`;
}
const kicker = (t, x, y) => `<div style="position:absolute;left:${x}px;top:${y}px;font:800 22px/1 Archivo;letter-spacing:.22em;color:${Y}">${t}</div>`;
const kick = t => `<div style="font:800 24px/1 Archivo;letter-spacing:.22em;color:${Y};margin-bottom:22px">${t}</div>`;
const logo = (x, y) => `<div style="position:absolute;left:${x}px;top:${y}px">${lockup(26, S.reverse)}</div>`;
const credit = (t, r, y) => `<div style="position:absolute;right:${r}px;top:${y}px;font:600 15px/1.3 Archivo;letter-spacing:.1em;color:rgba(255,255,255,.75);text-transform:uppercase;text-align:right;max-width:440px">${t}</div>`;
const src = (t, x, b) => `<div style="position:absolute;left:${x}px;bottom:${b}px;font:600 16px/1.3 Archivo;letter-spacing:.08em;color:rgba(255,255,255,.6);text-transform:uppercase">${t}</div>`;
const swipe = (r, b) => `<div style="position:absolute;right:${r}px;bottom:${b}px;font-family:Anton;font-size:30px;color:${Y};letter-spacing:.04em">GESER →</div>`;
const H1 = (html, size, extra = '') => `<p class="anton" style="font-size:${size}px;line-height:1.12;color:${W};--hlb:${Y};--hlt:${K};${extra}">${html}</p>`;

const slides = {
  cover: (w, h, tall) => {
    const s = tall ? 760 : 600, fx = tall ? 160 : 240, fy = tall ? 300 : 190;
    return leafBg(w, h) + logo(48, 44) + credit('Foto: courtesy of PDM Brand', 48, 52)
      + leafFrame(fx, fy, s, img('pdm_ph_legs.jpg'), '30% 40%', 0)
      + `<div style="position:absolute;left:56px;right:56px;bottom:${tall ? 380 : 110}px">`
      + `<div style="font:800 24px/1 Archivo;letter-spacing:.22em;color:${Y};margin-bottom:22px">PDM BRAND · BANGKOK</div>`
      + H1('Dari jauh kayak daun pisang. <span class="hl">Ternyata celana.</span>', tall ? 100 : 86) + `</div>`
      + swipe(56, tall ? 330 : 56);
  },
  detail: (w, h, tall) => leafBg(w, h, 90) + logo(48, 44) + credit('Foto: courtesy of PDM Brand', 48, 52)
    + `<div style="position:absolute;left:0;right:0;top:${tall ? 170 : 130}px;height:${tall ? 980 : 640}px;background:url(${img('pdm_ph_waist.jpg')}) center 35%/cover;clip-path:polygon(0 4%,100% 0,100% 96%,0 100%)"></div>`
    + `<div style="position:absolute;right:56px;top:${tall ? 870 : 690}px;width:300px;height:300px;border-radius:50%;border:10px solid ${Y};background:url(${img('pdm_ph_legs.jpg')}) 50% 30%/260%;box-shadow:0 20px 60px rgba(0,0,0,.5)"></div>`
    + `<div style="position:absolute;left:56px;right:${tall ? 56 : 380}px;top:${tall ? 1200 : 820}px">`
    + kick('YANG BIKIN ORANG NENGOK') + H1('Urat sejajar, <span class="hl">hijau gradasi.</span>', 80)
    + `<p style="font:400 32px/1.45 Archivo;color:#E8F0DF;margin-top:22px">Tekstur dan motifnya dibuat mirip daun pisang. Dipadukan dengan potongan celana bahan yang rapi, hasilnya kayak daun pisang yang dijahit jadi celana kantoran.</p></div>`
    + src('Sumber: @pdmbrand, Ussfeeds', 56, tall ? 330 : 40) + swipe(56, tall ? 330 : 40),
  brand: (w, h, tall) => {
    const t = (f, x, y, s, lab, price) => `<div style="position:absolute;left:${x}px;top:${y}px;width:${s}px">
      <div style="width:${s}px;height:${s}px;background:url(${img(f)}) center/cover;border:6px solid ${Y}"></div>
      <div style="margin-top:14px;font-family:Anton;font-size:36px;color:${W};text-transform:uppercase;line-height:1">${lab}</div>
      <div style="font:700 22px/1.3 Archivo;color:${Y};margin-top:6px">${price}</div></div>`;
    const y0 = tall ? 700 : 560, s = 300;
    return leafBg(w, h, 70) + logo(48, 44) + credit('Foto: pdmbrand.com', 48, 52)
      + `<div style="position:absolute;left:56px;right:56px;top:${tall ? 250 : 150}px">` + kick('SIAPA PDM?')
      + H1('Brand yang hobi bikin <span class="hl">barang Thailand jadi aneh-aneh</span>', 70)
      + `<p style="font:400 29px/1.45 Archivo;color:#E8F0DF;margin-top:20px;max-width:900px">Didirikan Doonyapol Srichan di Bangkok tahun 2014. Awalnya cuma bikin ulang tikar Thailand jadi karpet modern.</p></div>`
      + t('pdm_durian1.jpg', 56, y0 + 120, s, 'Tas durian', '3.990 baht') + t('pdm_chang2.jpg', 390, y0 + 120, s, 'Celana gajah', '1.290 baht') + t('pdm_leafmat.jpg', 724, y0 + 120, s, 'Tikar daun', '1.890 baht (promo)')
      + src('Sumber: pdmbrand.com, Branding in Asia · harga per 20/11/2026', 56, tall ? 330 : 40) + swipe(56, tall ? 330 : 40);
  },
  ask: (w, h, tall) => leafBg(w, h, 84) + logo(48, 44)
    + `<div style="position:absolute;left:56px;right:56px;top:0;bottom:${tall ? 300 : 0}px;display:flex;flex-direction:column;justify-content:center">`
    + kick('KITA JUGA PUNYA DAUN PISANG') + H1('Kalau brand lokal bikin ini, <span class="hl">lo berani pakai?</span>', 104)
    + `<p style="font:400 32px/1.45 Archivo;color:#E8F0DF;margin-top:30px">Di sini daun pisang buat bungkus nasi, pepes, sampai payung dadakan pas hujan. Di Bangkok, jadi celana.</p>`
    + `<div style="display:flex;gap:20px;margin-top:44px">${['BERANI', 'BUAT KONDANGAN', 'NGGAK DULU'].map((x, i) => `<div style="font-family:Anton;font-size:34px;padding:14px 24px;${i === 0 ? `background:${Y};color:${K}` : `border:4px solid ${Y};color:${Y}`}">${x}</div>`).join('')}</div>`
    + `<p style="font:700 26px/1.4 Archivo;color:${Y};margin-top:26px">Jawab di komentar.</p></div>`,
};
const order = ['cover', 'detail', 'brand', 'ask'];
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  for (const [dir, w, hh] of [['IG-FB_1080x1350', 1080, 1350], ['TikTok_1080x1920', 1080, 1920]]) {
    fs.mkdirSync(path.join(OUT, dir), { recursive: true });
    const tall = hh > 1500;
    const all = order.map(k => slides[k](w, hh, tall)).concat([frameCTA(w, hh)]);
    for (let i = 0; i < all.length; i++) {
      await p.setViewportSize({ width: w, height: hh });
      await p.setContent(`<!doctype html><html><head><meta charset="utf-8"><style>${FONTCSS}${BASE}</style></head><body><div style="position:relative;width:${w}px;height:${hh}px;overflow:hidden;--u:${w / 1080}">${all[i]}</div></body></html>`);
      await p.evaluate(() => document.fonts.ready);
      await p.screenshot({ path: path.join(OUT, dir, `slide-${String(i + 1).padStart(2, '0')}.png`) });
    }
  }
  await b.close(); console.log('ok');
})();
