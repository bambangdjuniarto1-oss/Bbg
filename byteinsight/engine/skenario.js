// Byte Insight — layout seri skenario: 'skencover' (cover + grid 12 thumbnail) & 'skenario' (1 skenario per slide).
// skenario c = { n, total, title, en, img, pos, credit, p1, p2, kendali:[teks, bahaya?], manusia:[teks, bahaya?], series }
const { C, S, lockup, ab, img64 } = require('./brand.js');
const { L } = require('./templates.js');
const G = (w, h) => { const u = w / 1080, tall = h / w > 1.6; return { u, tall, m: 72 * u, mt: (tall ? 200 : 64) * u, mb: (tall ? 330 : 56) * u }; };
const mono = (t, s, col, o = '') => `<span class="mono" style="font-size:${s}px;letter-spacing:.12em;color:${col};text-transform:uppercase;${o}">${t}</span>`;
const foot = (u, swipe = true) => `<div style="display:flex;justify-content:space-between;align-items:center;border-top:1px solid rgba(255,255,255,.16);padding-top:${16 * u}px">${mono('@ai.byteinsight', 19 * u, '#fff', 'text-transform:none;letter-spacing:.04em')}${swipe ? mono('Geser →', 19 * u, C.fog) : ''}</div>`;

L.skenario = (w, h, c) => {
  const { u, tall, m, mt, mb } = G(w, h);
  const nn = String(c.n).padStart(2, '0'), tot = String(c.total || 12).padStart(2, '0');
  const meter = (k, [v, bad]) => `<div style="flex:1;background:${C.ink2};border-left:${6 * u}px solid ${bad ? C.signal : C.blue};padding:${14 * u}px ${18 * u}px">
    ${mono(k, 16 * u, C.fog, 'display:block;margin-bottom:' + 6 * u + 'px')}<span style="font:700 ${28 * u}px/1.15 Plex;color:#fff">${v}</span></div>`;
  return `<div style="position:absolute;inset:0;background:${C.ink}">` + ab(`left:${m}px;right:${m}px;top:${mt}px;bottom:${mb}px;display:flex;flex-direction:column;gap:${(tall ? 26 : 20) * u}px`,
    `<div style="display:flex;justify-content:space-between;align-items:center">${mono(`${c.series || 'Skenario'} ${nn} / ${tot}`, 19 * u, C.signal)}${lockup(26 * u, S.white)}</div>`
    + `<div><h1 class="h" style="font-size:${(c.hs || 74) * u}px;line-height:1;color:#fff">${c.title}</h1>${c.en ? `<div style="margin-top:${10 * u}px">${mono(c.en, 18 * u, C.fog)}</div>` : ''}</div>`
    + `<div style="flex:1;min-height:0;position:relative;background:url('${img64(c.img)}') ${c.pos || 'center'}/cover;border-radius:${4 * u}px">
        <div class="h" style="position:absolute;left:0;top:0;background:${C.blue};color:#fff;font-size:${58 * u}px;line-height:1;padding:${12 * u}px ${18 * u}px">${nn}</div>
        <div style="position:absolute;left:${14 * u}px;bottom:${14 * u}px;background:rgba(14,14,16,.78);padding:${7 * u}px ${11 * u}px">${mono(c.credit, 14 * u, '#fff', 'letter-spacing:.06em')}</div></div>`
    + `<div style="font:400 ${(tall ? 33 : 31) * u}px/1.42 Plex;color:rgba(255,255,255,.88)">${c.p1}${c.p2 ? `<div style="margin-top:${10 * u}px;color:#fff;font-weight:600">${c.p2}</div>` : ''}</div>`
    + `<div style="display:flex;gap:${12 * u}px">${meter('Yang pegang kendali', c.kendali)}${meter('Nasib manusia', c.manusia)}</div>`
    + foot(u)) + '</div>';
};

