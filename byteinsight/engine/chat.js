// Byte Insight — layout "screenshot chat" ala aplikasi Claude (dibuat ulang, bukan screenshot asli).
// Wajib: isi percakapan harus jawaban asli, dan slide mencantumkan label "Tampilan dibuat ulang".
// layout 'chat': c = { title, blocks:[{t:'user',text}|{t:'p',text}|{t:'h',text}|{t:'li',items:[]}|{t:'more'}], end:true (ikon + tombol aksi), input:true, note, no }
// layout 'chatcover': c = { series, prompt, headline, dek }
const { C, S, lockup, mark, ab, pill, arrow, img64 } = require('./brand.js');
const { L, G } = require('./templates.js');

const CL = { bg: '#FAF9F5', bubble: '#F0EEE6', ink: '#141413', mut: '#73726C', line: '#E5E3DA', orange: '#D97757' };
// ikon spark generik (garis memancar), bukan logo resmi
const spark = (s, col = CL.orange) => `<svg width="${s}" height="${s}" viewBox="0 0 40 40">${[0, 30, 60, 90, 120, 150, 180, 210, 240, 270, 300, 330].map((a, i) => `<line x1="20" y1="20" x2="20" y2="${i % 2 ? 5 : 2}" stroke="${col}" stroke-width="${i % 2 ? 3 : 3.6}" stroke-linecap="round" transform="rotate(${a + (i % 3) * 4} 20 20)"/>`).join('')}</svg>`;
const ico = {
  menu: s => `<svg width="${s}" height="${s}" viewBox="0 0 24 24"><rect x="3.5" y="4" width="17" height="16" rx="3" fill="none" stroke="${CL.mut}" stroke-width="1.8"/><path d="M9 4v16" stroke="${CL.mut}" stroke-width="1.8"/></svg>`,
  share: s => `<svg width="${s}" height="${s}" viewBox="0 0 24 24"><path d="M12 15V4M8 8l4-4 4 4M5 13v6h14v-6" fill="none" stroke="${CL.mut}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>`,
  copy: s => `<svg width="${s}" height="${s}" viewBox="0 0 24 24"><rect x="8" y="8" width="12" height="12" rx="2" fill="none" stroke="${CL.mut}" stroke-width="1.8"/><path d="M16 8V5a1 1 0 0 0-1-1H5a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h3" fill="none" stroke="${CL.mut}" stroke-width="1.8"/></svg>`,
  up: s => `<svg width="${s}" height="${s}" viewBox="0 0 24 24"><path d="M7 11v9H4v-9zM7 11l4-7c1.5 0 2.5 1 2.2 2.6L12.6 10H19a1.6 1.6 0 0 1 1.6 1.9l-1.3 6.6A2 2 0 0 1 17.3 20H7" fill="none" stroke="${CL.mut}" stroke-width="1.8" stroke-linejoin="round"/></svg>`,
  down: s => `<svg width="${s}" height="${s}" viewBox="0 0 24 24" style="transform:scaleY(-1)"><path d="M7 11v9H4v-9zM7 11l4-7c1.5 0 2.5 1 2.2 2.6L12.6 10H19a1.6 1.6 0 0 1 1.6 1.9l-1.3 6.6A2 2 0 0 1 17.3 20H7" fill="none" stroke="${CL.mut}" stroke-width="1.8" stroke-linejoin="round"/></svg>`,
  retry: s => `<svg width="${s}" height="${s}" viewBox="0 0 24 24"><path d="M4 12a8 8 0 1 0 2.4-5.7M4 4v4h4" fill="none" stroke="${CL.mut}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>`,
};
const grid = u => `background:${C.blue};background-image:linear-gradient(rgba(255,255,255,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.07) 1px,transparent 1px);background-size:${90 * u}px ${90 * u}px`;

