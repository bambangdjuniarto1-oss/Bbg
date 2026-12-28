// Byte Insight — layout slide. Setiap layout: (w, h, c) => HTML. Ukuran: 1080x1350 (feed) atau 1080x1920 (TikTok/Story).
// Tema per slide: c.theme = 'paper' (default) | 'ink' | 'blue' | 'signal'.
const { C, HANDLE, S, lockup, mark, ab, pill, arrow, img64 } = require('./brand.js');

const TH = {
  paper: { bg: C.paper, fg: C.ink, mut: C.grey, ac: C.blue, line: C.ink, soft: C.stone, logo: S.primary, hlb: C.blue, hlt: '#fff', kick: C.signal },
  ink: { bg: C.ink, fg: C.paper, mut: C.fog, ac: '#6F8BFF', line: C.paper, soft: C.ink2, logo: S.reverse, hlb: C.blue, hlt: '#fff', kick: C.signal },
  blue: { bg: C.blue, fg: '#fff', mut: 'rgba(255,255,255,.78)', ac: C.ink, line: '#fff', soft: 'rgba(255,255,255,.12)', logo: S.white, hlb: C.ink, hlt: '#fff', kick: '#fff' },
  signal: { bg: C.signal, fg: C.ink, mut: 'rgba(14,14,16,.72)', ac: '#fff', line: C.ink, soft: 'rgba(14,14,16,.1)', logo: S.primary, hlb: C.ink, hlt: '#fff', kick: C.ink },
};
const th = c => TH[c.theme || 'paper'];
// margin & zona aman. TikTok/Story: atas 210, bawah 380, kanan dilebihkan buat tombol TikTok.
const G = (w, h) => { const u = w / 1080, tall = h / w > 1.6; return { u, tall, m: 72 * u, mr: (tall ? 140 : 72) * u, mt: (tall ? 210 : 72) * u, mb: (tall ? 380 : 72) * u }; };
const vars = t => `--fg:${t.fg};--mut:${t.mut};--ac:${t.ac};--hlb:${t.hlb};--hlt:${t.hlt}`;
const P = (txt, s, t, o = '') => `<p style="font:400 ${s}px/1.45 Plex;color:${t.fg};${o}">${txt}</p>`;
const H = (txt, s, t, o = '') => `<h1 class="h" style="font-size:${s}px;color:${t.fg};${o}">${txt}</h1>`;
const K = (txt, s, t) => `<div class="mono" style="font-size:${s}px;color:${t.kick}">${txt}</div>`;
const credit = (txt, s) => txt ? `<span style="font:600 ${s}px/1.2 'Plex Mono';letter-spacing:.06em;color:#fff;background:rgba(14,14,16,.72);padding:${s * .45}px ${s * .6}px;text-transform:uppercase">${txt}</span>` : '';
// img:'slot' = placeholder (buat template kosong)
const photo = (c, st) => c.img === 'slot'
  ? `background:repeating-linear-gradient(135deg,#CFCAC0 0 14px,#DBD7CE 14px 28px);${st || ''}`
  : `background:url(${img64(c.img)}) ${c.pos || 'center'}/cover;${st || ''}`;

// header + footer standar untuk slide isi
function frame(w, h, c, inner, o = {}) {
  const t = th(c), { u, tall, m, mr, mt, mb } = G(w, h);
  const right = c.no ? `<span class="mono" style="font-size:${22 * u}px;color:${t.mut}">${c.no}</span>` : (c.series ? `<span class="mono" style="font-size:${20 * u}px;color:${t.mut}">${c.series}</span>` : '');
  const foot = c.src ? `<div style="font:500 ${19 * u}px/1.4 'Plex Mono';letter-spacing:.04em;color:${t.mut}">SUMBER: ${c.src}${c.credit && !o.creditInside ? `<br>FOTO: ${c.credit}` : ''}</div>` : '<div></div>';
  return `<div style="position:absolute;inset:0;${vars(t)};background:${t.bg}">`
    + ab(`left:${m}px;right:${mr}px;top:${mt}px;display:flex;justify-content:space-between;align-items:center`, lockup(24 * u, t.logo) + right)
    + ab(`left:${m}px;right:${mr}px;top:${mt + 62 * u}px;height:${3 * u}px;background:${t.line}`)
    + ab(`left:${m}px;right:${mr}px;top:${mt + 120 * u}px;bottom:${mb + 110 * u}px;display:flex;flex-direction:column;justify-content:${c.align || o.align || 'center'};gap:${30 * u}px`, inner)
    + ab(`left:${m}px;right:${mr}px;bottom:${mb}px;display:flex;justify-content:space-between;align-items:flex-end;gap:${30 * u}px`,
      foot + (c.last ? '' : `<div style="display:flex;align-items:center;gap:${10 * u}px;flex:none"><span class="mono" style="font-size:${20 * u}px;color:${t.fg}">Geser</span>${arrow(26 * u, t.fg)}</div>`))
    + '</div>';
}

