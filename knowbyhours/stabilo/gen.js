// KnowByHours · Opsi 2 "Stabilo" — PNG asset generator
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const ROOT = process.env.KBH_BRANDKIT || path.join(__dirname, '..', 'brand-kit', 'generated');
const FD = fs.existsSync(path.join(__dirname, 'fonts')) ? path.join(__dirname, 'fonts') : ROOT + '/08_Font';
const b64 = f => fs.readFileSync(path.join(FD, f)).toString('base64');
const FONTCSS = [
  ['Anton', 400, 'Anton-Regular.ttf'], ['Archivo', 400, 'Archivo-Regular.ttf'],
  ['Archivo', 600, 'Archivo-SemiBold.ttf'], ['Archivo', 800, 'Archivo-ExtraBold.ttf'],
].map(([f, w, file]) => `@font-face{font-family:'${f}';font-weight:${w};src:url(data:font/ttf;base64,${b64(file)}) format('truetype')}`).join('');

const Y = '#FFE14D', K = '#0B0B0C', W = '#FFFFFF', G = '#8A8A8F', B = '#2F5BFF';
const BASE = `*{box-sizing:border-box;margin:0;padding:0}html,body{background:transparent}
body{font-family:Archivo,sans-serif;-webkit-font-smoothing:antialiased}
.anton{font-family:Anton,sans-serif;text-transform:uppercase;line-height:1.02;letter-spacing:.01em;font-weight:400}
.hl{background:linear-gradient(176deg,transparent 12%,var(--hlb) 12%,var(--hlb) 90%,transparent 90%);color:var(--hlt);padding:0 .08em;margin-right:.06em;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.cut .bg{display:none!important}.cut .avatar{border-radius:50%}
#art{position:relative;overflow:hidden}`;

// ---------- building blocks ----------
const S = {
  primary:  { tile: Y, k: K, dot: K, text: K, hlb: Y, hlt: K, bg: W },
  reverse:  { tile: Y, k: K, dot: K, text: W, hlb: Y, hlt: K, bg: K },
  onyellow: { tile: K, k: Y, dot: Y, text: K, hlb: K, hlt: Y, bg: Y },
  black:    { tile: K, k: W, dot: W, text: K, hlb: K, hlt: W, bg: W },
  white:    { tile: W, k: K, dot: K, text: W, hlb: W, hlt: K, bg: K },
};
function sym(px, o = {}) {
  const { tile = Y, k = K, dot = K, kOnly = false } = o;
  const vb = kOnly ? '14 4 43 48' : '0 0 64 64', w = kOnly ? px * 43 / 48 : px;
  return `<svg width="${w}" height="${px}" viewBox="${vb}" style="display:block;flex:none">${kOnly ? '' : `<rect width="64" height="64" rx="6" fill="${tile}"/>`}<rect x="16" y="14" width="9.5" height="36" fill="${k}"/><polygon points="25.5,30 39.5,14 51,14 33.5,34" fill="${k}"/><polygon points="30.5,30 51,50 39.5,50 25.5,36.5" fill="${k}"/><rect x="47" y="6" width="8" height="8" fill="${dot}"/></svg>`;
}
const wm = (fs, s) => `<span class="anton" style="display:block;font-size:${fs}px;line-height:1;color:${s.text};--hlb:${s.hlb};--hlt:${s.hlt};white-space:nowrap"><span class="hl">KNOW</span>BYHOURS</span>`;
const lockup = (fs, s, op = 1) => `<div style="display:flex;align-items:center;gap:${.32 * fs}px;opacity:${op}">${sym(1.45 * fs, s)}${wm(fs, s)}</div>`;
// sub-brand lockup: logo + outlined tag (e.g. FOOTBALL for @knowbyhours.football)
const tagLockup = (fs, s, label = 'FOOTBALL', op = 1) => `<div style="display:flex;align-items:center;gap:${.36 * fs}px;opacity:${op}">${lockup(fs, s)}<span style="display:block;flex:none;border:${Math.max(2, Math.round(.11 * fs))}px solid ${s.hlb};color:${s.hlb};font:800 ${Math.round(.56 * fs)}px/1 Archivo;letter-spacing:.2em;padding:${Math.round(.3 * fs)}px ${Math.round(.32 * fs)}px ${Math.round(.26 * fs)}px ${Math.round(.42 * fs)}px">${label}</span></div>`;
const stacked = (fs, s) => `<div style="display:flex;flex-direction:column;align-items:center;gap:${.34 * fs}px">${sym(2.3 * fs, s)}${wm(fs, s)}</div>`;
const chev = (h, c) => `<svg height="${h}" width="${h * 2.7}" viewBox="0 0 54 20" style="display:block;flex:none"><g fill="none" stroke="${c}" stroke-width="4.5" stroke-linecap="square"><polyline points="4,3 12,10 4,17"/><polyline points="22,3 30,10 22,17"/><polyline points="40,3 48,10 40,17"/></g></svg>`;
const abs = (style, html = '') => `<div style="position:absolute;${style}">${html}</div>`;
const bg = c => `<div class="bg" style="position:absolute;inset:0;background:${c}"></div>`;
const grad = (hPct = 55, a = .88) => abs(`left:0;right:0;bottom:0;height:${hPct}%;background:linear-gradient(to bottom,rgba(11,11,12,0),rgba(11,11,12,${a * .55}) 45%,rgba(11,11,12,${a}))`);
const hlText = (txt, fs, color, hlb, hlt, extra = '') => `<p class="anton" style="font-size:${fs}px;color:${color};--hlb:${hlb};--hlt:${hlt};${extra}">${txt}</p>`;
const tag = (txt, fs, o = {}) => { if (!txt) return ''; const { bgc = Y, fg = K, border = null } = o; return `<span style="display:inline-block;background:${bgc};color:${fg};font:800 ${fs}px/1 Archivo;letter-spacing:.12em;padding:${.5 * fs}px ${.75 * fs}px ${.45 * fs}px;${border ? `border:${Math.max(2, fs * .12)}px solid ${border};` : ''}white-space:nowrap">${txt}</span>`; };
const swipe = (fs, c = 'dark') => `<div style="display:flex;align-items:center;gap:${fs * .35}px"><span class="anton" style="font-size:${fs}px;line-height:1;color:${c === 'dark' ? K : W};--hlb:${Y};--hlt:${K}"><span class="hl">SWIPE</span></span>${chev(fs * .62, c === 'dark' ? K : Y)}</div>`;
const ICON = {
  save: '<path d="M6 3h12v18l-6-4.5L6 21z"/>',
  share: '<path d="M2.5 11.2 21.5 3l-7.6 18.5-2.6-7.7z"/>',
  comment: '<path d="M3 4h18v13H9l-6 4.5z"/>',
};
const icon = (n, px, c) => `<svg width="${px}" height="${px}" viewBox="0 0 24 24" fill="${c}" style="display:block">${ICON[n]}</svg>`;
const PHOTO = {
  a: 'radial-gradient(60% 45% at 30% 28%,#a7a7a7,transparent 70%),radial-gradient(55% 55% at 78% 58%,#6e6e6e,transparent 72%),linear-gradient(160deg,#4d4d4d,#121212)',
  b: 'radial-gradient(45% 40% at 70% 30%,#b9b9b9,transparent 70%),radial-gradient(70% 60% at 20% 80%,#555,transparent 70%),linear-gradient(200deg,#3d3d3d,#0f0f0f)',
};

