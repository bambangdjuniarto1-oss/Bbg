// Byte Insight — layout "Gunung Es" (peta level tools AI). Tema gelap Newsroom: ink + biru + signal.
// Logo tools: byteinsight/logos-tools/*.svg (LobeHub Icons, MIT). Logo = merek dagang masing-masing perusahaan.
// layout 'gunung'  : c = { headline, dek, levels:[{id,label}], tools:[{k,name,role,lv,side:'l'|'r'}] }
// layout 'level'   : c = { lv (0..3), kick, title, dek, cards:[{k,name,role,desc}], sections:[{k:'— CIRI', items:[]|text}], callout:{a,b} }
const fs = require('fs'), path = require('path');
const { C, S, lockup, ab, arrow } = require('./brand.js');
const { L, G } = require('./templates.js');

const LOGO = path.join(__dirname, '..', 'logos-tools');
const SKY = '#8FA6FF'; // biru terang untuk teks di latar gelap
// k -> { f: file svg, bg, fg, ring }
const T = {
  chatgpt: { f: 'openai', bg: '#fff', fg: '#000' },
  claude: { f: 'claude', bg: '#D97757', fg: '#fff' },
  cursor: { f: 'cursor', bg: '#111', fg: '#fff', ring: 1 },
  notion: { f: 'notion', bg: '#fff', fg: '#000' },
  n8n: { f: 'n8n-color', bg: '#fff' },
  notebooklm: { f: 'notebooklm', bg: '#fff', fg: '#000' },
  v0: { f: 'v0', bg: '#fff', fg: '#000' },
  manus: { f: 'manus', bg: '#fff', fg: '#000' },
  higgsfield: { png: 'higgsfield.png', bg: '#D1FE17' }, // ikon resmi dari higgsfield.ai
  claudecode: { f: 'claudecode-color', bg: '#F4EFE6' },
  mcp: { f: 'mcp', bg: '#fff', fg: '#000' },
  ollama: { f: 'ollama', bg: '#fff', fg: '#000' },
  hermes: { f: 'hermesagent', bg: '#fff', fg: '#000' },
  opencode: { f: 'opencode', bg: '#111', fg: '#fff', ring: 1 },
  comfyui: { f: 'comfyui-color', bg: '#1A1A1E', ring: 1 },
  sendiri: { svg: s => `<svg width="${s}" height="${s}" viewBox="0 0 24 24"><path d="M12 2.5 4.5 5.5v6c0 4.6 3.1 8.6 7.5 10 4.4-1.4 7.5-5.4 7.5-10v-6z" fill="none" stroke="#fff" stroke-width="1.9" stroke-linejoin="round"/><path d="m8.6 12.2 2.4 2.4 4.6-4.8" fill="none" stroke="#fff" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg>`, bg: C.blue, sq: 1 },
};
const svgCache = {};
const raw = (f, s, fg) => {
  const p = path.join(LOGO, f + '.svg');
  if (!fs.existsSync(p)) return `<span class="h" style="font-size:${s * .5}px;color:${fg || '#000'}">${f[0].toUpperCase()}</span>`;
  const x = svgCache[f] || (svgCache[f] = fs.readFileSync(p, 'utf8'));
  return x.replace(/height="1em"/, `height="${s}"`).replace(/width="1em"/, `width="${s}"`).replace('<svg ', `<svg style="color:${fg || '#000'};display:block" `).replace(/style="flex:none;line-height:1"/, '');
};
const logo = (k, s) => {
  const t = T[k] || { f: k, bg: '#fff' };
  if (t.png) return `<div style="flex:none;width:${s}px;height:${s}px;border-radius:50%;background:url(data:image/png;base64,${fs.readFileSync(path.join(LOGO, t.png)).toString('base64')}) center/112%"></div>`;
  const inner = t.svg ? t.svg(s * .56) : raw(t.f, s * .58, t.fg);
  return `<div style="flex:none;width:${s}px;height:${s}px;border-radius:${t.sq ? s * .26 : s / 2}px;background:${t.bg};display:flex;align-items:center;justify-content:center;${t.ring ? `box-shadow:inset 0 0 0 ${Math.max(1, s * .03)}px rgba(255,255,255,.28);` : ''}">${inner}</div>`;
};