const L = {};

// COVER: c = {theme, series, date, headline, dek, img, pos, imgMode:'top'|'full', credit, hs}
L.cover = (w, h, c) => {
  const t = th(c), { u, tall, m, mr, mt, mb } = G(w, h), hs = (c.hs || (tall ? 124 : 112)) * u;
  const full = c.img && c.imgMode === 'full', top = c.img && !full;
  const fg = full ? '#fff' : t.fg, tt = full ? { ...t, fg: '#fff', mut: 'rgba(255,255,255,.8)' } : t;
  const ph = Math.round(h * (tall ? .46 : .5));
  let s = `<div style="position:absolute;inset:0;${vars(tt)};background:${t.bg}">`;
  if (full) s += ab(`inset:0;${photo(c)}`) + ab(`left:0;right:0;bottom:0;height:70%;background:linear-gradient(rgba(14,14,16,0),rgba(14,14,16,.88) 50%,${C.ink})`);
  if (top) s += ab(`left:0;right:0;top:0;height:${ph}px;${photo(c)}`);
  if (!c.img) s += ab(`left:0;right:0;top:0;height:${14 * u}px;background:${t.line}`);
  const hdrTop = top ? ph + 40 * u : mt + 20 * u;
  s += ab(`left:${m}px;right:${mr}px;top:${top ? mt : mt + 20 * u}px;display:flex;justify-content:space-between;align-items:center`,
    (c.series ? pill(c.series, 22 * u, full || top ? C.ink : (c.theme === 'blue' || c.theme === 'signal' ? C.ink : C.ink), '#fff', c.theme === 'signal' ? '#fff' : C.signal) : '<span></span>')
    + (c.date ? `<span class="mono" style="font-size:${20 * u}px;color:${full || top ? '#fff' : t.mut};${top ? 'text-shadow:0 1px 6px rgba(0,0,0,.5)' : ''}">${c.date}</span>` : ''));
  if (c.credit && c.img) s += ab(`right:${mr}px;top:${top ? ph - 56 * u : mt + 80 * u}px`, credit('Foto: ' + c.credit, 16 * u));
  s += ab(`left:${m}px;right:${mr}px;bottom:${mb + 110 * u}px;${top ? `top:${hdrTop}px;` : ''}display:flex;flex-direction:column;justify-content:flex-end;gap:${26 * u}px`,
    H(c.headline, hs, { fg }) + (c.dek ? P(c.dek, 34 * u, { fg: tt.mut }, 'max-width:92%') : ''));
  s += ab(`left:${m}px;right:${mr}px;bottom:${mb}px;display:flex;justify-content:space-between;align-items:center`,
    lockup(28 * u, full ? S.reverse : t.logo) + (c.swipe === false ? '' : `<div style="display:flex;align-items:center;gap:${10 * u}px"><span class="mono" style="font-size:${22 * u}px;color:${fg}">Geser</span>${arrow(30 * u, fg)}</div>`));
  return s + '</div>';
};