L.chat = (w, h, c) => {
  const { u, tall, m, mr, mt, mb } = G(w, h), fs = (c.fs || (tall ? 36 : 34)) * u;
  const blk = b => {
    if (b.t === 'user') return `<div style="display:flex;justify-content:flex-end;margin-bottom:${34 * u}px"><div style="max-width:86%;background:${CL.bubble};border-radius:${22 * u}px;padding:${22 * u}px ${28 * u}px;font:400 ${fs * .96}px/1.5 Inter;color:${CL.ink}">${b.text}</div></div>`;
    if (b.t === 'h') return `<div style="font:600 ${fs * 1.06}px/1.35 SSerif;color:${CL.ink};margin:${8 * u}px 0 ${12 * u}px">${b.text}</div>`;
    if (b.t === 'li') return `<ul style="margin:0 0 ${20 * u}px ${34 * u}px;padding:0">${b.items.map(i => `<li style="font:400 ${fs}px/1.55 SSerif;color:${CL.ink};margin-bottom:${8 * u}px">${i}</li>`).join('')}</ul>`;
    if (b.t === 'more') return `<div style="font:400 ${fs}px/1 SSerif;color:${CL.mut}">…</div>`;
    return `<p style="font:400 ${fs}px/1.55 SSerif;color:${CL.ink};margin-bottom:${20 * u}px">${b.text}</p>`;
  };
  const top = 66 * u + mt, bot = mb + 86 * u;
  return `<div style="position:absolute;inset:0;${grid(u)}">`
    + ab(`left:${m}px;right:${mr}px;top:${mt}px;display:flex;justify-content:space-between;align-items:center`, lockup(24 * u, S.white) + `<span class="mono" style="font-size:${22 * u}px;color:#fff">${c.no || ''}</span>`)
    + ab(`left:${m - 16 * u}px;right:${mr - 16 * u}px;top:${top}px;bottom:${bot}px;background:${CL.bg};border-radius:${30 * u}px;overflow:hidden;box-shadow:0 ${20 * u}px ${60 * u}px rgba(0,0,0,.35);display:flex;flex-direction:column`,
      `<div style="flex:none;height:${84 * u}px;display:flex;align-items:center;justify-content:space-between;padding:0 ${30 * u}px;border-bottom:1px solid ${CL.line}">${ico.menu(34 * u)}<span style="font:500 ${24 * u}px Inter;color:${CL.ink}">${c.title || ''} <span style="color:${CL.mut}">⌄</span></span>${ico.share(32 * u)}</div>`
      + `<div style="flex:1;padding:${36 * u}px ${44 * u}px 0;overflow:hidden;position:relative">${(c.blocks || []).map(blk).join('')}
          ${c.end ? `<div style="display:flex;align-items:center;gap:${26 * u}px;margin-top:${10 * u}px">${spark(40 * u)}<span style="flex:1"></span>${ico.copy(30 * u)}${ico.up(30 * u)}${ico.down(30 * u)}${ico.retry(30 * u)}</div>` : ''}
          ${c.cut !== false && !c.end ? `<div style="position:absolute;left:0;right:0;bottom:0;height:${80 * u}px;background:linear-gradient(rgba(250,249,245,0),${CL.bg})"></div>` : ''}</div>`
      + (c.input ? `<div style="flex:none;margin:0 ${30 * u}px ${30 * u}px;border:1.5px solid ${CL.line};background:#fff;border-radius:${24 * u}px;padding:${22 * u}px ${24 * u}px;display:flex;align-items:center;justify-content:space-between;box-shadow:0 2px 8px rgba(0,0,0,.04)"><span style="font:400 ${26 * u}px Inter;color:${CL.mut}">Balas ke Claude…</span><span style="width:${54 * u}px;height:${54 * u}px;border-radius:${14 * u}px;background:${CL.orange};display:flex;align-items:center;justify-content:center">${arrow(28 * u, '#fff').replace('M4 12h15M13 5l7 7-7 7', 'M12 20V5M5 12l7-7 7 7')}</span></div>` : ''))
    + ab(`left:${m}px;right:${mr}px;bottom:${mb}px;display:flex;justify-content:space-between;align-items:flex-end;gap:${20 * u}px`,
      `<div style="font:500 ${17 * u}px/1.45 'Plex Mono';letter-spacing:.03em;color:rgba(255,255,255,.82)">${c.note || 'TAMPILAN DIBUAT ULANG · ISI = JAWABAN ASLI CLAUDE'}</div>`
      + (c.last ? '' : `<div style="display:flex;align-items:center;gap:${10 * u}px;flex:none"><span class="mono" style="font-size:${20 * u}px;color:#fff">Geser</span>${arrow(26 * u, '#fff')}</div>`))
    + '</div>';
};