// ---------- renderer ----------
let browser; const ctxs = {}; let count = 0;
async function page(scale) {
  if (!ctxs[scale]) { const c = await browser.newContext({ deviceScaleFactor: scale, viewport: { width: 1200, height: 800 } }); ctxs[scale] = await c.newPage(); }
  return ctxs[scale];
}
const doc = (body, css, cls) => `<!doctype html><html><head><meta charset="utf-8"><style>${FONTCSS}${BASE}${css || ''}</style></head><body class="${cls}">${body}</body></html>`;
function outPath(dir, variant, name) { const p = path.join(ROOT, dir, variant); fs.mkdirSync(p, { recursive: true }); return path.join(p, name + '.png'); }
// fixed-size canvas: renders "Background_PNG" and "Cutout_PNG"
async function canvas(dir, name, w, h, html, { scale = 1, only = null, css = '' } = {}) {
  const p = await page(scale);
  await p.setViewportSize({ width: w, height: h });
  for (const [variant, cls] of [['Background_PNG', ''], ['Cutout_PNG', 'cut']]) {
    if (only && only !== variant) continue;
    await p.setContent(doc(`<div id="art" style="width:${w}px;height:${h}px">${html}</div>`, css, cls));
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: outPath(dir, variant, name), omitBackground: true, clip: { x: 0, y: 0, width: w, height: h } });
    count++;
  }
}
// auto-size element (logos, elements): bg + clear-space padding vs tight cutout
async function element(dir, name, inner, { bgc = W, pad = 80, padCut = 6, scale = 2 } = {}) {
  const p = await page(scale);
  await p.setViewportSize({ width: 3000, height: 2000 });
  for (const [variant, cls, padding, b] of [['Background_PNG', '', pad, bgc], ['Cutout_PNG', 'cut', padCut, 'transparent']]) {
    await p.setContent(doc(`<div id="art" style="display:inline-block;padding:${padding}px;background:${b}">${inner}</div>`, '', cls));
    await p.evaluate(() => document.fonts.ready);
    await p.locator('#art').screenshot({ path: outPath(dir, variant, name), omitBackground: true });
    count++;
  }
}

// ---------- 01 LOGO ----------
async function logos() {
  const D = '01_Logo';
  const names = { primary: 'Primary_untuk-latar-terang', reverse: 'Reverse_untuk-latar-gelap', onyellow: 'OnYellow_untuk-latar-kuning', black: 'Hitam_satu-warna', white: 'Putih_satu-warna' };
  for (const [k, n] of Object.entries(names)) {
    const s = S[k], fsz = 200;
    await element(D, `KBH_Logo_Horizontal_${n}`, lockup(fsz, s), { bgc: s.bg, pad: 1.45 * fsz * .5 + 40 });
    await element(D, `KBH_Logo_Stacked_${n}`, stacked(fsz, s), { bgc: s.bg, pad: 1.45 * fsz * .5 + 40 });
    await element(D, `KBH_Wordmark_${n}`, wm(fsz, s), { bgc: s.bg, pad: 120 });
  }
  const syms = {
    Kuning: [{ tile: Y, k: K, dot: K }, K], Hitam: [{ tile: K, k: Y, dot: Y }, W], Putih: [{ tile: W, k: K, dot: K }, K],
  };
  for (const [n, [o, b]] of Object.entries(syms)) await element(D, `KBH_Simbol_Tile_${n}`, sym(700, o), { bgc: b, pad: 160, padCut: 0 });
  const konly = { Hitam: [{ k: K, dot: K }, Y], Kuning: [{ k: Y, dot: Y }, K], Putih: [{ k: W, dot: W }, K] };
  for (const [n, [o, b]] of Object.entries(konly)) await element(D, `KBH_Simbol_Huruf-K_${n}`, sym(700, { ...o, kOnly: true }), { bgc: b, pad: 160, padCut: 0 });
}