// ISI: c = {theme, no, kick, title, body:[], bullets:[], img, credit, src}
L.isi = (w, h, c) => {
  const t = th(c), { u } = G(w, h);
  return frame(w, h, c, (c.kick ? K(c.kick, 24 * u, t) : '') + H(c.title, (c.ts || 72) * u, t)
    + (c.img ? `<div style="height:${(c.imgH || 420) * u}px;${photo(c)};position:relative">${c.credit ? `<div style="position:absolute;right:${12 * u}px;bottom:${12 * u}px">${credit('Foto: ' + c.credit, 15 * u)}</div>` : ''}</div>` : '')
    + (c.body || []).map(p => P(p, (c.bs || 34) * u, t)).join('')
    + (c.bullets ? `<div style="display:flex;flex-direction:column;gap:${18 * u}px">${c.bullets.map(b => `<div style="display:flex;gap:${20 * u}px;align-items:flex-start"><i style="flex:none;width:${16 * u}px;height:${16 * u}px;background:${t.ac === C.ink ? C.ink : C.blue};margin-top:${15 * u}px"></i>${P(b, 32 * u, t)}</div>`).join('')}</div>` : ''),
    { creditInside: true });
};

// EXPLAINER / LANGKAH: c = {theme, no, step, kick, title, body, img (screenshot), credit, src}
L.explainer = (w, h, c) => {
  const t = th(c), { u } = G(w, h);
  return frame(w, h, c, `<div style="display:flex;align-items:flex-end;gap:${24 * u}px"><span class="h" style="font-size:${150 * u}px;line-height:.8;color:${C.blue === t.bg ? C.ink : C.blue}">${c.step}</span>${c.kick ? `<span style="padding-bottom:${8 * u}px">${K(c.kick, 22 * u, t)}</span>` : ''}</div>`
    + H(c.title, (c.ts || 64) * u, t) + (c.body ? P(c.body, 33 * u, t) : '')
    + (c.img ? `<div style="flex:1;min-height:${260 * u}px;border:${4 * u}px solid ${t.fg};${photo(c, 'background-size:contain;background-repeat:no-repeat;background-color:' + t.soft)};position:relative">${c.credit ? `<div style="position:absolute;right:${10 * u}px;bottom:${10 * u}px">${credit(c.credit, 15 * u)}</div>` : ''}</div>`
      : (c.shot ? `<div style="flex:1;min-height:${260 * u}px;border:${4 * u}px dashed ${t.mut};display:flex;align-items:center;justify-content:center"><span class="mono" style="font-size:${20 * u}px;color:${t.mut}">${c.shot}</span></div>` : '')),
    { align: 'flex-start', creditInside: true });
};

// BERITA SINGKAT (Byte Brief): c = {theme, date, label, headline, points:[], img, pos, credit, src}
L.berita = (w, h, c) => {
  const t = th(c), { u, tall, m, mr, mt, mb } = G(w, h), ph = c.img ? Math.round(h * (tall ? .3 : .34)) : 0;
  let s = `<div style="position:absolute;inset:0;${vars(t)};background:${t.bg}">`;
  s += ab(`left:${m}px;right:${mr}px;top:${mt}px;display:flex;justify-content:space-between;align-items:flex-end`,
    `<div style="display:flex;align-items:center;gap:${16 * u}px">${mark(44 * u, t.logo)}<span class="h" style="font-size:${46 * u}px;color:${t.fg};letter-spacing:-.03em">Byte Brief</span></div><span class="mono" style="font-size:${20 * u}px;color:${t.mut}">${c.date || ''}</span>`);
  s += ab(`left:${m}px;right:${mr}px;top:${mt + 70 * u}px;height:${8 * u}px;background:${t.line}`);
  let y = mt + 100 * u;
  if (c.img) { s += ab(`left:${m}px;right:${mr}px;top:${y}px;height:${ph}px;${photo(c)}`) + (c.credit ? ab(`right:${mr + 12 * u}px;top:${y + ph - 50 * u}px`, credit('Foto: ' + c.credit, 15 * u)) : ''); y += ph + 30 * u; }
  s += ab(`left:${m}px;right:${mr}px;top:${y}px;bottom:${mb + 90 * u}px;display:flex;flex-direction:column;gap:${26 * u}px`,
    `<div>${pill(c.label || 'Baru', 22 * u, c.theme === 'signal' ? C.ink : C.signal, '#fff')}</div>` + H(c.headline, (c.hs || (c.img ? 70 : 84)) * u, t)
    + (c.points ? `<div style="border-top:${3 * u}px solid ${t.line};padding-top:${20 * u}px;display:flex;flex-direction:column;gap:${16 * u}px">${K('Yang perlu lo tahu', 20 * u, { kick: t.mut })}${c.points.map((p, i) => `<div style="display:flex;gap:${18 * u}px"><span class="mono" style="font-size:${24 * u}px;color:${t.ac === C.ink ? C.ink : C.blue};padding-top:${6 * u}px">0${i + 1}</span>${P(p, (c.ps || 30) * u, t)}</div>`).join('')}</div>` : ''));
  s += ab(`left:${m}px;right:${mr}px;bottom:${mb}px;display:flex;justify-content:space-between;align-items:flex-end;gap:${30 * u}px`,
    `<div style="font:500 ${18 * u}px/1.4 'Plex Mono';color:${t.mut}">${c.src ? 'SUMBER: ' + c.src : ''}</div><span style="font:600 ${22 * u}px Plex;color:${t.fg};flex:none">${HANDLE}</span>`);
  return s + '</div>';
};

