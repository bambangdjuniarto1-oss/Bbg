// KnowByHours FEATURE template — color follows the topic, yellow #FFE14D stays the brand accent.
// node feature.js <cfg.js> <outDir>
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const { FONTCSS, BASE, S, Y, K, W, lockup, frameCTA } = require('./gen.js');
const cfg = require(path.resolve(process.argv[2]));
const OUT = process.argv[3];
const T = cfg.theme; // {deep, mid, dark, tint, pattern, frame}
const img = f => 'data:image/jpeg;base64,' + fs.readFileSync(f).toString('base64');

const patterns = {
  veins: a => `repeating-linear-gradient(${a}deg,rgba(255,255,255,.06) 0 3px,transparent 3px 26px),repeating-linear-gradient(${a}deg,rgba(0,0,0,.10) 0 1px,transparent 1px 9px)`,
  waves: () => `repeating-radial-gradient(ellipse 140% 60% at 50% 120%,rgba(255,255,255,.06) 0 2px,transparent 2px 34px)`,
  dots: () => `radial-gradient(rgba(255,255,255,.09) 2.5px,transparent 3px) 0 0/34px 34px`,
  grid: () => `linear-gradient(rgba(255,255,255,.05) 1px,transparent 1px) 0 0/60px 60px,linear-gradient(90deg,rgba(255,255,255,.05) 1px,transparent 1px) 0 0/60px 60px`,
  rays: () => `repeating-conic-gradient(from 0deg at 50% 110%,rgba(255,255,255,.05) 0 4deg,transparent 4deg 12deg)`,
};
const bg = (a = 78) => `
<div style="position:absolute;inset:0;background:radial-gradient(120% 90% at 30% 20%,${T.mid} 0%,${T.deep} 55%,${T.dark} 100%)"></div>
<div style="position:absolute;inset:-20%;background:${patterns[T.pattern](a)};transform:rotate(-4deg)"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 55%,rgba(0,0,0,.45) 100%)"></div>`;

// shaped photo frames, yellow outline = brand
const shapes = {
  leaf: '0 100% 0 100%', drop: '50% 50% 50% 0', arch: '50% 50% 0 0 / 40% 40% 0 0', circle: '50%', blob: '58% 42% 63% 37% / 45% 55% 45% 55%',
};
function frame(x, y, w, h, photo, pos = 'center', rot = 0) {
  const r = shapes[T.frame];
  const rotWrap = T.frame === 'leaf' ? 45 + rot : T.frame === 'drop' ? 135 + rot : rot;
  return `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;transform:rotate(${rotWrap}deg);border-radius:${r};overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.55);outline:10px solid ${Y};outline-offset:-1px">
    <div style="position:absolute;${rotWrap ? 'left:-30%;top:-30%;width:160%;height:160%' : 'inset:0'};transform:rotate(${-rotWrap}deg);background:url(${photo}) ${pos}/cover"></div></div>`;
}
const logo = () => `<div style="position:absolute;left:48px;top:44px">${lockup(26, S.reverse)}</div>`;
const credit = t => `<div style="position:absolute;right:48px;top:52px;font:600 15px/1.3 Archivo;letter-spacing:.1em;color:rgba(255,255,255,.75);text-transform:uppercase;text-align:right;max-width:460px">${t}</div>`;
const src = (t, b) => `<div style="position:absolute;left:56px;right:300px;bottom:${b}px;font:600 16px/1.3 Archivo;letter-spacing:.08em;color:rgba(255,255,255,.6);text-transform:uppercase">${t}</div>`;
const swipe = b => `<div style="position:absolute;right:56px;bottom:${b}px;font-family:Anton;font-size:30px;color:${Y};letter-spacing:.04em">GESER →</div>`;
const kick = t => `<div style="font:800 24px/1 Archivo;letter-spacing:.22em;color:${Y};margin-bottom:22px">${t}</div>`;
const H1 = (html, size) => `<p class="anton" style="font-size:${size}px;line-height:1.12;color:${W};--hlb:${Y};--hlt:${K}">${html}</p>`;
const body = t => `<p style="font:400 31px/1.45 Archivo;color:${T.tint};margin-top:22px">${t}</p>`;