// ---------- 02 WATERMARK ----------
async function watermarks() {
  const D = '02_Watermark';
  const set = [
    ['Logo_Putih_100', lockup(60, S.reverse), PHOTO.a],
    ['Logo_Putih_80', lockup(60, S.reverse, .8), PHOTO.a],
    ['Logo_Hitam_100', lockup(60, S.primary), '#EDEDED'],
    ['Logo_Hitam_80', lockup(60, S.primary, .8), '#EDEDED'],
    ['Logo_Monokrom-Putih_70', lockup(60, S.white, .7), PHOTO.b],
    ['Simbol_Kuning_100', sym(120), PHOTO.a],
    ['Simbol_Putih_80', `<div style="opacity:.8">${sym(120, { tile: W, k: K, dot: K })}</div>`, PHOTO.b],
    ['Wordmark_Putih_100', wm(60, S.reverse), PHOTO.a],
  ];
  for (const [n, h, b] of set) await element(D + '/Lockup', `KBH_Watermark_${n}`, h, { bgc: b, pad: 60, padCut: 4, scale: 3 });
  // YouTube branding watermark 150x150
  await canvas(D + '/Lockup', 'KBH_YouTube-Branding-Watermark_150x150', 150, 150, `${bg(PHOTO.a)}${abs('inset:0;display:flex;align-items:center;justify-content:center', sym(150))}`);
  // full-frame overlays positioned per spec
  const F = D + '/Overlay_Siap-Tempel';
  const frames = [
    ['Instagram-Feed_1080x1350', 1080, 1350, abs('left:0;right:0;bottom:52px;display:flex;justify-content:center', lockup(32, S.reverse))],
    ['Instagram-Square_1080x1080', 1080, 1080, abs('left:0;right:0;bottom:48px;display:flex;justify-content:center', lockup(30, S.reverse))],
    ['Reels-TikTok-Shorts_1080x1920', 1080, 1920, abs('right:56px;top:190px', lockup(30, S.reverse, .85))],
    ['Story_1080x1920', 1080, 1920, abs('left:64px;top:200px', lockup(30, S.reverse))],
    ['YouTube-Video_1920x1080', 1920, 1080, abs('right:64px;top:56px', lockup(30, S.reverse, .85))],
    ['X-Twitter_1600x900', 1600, 900, abs('left:56px;bottom:48px', lockup(30, S.reverse))],
    ['Facebook-LinkedIn_1200x630', 1200, 630, abs('left:48px;bottom:40px', lockup(26, S.reverse))],
  ];
  for (const [n, w, h, el] of frames) await canvas(F, `KBH_Watermark-Overlay_${n}`, w, h, bg(PHOTO.a) + el);
}

// ---------- 03 PROFILE PICTURE ----------
async function profiles() {
  const D = '03_Foto-Profil';
  const plats = [['Instagram-Threads', 1080], ['TikTok', 1080], ['YouTube', 800], ['Facebook', 720], ['X-Twitter', 400], ['LinkedIn', 400]];
  const vars = { Kuning: { tile: Y, k: K, dot: K }, Hitam: { tile: K, k: Y, dot: Y } };
  for (const [pn, px] of plats) for (const [vn, o] of Object.entries(vars)) {
    await canvas(D, `KBH_Profil_${pn}_${px}x${px}_${vn}`, px, px,
      `<div class="avatar" style="position:absolute;inset:0;background:${o.tile};display:flex;align-items:center;justify-content:center">${sym(px * .5, { ...o, kOnly: true })}</div>`);
  }
}

// ---------- 04 COVER / BANNER ----------
function banner(w, h, o) {
  const { fs, tg, pl, row = false, ox = 0 } = o;
  const stripes = side => abs(`${side}:0;top:0;bottom:0;width:${Math.round(w * .26)}px;background:repeating-linear-gradient(115deg,${Y} 0 ${Math.round(h * .03)}px,transparent ${Math.round(h * .03)}px ${Math.round(h * .085)}px);-webkit-mask-image:linear-gradient(to ${side === 'left' ? 'right' : 'left'},#000 10%,transparent)`);
  const txt = `<p style="font:800 ${tg}px/1.2 Archivo;letter-spacing:.22em;color:${W};white-space:nowrap">YANG PENTING, KAMI TANDAI.</p>`;
  const pil = pl ? `<p style="font:600 ${pl}px/1.3 Archivo;letter-spacing:.14em;color:${G};white-space:nowrap">FAKTA UNIK · BUDAYA · FENOMENA SOSIAL · POLITIK · EDUKASI · LIFESTYLE · ENTERTAINMENT</p>` : '';
  const content = row
    ? `<div style="display:flex;align-items:center;gap:${fs * .9}px">${lockup(fs, S.reverse)}<div style="width:3px;height:${fs * 1.2}px;background:${Y}"></div>${txt}</div>`
    : `<div style="display:flex;flex-direction:column;align-items:center;gap:${fs * .32}px">${lockup(fs, S.reverse)}${txt}${pil}</div>`;
  return bg(K) + stripes('left') + stripes('right') + abs(`inset:0;display:flex;align-items:center;justify-content:center;padding-left:${ox}px`, content);
}
async function banners() {
  const D = '04_Cover-Banner';
  await canvas(D, 'KBH_Banner_YouTube_2560x1440', 2560, 1440, banner(2560, 1440, { fs: 120, tg: 30, pl: 18 }));
  await canvas(D, 'KBH_Header_X-Twitter_1500x500', 1500, 500, banner(1500, 500, { fs: 86, tg: 22, pl: 13, ox: 160 }));
  await canvas(D, 'KBH_Cover_Facebook_1702x630', 1702, 630, banner(1702, 630, { fs: 92, tg: 23, pl: 14 }));
  await canvas(D, 'KBH_Cover_LinkedIn-Page_1128x191', 1128, 191, banner(1128, 191, { fs: 34, tg: 13, row: true }), { scale: 2 });
  await canvas(D, 'KBH_Banner_LinkedIn-Personal_1584x396', 1584, 396, banner(1584, 396, { fs: 62, tg: 17, pl: 11, ox: 260 }));
}