// PERBANDINGAN / SPEK: c = {theme, no, kick, title, a, b, rows:[[label, va, vb, win]], note, src}
L.banding = (w, h, c) => {
  const t = th(c), { u } = G(w, h), bd = `${2 * u}px solid ${t.fg}33`;
  const cell = (v, on) => `<div style="padding:${18 * u}px ${16 * u}px;font:${on ? 700 : 400} ${28 * u}px/1.3 Plex;color:${on ? '#fff' : t.fg};background:${on ? C.blue : 'transparent'}">${v}</div>`;
  const head = n => `<div style="padding:${18 * u}px ${16 * u}px;background:${t.fg};color:${t.bg};font:800 ${34 * u}px/1.1 Bricolage;letter-spacing:-.02em">${n}</div>`;
  return frame(w, h, c, (c.kick ? K(c.kick, 24 * u, t) : '') + H(c.title, (c.ts || 66) * u, t)
    + `<div style="display:grid;grid-template-columns:${c.labW || 260}fr 400fr 400fr;border-top:${3 * u}px solid ${t.fg}"><div></div>${head(c.a)}${head(c.b)}
      ${c.rows.map(([l, a, b, win]) => `<div class="mono" style="font-size:${19 * u}px;color:${t.mut};padding:${22 * u}px ${10 * u}px ${18 * u}px 0;border-bottom:${bd}">${l}</div><div style="border-bottom:${bd}">${cell(a, win === 'a')}</div><div style="border-bottom:${bd}">${cell(b, win === 'b')}</div>`).join('')}</div>`
    + (c.note ? P(c.note, 26 * u, { fg: t.mut }) : ''), { align: 'flex-start' });
};

// TIPS: c = {theme, no, kick, title, tips:[[judul, isi]], src}
L.tips = (w, h, c) => {
  const t = th(c), { u } = G(w, h);
  return frame(w, h, c, (c.kick ? K(c.kick, 24 * u, t) : '') + H(c.title, (c.ts || 66) * u, t)
    + `<div style="display:flex;flex-direction:column;gap:${18 * u}px">${c.tips.map(([a, b], i) => `<div style="display:flex;gap:${24 * u}px;background:${t.soft};padding:${24 * u}px ${26 * u}px;align-items:flex-start"><span class="h" style="flex:none;width:${54 * u}px;height:${54 * u}px;background:${C.blue === t.bg ? C.ink : C.blue};color:#fff;font-size:${30 * u}px;display:flex;align-items:center;justify-content:center;letter-spacing:0">${i + 1}</span><div><div class="h" style="font-size:${36 * u}px;color:${t.fg};line-height:1.15">${a}</div>${b ? P(b, 27 * u, { fg: t.mut }, `margin-top:${6 * u}px`) : ''}</div></div>`).join('')}</div>`, { align: 'flex-start' });
};

// QUOTE: c = {theme, quote, name, role, img, credit, src}
L.quote = (w, h, c) => {
  const t = th(c), { u } = G(w, h);
  return frame(w, h, c, `<div class="h" style="font-size:${260 * u}px;line-height:.6;height:${120 * u}px;color:${C.blue === t.bg ? C.ink : C.blue}">“</div>`
    + H(c.quote, (c.qs || 64) * u, t, 'font-weight:700;letter-spacing:-.02em;line-height:1.12')
    + `<div style="display:flex;align-items:center;gap:${22 * u}px;margin-top:${10 * u}px">${c.img ? `<div style="width:${110 * u}px;height:${110 * u}px;border-radius:50%;${photo(c)};flex:none"></div>` : `<i style="width:${60 * u}px;height:${6 * u}px;background:${t.fg};display:block"></i>`}<div><div style="font:700 ${32 * u}px Plex;color:${t.fg}">${c.name}</div><div style="font:400 ${26 * u}px Plex;color:${t.mut}">${c.role || ''}</div></div></div>`);
};

