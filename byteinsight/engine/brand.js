// Byte Insight — identitas "Newsroom": token warna, font, logo, dan komponen dasar.
// Dipakai semua mesin render di folder ini (post.js, reel.js, brandkit.js).
const fs = require('fs'), path = require('path');

// ---------- warna ----------
const C = {
  paper: '#F3F1EC', // latar utama terang
  ink: '#0E0E10',   // teks & latar gelap
  ink2: '#1A1A1E',  // panel di latar gelap
  blue: '#1F4BFF',  // Electric: aksen utama, highlight, piksel logo
  signal: '#FF5A1F',// Signal: breaking, label BARU, peringatan
  stone: '#E6E2D8', // panel di latar terang, garis lembut
  grey: '#5E5C57',  // teks sekunder di latar terang
  fog: '#A3A09A',   // teks sekunder di latar gelap
  white: '#FFFFFF',
};
const HANDLE = '@ai.byteinsight';

// ---------- font (di-embed base64 supaya aman di setContent) ----------
const FD = path.join(__dirname, '..', 'fonts');
const face = (fam, file, w, st = 'normal') => `@font-face{font-family:'${fam}';font-weight:${w};font-style:${st};src:url(data:font/woff2;base64,${fs.readFileSync(path.join(FD, file)).toString('base64')}) format('woff2')}`;
const FONTCSS = [
  face('Bricolage', 'BricolageGrotesque-500.woff2', 500), face('Bricolage', 'BricolageGrotesque-700.woff2', 700), face('Bricolage', 'BricolageGrotesque-800.woff2', 800),
  face('Plex', 'IBMPlexSans-400.woff2', 400), face('Plex', 'IBMPlexSans-400i.woff2', 400, 'italic'), face('Plex', 'IBMPlexSans-500.woff2', 500),
  face('Plex', 'IBMPlexSans-600.woff2', 600), face('Plex', 'IBMPlexSans-700.woff2', 700),
  face('Plex Mono', 'IBMPlexMono-500.woff2', 500), face('Plex Mono', 'IBMPlexMono-600.woff2', 600),
  // dipakai layout chat (tiruan tampilan aplikasi chat AI)
  face('Inter', 'Inter-400.woff2', 400), face('Inter', 'Inter-500.woff2', 500), face('Inter', 'Inter-600.woff2', 600),
  face('SSerif', 'SourceSerif4-400.woff2', 400), face('SSerif', 'SourceSerif4-400i.woff2', 400, 'italic'), face('SSerif', 'SourceSerif4-600.woff2', 600),
].join('');
const BASE = `*{margin:0;padding:0;box-sizing:border-box}body{background:transparent;-webkit-font-smoothing:antialiased}
.h{font-family:Bricolage;font-weight:800;letter-spacing:-.025em;line-height:1.02}
.mono{font-family:'Plex Mono';font-weight:600;letter-spacing:.12em;text-transform:uppercase}
.hl{background:var(--hlb,${C.blue});color:var(--hlt,#fff);padding:0 .1em;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.ac{color:var(--ac,${C.blue})}`;