const L = {
  cover: (s, tall) => {
    const k = (tall && s.fs) || 1, fw = Math.round((T.frame === 'drop' ? (tall ? 680 : 540) : (tall ? 760 : 600)) * k), fh = Math.round((T.frame === 'arch' ? (tall ? 900 : 700) : (T.frame === 'drop' ? (tall ? 680 : 540) : (tall ? 760 : 600))) * k);
    const fx = (1080 - fw) / 2, fy = (tall ? 260 : 150) + (T.frame === 'drop' ? 40 : 0);
    return bg() + logo() + credit(s.credit) + frame(fx, fy, fw, fh, img(s.photo), s.pos)
      + `<div style="position:absolute;left:56px;right:56px;bottom:${tall ? 380 : 110}px">${kick(s.kick)}${H1(s.title, tall ? (s.hs || 96) * 1.08 : (s.hs || 86))}${s.sub ? `<p style="font:600 30px/1.4 Archivo;color:${T.tint};margin-top:20px">${s.sub}</p>` : ''}</div>` + (s.noSwipe ? '' : swipe(tall ? 330 : 56));
  },
  story: (s, tall) => bg(90) + logo() + credit(s.credit)
    + `<div style="position:absolute;left:0;right:0;top:${tall ? 170 : 130}px;height:${tall ? 980 : 620}px;background:url(${img(s.photo)}) ${s.pos || 'center'}/cover;clip-path:polygon(0 4%,100% 0,100% 96%,0 100%)"></div>`
    + (s.inset ? `<div style="position:absolute;right:56px;top:${tall ? 870 : 660}px;width:300px;height:300px;border-radius:50%;border:10px solid ${Y};background:url(${img(s.inset)}) ${s.insetPos || 'center'}/cover;box-shadow:0 20px 60px rgba(0,0,0,.5)"></div>` : '')
    + `<div style="position:absolute;left:56px;right:${tall ? 56 : (s.inset ? 380 : 56)}px;top:${tall ? 1200 : 800}px">${kick(s.kick)}${H1(s.title, 74)}${body(s.body)}</div>`
    + src(s.src, tall ? 330 : 40) + swipe(tall ? 330 : 40),
  facts: (s, tall) => bg(70) + logo()
    + `<div style="position:absolute;left:56px;right:56px;top:${tall ? 260 : 150}px">${kick(s.kick)}${H1(s.title, 70)}</div>`
    + `<div style="position:absolute;left:56px;right:56px;top:${tall ? 640 : 430}px;display:flex;flex-direction:column;gap:${tall ? 34 : 26}px">${s.items.map(([n, t]) => `
        <div style="display:flex;gap:28px;align-items:center;background:rgba(0,0,0,.25);border-left:10px solid ${Y};padding:22px 26px">
          <div class="anton" style="font-size:${tall ? 60 : 54}px;line-height:1;color:${Y};width:${tall ? 300 : 280}px;flex:none">${n}</div>
          <div style="font:600 29px/1.35 Archivo;color:${W}">${t}</div></div>`).join('')}</div>`
    + src(s.src, tall ? 330 : 40) + swipe(tall ? 330 : 40),
  quotes: (s, tall) => bg(80) + logo()
    + `<div style="position:absolute;left:56px;right:56px;top:${tall ? 260 : 150}px">${kick(s.kick)}${H1(s.title, 70)}</div>`
    + `<div style="position:absolute;left:56px;right:56px;top:${tall ? 640 : 440}px;display:flex;flex-direction:column;gap:${tall ? 30 : 22}px">${s.items.map(([q, t], i) => `
        <div style="background:${i % 2 ? 'rgba(0,0,0,.28)' : W};padding:24px 30px;border-radius:26px ${i % 2 ? '26px 26px 4px' : '26px 26px 26px 4px'};max-width:${i % 2 ? '86%' : '90%'};align-self:${i % 2 ? 'flex-end' : 'flex-start'};${i % 2 ? `border:3px solid ${Y}` : ''}">
          <div style="font:700 ${tall ? 34 : 31}px/1.35 Archivo;color:${i % 2 ? W : K}">${q}</div>
          <div style="font:600 21px/1.3 Archivo;color:${i % 2 ? Y : '#6b6b70'};margin-top:8px">${t}</div></div>`).join('')}</div>`
    + src(s.src, tall ? 330 : 40) + swipe(tall ? 330 : 40),
  note: (s, tall) => bg(76) + logo()
    + `<div style="position:absolute;left:56px;right:56px;top:0;bottom:${tall ? 300 : 0}px;display:flex;flex-direction:column;justify-content:center">`
    + kick(s.kick) + (s.big ? `<div class="anton" style="font-size:${s.bs || 150}px;line-height:1;color:${Y};margin-bottom:18px">${s.big}</div>` : '') + H1(s.title, s.ts || 82)
    + (s.paras || []).map(body).join('') + `</div>` + (s.src ? src(s.src, tall ? 330 : 40) : '') + swipe(tall ? 330 : 40),
  ask: (s, tall) => bg(84) + logo()
    + `<div style="position:absolute;left:56px;right:56px;top:0;bottom:${tall ? 300 : 0}px;display:flex;flex-direction:column;justify-content:center">`
    + kick(s.kick) + H1(s.title, 100) + body(s.body)
    + `<div style="display:flex;flex-wrap:wrap;gap:20px;margin-top:44px">${s.options.map((x, i) => `<div style="font-family:Anton;font-size:34px;padding:14px 24px;${i === 0 ? `background:${Y};color:${K}` : `border:4px solid ${Y};color:${Y}`}">${x}</div>`).join('')}</div>`
    + `<p style="font:700 26px/1.4 Archivo;color:${Y};margin-top:26px">Jawab di komentar.</p></div>`,
};

(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  const sets = cfg.formats || [['IG-FB_1080x1350', 1080, 1350], ['TikTok_1080x1920', 1080, 1920]];
  for (const [dir, w, hh] of sets) {
    fs.mkdirSync(path.join(OUT, dir), { recursive: true });
    const tall = hh > 1500;
    const all = cfg.slides.map(s => L[s.layout](s, tall)).concat(cfg.noCTA ? [] : [frameCTA(w, hh)]);
    for (let i = 0; i < all.length; i++) {
      await p.setViewportSize({ width: w, height: hh });
      await p.setContent(`<!doctype html><html><head><meta charset="utf-8"><style>${FONTCSS}${BASE}</style></head><body><div style="position:relative;width:${w}px;height:${hh}px;overflow:hidden;--u:${w / 1080}">${all[i]}</div></body></html>`);
      await p.evaluate(() => document.fonts.ready);
      await p.screenshot({ path: path.join(OUT, dir, `slide-${String(i + 1).padStart(2, '0')}.png`) });
    }
  }
  await b.close(); console.log('ok', OUT);
})().catch(e => { console.error(e); process.exit(1); });