// ---------- 05 POST TEMPLATES ----------
function frameFoto(w, h, o = {}) {
  const u = Math.min(w, h) / 1080, land = w / h > 1.3;
  const fs = o.fs || Math.round((land ? 36 : 32) * u), m = Math.round(52 * u);
  const wmEl = land
    ? abs(`left:${m}px;bottom:${m}px`, lockup(fs, S.reverse))
    : abs(`left:0;right:0;bottom:${m}px;display:flex;justify-content:center`, lockup(fs, S.reverse));
  return bg(o.bgc || K) + grad(o.gh || 55) + abs(`right:${m}px;top:${m}px;width:${Math.round(22 * u)}px;height:${Math.round(22 * u)}px;background:${Y}`)
    + wmEl + (o.swipe ? abs(`right:${m}px;bottom:${m}px;height:${1.45 * fs}px;display:flex;align-items:center`, chev(fs * .7, Y)) : '') + (o.extra || '');
}
function frameIsi(w, h, dark = false, extra = '') {
  const u = Math.min(w, h) / 1080, m = Math.round(64 * u), fs = Math.round(26 * u);
  const fg = dark ? W : K;
  return bg(dark ? K : W) + abs(`left:${m}px;top:${m}px`, lockup(fs, dark ? S.reverse : S.primary))
    + abs(`right:${m}px;top:${m + (1.45 * fs - 22 * u) / 2}px;width:${Math.round(22 * u)}px;height:${Math.round(22 * u)}px;background:${dark ? Y : K}`)
    + abs(`left:${m}px;right:${m}px;top:${Math.round(m + 1.45 * fs + 30 * u)}px;height:${Math.max(3, Math.round(4 * u))}px;background:${fg}`)
    + abs(`left:${m}px;bottom:${m}px;font:600 ${Math.round(22 * u)}px/1 Archivo;color:${G};letter-spacing:.1em`, 'SUMBER:')
    + abs(`right:${m}px;bottom:${m - 8 * u}px`, swipe(Math.round(36 * u), dark ? 'light' : 'dark')) + extra;
}
function frameCTA(w, h, o = {}) {
  const handle = o.handle || '@knowbyhours', logoHtml = o.tag ? tagLockup(46 * Math.min(w, h) / 1080, S.onyellow, o.tag) : null;
  const u = Math.min(w, h) / 1080, tall = h / w > 1.6, en = o.lang === 'en';
  const act = (n, l) => `<div style="display:flex;flex-direction:column;align-items:center;gap:${16 * u}px"><div style="width:${120 * u}px;height:${120 * u}px;background:${K};display:flex;align-items:center;justify-content:center">${icon(n, 56 * u, Y)}</div><span style="font:800 ${22 * u}px/1 Archivo;letter-spacing:.14em;color:${K}">${l}</span></div>`;
  return bg(Y) + abs(`inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:${(tall ? 90 : 60) * u}px;text-align:center`,
    `<div>${hlText(en ? 'NOW YOU KNOW.' : 'UDAH TAHU?', (en ? 150 : 170) * u, K, K, Y)}${hlText(en ? '<span class="hl">DON&rsquo;T KEEP IT</span><br><span class="hl">TO YOURSELF.</span>' : '<span class="hl">JANGAN DISIMPAN</span><br><span class="hl">SENDIRI.</span>', 76 * u, K, K, Y, `margin-top:${18 * u}px;line-height:1.12`)}</div>
     <div style="display:flex;gap:${56 * u}px">${act('save', en ? 'SAVE' : 'SIMPAN')}${act('share', en ? 'SHARE' : 'BAGIKAN')}${act('comment', en ? 'COMMENT' : 'KOMENTAR')}</div>
     <div style="display:flex;flex-direction:column;align-items:center;gap:${18 * u}px"><span style="font:800 ${22 * u}px/1 Archivo;letter-spacing:.3em;color:${K}">FOLLOW</span>${logoHtml || lockup(46 * u, S.onyellow)}<span style="font:600 ${28 * u}px/1 Archivo;color:${K}">${handle}</span></div>`);
}
function frameStoryPost() {
  const w = 1080, h = 1920;
  return bg(Y) + abs('left:0;right:0;top:200px;display:flex;justify-content:center', lockup(34, S.onyellow))
    + abs('left:0;right:0;top:330px;text-align:center', hlText('<span class="hl">POST BARU!</span>', 150, K, K, Y))
    + abs(`left:900px;top:560px;width:20px;height:950px;background:${K}`) + abs(`left:160px;top:1490px;width:760px;height:20px;background:${K}`) // offset shadow (L-shape so the window stays transparent)
    + `<div class="bg" style="position:absolute;left:140px;top:540px;width:760px;height:950px;background:${W}"></div>`
    + abs(`left:140px;top:540px;width:760px;height:950px;border:10px solid ${K};background:transparent`)
    + abs('left:0;right:0;top:1580px;display:flex;justify-content:center', `<div style="display:flex;align-items:center;gap:18px"><span class="anton" style="font-size:56px;color:${K}">TAP UNTUK BACA</span>${chev(36, K)}</div>`);
}
function frameStory(w = 1080, h = 1920) {
  return bg(K) + grad(45) + abs('left:72px;top:210px', lockup(30, S.reverse)) + abs(`right:72px;top:${210 + 1.45 * 30 / 2 - 11}px;width:22px;height:22px;background:${Y}`)
    + abs('left:0;right:0;bottom:300px;display:flex;justify-content:center', `<div style="display:flex;align-items:center;gap:16px"><span class="anton" style="font-size:52px;color:${W};--hlb:${Y};--hlt:${K}"><span class="hl">BACA DI FEED</span></span>${chev(32, Y)}</div>`);
}
function frameCover916(w = 1080, h = 1920) {
  return bg(K) + grad(60) + abs('left:0;right:0;top:300px;display:flex;justify-content:center', lockup(32, S.reverse))
    + abs(`left:0;right:0;bottom:430px;display:flex;justify-content:center`, `<div style="width:120px;height:14px;background:${Y}"></div>`);
}
function frameYTThumb(extra = '') {
  return bg(K) + abs('left:0;top:0;bottom:0;width:70%;background:linear-gradient(to right,rgba(11,11,12,.9),rgba(11,11,12,.55) 55%,rgba(11,11,12,0))')
    + abs(`inset:0;border:12px solid ${Y}`) + abs('left:40px;top:36px', lockup(24, S.reverse)) + extra;
}
function frameYTEnd() {
  const box = (x, y, l) => abs(`left:${x}px;top:${y}px;width:640px;height:360px;border:6px solid ${Y}`, `<span style="position:absolute;left:16px;top:14px;font:800 18px/1 Archivo;letter-spacing:.16em;color:${Y}">${l}</span>`);
  return bg(K) + abs('left:120px;top:120px', hlText('<span class="hl">TONTON JUGA</span>', 96, W, Y, K))
    + box(120, 340, 'VIDEO TERBARU') + box(800, 340, 'PALING BANYAK DITONTON')
    + abs(`left:1520px;top:370px;width:300px;height:300px;border-radius:50%;border:6px solid ${W}`)
    + abs('left:1520px;top:700px;width:300px;text-align:center;font:800 20px/1 Archivo;letter-spacing:.2em;color:#FFF', 'SUBSCRIBE')
    + abs('left:120px;bottom:90px', lockup(34, S.reverse)) + abs(`right:120px;bottom:${90 + 1.45 * 34 / 2 - 12}px;font:600 24px/1 Archivo;color:${G}`, '@knowbyhours');
}
function highlightCover(label) {
  return bg(Y) + abs('inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:40px', `${sym(220, { tile: K, k: Y, dot: Y })}<p class="anton" style="font-size:120px;color:${K}">${label}</p>`);
}
async function templates() {
  const D = '05_Template-Post';
  const IG = D + '/Instagram', TT = D + '/TikTok', YT = D + '/YouTube', X = D + '/X-Twitter', FB = D + '/Facebook', LI = D + '/LinkedIn', TH = D + '/Threads';
  // Instagram
  await canvas(IG, 'IG_Feed-Portrait_1080x1350_01-Cover-Foto', 1080, 1350, frameFoto(1080, 1350, { swipe: true }));
  await canvas(IG, 'IG_Feed-Portrait_1080x1350_02-Isi-Terang', 1080, 1350, frameIsi(1080, 1350));
  await canvas(IG, 'IG_Feed-Portrait_1080x1350_03-Isi-Gelap', 1080, 1350, frameIsi(1080, 1350, true));
  await canvas(IG, 'IG_Feed-Portrait_1080x1350_04-Penutup-CTA', 1080, 1350, frameCTA(1080, 1350));
  await canvas(IG, 'IG_Feed-Square_1080x1080_01-Cover-Foto', 1080, 1080, frameFoto(1080, 1080, { swipe: true }));
  await canvas(IG, 'IG_Feed-Square_1080x1080_02-Isi-Terang', 1080, 1080, frameIsi(1080, 1080));
  await canvas(IG, 'IG_Feed-Square_1080x1080_03-Penutup-CTA', 1080, 1080, frameCTA(1080, 1080));
  await canvas(IG, 'IG_Story_1080x1920_01-Frame-Foto', 1080, 1920, frameStory());
  await canvas(IG, 'IG_Story_1080x1920_02-Post-Baru', 1080, 1920, frameStoryPost());
  await canvas(IG, 'IG_Story_1080x1920_03-Penutup-CTA', 1080, 1920, frameCTA(1080, 1920));
  await canvas(IG, 'IG_Reels-Cover_1080x1920', 1080, 1920, frameCover916());
  for (const l of ['FAKTA', 'BUDAYA', 'POLITIK', 'EDUKASI', 'VIRAL', 'LIFESTYLE'])
    await canvas(IG + '/Highlight-Cover', `IG_Highlight-Cover_1080x1920_${l}`, 1080, 1920, highlightCover(l));
  // TikTok
  await canvas(TT, 'TikTok_Video-Cover_1080x1920', 1080, 1920, frameCover916());
  await canvas(TT, 'TikTok_Photo-Mode_1080x1920_01-Cover-Foto', 1080, 1920, frameStory());
  await canvas(TT, 'TikTok_Photo-Mode_1080x1920_02-Isi-Terang', 1080, 1920, frameIsi(1080, 1920));
  await canvas(TT, 'TikTok_Photo-Mode_1080x1920_03-Penutup-CTA', 1080, 1920, frameCTA(1080, 1920));
  // YouTube
  await canvas(YT, 'YouTube_Thumbnail_1280x720', 1280, 720, frameYTThumb());
  await canvas(YT, 'YouTube_Shorts-Cover_1080x1920', 1080, 1920, frameCover916());
  await canvas(YT, 'YouTube_End-Screen_1920x1080', 1920, 1080, frameYTEnd());
  // X
  await canvas(X, 'X_Post_1600x900_01-Foto', 1600, 900, frameFoto(1600, 900));
  await canvas(X, 'X_Post_1600x900_02-Teks', 1600, 900, frameIsi(1600, 900));
  // Facebook
  await canvas(FB, 'FB_Feed_1080x1350_01-Cover-Foto', 1080, 1350, frameFoto(1080, 1350, { swipe: true }));
  await canvas(FB, 'FB_Feed_1080x1350_02-Isi-Terang', 1080, 1350, frameIsi(1080, 1350));
  await canvas(FB, 'FB_Link-Post_1200x630', 1200, 630, frameFoto(1200, 630));
  await canvas(FB, 'FB_Story_1080x1920', 1080, 1920, frameStory());
  // LinkedIn
  await canvas(LI, 'LinkedIn_Post_1200x627_01-Foto', 1200, 627, frameFoto(1200, 627));
  await canvas(LI, 'LinkedIn_Post_1200x1200_02-Teks', 1200, 1200, frameIsi(1200, 1200));
  // Threads
  await canvas(TH, 'Threads_Post_1080x1350_01-Cover-Foto', 1080, 1350, frameFoto(1080, 1350, { swipe: true }));
  await canvas(TH, 'Threads_Post_1080x1350_02-Isi-Terang', 1080, 1350, frameIsi(1080, 1350));
}