L.skencover = (w, h, c) => {
  const { u, tall, m, mt, mb } = G(w, h);
  const cols = 6, gap = 8 * u, tw = (w - 2 * m - gap * (cols - 1)) / cols;
  const grid = (c.thumbs || []).map((t, i) => `<div style="position:relative;width:${tw}px;height:${tw}px;background:url('${img64(t)}') center/cover">
    <span class="mono" style="position:absolute;left:0;top:0;background:${C.ink};color:#fff;font-size:${15 * u}px;padding:${3 * u}px ${6 * u}px">${String(i + 1).padStart(2, '0')}</span></div>`).join('');
  return `<div style="position:absolute;inset:0;background:${C.ink}">`
    + ab(`left:0;top:0;right:0;height:${(tall ? 1060 : 640) * u}px;background:url('${img64(c.img)}') ${c.pos || 'center'}/cover`, '')
    + ab(`left:0;top:0;right:0;height:${(tall ? 1060 : 640) * u}px;background:linear-gradient(180deg,rgba(14,14,16,.75) 0%,rgba(14,14,16,0) 30%,rgba(14,14,16,.2) 60%,${C.ink} 100%)`, '')
    + ab(`left:${m}px;right:${m}px;top:${mt}px;bottom:${mb}px;display:flex;flex-direction:column;gap:${(tall ? 26 : 20) * u}px;--hlb:${C.blue};--hlt:#fff`,
      `<div style="display:flex;justify-content:space-between;align-items:center">${lockup(30 * u, S.white)}<span style="display:inline-flex;align-items:center;gap:${10 * u}px;background:${C.signal};color:#fff;font:600 ${20 * u}px/1 'Plex Mono';letter-spacing:.12em;padding:${11 * u}px ${15 * u}px;text-transform:uppercase"><i style="width:${10 * u}px;height:${10 * u}px;background:#fff;display:block;border-radius:50%"></i>${c.tag}</span></div>`
      + `<div style="flex:1"></div>`
      + `<div style="width:${110 * u}px;height:${8 * u}px;background:${C.signal}"></div>`
      + `<h1 class="h" style="font-size:${(c.hs || 92) * u}px;line-height:.98;color:#fff">${c.headline}</h1>`
      + `<p style="font:500 ${31 * u}px/1.4 Plex;color:rgba(255,255,255,.82);padding-left:${20 * u}px;border-left:${5 * u}px solid ${C.blue}">${c.dek}</p>`
      + `<div style="display:flex;flex-wrap:wrap;gap:${gap}px">${grid}</div>`
      + `<div style="display:flex;justify-content:space-between">${mono(c.credit, 15 * u, C.fog, 'letter-spacing:.06em')}${mono('12 skenario · geser →', 15 * u, C.fog)}</div>`
      + foot(u, false)) + '</div>';
};
module.exports = { L };

// 'skenario2': 2 skenario per slide (buat batas carousel 10 slide). c = { total, items:[{n,title,en,img,pos,credit,p1,p2,kendali,manusia}] }
L.skenario2 = (w, h, c) => {
  const { u, tall, m, mt, mb } = G(w, h);
  const two = n => String(n).padStart(2, '0');
  const meter = (k, [v, bad]) => `<div style="background:${C.ink2};border-left:${5 * u}px solid ${bad ? C.signal : C.blue};padding:${8 * u}px ${12 * u}px;display:flex;justify-content:space-between;gap:${10 * u}px;align-items:baseline">
    ${mono(k, 13 * u, C.fog)}<span style="font:700 ${21 * u}px/1.15 Plex;color:#fff;text-align:right">${v}</span></div>`;
  const row = it => `<div style="flex:1;min-height:0;display:flex;gap:${24 * u}px">
    <div style="width:${(tall ? 380 : 390) * u}px;flex:none;position:relative;background:url('${img64(it.img)}') ${it.pos || 'center'}/cover;border-radius:${4 * u}px">
      <div class="h" style="position:absolute;left:0;top:0;background:${C.blue};color:#fff;font-size:${46 * u}px;line-height:1;padding:${10 * u}px ${14 * u}px">${two(it.n)}</div>
      <div style="position:absolute;left:${10 * u}px;right:${10 * u}px;bottom:${10 * u}px"><span style="background:rgba(14,14,16,.8);padding:${5 * u}px ${8 * u}px;display:inline-block">${mono(it.credit, 11.5 * u, '#fff', 'letter-spacing:.04em')}</span></div></div>
    <div style="flex:1;display:flex;flex-direction:column;gap:${10 * u}px;min-width:0">
      <div><h2 class="h" style="font-size:${(it.hs2 || 46) * u}px;line-height:1;color:#fff">${it.title}</h2><div style="margin-top:${6 * u}px">${mono(it.en, 15 * u, C.fog)}</div></div>
      <div style="font:400 ${(tall ? 26 : 24.5) * u}px/1.38 Plex;color:rgba(255,255,255,.86)">${it.p1} <b style="color:#fff">${it.p2}</b></div>
      <div style="flex:1"></div>
      <div style="display:flex;flex-direction:column;gap:${6 * u}px">${meter('Kendali', it.kendali)}${meter('Manusia', it.manusia)}</div></div></div>`;
  const a = c.items[0].n, b = c.items[c.items.length - 1].n;
  return `<div style="position:absolute;inset:0;background:${C.ink}">` + ab(`left:${m}px;right:${m}px;top:${mt}px;bottom:${mb}px;display:flex;flex-direction:column;gap:${(tall ? 30 : 24) * u}px`,
    `<div style="display:flex;justify-content:space-between;align-items:center">${mono(`Skenario ${two(a)}–${two(b)} / ${two(c.total || 12)}`, 19 * u, C.signal)}${lockup(26 * u, S.white)}</div>`
    + c.items.map(row).join(`<div style="height:1px;background:rgba(255,255,255,.14);flex:none"></div>`)
    + foot(u)) + '</div>';
};
