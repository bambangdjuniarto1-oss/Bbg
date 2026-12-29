// Byte Insight — layout 'kover': cover padat buat berita/Reels. Foto full-bleed + papan skor/angka + headline besar + dek.
// c = { img, pos, tag, headline, hs, dek, score:{label, rows:[[nama, skor, menang?]]}, stat:{n, t}, credit }
// Versi 9:16 menaruh isi penting di zona tengah (aman buat crop grid 4:5 & UI Reels).
const { C, S, lockup, ab, img64 } = require('./brand.js');
const { L, G } = require('./templates.js');

L.kover = (w, h, c) => {
  const { u, tall, m } = G(w, h);
  const PH = tall ? 1180 * u : 900 * u;              // tinggi foto
  const yH = tall ? 1010 * u : 790 * u;              // awal blok headline
  const bot = tall ? 1650 * u : h - 40 * u;          // batas bawah isi (9:16: di atas UI Reels)
  let s = `<div style="position:absolute;inset:0;background:${C.ink}">`;
  s += ab(`left:0;top:0;width:${w}px;height:${PH}px;background:url('${img64(c.img)}') ${c.pos || 'center'}/cover;filter:contrast(1.08) saturate(1.12)`, '');
  s += ab(`left:0;top:0;width:${w}px;height:${PH}px;background:linear-gradient(180deg,rgba(14,14,16,.8) 0%,rgba(14,14,16,0) 26%,rgba(14,14,16,0) 50%,rgba(14,14,16,.85) 82%,${C.ink} 100%)`, '');
  (c.labels || []).forEach(l => { s += ab(`left:${l.x * w}px;top:${(tall ? l.yt || l.y : l.y) * PH}px`, `<span class="mono" style="font-size:${18 * u}px;letter-spacing:.12em;color:#fff;background:rgba(14,14,16,.78);padding:${8 * u}px ${12 * u}px;text-transform:uppercase">${l.t}</span>`); });
  // atas: logo + tag
  const top = tall ? 300 * u : 52 * u;
  s += ab(`left:${m}px;right:${m}px;top:${top}px;display:flex;justify-content:space-between;align-items:center`,
    lockup(30 * u, S.white) + (c.tag ? `<span style="display:inline-flex;align-items:center;gap:${10 * u}px;background:${C.signal};color:#fff;font:600 ${21 * u}px/1 'Plex Mono';letter-spacing:.12em;padding:${11 * u}px ${15 * u}px;text-transform:uppercase"><i style="width:${10 * u}px;height:${10 * u}px;background:#fff;display:block;border-radius:50%"></i>${c.tag}</span>` : ''));
  // papan skor ala siaran TV
  if (c.score) {
    const r = c.score.rows.map(([n, v, win]) => `<div style="display:flex;align-items:stretch;height:${62 * u}px">
      <div style="flex:1;display:flex;align-items:center;gap:${12 * u}px;padding:0 ${20 * u}px;background:${win ? C.blue : 'rgba(14,14,16,.88)'};font:700 ${27 * u}px Plex;color:#fff;letter-spacing:.02em;text-transform:uppercase">${win ? `<i style="width:0;height:0;border-left:${12 * u}px solid #fff;border-top:${8 * u}px solid transparent;border-bottom:${8 * u}px solid transparent"></i>` : `<i style="width:${12 * u}px"></i>`}${n}</div>
      <div style="width:${92 * u}px;display:flex;align-items:center;justify-content:center;background:${win ? C.signal : C.paper};font:800 ${42 * u}px Bricolage;color:${win ? '#fff' : C.ink}">${v}</div></div>`).join(`<div style="height:${3 * u}px"></div>`);
    s += ab(`left:${m}px;top:${yH - (tall ? 210 : 180) * u}px;width:${470 * u}px;box-shadow:0 ${14 * u}px ${40 * u}px rgba(0,0,0,.5)`,
      `<div class="mono" style="display:inline-block;background:${C.ink};color:${C.fog};font-size:${17 * u}px;letter-spacing:.14em;padding:${8 * u}px ${12 * u}px">${c.score.label}</div>${r}`);
  }
  // angka besar di kanan
  if (c.stat) s += ab(`right:${m}px;top:${yH - (tall ? 230 : 200) * u}px;text-align:right`,
    `<div class="h" style="font-size:${150 * u}px;line-height:.85;color:#fff;text-shadow:0 ${6 * u}px ${30 * u}px rgba(0,0,0,.5)">${c.stat.n}</div><div class="mono" style="font-size:${18 * u}px;letter-spacing:.12em;color:#fff;margin-top:${10 * u}px;background:rgba(14,14,16,.75);display:inline-block;padding:${6 * u}px ${10 * u}px">${c.stat.t}</div>`);
  // headline + dek
  s += ab(`left:${m}px;right:${m}px;top:${yH}px;--hlb:${C.blue};--hlt:#fff`,
    `<div style="width:${110 * u}px;height:${8 * u}px;background:${C.signal};margin-bottom:${22 * u}px"></div>`
    + `<h1 class="h" style="font-size:${(c.hs || 92) * u}px;line-height:.98;color:#fff;letter-spacing:-.01em">${c.headline}</h1>`
    + (c.dek ? `<p style="font:500 ${(tall ? 33 : 31) * u}px/1.4 Plex;color:rgba(255,255,255,.82);margin-top:${22 * u}px;padding-left:${20 * u}px;border-left:${5 * u}px solid ${C.blue}">${c.dek}</p>` : ''));
  // bawah: kredit + handle
  s += ab(`left:${m}px;right:${m}px;top:${bot - 40 * u}px;display:flex;justify-content:space-between;align-items:center;border-top:1px solid rgba(255,255,255,.18);padding-top:${16 * u}px`,
    `<span class="mono" style="font-size:${17 * u}px;letter-spacing:.08em;color:rgba(255,255,255,.7);text-transform:uppercase">${c.credit || ''}</span><span class="mono" style="font-size:${19 * u}px;color:#fff">@ai.byteinsight</span>`);
  return s + '</div>';
};
module.exports = { L };