// ---------- 06 CONTOH POST (examples) ----------
async function examples() {
  const D = '06_Contoh-Post';
  const h1 = (txt, fs, extra = '') => hlText(txt, fs, W, Y, K, `line-height:1.04;${extra}`);
  await canvas(D, 'Contoh_IG-Feed_1080x1350_Cover', 1080, 1350, frameFoto(1080, 1350, {
    swipe: true, bgc: PHOTO.a, gh: 65,
    extra: abs('left:52px;top:52px', tag('FAKTA UNIK', 24)) + abs('left:56px;right:56px;bottom:170px', h1('Indonesia punya <span class="hl">718 bahasa daerah.</span> Kamu bisa berapa?', 96)),
  }));
  await canvas(D, 'Contoh_IG-Feed_1080x1350_Isi', 1080, 1350, frameIsi(1080, 1350, false,
    abs('left:64px;right:64px;top:230px', `${hlText('Kenapa bisa <span class="hl">sebanyak itu?</span>', 84, K, Y, K, 'line-height:1.05')}<p style="font:400 34px/1.5 Archivo;color:${K};margin-top:44px">Indonesia terdiri dari ribuan pulau. Jarak dan isolasi geografis membuat tiap komunitas mengembangkan bahasanya sendiri.</p><p style="font:400 34px/1.5 Archivo;color:${K};margin-top:28px">Papua saja menyumbang <b style="font-weight:800">lebih dari 400 bahasa.</b></p>`)
    + abs('left:186px;bottom:64px;font:600 22px/1 Archivo;color:#8A8A8F;letter-spacing:.04em', 'Badan Bahasa, Kemendikbudristek')));
  await canvas(D, 'Contoh_TikTok-Reels_1080x1920_Cover', 1080, 1920, bg(PHOTO.b) + grad(60) + abs('left:0;right:0;top:300px;display:flex;justify-content:center', lockup(32, S.reverse))
    + abs('left:80px;right:80px;top:1120px;text-align:center', tag('BUDAYA', 26) + h1('Kenapa kita suka <span class="hl">ngaret?</span>', 120, 'margin-top:36px')));
  await canvas(D, 'Contoh_YouTube-Thumbnail_1280x720', 1280, 720, frameYTThumb(abs('left:48px;bottom:56px;width:640px', h1('<span class="hl">Jam karet:</span> budaya atau alasan?', 92))).replace(bg(K), bg(PHOTO.a)));
  await canvas(D, 'Contoh_X-Post_1600x900', 1600, 900, frameFoto(1600, 900, {
    bgc: PHOTO.b, gh: 70, extra: abs('left:56px;top:52px', tag('FENOMENA SOSIAL', 24)) + abs('left:56px;right:300px;bottom:150px', h1('War tiket konser: <span class="hl">habis dalam 5 menit,</span> kok bisa?', 84)),
  }));
}