// gunung es — bentuk dasar, dipakai di cover (besar) dan indikator level (kecil)
// koordinat viewBox 0..1000 x 0..1000; garis air di y=200
const ICE = {
  tip: 'M500 40 L560 120 L590 150 L640 200 L360 200 L420 135 L455 95 Z',
  body: 'M360 200 L640 200 L700 300 L720 420 L690 560 L650 680 L600 800 L540 920 L500 985 L460 920 L400 800 L350 680 L310 560 L280 420 L300 300 Z',
  bands: [[40, 200], [200, 470], [470, 830], [830, 985]],
};
const iceSVG = (W, H, hi = -1, big = false) => {
  const id = 'i' + Math.random().toString(36).slice(2, 7);
  const band = hi < 0 ? '' : `<clipPath id="${id}c"><rect x="0" y="${ICE.bands[hi][0]}" width="1000" height="${ICE.bands[hi][1] - ICE.bands[hi][0]}"/></clipPath>
    <g clip-path="url(#${id}c)"><path d="${hi === 0 ? ICE.tip : ICE.body}" fill="${C.signal}" opacity=".95"/></g>`;
  return `<svg width="${W}" height="${H}" viewBox="0 0 1000 1000" preserveAspectRatio="none" style="display:block;overflow:visible">
    <defs>
      <linearGradient id="${id}t" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".55" stop-color="#DCE3FF"/><stop offset="1" stop-color="#9FB1FF"/></linearGradient>
      <linearGradient id="${id}b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4C6BFF"/><stop offset=".45" stop-color="${C.blue}"/><stop offset="1" stop-color="#0A1A7A"/></linearGradient>
      <linearGradient id="${id}s" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000" stop-opacity=".0"/><stop offset=".5" stop-color="#000" stop-opacity=".0"/><stop offset="1" stop-color="#000" stop-opacity=".35"/></linearGradient>
      <radialGradient id="${id}g" cx=".5" cy=".55" r=".5"><stop offset="0" stop-color="${C.blue}" stop-opacity=".55"/><stop offset="1" stop-color="${C.blue}" stop-opacity="0"/></radialGradient>
    </defs>
    ${big ? `<ellipse cx="500" cy="560" rx="470" ry="470" fill="url(#${id}g)"/>` : ''}
    <path d="${ICE.body}" fill="url(#${id}b)" ${hi >= 0 && hi !== 0 ? 'opacity=".35"' : ''}/>
    <path d="${ICE.body}" fill="url(#${id}s)"/>
    ${big ? `<path d="M500 200 L560 330 L520 480 L560 640 L520 820 L500 985" fill="none" stroke="rgba(255,255,255,.14)" stroke-width="3"/>` : ''}
    <path d="${ICE.tip}" fill="url(#${id}t)" ${hi > 0 ? 'opacity=".35"' : ''}/>
    <path d="M500 40 L520 200" stroke="rgba(14,14,16,.12)" stroke-width="4" fill="none"/>
    ${band}
    <line x1="-60" y1="200" x2="1060" y2="200" stroke="rgba(255,255,255,.45)" stroke-width="${big ? 2.5 : 6}" stroke-dasharray="${big ? '10 10' : '0'}"/>
  </svg>`;
};

const bg = u => `background:radial-gradient(120% 70% at 50% 100%,#0B1B6B 0%,${C.ink} 62%),${C.ink}`;
const head = (w, u, m, mr, mt, no) => ab(`left:${m}px;right:${mr}px;top:${mt}px;display:flex;justify-content:space-between;align-items:center`,
  lockup(26 * u, S.white) + `<span class="mono" style="font-size:${20 * u}px;color:#fff;border:1px solid rgba(255,255,255,.3);border-radius:${30 * u}px;padding:${8 * u}px ${18 * u}px">${no || ''}</span>`);
const foot = (u, m, mr, mb, last) => ab(`left:${m}px;right:${mr}px;bottom:${mb}px;display:flex;justify-content:space-between;align-items:center`,
  `<span class="mono" style="font-size:${21 * u}px;color:rgba(255,255,255,.75)">@ai.byteinsight</span>` + (last ? '' : `<div style="display:flex;align-items:center;gap:${10 * u}px"><span class="mono" style="font-size:${21 * u}px;color:#fff">Geser</span>${arrow(28 * u, '#fff')}</div>`));