L.chatcover = (w, h, c) => {
  const { u, tall, m, mr, mt, mb } = G(w, h);
  return `<div style="position:absolute;inset:0;${grid(u)}">`
    + ab(`left:${m}px;right:${mr}px;top:${mt + 10 * u}px;display:flex;justify-content:space-between;align-items:center`, (c.series ? pill(c.series, 22 * u, C.ink, '#fff', C.signal) : '') + `<span class="mono" style="font-size:${20 * u}px;color:#fff">${c.date || ''}</span>`)
    // potongan chat: bubble pertanyaan + spark
    + ab(`left:${m + 40 * u}px;right:${mr - 10 * u}px;top:${mt + (tall ? 200 : 120) * u}px;transform:rotate(-2.5deg)`,
      `<div style="background:${CL.bg};border-radius:${28 * u}px;padding:${30 * u}px ${32 * u}px;box-shadow:0 ${24 * u}px ${70 * u}px rgba(0,0,0,.4)">
        <div style="display:flex;justify-content:flex-end"><div style="max-width:92%;background:${CL.bubble};border-radius:${20 * u}px;padding:${20 * u}px ${26 * u}px;font:400 ${29 * u}px/1.45 Inter;color:${CL.ink}">${c.prompt}</div></div>
        <div style="display:flex;align-items:center;gap:${16 * u}px;margin-top:${24 * u}px">${spark(42 * u)}<span style="font:400 italic ${28 * u}px SSerif;color:${CL.mut}">sedang menjawab…</span></div></div>`)
    + ab(`left:${m}px;right:${mr}px;bottom:${mb + 110 * u}px;display:flex;flex-direction:column;gap:${24 * u}px;--hlb:${C.ink};--hlt:#fff`,
      `<h1 class="h" style="font-size:${(c.hs || 100) * u}px;color:#fff">${c.headline}</h1>` + (c.dek ? `<p style="font:400 ${33 * u}px/1.45 Plex;color:rgba(255,255,255,.88)">${c.dek}</p>` : ''))
    + ab(`left:${m}px;right:${mr}px;bottom:${mb}px;display:flex;justify-content:space-between;align-items:center`,
      lockup(28 * u, S.white) + `<div style="display:flex;align-items:center;gap:${10 * u}px"><span class="mono" style="font-size:${22 * u}px;color:#fff">Geser</span>${arrow(30 * u, '#fff')}</div>`)
    + '</div>';
};
// THUMB (cover gaya "kartu judul"): langit malam + elemen chat di atas, tab label + kotak headline kapital di bawah.
// c = { tab, headline, prompt, split (0-1, tinggi area visual) }
L.thumb = (w, h, c) => {
  const { u, tall, m } = G(w, h), sp = Math.round(h * (c.split || (tall ? .5 : .57)));
  let r = 7, rnd = () => (r = (r * 16807) % 2147483647) / 2147483647, st = '';
  for (let i = 0; i < 260; i++) { const x = rnd() * w, y = rnd() * sp, s = (rnd() < .9 ? 1.4 : 3.2) * u, o = .35 + rnd() * .65;
    st += `<i style="position:absolute;left:${x}px;top:${y}px;width:${s}px;height:${s}px;border-radius:50%;background:#fff;opacity:${o}"></i>`; }
  const bw = w - 2 * m;
  return `<div style="position:absolute;inset:0;${grid(u)}">`
    + ab(`left:0;top:0;width:${w}px;height:${sp}px;overflow:hidden;background:radial-gradient(ellipse at 70% 30%,#24306B 0%,#0B1030 45%,#05070F 100%)`,
      (c.img
        ? `<div style="position:absolute;inset:0;background:url('${img64(c.img)}') ${c.pos || 'center 30%'}/cover;filter:${c.color ? 'contrast(1.08) saturate(1.1)' : 'grayscale(1) contrast(1.15) brightness(.82)'}"></div><div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(5,7,15,.35),rgba(5,7,15,0) 35%,rgba(5,7,15,.15) 70%,rgba(5,7,15,.75)),linear-gradient(rgba(31,75,255,${c.color ? 0 : .14}),rgba(31,75,255,${c.color ? 0 : .14}));mix-blend-mode:normal"></div>${c.credit ? `<div class="mono" style="position:absolute;${c.creditBR ? `right:${m}px;bottom:${84 * u}px;background:rgba(14,14,16,.72);padding:${7 * u}px ${11 * u}px;` : `left:${m}px;top:${(tall ? 150 : 30) * u}px;text-shadow:0 1px 4px rgba(0,0,0,.6);`}max-width:${520 * u}px;line-height:1.5;font-size:${15 * u}px;color:rgba(255,255,255,.9)">${c.credit}</div>` : ''}`
        : `<div style="position:absolute;inset:0;background:linear-gradient(115deg,transparent 30%,rgba(140,160,255,.16) 45%,rgba(255,220,200,.10) 52%,transparent 66%)"></div>${st}`
        + `<div style="position:absolute;left:50%;top:${sp * .5}px;transform:translate(-50%,-50%);width:${380 * u}px;height:${380 * u}px;border-radius:50%;background:radial-gradient(circle,rgba(217,119,87,.55),rgba(217,119,87,0) 68%)"></div>`
        + `<div style="position:absolute;left:50%;top:${sp * .5}px;transform:translate(-50%,-50%)">${spark(230 * u)}</div>`)
      + (!c.prompt ? '' : `<div style="position:absolute;right:${m}px;top:${sp * .16}px;max-width:${560 * u}px;background:${CL.bubble};border-radius:${26 * u}px ${26 * u}px ${6 * u}px ${26 * u}px;padding:${20 * u}px ${28 * u}px;font:500 ${30 * u}px/1.35 Inter;color:${CL.ink};box-shadow:0 ${12 * u}px ${40 * u}px rgba(0,0,0,.5)">${c.prompt}</div>`))
    + ab(`left:0;top:${sp}px;width:${w}px;height:${6 * u}px;background:${C.signal}`, '')
    + ab(`left:${m}px;top:${sp - 64 * u}px;height:${70 * u}px;padding:0 ${30 * u}px;background:${C.blue};display:flex;align-items:center;gap:${14 * u}px`,
      mark(40 * u, S.onblue) + `<span class="h" style="font-size:${36 * u}px;color:#fff">${c.tab || 'Byte Insight'}</span>`)
    + ab(`left:${m}px;width:${bw}px;top:${sp + 50 * u}px;background:${C.paper};padding:${40 * u}px ${36 * u}px;box-shadow:${12 * u}px ${12 * u}px 0 ${C.ink}`,
      `<div class="h" style="font-size:${(c.hs || 64) * u}px;line-height:1.02;text-transform:uppercase;text-align:center;color:${C.ink};--hlb:${C.signal};--hlt:#fff">${c.headline}</div>`)
    + ab(`left:${m}px;right:${m}px;bottom:${(tall ? 380 : 56) * u}px;display:flex;justify-content:space-between;align-items:center`,
      `<span class="mono" style="font-size:${22 * u}px;color:#fff">@ai.byteinsight</span>${c.swipe === false ? '' : `<div style="display:flex;align-items:center;gap:${10 * u}px"><span class="mono" style="font-size:${22 * u}px;color:#fff">Geser</span>${arrow(30 * u, '#fff')}</div>`}`)
    + '</div>';
};
module.exports = { L, CL, spark };