// CTA: c = {theme, title, q}
const ico = {
  save: s => `<svg width="${s}" height="${s}" viewBox="0 0 24 24"><path d="M6 3h12v18l-6-4-6 4z" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"/></svg>`,
  share: s => `<svg width="${s}" height="${s}" viewBox="0 0 24 24"><path d="M21 3 10 14M21 3l-7 18-4-7-7-4z" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"/></svg>`,
  comment: s => `<svg width="${s}" height="${s}" viewBox="0 0 24 24"><path d="M4 5h16v11H9l-5 4z" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"/></svg>`,
};
L.cta = (w, h, c) => {
  const t = TH[c.theme || 'ink'], { u, m, mr, mt, mb } = G(w, h);
  const it = (i, l) => `<div style="display:flex;flex-direction:column;align-items:center;gap:${14 * u}px;color:${t.fg}">${ico[i](64 * u)}<span class="mono" style="font-size:${20 * u}px">${l}</span></div>`;
  return `<div style="position:absolute;inset:0;${vars(t)};background:${t.bg}">`
    + ab(`left:${m}px;right:${mr}px;top:${mt}px;bottom:${mb}px;display:flex;flex-direction:column;justify-content:center;gap:${44 * u}px`,
      mark(150 * u, t.logo) + H(c.title || `Update tech &amp; AI,<br><span class="hl">tanpa ribet.</span>`, 96 * u, t)
      + P(`Follow <b>${HANDLE}</b> buat berita, ulasan tools, dan tips yang bisa langsung lo pakai.`, 34 * u, { fg: t.mut })
      + `<div style="display:flex;gap:${70 * u}px;margin-top:${10 * u}px">${it('save', 'Simpan')}${it('share', 'Kirim')}${it('comment', 'Komen')}</div>`
      + (c.q ? `<div style="border:${3 * u}px solid ${t.fg};padding:${22 * u}px ${26 * u}px;font:600 ${30 * u}px/1.35 Plex;color:${t.fg}"><span class="mono" style="font-size:${18 * u}px;color:${C.signal};display:block;margin-bottom:${8 * u}px">Jawab di komen</span>${c.q}</div>` : ''))
    + '</div>';
};

// COVER REELS (1080x1920). Teks penting di zona tengah 1080x1440 (y 240–1680) supaya aman di grid IG 3:4.
// c = {img, pos, series, headline, dek, credit, theme}
L.reelcover = (w, h, c) => {
  const u = w / 1080, hs = (c.hs || 128) * u;
  return `<div style="position:absolute;inset:0;background:${C.ink};--hlb:${C.blue};--hlt:#fff">`
    + (c.img ? ab(`inset:0;${photo(c)}`) : ab(`inset:0;background:${C.ink2}`))
    + ab(`left:0;right:0;bottom:0;height:62%;background:linear-gradient(rgba(14,14,16,0),rgba(14,14,16,.9) 45%,${C.ink})`)
    + ab(`left:0;right:0;top:${300 * u}px;display:flex;justify-content:center`, c.series ? pill(c.series, 26 * u, C.signal, '#fff') : '')
    + ab(`left:${80 * u}px;right:${80 * u}px;bottom:${460 * u}px;text-align:center;display:flex;flex-direction:column;gap:${24 * u}px;align-items:center`,
      H(c.headline, hs, { fg: '#fff' }) + (c.dek ? P(c.dek, 38 * u, { fg: 'rgba(255,255,255,.85)' }) : ''))
    + ab(`left:0;right:0;bottom:${300 * u}px;display:flex;justify-content:center`, lockup(32 * u, S.reverse))
    + (c.credit ? ab(`right:${60 * u}px;top:${300 * u}px`, credit(c.credit, 17 * u)) : '')
    + '</div>';
};

module.exports = { L, TH, G };