const tag = (t, u, on) => `<span class="mono" style="font-size:${19 * u}px;letter-spacing:.12em;padding:${7 * u}px ${14 * u}px;background:${on ? C.signal : C.ink};color:#fff;border:1px solid ${on ? C.signal : 'rgba(255,255,255,.35)'}">${t}</span>`;

L.gunung = (w, h, c) => {
  const { u, tall, m, mr, mt, mb } = G(w, h);
  const top = mt + (tall ? 90 : 80) * u, hs = (c.hs || (tall ? 92 : 84)) * u;
  // area gunung
  const iy = top + (tall ? 330 : 300) * u, ib = h - mb - (tall ? 70 : 60) * u, IH = ib - iy, IW = (tall ? 620 : 640) * u, cx = w / 2, ix = cx - IW / 2;
  const Y = v => iy + IH * v / 1000, X = v => ix + IW * v / 1000;
  const lv = ICE.bands;
  let s = `<div style="position:absolute;inset:0;${bg(u)}">` + head(w, u, m, mr, mt, c.no || 'PETA AI');
  s += ab(`left:${m}px;right:${m}px;top:${top}px;text-align:center;--hlb:${C.blue};--hlt:#fff`, `<h1 class="h" style="font-size:${hs}px;color:#fff;line-height:1.02">${c.headline}</h1>` + (c.dek ? `<p style="font:400 ${28 * u}px/1.4 Plex;color:${C.fog};margin-top:${16 * u}px">${c.dek}</p>` : ''));
  s += ab(`left:${ix}px;top:${iy}px`, iceSVG(IW, IH, -1, true));
  // garis air penuh
  s += ab(`left:0;right:0;top:${Y(200)}px;height:${Y(1000) - Y(200) + mb + 80 * u}px;background:linear-gradient(rgba(31,75,255,.10),rgba(31,75,255,0));border-top:${1.5 * u}px solid rgba(255,255,255,.25)`, '');
  // label level
  (c.levels || []).forEach((L2, i) => { const yy = Y((c.tagY || [150, 236, 578, 872])[i]); s += ab(`left:${cx}px;top:${yy}px;transform:translate(-50%,-50%)`, tag(L2, u, false)); });
  // tools
  const by = {}; (c.tools || []).forEach(t => { (by[t.lv + t.side] = by[t.lv + t.side] || []).push(t); });
  const edge = (yv, side) => { // titik tepi gunung kira-kira di ketinggian yv
    const half = yv < 200 ? 140 * (yv - 40) / 160 : yv < 420 ? 140 + 80 * (yv - 200) / 220 : 220 - 220 * Math.pow((yv - 420) / 565, 1.25);
    return X(side === 'l' ? 500 - half * .82 : 500 + half * .82);
  };
  const ls = (tall ? 68 : 56) * u, fsN = (tall ? 31 : 26) * u, fsR = (tall ? 21 : 18) * u;
  Object.values(by).forEach(arr => arr.forEach((t, j) => {
    const [a, b] = (c.ranges || [[120, 120], [262, 505], [630, 815], [918, 918]])[t.lv];
    const yv = arr.length === 1 ? (a + b) / 2 : a + (b - a) * j / (arr.length - 1), y = Y(yv);
    const ex = edge(yv, t.side), lx = t.side === 'l' ? m + (tall ? 20 : 0) * u : w - mr - (tall ? 20 : 0) * u;
    const card = `<div style="display:flex;align-items:center;gap:${14 * u}px;${t.side === 'l' ? 'flex-direction:row-reverse;text-align:right' : ''}">${logo(t.k, ls)}<div><div class="h" style="font-size:${fsN}px;color:#fff;line-height:1">${t.name}</div><div style="font:500 ${fsR}px/1.2 Plex;color:${SKY};margin-top:${5 * u}px">${t.role}</div></div></div>`;
    const cardW = 290 * u, cxL = t.side === 'l' ? lx : lx - cardW;
    s += ab(`left:${cxL}px;width:${cardW}px;top:${y}px;transform:translateY(-50%);display:flex;justify-content:${t.side === 'l' ? 'flex-start' : 'flex-end'}`, card);
    const x1 = t.side === 'l' ? cxL + cardW + 10 * u : ex + 8 * u, x2 = t.side === 'l' ? ex - 8 * u : cxL - 10 * u;
    if (x2 > x1) s += ab(`left:${x1}px;top:${y}px;width:${x2 - x1}px;height:0;border-top:${1.5 * u}px solid rgba(255,255,255,.4)`, `<i style="position:absolute;${t.side === 'l' ? 'right' : 'left'}:${-5 * u}px;top:${-5.75 * u}px;width:${10 * u}px;height:${10 * u}px;border-radius:50%;background:#fff"></i>`);
  }));
  s += foot(u, m, mr, mb);
  return s + '</div>';
};