// ---------- logo ----------
// Mark: tile kotak membulat, huruf "b" geometris, satu "piksel" (byte) di kanan atas.
// opsi: tile, b (null = dibolongi/transparan), px (null = dibolongi), round (radius 0-50)
let _id = 0;
function mark(size, o = {}) {
  const tile = o.tile || C.ink, b = o.b === undefined ? C.paper : o.b, px = o.px === undefined ? C.blue : o.px, r = o.round ?? 16, id = 'm' + (++_id);
  const B = `<rect x="27" y="17" width="14" height="66"/><path fill-rule="evenodd" d="M52 39a22 22 0 1 1 0 44a22 22 0 1 1 0-44zM52 51a10 10 0 1 0 0 20a10 10 0 1 0 0-20z"/>`;
  const P = `<rect x="64" y="17" width="15" height="15"/>`;
  const knock = b === null || px === null;
  return `<svg width="${size}" height="${size}" viewBox="0 0 100 100" style="display:block;flex:none">${knock ? `<defs><mask id="${id}"><rect width="100" height="100" fill="#fff"/><g fill="#000">${b === null ? B : ''}${px === null ? P : ''}</g></mask></defs>` : ''}
  <rect width="100" height="100" rx="${r}" fill="${tile}" ${knock ? `mask="url(#${id})"` : ''}/>${b ? `<g fill="${b}">${B}</g>` : ''}${px ? `<g fill="${px}">${P}</g>` : ''}</svg>`;
}
// skema warna logo
const S = {
  primary: { tile: C.ink, b: C.paper, px: C.blue, text: C.ink },   // latar terang
  reverse: { tile: C.paper, b: C.ink, px: C.blue, text: C.paper }, // latar gelap
  onblue: { tile: C.ink, b: C.paper, px: C.paper, text: C.ink },   // latar biru
  white: { tile: '#fff', b: null, px: null, text: '#fff' },        // satu warna putih
  black: { tile: '#000', b: null, px: null, text: '#000' },        // satu warna hitam
};
const word = (s, color) => `<span style="font:800 ${s}px/1 Bricolage;letter-spacing:-.035em;color:${color};white-space:nowrap">byte insight</span>`;
// horizontal: mark + wordmark. s = tinggi huruf (px)
const lockup = (s, sc = S.primary) => `<div style="display:inline-flex;align-items:center;gap:${s * .32}px">${mark(s * 1.3, sc)}${word(s, sc.text)}</div>`;
// stacked (logo utama): mark di atas, wordmark di bawah
const stacked = (s, sc = S.primary) => `<div style="display:inline-flex;flex-direction:column;align-items:center;gap:${s * .45}px">${mark(s * 2.6, sc)}${word(s, sc.text)}</div>`;
// watermark Reels: kecil, putih, ada bayangan halus
const watermark = (s = 24, handle = false) => `<div style="display:inline-flex;align-items:center;gap:${s * .3}px;filter:drop-shadow(0 2px 6px rgba(0,0,0,.45))">${mark(s * 1.25, { tile: '#fff', b: C.ink, px: C.blue })}${handle ? `<span style="font:600 ${s * .9}px/1 Plex;color:#fff">${HANDLE}</span>` : word(s, '#fff')}</div>`;

// ---------- komponen ----------
const ab = (s, h = '') => `<div style="position:absolute;${s}">${h}</div>`;
const pill = (t, s, bg = C.ink, fg = '#fff', dot) => `<span style="display:inline-flex;align-items:center;gap:${s * .5}px;font:600 ${s}px/1 'Plex Mono';letter-spacing:.12em;text-transform:uppercase;background:${bg};color:${fg};padding:${s * .55}px ${s * .7}px">${dot ? `<i style="width:${s * .55}px;height:${s * .55}px;background:${dot};display:block"></i>` : ''}${t}</span>`;
const arrow = (s, c) => `<svg width="${s}" height="${s}" viewBox="0 0 24 24" style="display:block"><path d="M4 12h15M13 5l7 7-7 7" fill="none" stroke="${c}" stroke-width="2.6" stroke-linecap="square"/></svg>`;
const doc = (w, h, body, extra = '') => `<!doctype html><html><head><meta charset="utf-8"><style>${FONTCSS}${BASE}${extra}</style></head><body><div id="art" style="position:relative;width:${w}px;height:${h}px;overflow:hidden">${body}</div></body></html>`;
const img64 = f => /^(data:|https?:)/.test(f) ? f : `data:image/${/\.png$/i.test(f) ? 'png' : 'jpeg'};base64,${fs.readFileSync(path.resolve(f)).toString('base64')}`;

module.exports = { C, HANDLE, FONTCSS, BASE, mark, S, word, lockup, stacked, watermark, ab, pill, arrow, doc, img64 };