// ---------- 07 ELEMEN GRAFIS ----------
async function elements() {
  const D = '07_Elemen-Grafis';
  const cats = ['FAKTA UNIK', 'VIRAL', 'POLITIK', 'BUDAYA', 'EDUKASI', 'WAWASAN', 'FENOMENA SOSIAL', 'CERITA', 'LIFESTYLE', 'ENTERTAINMENT', 'INFO', 'BREAKING'];
  for (const c of cats) {
    const n = c.replace(/ /g, '-');
    await element(D + '/Tag-Kategori', `Tag_${n}_Kuning`, tag(c, 40), { bgc: K, pad: 50, padCut: 0 });
    await element(D + '/Tag-Kategori', `Tag_${n}_Hitam`, tag(c, 40, { bgc: K, fg: Y }), { bgc: W, pad: 50, padCut: 0 });
    await element(D + '/Tag-Kategori', `Tag_${n}_Outline`, tag(c, 40, { bgc: W, fg: K, border: K }), { bgc: Y, pad: 50, padCut: 0 });
  }
  const bar = (w, h, c) => `<svg width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" style="display:block"><polygon points="${h * .12},${h * .14} ${w},0 ${w - h * .1},${h * .86} 0,${h}" fill="${c}"/></svg>`;
  for (const [n, w, h] of [['S', 420, 96], ['M', 820, 116], ['L', 1300, 136]]) {
    await element(D + '/Highlight-Stabilo', `Highlight_${n}_Kuning`, bar(w, h, Y), { bgc: K, pad: 60, padCut: 0 });
    await element(D + '/Highlight-Stabilo', `Highlight_${n}_Hitam`, bar(w, h, K), { bgc: Y, pad: 60, padCut: 0 });
  }
  await element(D + '/Navigasi', 'Swipe_Hitam', swipe(90, 'dark'), { bgc: W, pad: 60 });
  await element(D + '/Navigasi', 'Swipe_Putih', swipe(90, 'light'), { bgc: K, pad: 60 });
  await element(D + '/Navigasi', 'Geser_Hitam', swipe(90, 'dark').replace('SWIPE', 'GESER'), { bgc: W, pad: 60 });
  await element(D + '/Navigasi', 'Geser_Putih', swipe(90, 'light').replace('SWIPE', 'GESER'), { bgc: K, pad: 60 });
  await element(D + '/Navigasi', 'Panah_Kuning', chev(80, Y), { bgc: K, pad: 60 });
  await element(D + '/Navigasi', 'Panah_Hitam', chev(80, K), { bgc: Y, pad: 60 });
  const stamp = (t, b, f, rot) => `<div style="transform:rotate(${rot}deg);margin:40px"><div class="anton" style="font-size:120px;background:${b};color:${f};padding:14px 40px 10px;border:8px solid ${K}">${t}</div></div>`;
  await element(D + '/Stempel', 'Stempel_FAKTA', stamp('FAKTA', Y, K, -4), { bgc: W, pad: 40, padCut: 0 });
  await element(D + '/Stempel', 'Stempel_HOAKS', stamp('HOAKS', K, Y, 4), { bgc: W, pad: 40, padCut: 0 });
  await element(D + '/Stempel', 'Stempel_CEK-FAKTA', stamp('CEK FAKTA', Y, K, -3), { bgc: W, pad: 40, padCut: 0 });
  await element(D + '/Stempel', 'Stempel_BARU', stamp('BARU!', Y, K, -6), { bgc: K, pad: 40, padCut: 0 });
  await element(D + '/Stempel', 'Stempel_VIRAL', stamp('VIRAL', K, Y, 5), { bgc: Y, pad: 40, padCut: 0 });
  for (const [n, c, b] of [['Kuning', Y, K], ['Hitam', K, Y], ['Putih', W, K]]) {
    await element(D + '/Ikon', `Ikon-Kutipan_${n}`, `<svg width="300" height="200" viewBox="0 0 150 100" style="display:block"><g fill="${c}"><path d="M22 0h30L38 36h22v64H0V36z"/><path d="M112 0h30l-14 36h22v64H90V36z"/></g></svg>`, { bgc: b, pad: 60, padCut: 10 });
    await element(D + '/Ikon', `Titik-Notifikasi_${n}`, `<div style="width:120px;height:120px;background:${c}"></div>`, { bgc: b, pad: 60, padCut: 0 });
    for (const ic of ['save', 'share', 'comment']) await element(D + '/Ikon', `Ikon-${{ save: 'Simpan', share: 'Bagikan', comment: 'Komentar' }[ic]}_${n}`, icon(ic, 240, c), { bgc: b, pad: 60, padCut: 0 });
  }
  await canvas(D + '/Pola', 'Pola-Garis-Stabilo_1080x1080', 1080, 1080, bg(K) + abs(`inset:0;background:repeating-linear-gradient(115deg,${Y} 0 34px,transparent 34px 96px)`));
  await canvas(D + '/Pola', 'Pola-Kotak-Notifikasi_1080x1080', 1080, 1080, bg(Y) + abs(`inset:0;background:linear-gradient(${K},${K}) 0 0/36px 36px no-repeat;background-repeat:repeat;background-size:36px 36px;-webkit-mask:repeating-conic-gradient(#000 0 25%,transparent 0 50%) 0 0/144px 144px`));
  await canvas(D + '/Overlay', 'Gradien-Bawah_1080x1350', 1080, 1350, bg(PHOTO.a) + grad(60));
  await canvas(D + '/Overlay', 'Gradien-Bawah_1080x1920', 1080, 1920, bg(PHOTO.a) + grad(55));
  await canvas(D + '/Overlay', 'Gradien-Kiri_1920x1080', 1920, 1080, bg(PHOTO.a) + abs('left:0;top:0;bottom:0;width:70%;background:linear-gradient(to right,rgba(11,11,12,.9),rgba(11,11,12,.55) 55%,rgba(11,11,12,0))'));
}