L.level = (w, h, c) => {
  const { u, tall, m, mr, mt, mb } = G(w, h);
  const top = mt + (tall ? 110 : 96) * u;
  let s = `<div style="position:absolute;inset:0;${bg(u)}">` + head(w, u, m, mr, mt, c.no);
  // indikator gunung kecil
  s += ab(`right:${mr + 6 * u}px;top:${top - 6 * u}px`, iceSVG(118 * u, 170 * u, c.lv));
  const card = d => `<div style="display:flex;gap:${24 * u}px;align-items:flex-start;padding:${30 * u}px ${30 * u}px;background:linear-gradient(135deg,rgba(255,255,255,.07),rgba(255,255,255,.025));border:1px solid rgba(255,255,255,.13);border-radius:${22 * u}px">${logo(d.k, 80 * u)}
    <div style="flex:1;min-width:0"><div style="display:flex;align-items:baseline;gap:${12 * u}px;flex-wrap:wrap"><span class="h" style="font-size:${38 * u}px;color:#fff;line-height:1.05">${d.name}</span><span style="font:600 ${21 * u}px Plex;color:${SKY}">${d.role}</span></div>
    <p style="font:400 ${(tall ? 27 : 26) * u}px/1.42 Plex;color:rgba(255,255,255,.82);margin-top:${8 * u}px">${d.desc}</p></div></div>`;
  const sec = x => `<div><div class="mono" style="font-size:${19 * u}px;letter-spacing:.12em;color:${C.signal};margin-bottom:${14 * u}px">— ${x.k}</div>`
    + (Array.isArray(x.items) ? `<div style="display:flex;flex-direction:column;gap:${12 * u}px">${x.items.map(i => `<div style="display:flex;gap:${18 * u}px;align-items:flex-start"><i style="flex:none;width:${12 * u}px;height:${12 * u}px;background:${C.blue};margin-top:${14 * u}px"></i><span style="font:600 ${(tall ? 31 : 29) * u}px/1.35 Plex;color:#fff">${i}</span></div>`).join('')}</div>`
      : `<p style="font:400 ${(tall ? 29 : 27) * u}px/1.45 Plex;color:rgba(255,255,255,.8)">${x.text}</p>`) + '</div>';
  const call = c.callout ? `<div style="border-left:${7 * u}px solid ${C.signal};background:rgba(31,75,255,.22);padding:${22 * u}px ${28 * u}px;font:500 ${(tall ? 29 : 27) * u}px/1.35 Plex;color:rgba(255,255,255,.8)">${c.callout.a} → <b style="color:#fff;font-weight:700">${c.callout.b}</b></div>` : '';
  s += ab(`left:${m}px;right:${mr}px;top:${top}px;bottom:${mb + 70 * u}px;display:flex;flex-direction:column;gap:${(tall ? 30 : 24) * u}px;--hlb:${C.blue};--hlt:#fff`,
    `<div style="padding-right:${150 * u}px">${c.kick ? `<div class="mono" style="font-size:${20 * u}px;letter-spacing:.12em;color:${C.fog};margin-bottom:${12 * u}px">${c.kick}</div>` : ''}<h1 class="h" style="font-size:${(c.ts || 78) * u}px;color:#fff;line-height:1">${c.title}</h1>${c.dek ? `<p style="font:400 ${27 * u}px/1.4 Plex;color:${C.fog};margin-top:${14 * u}px">${c.dek}</p>` : ''}</div>`
    + `<div style="display:flex;flex-direction:column;gap:${(tall ? 20 : 16) * u}px;margin-top:${6 * u}px">${(c.cards || []).map(card).join('')}</div>`
    + (c.sections || []).map(sec).join('') + call);
  s += foot(u, m, mr, mb, c.last);
  return s + '</div>';
};
module.exports = { L, logo, T };
