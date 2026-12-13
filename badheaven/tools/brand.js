// Data brand bersama: palet, font, helper CSS. Dipakai semua generator.
const fs = require('fs'); const path = require('path');
const ROOT = path.resolve(__dirname, '..');
const NM = path.join(ROOT, 'node_modules');
const f = (p) => 'file://' + path.join(NM, p);

const FONTS = `
@font-face{font-family:'Anybody';src:url(${'file://' + ROOT}/fonts/Anybody-Variable.woff2) format('woff2');font-weight:100 900;font-stretch:50% 150%}
@font-face{font-family:'Plex Mono';src:url(${f('@fontsource/ibm-plex-mono/files/ibm-plex-mono-latin-400-normal.woff2')});font-weight:400}
@font-face{font-family:'Plex Mono';src:url(${f('@fontsource/ibm-plex-mono/files/ibm-plex-mono-latin-600-normal.woff2')});font-weight:600}
@font-face{font-family:'Big Shoulders';src:url(${f('@fontsource-variable/big-shoulders-display/files/big-shoulders-display-latin-wght-normal.woff2')});font-weight:100 900}
@font-face{font-family:'Bodoni Moda';src:url(${f('@fontsource-variable/bodoni-moda/files/bodoni-moda-latin-wght-normal.woff2')});font-weight:400 900}
@font-face{font-family:'Bodoni Moda';src:url(${f('@fontsource-variable/bodoni-moda/files/bodoni-moda-latin-wght-italic.woff2')});font-weight:400 900;font-style:italic}
@font-face{font-family:'Space Grotesk';src:url(${f('@fontsource-variable/space-grotesk/files/space-grotesk-latin-wght-normal.woff2')});font-weight:300 700}
@font-face{font-family:'Inter Tight';src:url(${f('@fontsource-variable/inter-tight/files/inter-tight-latin-wght-normal.woff2')});font-weight:100 900}
`;

// tekstur grain (SVG noise) sebagai data URI
const grain = (op = 0.18, freq = 0.9) =>
  `url("data:image/svg+xml;utf8,${encodeURIComponent(`<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='${freq}' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 ${op} 0'/></filter><rect width='100%' height='100%' filter='url(#n)'/></svg>`)}")`;

const logo = (name) => {
  const s = fs.readFileSync(path.join(ROOT, 'logo', name + '.svg'), 'utf8');
  return s.replace(/ width="[\d.]+" height="[\d.]+"/, ' width="100%" height="100%" preserveAspectRatio="xMidYMid meet"');
};
const logoFill = (name, fill) => logo(name).replace(/fill="#[0-9A-Fa-f]{6}"/, `fill="${fill}"`);

module.exports = { ROOT, FONTS, grain, logo, logoFill };

// ===== Palet terpilih: C "RUST & ASH" (+ Dust sebagai netral terang) =====
const PAL = {
  ink: { hex: '#0B0B0B', cmyk: 'C60 M50 Y50 K100', name: 'Ink Black' },
  ash: { hex: '#2A2928', cmyk: 'C0 M4 Y6 K88', name: 'Ash' },
  concrete: { hex: '#A6A29A', cmyk: 'C0 M2 Y8 K38', name: 'Concrete' },
  rust: { hex: '#E8501E', cmyk: 'C0 M78 Y92 K3', name: 'Rust Orange' },
  maroon: { hex: '#6B1218', cmyk: 'C25 M95 Y85 K35', name: 'Maroon' },
  dust: { hex: '#E4E0D8', cmyk: 'C3 M4 Y8 K6', name: 'Dust' },
};
const C = Object.fromEntries(Object.entries(PAL).map(([k, v]) => [k, v.hex]));

// tekstur beton (noise kasar + bintik) untuk latar
const concrete = (base = C.concrete) =>
  `${grain(0.35, 0.65)}, url("data:image/svg+xml;utf8,${encodeURIComponent(`<svg xmlns='http://www.w3.org/2000/svg' width='600' height='600'><filter id='c'><feTurbulence type='fractalNoise' baseFrequency='0.012' numOctaves='5' seed='7'/><feColorMatrix values='0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .55 -.12'/></filter><rect width='100%' height='100%' filter='url(#c)'/></svg>`)}"), ${base}`;

// CSS dasar semua template (font A: Anybody + IBM Plex Mono)
const baseCSS = (w, h) => `${FONTS}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:${w}px;height:${h}px;overflow:hidden;background:${C.ink};color:${C.dust};font-family:'Plex Mono',monospace;-webkit-font-smoothing:antialiased}
.grain{position:absolute;inset:0;background:${grain(0.28)};pointer-events:none;mix-blend-mode:overlay;z-index:50}
.hl{font-family:'Anybody';font-weight:900;text-transform:uppercase;line-height:.88;letter-spacing:-.012em}
.mono{font-family:'Plex Mono';font-weight:600;letter-spacing:.14em;text-transform:uppercase}
.photo{position:absolute;inset:0;background-size:cover;background-position:center;filter:grayscale(.1) contrast(1.08)}
.svgfit svg{display:block;width:100%;height:auto}
`;
module.exports.PAL = PAL; module.exports.C = C; module.exports.concrete = concrete; module.exports.baseCSS = baseCSS;

// render daftar job {dir,name,w,h,html} -> PNG (Playwright)
async function renderJobs(jobs, OUT) {
  const { chromium } = require('playwright');
  const b = await chromium.launch(); const p = await b.newPage();
  const only = process.env.ONLY;
  for (const j of jobs) {
    if (only && !j.name.includes(only)) continue;
    const d = path.join(OUT, j.dir); fs.mkdirSync(d, { recursive: true });
    await p.setViewportSize({ width: j.w, height: j.h });
    const f = path.join(d, '.' + j.name + '.html'); fs.writeFileSync(f, j.html);
    await p.goto('file://' + f); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(80);
    await p.screenshot({ path: path.join(d, j.name + (j.ext || '.png')), type: j.ext === '.jpg' ? 'jpeg' : 'png', quality: j.ext === '.jpg' ? 88 : undefined });
    fs.unlinkSync(f);
  }
  await b.close(); console.log('rendered', jobs.length);
}
module.exports.renderJobs = renderJobs;

// ikon perawatan (garis), ukuran viewBox 40x40, stroke currentColor
const CARE = {
  wash30: `<svg viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M4 12 L8 34 H32 L36 12"/><path d="M4 12 q4 4 8 0 t8 0 t8 0 t8 0"/><text x="20" y="29" font-size="11" font-family="Plex Mono" font-weight="600" text-anchor="middle" fill="currentColor" stroke="none">30</text></svg>`,
  noBleach: `<svg viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M20 5 L36 34 H4 Z"/><path d="M8 8 L32 36 M32 8 L8 36"/></svg>`,
  ironLow: `<svg viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M6 30 H36 L33 14 H14 Q8 14 6 30 Z"/><circle cx="21" cy="24" r="1.6" fill="currentColor"/></svg>`,
  noTumble: `<svg viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="2.4"><rect x="5" y="5" width="30" height="30"/><circle cx="20" cy="20" r="10"/><path d="M5 5 L35 35 M35 5 L5 35"/></svg>`,
  noDryClean: `<svg viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="2.4"><circle cx="20" cy="20" r="13"/><path d="M7 7 L33 33 M33 7 L7 33"/></svg>`,
  insideOut: `<svg viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M12 6 L5 12 L9 18 L12 16 V34 H28 V16 L31 18 L35 12 L28 6 Q20 12 12 6Z"/><path d="M15 25 h10 M22 22 l3 3 -3 3"/></svg>`,
};
module.exports.CARE = CARE;