// ---------- 09 BRAND GUIDE ----------
const rgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
const cmyk = h => { const [r, g, b] = rgb(h).map(v => v / 255), k = 1 - Math.max(r, g, b); if (k === 1) return [0, 0, 0, 100]; return [(1 - r - k) / (1 - k), (1 - g - k) / (1 - k), (1 - b - k) / (1 - k), k].map(v => Math.round(v * 100)); };
async function guide() {
  const D = '09_Brand-Guide';
  const title = (t, sub) => abs('left:96px;top:80px', `<p style="font:800 18px/1 Archivo;letter-spacing:.24em;color:${G}">KNOWBYHOURS · BRAND GUIDE · ${sub}</p>${hlText(`<span class="hl">${t}</span>`, 84, K, Y, K, 'margin-top:18px')}`) + abs('right:96px;top:80px', lockup(26, S.primary));
  const pal = [['Tinta Hitam', K, 'Teks, latar headline, frame', '45%'], ['Stabilo Kuning', Y, 'Highlight, simbol, tag', '15%'], ['Kertas Putih', W, 'Slide teks, infografik', '30%'], ['Abu Arsip', G, 'Sumber, tanggal, meta', '8%'], ['Biru Tautan', B, 'Khusus link & “baca selengkapnya”', '2%']];
  const card = ([n, h, r, p]) => { const [R, Gg, Bb] = rgb(h), [c, m, y, k] = cmyk(h); return `<div style="flex:1;background:${W};border:2px solid ${K};display:flex;flex-direction:column"><div style="height:380px;background:${h};border-bottom:2px solid ${K};display:flex;align-items:flex-end;padding:20px"><span class="anton" style="font-size:56px;color:${h === K || h === B || h === G ? W : K}">${p}</span></div><div style="padding:24px;display:flex;flex-direction:column;gap:8px;font:400 20px/1.35 Archivo;color:${K}"><b style="font-weight:800;font-size:28px">${n}</b><span>HEX ${h.toUpperCase()}</span><span>RGB ${R} ${Gg} ${Bb}</span><span>CMYK ${c} ${m} ${y} ${k}</span><span style="color:#555;margin-top:6px">${r}</span></div></div>`; };
  await canvas(D, 'Guide_01_Palet-Warna_1920x1080', 1920, 1080, bg(W) + title('Palet warna', '01') + abs('left:96px;right:96px;top:290px;display:flex;gap:24px', pal.map(card).join('')));
  const spec = (f, w, n, use, sample) => `<div style="flex:1;border:2px solid ${K};background:${W};padding:40px;display:flex;flex-direction:column;gap:18px"><div style="font-family:${f};font-weight:${w};font-size:200px;line-height:.9;color:${K}">Aa</div><b style="font:800 32px/1 Archivo;color:${K}">${n}</b><span style="font:400 20px/1.4 Archivo;color:#555">${use}</span><div style="font-family:${f};font-weight:${w};font-size:34px;line-height:1.25;color:${K};${f === 'Anton' ? 'text-transform:uppercase' : ''}">${sample}</div></div>`;
  await canvas(D, 'Guide_02_Tipografi_1920x1080', 1920, 1080, bg(W) + title('Tipografi', '02') + abs('left:96px;right:96px;top:290px;bottom:96px;display:flex;gap:24px',
    spec('Anton', 400, 'Anton · Regular', 'Headline, judul, logo. Selalu HURUF KAPITAL. Leading 0,95–1,05.', 'ABCDEFGHIJKLMNOPQRSTUVWXYZ<br>0123456789 ?!”%') +
    spec('Archivo', 400, 'Archivo · Regular / SemiBold / ExtraBold', 'Isi carousel, caption, subtitle, tag (ExtraBold + spasi huruf 12%).', 'Aa Bb Cc Dd Ee Ff Gg Hh Ii Jj<br>Kk Ll Mm Nn Oo Pp Qq Rr 0123') +
    `<div style="flex:.8;border:2px solid ${K};background:${Y};padding:40px;display:flex;flex-direction:column;justify-content:center;gap:26px;color:${K}">${[['H1 · 96 pt', '<span class="anton" style="font-size:64px">Headline</span>'], ['H2 · 44 pt', '<span style="font:800 36px Archivo">Subjudul</span>'], ['Body · 26 pt', '<span style="font:400 24px Archivo">Isi carousel dan caption</span>'], ['Tag · 16 pt', '<span style="font:800 18px Archivo;letter-spacing:.12em">FAKTA UNIK</span>']].map(([a, b]) => `<div><div style="font:600 16px/1 Archivo;letter-spacing:.1em;margin-bottom:6px">${a}</div>${b}</div>`).join('')}</div>`));
  const tile = (inner, label, bad = true) => `<div style="flex:1;display:flex;flex-direction:column;gap:14px"><div style="height:230px;border:2px solid ${K};background:${W};display:flex;align-items:center;justify-content:center;position:relative;overflow:hidden">${inner}${bad ? `<svg width="44" height="44" viewBox="0 0 44 44" style="position:absolute;right:12px;top:12px"><rect width="44" height="44" fill="${K}"/><path d="M13 13l18 18M31 13L13 31" stroke="${Y}" stroke-width="5"/></svg>` : ''}</div><span style="font:600 19px/1.3 Archivo;color:${K}">${label}</span></div>`;
  const clr = `<div style="position:relative;padding:${1.45 * 64 * .5}px;border:3px dashed ${K}">${lockup(64, S.primary)}<span style="position:absolute;left:8px;top:6px;font:600 15px Archivo;color:${G}">X = ½ tinggi simbol</span></div>`;
  await canvas(D, 'Guide_03_Penggunaan-Logo_1920x1080', 1920, 1080, bg(W) + title('Penggunaan logo', '03')
    + abs('left:96px;top:290px;width:820px;height:400px;border:2px solid #0B0B0C;display:flex;align-items:center;justify-content:center;background:#F4F4F4', clr)
    + abs('left:96px;top:710px;width:820px;font:400 21px/1.5 Archivo;color:#0B0B0C', '<b style="font-weight:800">Area aman:</b> beri ruang kosong minimal setengah tinggi simbol di semua sisi.<br><b style="font-weight:800">Ukuran minimum:</b> simbol 48 px · logo horizontal 160 px · cetak 25 mm.')
    + abs('left:960px;right:96px;top:290px;display:grid;grid-template-columns:1fr 1fr;gap:24px',
      tile(`<div style="transform:scaleX(1.5)">${lockup(30, S.primary)}</div>`, 'Jangan ditarik / diubah proporsinya') +
      tile(lockup(30, { ...S.primary, tile: B, hlb: '#FF5A5A' }), 'Jangan ganti warna di luar palet') +
      tile(`<div style="display:flex;align-items:center;gap:10px">${sym(44)}<span class="anton" style="font-size:30px;color:${K}">KNOWBYHOURS</span></div>`, 'Jangan hilangkan highlight pada KNOW') +
      tile(`<div style="position:absolute;inset:0;background:${PHOTO.b.replace(/#4d4d4d|#3d3d3d/, '#d0d0d0')}"></div><div style="position:relative">${lockup(30, S.primary)}</div>`, 'Jangan taruh versi hitam di foto gelap')));
  const mini = (w, h, label, el) => `<div style="display:flex;flex-direction:column;gap:14px;align-items:flex-start"><div style="position:relative;width:${w}px;height:${h}px;background:${PHOTO.a};border:2px solid ${K};overflow:hidden">${el}</div><span style="font:600 19px/1.35 Archivo;color:${K}">${label}</span></div>`;
  await canvas(D, 'Guide_04_Penempatan-Watermark_1920x1080', 1920, 1080, bg(W) + title('Penempatan watermark', '04') + abs('left:96px;right:96px;top:290px;display:flex;gap:48px;align-items:flex-start',
    mini(320, 400, '<b>Feed IG/FB/Threads 4:5</b><br>Tengah bawah · lebar 20% · 100%', abs('left:0;right:0;bottom:16px;display:flex;justify-content:center', lockup(10, S.reverse))) +
    mini(270, 480, '<b>Reels/TikTok/Shorts 9:16</b><br>Kanan atas · di bawah 10% atas · 85%', abs('right:14px;top:50px', lockup(9, S.reverse, .85))) +
    mini(480, 270, '<b>YouTube 16:9</b><br>Kanan atas · 85% · simbol saja untuk branding', abs('right:18px;top:16px', lockup(10, S.reverse, .85))) +
    mini(400, 225, '<b>X / LinkedIn landscape</b><br>Kiri bawah · 100%', abs('left:14px;bottom:12px', lockup(10, S.reverse)))));
}

module.exports = { FONTCSS, BASE, S, Y, K, W, G, B, sym, wm, lockup, tagLockup, stacked, chev, abs, bg, grad, hlText, tag, swipe, icon, frameCTA, PHOTO };
if (require.main === module) (async () => {
  browser = await chromium.launch();
  const only = process.argv[2];
  const jobs = { logos, watermarks, profiles, banners, templates, examples, elements, guide };
  for (const [k, f] of Object.entries(jobs)) { if (only && only !== k) continue; const t = Date.now(); await f(); console.log(k, 'done', count, ((Date.now() - t) / 1000).toFixed(1) + 's'); }
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
