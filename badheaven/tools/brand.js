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
