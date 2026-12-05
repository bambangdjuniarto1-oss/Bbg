// Bidan Rika — Mom & Baby Care · token brand + komponen dasar (logo, ikon, ornamen, font)
// Semua template & generator brand kit ambil dari sini, jadi ganti warna cukup di PALETTES.
const fs = require('fs'), path = require('path');

const ROOT = path.join(__dirname, '..');
const FONT_DIR = path.join(ROOT, 'fonts');

// ---------- PALET ----------
// Opsi A = rekomendasi (dipakai default). Ganti lewat env PALET=B / PALET=C.
const PALETTES = {
  A: {
    nama: 'Terakota Lembut', ket: 'Terakota dari logo + cream + sage. Hangat, bersih, terasa natural & medis.',
    primary: '#C2735A', primaryDark: '#9E5641', primarySoft: '#E7B8A5',
    cream: '#FBF5EF', blush: '#F4E1D8', sand: '#EFE4DA',
    accent: '#8FA58C', accentDark: '#5C7559', accentSoft: '#DDE6DA',
    lilac: '#E4D6DF', ink: '#3B2A25', muted: '#7B6660', line: '#8C6A60', white: '#FFFFFF',
  },
  B: {
    nama: 'Dusty Rose', ket: 'Lebih pink, dekat dengan feed lama. Lembut & feminin.',
    primary: '#C47F86', primaryDark: '#9B5A61', primarySoft: '#EBC3C6',
    cream: '#FFF8F5', blush: '#F7E3E2', sand: '#F1E6E2',
    accent: '#D2A66C', accentDark: '#8F6A36', accentSoft: '#F4E6D1',
    lilac: '#E7DCE6', ink: '#3E2A2F', muted: '#806A70', line: '#8E6870', white: '#FFFFFF',
  },
  C: {
    nama: 'Peach Clay', ket: 'Peach-tanah liat + biru kalem. Ceria tapi tetap klinis.',
    primary: '#CF8B66', primaryDark: '#A2603E', primarySoft: '#F2C9AF',
    cream: '#FFF8F1', blush: '#FAE7D8', sand: '#F3E8DD',
    accent: '#7E9DB4', accentDark: '#4C6E87', accentSoft: '#DCE6EE',
    lilac: '#E2DDE8', ink: '#33302E', muted: '#76706B', line: '#86695C', white: '#FFFFFF',
  },
};
const PAL_KEY = (process.env.PALET || 'A').toUpperCase();
const C = PALETTES[PAL_KEY] || PALETTES.A;

// ---------- kontras WCAG ----------
const lum = hex => {
  const v = [1, 3, 5].map(i => parseInt(hex.slice(i, i + 2), 16) / 255).map(c => c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4);
  return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2];
};
const contrast = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((m, n) => n - m); return (x + 0.05) / (y + 0.05); };
const grade = r => r >= 7 ? 'AAA' : r >= 4.5 ? 'AA' : r >= 3 ? 'AA besar' : 'Gagal';

// ---------- FONT ----------
// Quicksand = judul & wordmark (paling mirip tulisan logo). Nunito = teks isi. Keduanya OFL.
const FONT_FILES = [
  ['Quicksand', 500, 'normal', 'Quicksand-500.woff2'], ['Quicksand', 600, 'normal', 'Quicksand-600.woff2'], ['Quicksand', 700, 'normal', 'Quicksand-700.woff2'],
  ['Nunito', 400, 'normal', 'Nunito-400.woff2'], ['Nunito', 600, 'normal', 'Nunito-600.woff2'], ['Nunito', 700, 'normal', 'Nunito-700.woff2'],
  ['Nunito', 800, 'normal', 'Nunito-800.woff2'], ['Nunito', 400, 'italic', 'Nunito-400-italic.woff2'], ['Nunito', 700, 'italic', 'Nunito-700-italic.woff2'],
];
let _fontcss;
const FONTCSS = () => _fontcss || (_fontcss = FONT_FILES.map(([f, w, st, file]) =>
  `@font-face{font-family:'${f}';font-weight:${w};font-style:${st};src:url(data:font/woff2;base64,${fs.readFileSync(path.join(FONT_DIR, file)).toString('base64')}) format('woff2')}`).join(''));

const BASE = () => `*{box-sizing:border-box;margin:0;padding:0}html,body{background:transparent}
body{font-family:Nunito,sans-serif;color:${C.ink};-webkit-font-smoothing:antialiased;text-rendering:geometricPrecision}
.q{font-family:Quicksand,sans-serif}.hl{color:${C.primary}}
#art{position:relative;overflow:hidden}`;

// ---------- ILUSTRASI LOGO (gambar ulang vektor, versi sementara) ----------
// Tangan dewasa menggenggam kepalan tangan bayi + blob warna, digambar ulang dari logo lama.
const ILLU_VB = '85 95 1185 705';
function illustration(h, o = {}) {
  const { line = C.line, b1 = C.primary, b2 = '#E8D5CF', b3 = C.lilac, b4 = '#D98A6C', b5 = '#EADDD8', cuff = '#E3C9CC', mono = null, sw = 7 } = o;
  const m = c => mono || c;
  const w = h * 1185 / 705;
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="${ILLU_VB}" style="display:block;flex:none;overflow:visible">
<g opacity="${mono ? 1 : 1}">
<ellipse cx="1035" cy="262" rx="78" ry="150" transform="rotate(-6 1035 262)" fill="${m(b1)}" ${mono ? 'opacity=".9"' : ''}/>
<rect x="1060" y="225" width="140" height="270" rx="70" transform="rotate(4 1130 360)" fill="${m(b2)}" opacity="${mono ? .45 : .9}"/>
<ellipse cx="925" cy="410" rx="42" ry="34" fill="${m(b3)}" ${mono ? 'opacity=".45"' : ''}/>
<ellipse cx="990" cy="565" rx="62" ry="68" transform="rotate(20 990 565)" fill="${m(b4)}" ${mono ? 'opacity=".75"' : ''}/>
<ellipse cx="1205" cy="505" rx="55" ry="26" transform="rotate(-10 1205 505)" fill="${m(b5)}" ${mono ? 'opacity=".4"' : ''}/>
</g>
<g fill="none" stroke="${m(line)}" stroke-width="${sw}" stroke-linecap="round" stroke-linejoin="round">
<path d="M100 425 C170 440 230 465 300 468 C335 470 360 462 385 452"/><path d="M100 645 C170 648 240 648 320 646"/>
<path d="M338 505 C333 540 333 575 340 605" stroke="${m(cuff)}" stroke-width="${sw * 2.6}" ${mono ? 'opacity=".5"' : ''}/>
<path d="M385 452 C420 430 470 440 490 470 C500 485 498 500 490 510"/><path d="M420 560 C440 535 480 528 500 540 C520 552 512 580 490 590"/>
<path d="M415 610 C440 590 480 590 500 605 C515 620 505 645 480 650"/><path d="M330 650 C380 680 440 690 500 668 C520 660 530 640 520 620"/>
<path d="M440 470 C470 480 480 520 470 545"/>
<path d="M492 505 C515 470 520 440 560 410 C620 360 700 310 790 255 C810 242 830 238 870 240 C900 242 930 246 960 248"/>
<path d="M500 540 C540 520 580 520 600 510 C640 480 700 460 760 470 C800 478 830 500 840 510"/><path d="M790 420 C805 450 820 480 838 505"/>
<path d="M600 510 C620 560 650 590 660 640"/>
<path d="M840 510 C800 560 740 600 680 620 C640 635 625 670 640 700 C650 718 690 722 720 712 C800 690 870 650 940 620"/>
<path d="M740 708 C760 740 780 775 800 780 C825 785 830 750 822 720"/><path d="M822 690 C845 720 860 760 868 770 C885 780 900 740 880 700"/>
<path d="M960 248 C1000 250 1040 262 1080 300"/><path d="M1030 590 C1080 560 1130 540 1180 520"/>
</g></svg>`;
}

// ---------- LOGO ----------
// varian: 'warna' (default), 'putih' (di atas terakota/foto), 'gelap' (1 warna ink), 'terakota' (1 warna)
function tone(v) {
  if (v === 'putih') return { name: C.white, sub: C.white, illu: { mono: C.white } };
  if (v === 'gelap') return { name: C.ink, sub: C.ink, illu: { mono: C.ink } };
  if (v === 'terakota') return { name: C.primary, sub: C.primary, illu: { mono: C.primary } };
  return { name: C.primary, sub: C.primaryDark, illu: {} };
}
const wordmark = (fs, v = 'warna', align = 'left') => {
  const t = tone(v);
  return `<div style="display:flex;flex-direction:column;align-items:${align === 'center' ? 'center' : 'flex-start'};line-height:1">
  <span class="q" style="font-weight:700;font-size:${fs}px;letter-spacing:-.005em;color:${t.name};white-space:nowrap">Bidan Rika</span>
  <span class="q" style="font-weight:600;font-size:${fs * .43}px;letter-spacing:.045em;color:${t.sub};margin-top:${fs * .14}px;white-space:nowrap">Mom &amp; Baby Care</span></div>`;
};
// horizontal = susunan logo lama (ilustrasi kiri, tulisan kanan)
const logoH = (fs, v = 'warna') => `<div style="display:flex;align-items:center;gap:${fs * .05}px">${illustration(fs * 1.55, { ...tone(v).illu, sw: 8 })}<div style="margin-left:${-fs * .22}px">${wordmark(fs, v)}</div></div>`;
// utama = bertumpuk (ilustrasi di atas, tulisan di tengah bawah)
const logoStack = (fs, v = 'warna') => `<div style="display:flex;flex-direction:column;align-items:center;gap:${fs * .18}px">${illustration(fs * 2.1, { ...tone(v).illu, sw: 7.5 })}${wordmark(fs, v, 'center')}</div>`;
// ikon bulat untuk foto profil
const logoRound = (px, v = 'warna') => {
  const bgc = v === 'putih' ? C.primary : C.cream;
  return `<div style="width:${px}px;height:${px}px;border-radius:50%;background:${bgc};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:${px * .03}px;overflow:hidden">
  ${illustration(px * .36, { ...tone(v).illu, sw: 9 })}
  <span class="q" style="font-weight:700;font-size:${px * .135}px;color:${tone(v).name};line-height:1;white-space:nowrap">Bidan Rika</span>
  <span class="q" style="font-weight:600;font-size:${px * .056}px;letter-spacing:.06em;color:${tone(v).sub};white-space:nowrap">Mom &amp; Baby Care</span></div>`;
};

// ---------- IKON LAYANAN (garis, 24x24) ----------
const ICONS = {
  bayi: '<circle cx="12" cy="13" r="7.5"/><path d="M12 5.5c-.2-1.7 1-2.8 2.5-2.3"/><path d="M9.3 15.6c1.5 1.2 3.9 1.2 5.4 0"/><circle cx="9.4" cy="12.2" r=".5" fill="currentColor"/><circle cx="14.6" cy="12.2" r=".5" fill="currentColor"/>',
  anak: '<circle cx="12" cy="5" r="2.5"/><path d="M12 8.2v6.6"/><path d="M7.5 10.2 12 12l4.5-1.8"/><path d="M9.3 21 12 14.8 14.7 21"/>',
  pijat: '<path d="M7 11.5V5.6a1.3 1.3 0 0 1 2.6 0V10"/><path d="M9.6 9.6V4.3a1.3 1.3 0 0 1 2.6 0V10"/><path d="M12.2 10V5a1.3 1.3 0 0 1 2.6 0v5.4"/><path d="M14.8 10.4V7.6a1.3 1.3 0 0 1 2.6 0v6c0 4-2.6 7-6.2 7-2.6 0-4-1.4-5.4-3.5L4 13.8a1.4 1.4 0 0 1 2.2-1.7L7 13"/>',
  newborn: '<path d="M8 3.5 4 6l1.8 3.5L8 8.5V20h8V8.5l2.2 1L20 6l-4-2.5c-.6 1.6-2.2 2.5-4 2.5s-3.4-.9-4-2.5z"/>',
  laktasi: '<path d="M12 3.5s6 6.4 6 10.5a6 6 0 0 1-12 0C6 9.9 12 3.5 12 3.5z"/><path d="M9.2 14.5a2.9 2.9 0 0 0 2.4 2.6"/>',
  hamil: '<circle cx="11" cy="4.5" r="2"/><path d="M10 8.2c-1.5 1-2 3-1.6 5 .3 1.3 0 3-.4 4.5L7.5 21"/><path d="M11.2 8.2c1 1 1.4 2 1.4 3 2.6.4 4 2.2 4 4.2s-1.6 3.3-3.8 3.3H11l-.4 2.3"/>',
  nifas: '<path d="M12 20s-7-4.4-7-9.6A3.9 3.9 0 0 1 12 8a3.9 3.9 0 0 1 7 2.4C19 15.6 12 20 12 20z"/><path d="M12 8V4.5M9.5 5.5 12 3l2.5 2.5"/>',
  mom: '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/><path d="M18.5 16.5l.7 1.8 1.8.7-1.8.7-.7 1.8-.7-1.8-1.8-.7 1.8-.7z"/>',
  renang: '<circle cx="12" cy="9" r="5"/><circle cx="12" cy="9" r="2"/><path d="M3 18c1.5 0 1.5-1 3-1s1.5 1 3 1 1.5-1 3-1 1.5 1 3 1 1.5-1 3-1 1.5 1 3 1"/>',
  cukur: '<circle cx="6.5" cy="17" r="2.6"/><circle cx="17.5" cy="17" r="2.6"/><path d="M8.2 15 16 4M15.8 15 8 4"/>',
  tindik: '<circle cx="12" cy="7" r="2.6"/><path d="M12 9.6v2.2"/><path d="M12 11.8l3.2 4.6L12 21l-3.2-4.6z"/>',
  promo: '<path d="M3.5 12.6V4.5h8.1l8.9 8.9-8 8z"/><circle cx="8" cy="9" r="1.4"/>',
  rumah: '<path d="M4 11 12 4l8 7v9H4z"/><path d="M12 17.6s-3-1.9-3-4a1.6 1.6 0 0 1 3-.8 1.6 1.6 0 0 1 3 .8c0 2.1-3 4-3 4z"/>',
  wa: '<path d="M4 20l1.3-3.8A8 8 0 1 1 8.2 19z"/><path d="M9 9.2c0 3 2.6 5.6 5.6 5.6l1-1.6-2-1-.9.8a4 4 0 0 1-1.9-1.9l.8-.9-1-2z" stroke-width="1.4"/>',
  lokasi: '<path d="M12 21s-6.5-6.1-6.5-11A6.5 6.5 0 0 1 18.5 10c0 4.9-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/>',
  kalender: '<rect x="3.5" y="5" width="17" height="15.5" rx="3"/><path d="M3.5 10h17M8 3v4M16 3v4"/><path d="M8.5 14.5l2 2 4-4"/>',
  cek: '<circle cx="12" cy="12" r="8.5"/><path d="M8.2 12.3l2.6 2.6 5-5.2"/>',
  bintang: '<path d="M12 3.6l2.6 5.3 5.8.8-4.2 4.1 1 5.8-5.2-2.7-5.2 2.7 1-5.8-4.2-4.1 5.8-.8z" fill="currentColor"/>',
  simpan: '<path d="M6.5 3.5h11v17L12 16.6l-5.5 3.9z"/>',
  bagikan: '<path d="M3 11.2 21 3.5l-7 17.3-2.6-7z"/><path d="M11.4 13.8 21 3.5"/>',
  sertifikat: '<path d="M12 3l7 3v5.5c0 4.6-3 8.1-7 9.5-4-1.4-7-4.9-7-9.5V6z"/><path d="M8.8 12.1l2.2 2.2 4.2-4.3"/>',
  sumber: '<path d="M4 5.5c2.7-1 5.3-1 8 .7 2.7-1.7 5.3-1.7 8-.7v13c-2.7-1-5.3-1-8 .7-2.7-1.7-5.3-1.7-8-.7z"/><path d="M12 6.2v13"/>',
  dokter: '<path d="M6 3.5v5a4 4 0 0 0 8 0v-5"/><path d="M10 12.5v2.7a4.5 4.5 0 0 0 9 0v-2"/><circle cx="19" cy="11" r="2"/>',
  jam: '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
  geser: '<path d="M5 12h13M13 6.5l5.5 5.5-5.5 5.5"/>',
  hati: '<path d="M12 20s-7.5-4.6-7.5-10.1A4.1 4.1 0 0 1 12 7.6a4.1 4.1 0 0 1 7.5 2.3C19.5 15.4 12 20 12 20z"/>',
  kutip: '<path d="M10 7c-3 1-4.5 3.4-4.5 6.6V17h4.5v-4.5H7.6c0-1.8 1-3.2 2.9-3.9zM18.5 7c-3 1-4.5 3.4-4.5 6.6V17h4.5v-4.5h-2.4c0-1.8 1-3.2 2.9-3.9z" fill="currentColor" stroke="none"/>',
};
const icon = (n, px, c = C.primary, sw = 1.7) => `<svg width="${px}" height="${px}" viewBox="0 0 24 24" fill="none" stroke="${c}" stroke-width="${sw}" stroke-linecap="round" stroke-linejoin="round" style="display:block;flex:none;color:${c}">${ICONS[n] || ''}</svg>`;

// ---------- ORNAMEN ----------
// blob organik (bentuk dari logo), lengkung garis, titik
const BLOBS = [
  'M54 6c22 2 40 22 42 46s-12 44-36 46S8 86 4 60 32 4 54 6z',
  'M50 4c26 0 46 16 46 42s-18 50-46 50S4 80 4 52 24 4 50 4z',
  'M58 8c20 6 36 26 30 50S58 98 34 92 2 62 10 36 38 2 58 8z',
];
const blob = (x, y, w, h, color, { k = 0, rot = 0, op = 1, z = 0 } = {}) =>
  `<svg style="position:absolute;left:${x}px;top:${y}px;transform:rotate(${rot}deg);opacity:${op};z-index:${z}" width="${w}" height="${h}" viewBox="0 0 100 100" preserveAspectRatio="none"><path d="${BLOBS[k % BLOBS.length]}" fill="${color}"/></svg>`;
const arc = (x, y, w, color, { rot = 0, op = 1, sw = 3 } = {}) =>
  `<svg style="position:absolute;left:${x}px;top:${y}px;transform:rotate(${rot}deg);opacity:${op}" width="${w}" height="${w * .5}" viewBox="0 0 200 100"><path d="M6 94C20 40 60 8 100 8s80 32 94 86" fill="none" stroke="${color}" stroke-width="${sw}" stroke-linecap="round" stroke-dasharray="2 12"/></svg>`;
const sparkle = (x, y, s, color, op = 1) =>
  `<svg style="position:absolute;left:${x}px;top:${y}px;opacity:${op}" width="${s}" height="${s}" viewBox="0 0 24 24"><path d="M12 1.5c.8 5.6 4.9 9.7 10.5 10.5-5.6.8-9.7 4.9-10.5 10.5C11.2 16.9 7.1 12.8 1.5 12 7.1 11.2 11.2 7.1 12 1.5z" fill="${color}"/></svg>`;
// pola: blob & hati garis tersebar
function pattern(w, h, { bg = C.cream, seed = 3, dense = 1 } = {}) {
  let s = seed; const r = () => (s = (s * 9301 + 49297) % 233280) / 233280;
  let out = `<div style="position:absolute;inset:0;background:${bg}"></div>`;
  const cols = [C.blush, C.primarySoft, C.accentSoft, C.lilac];
  const step = 170 / dense;
  for (let y = -40; y < h; y += step) for (let x = -40 + ((y / step) % 2) * step / 2; x < w; x += step) {
    const t = r();
    if (t < .45) out += blob(x + r() * 40, y + r() * 40, 50 + r() * 40, 46 + r() * 40, cols[Math.floor(r() * 4)], { k: Math.floor(r() * 3), rot: r() * 360, op: .8 });
    else if (t < .7) out += `<div style="position:absolute;left:${x + r() * 60}px;top:${y + r() * 60}px;transform:rotate(${r() * 40 - 20}deg)">${icon('hati', 34, C.primarySoft, 1.6)}</div>`;
    else out += `<div style="position:absolute;left:${x + r() * 80}px;top:${y + r() * 80}px;width:10px;height:10px;border-radius:50%;background:${C.accent};opacity:.5"></div>`;
  }
  return out;
}

// ---------- FOTO ----------
// src = path foto asli dari user. Kalau kosong → placeholder "foto dokumentasi asli".
const imgData = f => { const ext = path.extname(f).slice(1).toLowerCase(); return `data:image/${ext === 'jpg' ? 'jpeg' : ext};base64,${fs.readFileSync(f).toString('base64')}`; };
function photo(src, { pos = 'center', label = 'Foto dokumentasi asli', radius = '0', style = '' } = {}) {
  if (src) return `<div style="position:absolute;inset:0;border-radius:${radius};background:url(${imgData(src)}) ${pos}/cover;${style}"></div>`;
  return `<div style="position:absolute;inset:0;border-radius:${radius};overflow:hidden;background:linear-gradient(160deg,${C.blush},${C.sand});${style}">
    <div style="position:absolute;inset:0;background:repeating-linear-gradient(135deg,rgba(255,255,255,.35) 0 2px,transparent 2px 22px)"></div>
    <div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;opacity:.85">
      ${illustration(110, { mono: C.primary, sw: 9 })}
      <span style="font:700 22px/1 Nunito;letter-spacing:.14em;text-transform:uppercase;color:${C.primaryDark}">${label}</span></div></div>`;
}
const SHAPES = { arch: '999px 999px 36px 36px', round: '44px', blob: '58% 42% 55% 45% / 46% 52% 48% 54%', circle: '50%' };

const doc = (body, css = '') => `<!doctype html><html><head><meta charset="utf-8"><style>${FONTCSS()}${BASE()}${css}</style></head><body>${body}</body></html>`;

module.exports = { C, PALETTES, PAL_KEY, contrast, grade, FONTCSS, BASE, doc, illustration, wordmark, logoH, logoStack, logoRound, ICONS, icon, blob, arc, sparkle, pattern, photo, imgData, SHAPES, ROOT };
