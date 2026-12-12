// KnowByHours FOOTBALL template (@knowbyhours.football; brand lain lewat cfg.brand, mis. 'priden' = Priden Blue/Persib) — gaya Feature, logo pakai tag FOOTBALL. Teks English, kecuali lang:'id' (tim Indonesia).
// node stabilo/football.js <cfg.js> <outDir>
// Layout: cover, coverFull, score, stats, timeline, transfer, fixtures, table, player, quote, facts, note, ask
// Tim didefinisikan sekali di cfg.teams: { KODE:{name, color, color2, crest?} }. crest = path logo resmi (opsional);
// tanpa crest, badge berupa lingkaran warna tim + kode 3 huruf.
// Slide tanpa `photo` menampilkan kotak placeholder (supaya kelihatan posisi foto saat bikin draf).
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const { FONTCSS, BASE, S, W } = require('./gen.js');
const BRANDS = require('./brands.js');
const THEMES = require('./football-themes.js');
const cfg = require(path.resolve(process.argv[2]));
const OUT = process.argv[3];
const T = typeof cfg.theme === 'string' ? THEMES[cfg.theme] : { ...(THEMES[cfg.theme.base] || THEMES.news), ...cfg.theme };
const TEAMS = cfg.teams || {};
// Bahasa: default English; tim Indonesia (Timnas, klub liga Indonesia) pakai lang:'id'. Tema 'indo' otomatis 'id'.
const LANG = cfg.lang || (cfg.brand === 'priden' || cfg.theme === 'indo' || cfg.theme?.base === 'indo' ? 'id' : 'en');
const TX = {
  en: { photo: 'OFFICIAL CLUB / LEAGUE PHOTO', match: 'MATCH PHOTO<br>(OFFICIAL CLUB / LEAGUE)', presser: 'PRESS CONFERENCE / OFFICIAL PHOTO', swipe: 'SWIPE →', ft: 'FULL TIME',
    steps: ['RUMOUR', 'TALKS', 'HERE WE GO', 'OFFICIAL'], cols: ['P', 'W', 'D', 'L', 'GD', 'PTS'], team: 'TEAM', ask: 'Tell us in the comments.', res: { W: 'WON', D: 'DREW', L: 'LOST' } },
  id: { photo: 'FOTO RESMI KLUB / LIGA', match: 'FOTO PERTANDINGAN<br>(RESMI KLUB / LIGA)', presser: 'FOTO KONPERS / RESMI', swipe: 'GESER →', ft: 'FULL TIME',
    steps: ['RUMOR', 'NEGOSIASI', 'HERE WE GO', 'RESMI'], cols: ['M', 'MN', 'S', 'K', 'SG', 'POIN'], team: 'TIM', ask: 'Jawab di komentar.', res: { W: 'MENANG', D: 'SERI', L: 'KALAH' } },
}[LANG];
const TZ = cfg.tz || 'WIB';
const BRAND = cfg.brand || 'kbh', BR = BRANDS[BRAND];
const Y = BR.accent, K = BR.ink;  // aksen + teks di atas aksen (KnowByHours: kuning/hitam, Priden: putih/biru)
const TAG = cfg.tag || 'FOOTBALL', HANDLE = cfg.handle || BR.handle || '@knowbyhours.football';
const mime = f => /\.png$/i.test(f) ? 'image/png' : /\.webp$/i.test(f) ? 'image/webp' : /\.svg$/i.test(f) ? 'image/svg+xml' : 'image/jpeg';
const img = f => `data:${mime(f)};base64,` + fs.readFileSync(f).toString('base64');

// ---------- latar ----------
const patterns = {
  veins: a => `repeating-linear-gradient(${a}deg,rgba(255,255,255,.06) 0 3px,transparent 3px 26px),repeating-linear-gradient(${a}deg,rgba(0,0,0,.10) 0 1px,transparent 1px 9px)`,
  waves: () => `repeating-radial-gradient(ellipse 140% 60% at 50% 120%,rgba(255,255,255,.06) 0 2px,transparent 2px 34px)`,
  dots: () => `radial-gradient(rgba(255,255,255,.09) 2.5px,transparent 3px) 0 0/34px 34px`,
  grid: () => `linear-gradient(rgba(255,255,255,.05) 1px,transparent 1px) 0 0/60px 60px,linear-gradient(90deg,rgba(255,255,255,.05) 1px,transparent 1px) 0 0/60px 60px`,
  rays: () => `repeating-conic-gradient(from 0deg at 50% 110%,rgba(255,255,255,.05) 0 4deg,transparent 4deg 12deg)`,
  pitch: () => `repeating-linear-gradient(90deg,rgba(255,255,255,.045) 0 120px,transparent 120px 240px)`,  // garis potong rumput
  priden: () => BRANDS.priden.grid(54),
  stars: () => `radial-gradient(rgba(255,255,255,.16) 1.6px,transparent 2.2px) 0 0/46px 46px,radial-gradient(rgba(255,255,255,.08) 1.2px,transparent 1.8px) 23px 23px/46px 46px`,
};
const bg = (a = 78) => `
<div style="position:absolute;inset:0;background:radial-gradient(120% 90% at 30% 20%,${T.mid} 0%,${T.deep} 55%,${T.dark} 100%)"></div>
<div style="position:absolute;inset:-20%;background:${patterns[T.pattern](a)};transform:rotate(${T.pattern === 'pitch' ? 0 : -4}deg)"></div>
${T.pattern === 'pitch' ? `<div style="position:absolute;left:50%;top:58%;width:620px;height:620px;margin:-310px 0 0 -310px;border:4px solid rgba(255,255,255,.06);border-radius:50%"></div><div style="position:absolute;left:0;right:0;top:58%;height:4px;background:rgba(255,255,255,.06)"></div>` : ''}
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 55%,rgba(0,0,0,.45) 100%)"></div>`;

// foto (atau placeholder kalau belum ada)
const ph = (label = 'FOTO') => `background:repeating-linear-gradient(135deg,rgba(255,255,255,.07) 0 18px,rgba(255,255,255,.03) 18px 36px),${T.dark};display:flex;align-items:center;justify-content:center`;
const phText = (label) => `<span style="font:800 24px/1.3 Archivo;letter-spacing:.2em;color:rgba(255,255,255,.35);text-align:center;text-transform:uppercase">${label}</span>`;
const photoBox = (style, photo, pos = 'center', label = TX.photo, zoom = 0) => photo
  ? `<div style="position:absolute;${style};background:url(${img(photo)}) ${pos}/${zoom ? `${Math.round(zoom * 100)}% auto` : 'cover'} no-repeat"></div>`
  : `<div style="position:absolute;${style};${ph()}">${phText(label)}</div>`;

const shapes = { leaf: '0 100% 0 100%', drop: '50% 50% 50% 0', arch: '50% 50% 0 0 / 40% 40% 0 0', circle: '50%', blob: '58% 42% 63% 37% / 45% 55% 45% 55%' };
function frame(x, y, w, h, photo, pos = 'center') {
  const r = shapes[T.frame], rot = T.frame === 'leaf' ? 45 : T.frame === 'drop' ? 135 : 0;
  return `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;transform:rotate(${rot}deg);border-radius:${r};overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.55);outline:10px solid ${Y};outline-offset:-1px">
    ${photoBox(`${rot ? 'left:-30%;top:-30%;width:160%;height:160%' : 'inset:0'};transform:rotate(${-rot}deg)`, photo, pos)}</div>`;
}

// ---------- elemen ----------
const logo = () => `<div style="position:absolute;left:48px;top:44px">${BR.logo(TAG)}</div>`;
const credit = t => t ? `<div style="position:absolute;right:48px;top:52px;font:600 15px/1.3 Archivo;letter-spacing:.1em;color:rgba(255,255,255,.75);text-transform:uppercase;text-align:right;max-width:340px">${t}</div>` : '';
const src = (t, b) => t ? `<div style="position:absolute;left:56px;right:300px;bottom:${b}px;font:600 16px/1.3 Archivo;letter-spacing:.08em;color:rgba(255,255,255,.6);text-transform:uppercase">${t}</div>` : '';
const swipe = b => `<div style="position:absolute;right:56px;bottom:${b}px;font-family:Anton;font-size:30px;color:${Y};letter-spacing:.04em">${TX.swipe}</div>`;
const kick = t => t ? `<div style="font:800 24px/1.2 Archivo;letter-spacing:.22em;color:${Y};margin-bottom:22px;text-transform:uppercase">${t}</div>` : '';
const H1 = (html, size, extra = '') => `<p class="anton" style="font-size:${size}px;line-height:1.12;color:${W};--hlb:${Y};--hlt:${K};${extra}">${html}</p>`;
const body = t => `<p style="font:400 31px/1.45 Archivo;color:${T.tint};margin-top:22px">${t}</p>`;
const chip = (t, solid = true) => t ? `<span style="display:inline-block;font:800 22px/1 Archivo;letter-spacing:.16em;padding:11px 16px 9px;${solid ? `background:${Y};color:${K}` : `border:3px solid ${Y};color:${Y}`};text-transform:uppercase;white-space:nowrap">${t}</span>` : '';
const team = c => TEAMS[c] || { name: c, color: '#555', color2: W };
function badge(c, px) {
  const t = team(c);
  if (t.crest) return `<div style="width:${px}px;height:${px}px;flex:none;background:url(${img(t.crest)}) center/contain no-repeat;filter:drop-shadow(0 8px 18px rgba(0,0,0,.45))"></div>`;
  return `<div style="width:${px}px;height:${px}px;flex:none;border-radius:50%;background:${t.color};border:${Math.round(px * .06)}px solid ${t.color2 || W};display:flex;align-items:center;justify-content:center;box-shadow:0 8px 22px rgba(0,0,0,.4)"><span class="anton" style="font-size:${Math.round(px * .34)}px;color:${t.color2 || W};letter-spacing:.02em">${c}</span></div>`;
}
const bottom = tall => tall ? 330 : 40;  // TikTok: sisakan ruang untuk UI caption

// progress menuju target (mis. gol karier 988/1000): {value, max, label}
const meter = (m, tall) => m ? `<div style="margin-top:${tall ? 34 : 26}px"><div style="display:flex;align-items:baseline;justify-content:space-between"><span style="font:800 21px/1 Archivo;letter-spacing:.2em;color:${T.tint};text-transform:uppercase">${m.label || ''}</span><span class="anton" style="font-size:${tall ? 60 : 54}px;line-height:1;color:${Y}">${m.value.toLocaleString('en-US')}<span style="color:${W};opacity:.55"> / ${m.max.toLocaleString('en-US')}</span></span></div>
  <div style="position:relative;height:22px;margin-top:12px;background:rgba(255,255,255,.18)"><div style="position:absolute;left:0;top:0;bottom:0;width:${Math.min(100, m.value / m.max * 100)}%;background:${Y}"></div>${m.ticks ? Array.from({ length: m.ticks - 1 }, (_, i) => `<div style="position:absolute;top:0;bottom:0;left:${(i + 1) / m.ticks * 100}%;width:3px;background:rgba(0,0,0,.35)"></div>`).join('') : ''}</div></div>` : '';

// ---------- layout ----------
const L = {
  // Cover gaya Feature: foto dalam bingkai berbentuk, judul di bawah.
  cover: (s, tall) => {
    const k = (tall && s.fs) || 1, fw = Math.round((tall ? 760 : 600) * k), fh = Math.round((T.frame === 'arch' ? (tall ? 900 : 700) : (tall ? 760 : 600)) * k);
    return bg() + logo() + credit(s.credit) + frame((1080 - fw) / 2, tall ? 260 : 150, fw, fh, s.photo, s.pos)
      + `<div style="position:absolute;left:56px;right:56px;bottom:${tall ? 380 : 110}px">${s.chip ? `<div style="margin-bottom:20px">${chip(s.chip)}</div>` : ''}${kick(s.kick)}${H1(s.title, tall ? (s.hs || 96) * 1.08 : (s.hs || 86))}${s.sub ? `<p style="font:600 30px/1.4 Archivo;color:${T.tint};margin-top:20px">${s.sub}</p>` : ''}</div>` + (s.noSwipe ? '' : swipe(tall ? 330 : 56));
  },
  // Cover foto penuh (cocok untuk foto pertandingan yang lebar/ramai).
  coverFull: (s, tall) => photoBox('inset:0', s.photo, s.pos, TX.photo, s.zoom)
    + `<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.55) 0%,rgba(0,0,0,0) 22%,rgba(0,0,0,0) 40%,${T.dark}E6 72%,${T.dark} 100%)"></div>`
    + `<div style="position:absolute;left:0;right:0;bottom:0;height:14px;background:${Y}"></div>`
    + logo() + credit(s.credit)
    + `<div style="position:absolute;left:56px;right:56px;bottom:${tall ? 380 : 110}px">${s.chip ? `<div style="margin-bottom:20px">${chip(s.chip)}</div>` : ''}${kick(s.kick)}${H1(s.title, tall ? (s.hs || 96) * 1.08 : (s.hs || 86))}${s.sub ? `<p style="font:600 30px/1.4 Archivo;color:${T.tint};margin-top:20px">${s.sub}</p>` : ''}${meter(s.meter, tall)}</div>` + (s.noSwipe ? '' : swipe(tall ? 330 : 56)),

  // Dua foto berdampingan (mis. IN vs OUT). left/right: {photo, pos, zoom, name, label, out:true -> hitam-putih}
  split: (s, tall) => {
    const H = tall ? 1180 : 960;
    // panel angka (tanpa foto): {big:'2031', label:'UNTIL', note:'30 June'}
    const panel = (p, x) => `<div style="position:absolute;left:${x}px;top:0;width:540px;height:${H}px;background:${Y};display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center">
        ${p.label ? `<span style="font:800 26px/1 Archivo;letter-spacing:.28em;color:${K};border:4px solid ${K};padding:12px 18px 10px">${p.label}</span>` : ''}
        <div class="anton" style="font-size:${p.bs || 230}px;line-height:1;color:${K};margin-top:22px">${p.big}</div>
        ${p.note ? `<div class="anton" style="font-size:44px;line-height:1.1;color:${K};margin-top:10px">${p.note}</div>` : ''}</div>`;
    const side = (p, x) => p.big ? panel(p, x) : `<div style="position:absolute;left:${x}px;top:0;width:540px;height:${H}px;overflow:hidden">
        ${photoBox(`inset:0;${p.out ? 'filter:grayscale(1) brightness(.75)' : ''}`, p.photo, p.pos || 'center top', TX.photo, p.zoom)}
        <div style="position:absolute;left:0;right:0;bottom:0;height:45%;background:linear-gradient(rgba(0,0,0,0),rgba(0,0,0,.75))"></div>
        <div style="position:absolute;left:30px;right:30px;bottom:${tall ? 60 : 44}px">${p.label ? `<span style="display:inline-block;font:800 24px/1 Archivo;letter-spacing:.18em;padding:12px 16px 10px;${p.out ? `border:3px solid ${W};color:${W}` : `background:${Y};color:${K}`}">${p.label}</span>` : ''}
          <div class="anton" style="font-size:${tall ? 58 : 52}px;line-height:1.05;color:${W};margin-top:14px">${p.name || ''}</div></div></div>`;
    return bg() + side(s.left, 0) + side(s.right, 540)
      + `<div style="position:absolute;left:534px;top:0;width:12px;height:${H}px;background:${Y}"></div>`
      + `<div style="position:absolute;left:0;right:0;top:0;height:200px;background:linear-gradient(rgba(0,0,0,.6),rgba(0,0,0,0))"></div>`
      + logo() + credit(s.credit)
      + `<div style="position:absolute;left:56px;right:56px;top:${H + (tall ? 50 : 36)}px">${kick(s.kick)}${H1(s.title, s.ts || (tall ? 80 : 66))}${s.sub ? `<p style="font:600 ${tall ? 30 : 27}px/1.4 Archivo;color:${T.tint};margin-top:16px">${s.sub}</p>` : ''}</div>`
      + (s.noSwipe ? '' : swipe(bottom(tall)));
  },

  // Skor akhir: foto atas, papan skor, pencetak gol, venue + jam WIB.
  score: (s, tall) => {
    const pTop = tall ? 160 : 120, pH = s.photo === false ? 0 : (tall ? 640 : 430);
    const goals = side => (s.goals?.[side] || []).map(g => `<div style="font:600 25px/1.35 Archivo;color:${W};white-space:nowrap">${g}</div>`).join('');
    const side = (c, al) => `<div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:14px;min-width:0">${badge(c, tall ? 150 : 128)}<div class="anton" style="font-size:${tall ? 40 : 36}px;line-height:1.05;color:${W};text-align:center">${team(c).name}</div></div>`;
    return bg() + (pH ? photoBox(`left:0;right:0;top:${pTop}px;height:${pH}px;clip-path:polygon(0 0,100% 0,100% 88%,0 100%)`, s.photo, s.pos, TX.match) : '') + logo() + credit(s.credit)
      + `<div style="position:absolute;left:56px;right:56px;top:${pTop + pH + (pH ? -10 : 40)}px;bottom:${bottom(tall) + 40}px;display:flex;flex-direction:column;justify-content:center">
        <div style="display:flex;gap:12px;align-items:center;margin-bottom:18px">${chip(s.status || TX.ft)}${chip(s.comp, false)}</div>
        ${s.title ? H1(s.title, s.ts || 60) : ''}
        <div style="display:flex;align-items:center;gap:10px;margin-top:${tall ? 50 : 30}px;background:rgba(0,0,0,.28);border-top:6px solid ${Y};padding:${tall ? 34 : 26}px 20px">
          ${side(s.home)}
          <div style="flex:none;text-align:center"><div class="anton" style="font-size:${tall ? 170 : 150}px;line-height:.95;color:${Y};letter-spacing:.02em">${s.score[0]}<span style="color:${W};opacity:.55;margin:0 .14em">–</span>${s.score[1]}</div>${s.pen ? `<div style="font:800 22px/1 Archivo;letter-spacing:.14em;color:${W};margin-top:10px">PEN ${s.pen}</div>` : ''}</div>
          ${side(s.away)}
        </div>
        ${s.goals ? `<div style="display:flex;justify-content:space-between;gap:30px;margin-top:20px"><div>${goals(0)}</div><div style="text-align:right">${goals(1)}</div></div>` : ''}
        ${s.info ? `<div style="font:600 22px/1.4 Archivo;letter-spacing:.06em;color:${T.tint};margin-top:18px;opacity:.85">${s.info}</div>` : ''}
      </div>` + src(s.src, bottom(tall)) + (s.noSwipe ? '' : swipe(bottom(tall)));
  },

  // Skor akhir foto penuh (gaya "scorecard"): foto pemain memenuhi frame, papan skor di bawah.
  // zoom: 1.5–2 untuk crop rapat ke pemain (pos = titik fokus, mis. '42% 22%'). events: [[nama, menit, tipe?], ...] per sisi; tipe: 'og' (gol bunuh diri), 'pen', 'red' (kartu merah).
  scoreFull: (s, tall) => {
    const B = tall ? 360 : 70, bp = tall ? 150 : 132, win = s.score[0] > s.score[1] ? 0 : s.score[1] > s.score[0] ? 1 : -1;
    const ev = side => (s.events?.[side] || []).map(([n, m, t]) => `<div style="display:flex;align-items:center;gap:10px;${side ? 'justify-content:flex-end' : ''};font:600 ${tall ? 27 : 25}px/1.5 Archivo;color:${t === 'red' ? 'rgba(255,255,255,.7)' : W};white-space:nowrap">${t === 'og' ? `<span style="font-weight:800;color:${Y}">(OG)</span>` : ''}<span>${n}${t === 'pen' ? ` <span style="color:${Y}">(P)</span>` : ''}</span><span style="color:rgba(255,255,255,.45)">|</span><span class="anton" style="font-size:1.08em;color:${Y}">${m}</span>${t === 'red' ? '<span style="display:inline-block;width:15px;height:21px;background:#E03131;border-radius:2px"></span>' : ''}</div>`).join('');
    const num = (v, i) => `<span style="color:${i === win ? Y : W}">${v}</span>`;
    return photoBox('inset:0', s.photo, s.pos || 'center top', TX.match, s.zoom)
      + `<div style="position:absolute;left:0;right:0;top:0;height:260px;background:linear-gradient(rgba(0,0,0,.6),rgba(0,0,0,0))"></div>`
      + `<div style="position:absolute;left:0;right:0;bottom:0;height:${tall ? 1150 : 760}px;background:linear-gradient(180deg,rgba(0,0,0,0) 0%,${T.dark}B3 38%,${T.dark}F2 62%,${T.dark} 100%)"></div>`
      + logo() + credit(s.credit)
      + `<div style="position:absolute;left:56px;right:56px;bottom:${B}px">
          ${s.title ? `<div style="margin-bottom:${tall ? 34 : 26}px">${H1(s.title, s.ts || (tall ? 64 : 56))}</div>` : ''}
          <div style="display:flex;align-items:center;gap:14px;font:800 21px/1 Archivo;letter-spacing:.2em;color:${T.tint};text-transform:uppercase">${chip(s.status || TX.ft)}<span>${s.comp || ''}</span></div>
          <div style="height:5px;background:${Y};margin-top:18px"></div>
          <div style="display:flex;align-items:center;justify-content:space-between;padding:${tall ? 30 : 22}px 10px">
            <div style="width:${bp + 60}px;display:flex;flex-direction:column;align-items:center;gap:10px">${badge(s.home, bp)}<span class="anton" style="font-size:26px;color:${W};text-align:center;line-height:1.05">${team(s.home).name}</span></div>
            <div class="anton" style="font-size:${tall ? 210 : 190}px;line-height:.9;letter-spacing:.02em">${num(s.score[0], 0)}<span style="color:${W};opacity:.5;margin:0 .12em">–</span>${num(s.score[1], 1)}</div>
            <div style="width:${bp + 60}px;display:flex;flex-direction:column;align-items:center;gap:10px">${badge(s.away, bp)}<span class="anton" style="font-size:26px;color:${W};text-align:center;line-height:1.05">${team(s.away).name}</span></div>
          </div>
          <div style="height:2px;background:rgba(255,225,77,.5)"></div>
          ${s.events ? `<div style="display:flex;justify-content:space-between;gap:24px;margin-top:16px;min-height:40px"><div>${ev(0)}</div><div>${ev(1)}</div></div>` : ''}
          ${s.info ? `<div style="font:600 20px/1.4 Archivo;letter-spacing:.06em;color:${T.tint};opacity:.75;margin-top:14px">${s.info}</div>` : ''}
        </div>` + (s.noSwipe ? '' : swipe(tall ? 330 : 30));
  },

  // Rekor per laga: logo lawan + hasil. items: [kode, hasil 'W'|'D'|'L', catatan]
  record: (s, tall) => {
    const rc = { W: ['#2FB25E', TX.res?.W || 'WON'], D: ['#8A8A8F', TX.res?.D || 'DREW'], L: ['#E03131', TX.res?.L || 'LOST'] };
    return bg(74) + logo()
      + `<div style="position:absolute;left:56px;right:56px;top:${tall ? 230 : 140}px">${kick(s.kick)}${H1(s.title, s.ts || 64)}</div>`
      + `<div style="position:absolute;left:56px;right:56px;top:${tall ? 600 : 430}px;display:flex;flex-direction:column;gap:${tall ? 22 : 16}px">${s.items.map(([c, r, n]) => `
        <div style="display:flex;align-items:center;gap:24px;background:rgba(0,0,0,.3);border-left:10px solid ${rc[r][0]};padding:${tall ? 22 : 18}px 24px">
          ${badge(c, tall ? 96 : 84)}
          <div style="flex:1;min-width:0"><div class="anton" style="font-size:${tall ? 40 : 36}px;line-height:1.05;color:${W}">${team(c).name}</div>${n ? `<div style="font:600 22px/1.3 Archivo;color:${T.tint};margin-top:6px">${n}</div>` : ''}</div>
          <div style="flex:none;font:800 22px/1 Archivo;letter-spacing:.16em;padding:12px 16px 10px;background:${rc[r][0]};color:${W}">${rc[r][1]}</div></div>`).join('')}</div>`
      + (s.foot ? `<div style="position:absolute;left:56px;right:56px;top:${tall ? 1290 : 1050}px;font:700 26px/1.4 Archivo;color:${Y}">${s.foot}</div>` : '')
      + src(s.src, bottom(tall)) + swipe(bottom(tall));
  },

  // Statistik pertandingan: bar dua sisi per baris.
  stats: (s, tall) => {
    const hc = s.homeColor || Y, ac = s.awayColor || W;
    const row = ([label, a, b, unit = '']) => { const na = parseFloat(a), nb = parseFloat(b), tot = (na + nb) || 1, pa = na / tot * 100;
      return `<div><div style="display:flex;justify-content:space-between;align-items:baseline"><span class="anton" style="font-size:${tall ? 46 : 42}px;color:${na >= nb ? Y : W}">${a}${unit}</span><span style="font:800 21px/1 Archivo;letter-spacing:.16em;color:${T.tint};text-transform:uppercase">${label}</span><span class="anton" style="font-size:${tall ? 46 : 42}px;color:${nb > na ? Y : W}">${b}${unit}</span></div>
        <div style="display:flex;gap:6px;height:14px;margin-top:8px"><div style="flex:${pa};background:${hc}"></div><div style="flex:${100 - pa};background:${ac};opacity:.55"></div></div></div>`; };
    return bg(70) + logo()
      + `<div style="position:absolute;left:56px;right:56px;top:${tall ? 230 : 140}px">${kick(s.kick)}${H1(s.title, 66)}</div>`
      + `<div style="position:absolute;left:56px;right:56px;top:${tall ? 560 : 390}px;display:flex;justify-content:space-between;align-items:center">
          <div style="display:flex;align-items:center;gap:16px">${badge(s.home, 76)}<span class="anton" style="font-size:34px;color:${W}">${team(s.home).name}</span></div>
          <div style="display:flex;align-items:center;gap:16px"><span class="anton" style="font-size:34px;color:${W}">${team(s.away).name}</span>${badge(s.away, 76)}</div></div>`
      + `<div style="position:absolute;left:56px;right:56px;top:${tall ? 700 : 500}px;display:flex;flex-direction:column;gap:${tall ? 40 : 26}px">${s.rows.map(row).join('')}</div>`
      + src(s.src, bottom(tall)) + swipe(bottom(tall));
  },

  // Momen kunci / jalannya laga (menit per menit). type: goal, own, pen, red, yellow, var, sub, miss, ht
  timeline: (s, tall) => {
    const ico = { goal: '⚽', own: '⚽', pen: '⚽', red: '<span style="display:inline-block;width:22px;height:30px;background:#E03131;border-radius:3px"></span>', yellow: `<span style="display:inline-block;width:22px;height:30px;background:${Y};border-radius:3px"></span>`, var: '<span style="font:800 18px/1 Archivo;letter-spacing:.06em">VAR</span>', sub: '⇄', miss: '✕', ht: '◐' };
    return bg(82) + logo()
      + `<div style="position:absolute;left:56px;right:56px;top:${tall ? 230 : 140}px">${kick(s.kick)}${H1(s.title, 66)}</div>`
      + `<div style="position:absolute;left:56px;right:56px;top:${tall ? 560 : 400}px;display:flex;flex-direction:column;gap:${tall ? 26 : 18}px">
        <div style="position:absolute;left:62px;top:20px;bottom:20px;width:4px;background:rgba(255,255,255,.18)"></div>
        ${s.items.map(([m, type, t]) => `<div style="position:relative;display:flex;align-items:center;gap:24px">
          <div class="anton" style="flex:none;width:128px;height:66px;display:flex;align-items:center;justify-content:center;background:${type === 'goal' || type === 'pen' ? Y : 'rgba(0,0,0,.45)'};color:${type === 'goal' || type === 'pen' ? K : Y};font-size:38px;border:3px solid ${Y}">${m}</div>
          <div style="flex:none;width:40px;text-align:center;font-size:30px;color:${W}">${ico[type] || ''}</div>
          <div style="font:600 ${tall ? 30 : 28}px/1.35 Archivo;color:${W}">${t}</div></div>`).join('')}</div>`
      + src(s.src, bottom(tall)) + swipe(bottom(tall));
  },

  // Transfer: foto pemain, dari → ke, detail, dan meter status rumor.
  transfer: (s, tall) => {
    const steps = s.steps || TX.steps, cur = steps.indexOf(s.status);
    const fW = tall ? 640 : 470, fH = tall ? 760 : 560, fy = tall ? 190 : 130;
    return bg() + logo() + credit(s.credit) + frame(tall ? 220 : 56, fy, fW, fH, s.photo, s.pos)
      + (tall ? '' : `<div style="position:absolute;left:570px;right:56px;top:170px;display:flex;flex-direction:column;gap:22px">${(s.details || []).map(([k, v]) => `<div style="border-left:8px solid ${Y};padding:4px 0 4px 18px"><div style="font:800 19px/1 Archivo;letter-spacing:.18em;color:${T.tint};opacity:.8">${k}</div><div class="anton" style="font-size:44px;line-height:1.1;color:${W};margin-top:8px">${v}</div></div>`).join('')}</div>`)
      + `<div style="position:absolute;left:56px;right:56px;top:${fy + fH + (tall ? 50 : 40)}px">
          ${kick(s.kick)}${H1(s.title, s.ts || (tall ? 70 : 62))}
          <div style="display:flex;align-items:center;gap:22px;margin-top:${tall ? 36 : 26}px">
            ${badge(s.from, tall ? 96 : 82)}<span class="anton" style="font-size:34px;color:${W}">${team(s.from).name}</span>
            <span class="anton" style="font-size:52px;color:${Y};margin:0 6px">→</span>
            ${badge(s.to, tall ? 96 : 82)}<span class="anton" style="font-size:34px;color:${W}">${team(s.to).name}</span></div>
          ${tall ? `<div style="display:flex;flex-wrap:wrap;gap:14px 34px;margin-top:30px">${(s.details || []).map(([k, v]) => `<div><span style="font:800 19px/1 Archivo;letter-spacing:.18em;color:${T.tint};opacity:.8">${k}</span> <span class="anton" style="font-size:38px;color:${W};margin-left:8px">${v}</span></div>`).join('')}</div>` : ''}
          <div style="display:flex;gap:8px;margin-top:${tall ? 40 : 30}px">${steps.map((x, i) => `<div style="flex:1;text-align:center;padding:14px 4px 12px;font:800 20px/1 Archivo;letter-spacing:.1em;${i === cur ? `background:${Y};color:${K}` : i < cur ? `background:rgba(255,225,77,.25);color:${Y}` : `border:3px solid rgba(255,255,255,.25);color:rgba(255,255,255,.5)`}">${x}</div>`).join('')}</div>
          ${s.note ? `<p style="font:600 24px/1.4 Archivo;color:${T.tint};margin-top:16px">${s.note}</p>` : ''}
        </div>` + src(s.src, bottom(tall)) + swipe(bottom(tall));
  },

  // Jadwal. items: ['tgl', 'SATURDAY, 6 DEC'] atau [jam, home, away, info]. Zona waktu: cfg.tz (default WIB)
  fixtures: (s, tall) => bg(76) + logo()
    + `<div style="position:absolute;left:56px;right:56px;top:${tall ? 230 : 140}px">${kick(s.kick)}${H1(s.title, 66)}</div>`
    + `<div style="position:absolute;left:56px;right:56px;top:${tall ? 540 : 380}px;display:flex;flex-direction:column;gap:${tall ? 22 : 16}px">${s.items.map(it => it[0] === 'tgl'
        ? `<div style="font:800 22px/1 Archivo;letter-spacing:.2em;color:${Y};margin-top:10px">${it[1]}</div>`
        : `<div style="display:flex;align-items:center;gap:20px;background:rgba(0,0,0,.28);padding:${tall ? 26 : 22}px 22px">
            <div class="anton" style="flex:none;width:130px;font-size:42px;color:${Y};line-height:1">${it[0]}<div style="font:800 15px/1 Archivo;letter-spacing:.2em;color:${T.tint};margin-top:6px">${TZ}</div></div>
            <div style="flex:1;display:flex;align-items:center;gap:14px;min-width:0">${badge(it[1], 54)}<span class="anton" style="font-size:30px;color:${W};white-space:nowrap">${team(it[1]).name}</span><span style="font:800 20px/1 Archivo;color:${T.tint};opacity:.7;margin:0 4px">VS</span><span class="anton" style="font-size:30px;color:${W};white-space:nowrap">${team(it[2]).name}</span>${badge(it[2], 54)}</div>
            ${it[3] ? `<div style="flex:none;font:700 18px/1.2 Archivo;letter-spacing:.08em;color:${T.tint};text-align:right;max-width:170px;text-transform:uppercase">${it[3]}</div>` : ''}</div>`).join('')}</div>`
    + src(s.src, bottom(tall)) + swipe(bottom(tall)),

  // Daftar nilai pasar. rows: [{name, crest:'KODE' (opsional), sub (opsional), chg:'+€20M'|'-€5M'|'-', val:'€200M'}]
  // cols: ['PLAYER','CHANGE','NEW VALUE']; hi: index baris yang di-highlight. Naik = hijau, turun = merah.
  values: (s, tall) => {
    const n = s.rows.length, RH = Math.min(tall ? 108 : 88, Math.floor((tall ? 1040 : 760) / n)), up = '#3DDC97', dn = '#FF5A6E';
    const cols = s.cols || ['PLAYER', 'CHANGE', 'NEW VALUE'];
    const row = (r, i) => {
      const hi = (s.hi || []).includes(i), c = String(r.chg || '-'), col = c.startsWith('+') ? up : c.startsWith('-') && c !== '-' ? dn : T.tint;
      const arrow = c.startsWith('+') ? '▲ ' : c.startsWith('-') && c !== '-' ? '▼ ' : '';
      return `<div style="display:flex;align-items:center;height:${RH - 10}px;margin-bottom:10px;padding:0 22px;background:${hi ? Y : 'rgba(0,0,0,.30)'};border-left:6px solid ${hi ? K : col}">
        ${s.rank ? `<span class="anton" style="width:46px;font-size:${Math.round(RH * .36)}px;color:${hi ? K : T.tint}">${i + 1}</span>` : ''}
        ${r.crest ? `<div style="margin-right:16px">${badge(r.crest, Math.round(RH * .56))}</div>` : ''}
        <div style="flex:1;min-width:0"><div class="anton" style="font-size:${Math.round(RH * .40)}px;line-height:1.05;color:${hi ? K : W};white-space:nowrap">${r.name || team(r.crest).name}</div>
          ${r.sub ? `<div style="font:700 ${Math.round(RH * .17)}px/1.2 Archivo;letter-spacing:.1em;color:${hi ? K : T.tint};opacity:.85;text-transform:uppercase">${r.sub}</div>` : ''}</div>
        <div style="width:190px;text-align:right;font:800 ${Math.round(RH * .28)}px/1 Archivo;color:${hi ? K : col}">${arrow}${c.replace(/^[+-]/, '')}</div>
        <div class="anton" style="width:190px;text-align:right;font-size:${Math.round(RH * .42)}px;color:${hi ? K : Y}">${r.val}</div></div>`;
    };
    return bg(76) + logo()
      + `<div style="position:absolute;left:56px;right:56px;top:${tall ? 230 : 120}px">${kick(s.kick)}${H1(s.title, tall ? 72 : 62)}</div>`
      + `<div style="position:absolute;left:56px;right:56px;top:${tall ? 520 : 330}px">
          <div style="display:flex;padding:0 22px 12px 28px;font:800 16px/1 Archivo;letter-spacing:.18em;color:${T.tint};opacity:.8">${s.rank ? '<span style="width:46px">#</span>' : ''}<span style="flex:1">${cols[0]}</span><span style="width:190px;text-align:right">${cols[1]}</span><span style="width:190px;text-align:right">${cols[2]}</span></div>
          ${s.rows.map(row).join('')}</div>`
      + src(s.src, bottom(tall)) + swipe(bottom(tall));
  },

  // Bagan gugur. ties: [{label, a:['KODE'] | ['KODE1','KODE2'] (belum pasti -> "A / B"), b:[...]}, ...] (4 laga);
  // sf: ['SEMIFINAL 1', 'SEMIFINAL 2'] -> laga 1+2 ke SF1, 3+4 ke SF2. info opsional di bawah judul.
  bracket: (s, tall) => {
    const Y0 = tall ? 560 : 360, CH = tall ? 200 : 150, G1 = tall ? 28 : 22, G2 = tall ? 70 : 56, CW = 700, X0 = 56;
    const tops = [0, CH + G1, 2 * CH + G1 + G2, 3 * CH + 2 * G1 + G2].map(v => Y0 + v);
    const side = (codes, right) => {
      const one = codes.length === 1, px = one ? 76 : 54;
      const crests = codes.map(c => badge(c, px)).join(one ? '' : `<span class="anton" style="font-size:30px;color:${T.tint};opacity:.6">/</span>`);
      const names = one ? `<span class="anton" style="font-size:31px;color:${W};white-space:nowrap">${team(codes[0]).name}</span>`
        : `<span style="font:800 15px/1.3 Archivo;letter-spacing:.04em;color:${T.tint};text-transform:uppercase;text-align:${right ? 'right' : 'left'}">${codes.map((c, i) => `<span style="white-space:nowrap">${i ? '/ ' : ''}${team(c).name}</span>`).join('<br>')}</span>`;
      return `<div style="flex:1;min-width:0;display:flex;align-items:center;gap:10px;${right ? 'flex-direction:row-reverse' : ''}"><div style="display:flex;align-items:center;gap:6px;flex:none">${crests}</div>${names}</div>`;
    };
    const card = (t, y) => `<div style="position:absolute;left:${X0}px;top:${y}px;width:${CW}px;height:${CH}px;background:rgba(0,0,0,.32);border-left:8px solid ${Y};box-sizing:border-box;padding:14px 22px 0 22px">
        <div style="font:800 16px/1 Archivo;letter-spacing:.22em;color:${Y};text-transform:uppercase">${t.label || ''}</div>
        <div style="display:flex;align-items:center;gap:14px;height:${CH - 44}px">${side(t.a)}<span style="flex:none;font:800 20px/1 Archivo;color:${T.tint};opacity:.75;margin:0 8px">VS</span>${side(t.b, true)}</div></div>`;
    const XL = X0 + CW, XJ = XL + 36, XS = XJ + 18, SW = 1080 - 40 - XS;
    const conn = (i) => {
      const y1 = tops[2 * i] + CH / 2, y2 = tops[2 * i + 1] + CH / 2, ym = (y1 + y2) / 2, ln = `rgba(255,255,255,.55)`;
      return `<div style="position:absolute;left:${XL}px;top:${y1 - 2}px;width:${XJ - XL}px;height:4px;background:${ln}"></div>
        <div style="position:absolute;left:${XL}px;top:${y2 - 2}px;width:${XJ - XL}px;height:4px;background:${ln}"></div>
        <div style="position:absolute;left:${XJ - 2}px;top:${y1 - 2}px;width:4px;height:${y2 - y1 + 4}px;background:${ln}"></div>
        <div style="position:absolute;left:${XJ}px;top:${ym - 2}px;width:${XS - XJ}px;height:4px;background:${ln}"></div>
        <div style="position:absolute;left:${XS}px;top:${ym - 48}px;width:${SW}px;height:96px;background:${Y};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px">
          <span style="font:800 14px/1 Archivo;letter-spacing:.18em;color:${K}">${(s.sfKick || 'PEMENANG')}</span>
          <span class="anton" style="font-size:30px;line-height:1;color:${K};text-align:center">${(s.sf || ['SF 1', 'SF 2'])[i]}</span></div>`;
    };
    return bg(76) + logo()
      + `<div style="position:absolute;left:56px;right:56px;top:${tall ? 230 : 120}px">${kick(s.kick)}${H1(s.title, tall ? 72 : 64)}${s.info ? `<p style="font:600 22px/1.4 Archivo;color:${T.tint};margin-top:14px">${s.info}</p>` : ''}</div>`
      + s.ties.map((t, i) => card(t, tops[i])).join('') + conn(0) + conn(1)
      + src(s.src, bottom(tall)) + swipe(bottom(tall));
  },

  // Klasemen. rows: [pos, kode, main, menang, seri, kalah, selisih, poin]; zones: {1:'ucl', 18:'deg'} -> warna strip kiri
  table: (s, tall) => {
    const n = s.rows.length, rh = Math.min(tall ? 96 : 84, Math.floor(((tall ? 1920 - 330 - 560 : 1350 - 40 - 420) - 60) / (n + 1)));
    const zc = { ucl: Y, uel: '#FF9F43', uecl: '#4CD4A0', deg: '#E03131', po: '#7AA2FF' };
    const cols = TX.cols;
    const cell = (t, w, st = '') => `<div style="flex:none;width:${w}px;text-align:center;${st}">${t}</div>`;
    return bg(70) + logo()
      + `<div style="position:absolute;left:56px;right:56px;top:${tall ? 230 : 140}px">${kick(s.kick)}${H1(s.title, 62)}</div>`
      + `<div style="position:absolute;left:56px;right:56px;top:${tall ? 520 : 370}px">
        <div style="display:flex;align-items:center;height:${rh * .8}px;font:800 18px/1 Archivo;letter-spacing:.12em;color:${T.tint};opacity:.75;padding-left:18px">${cell('#', 50)}<div style="flex:1;padding-left:16px">${TX.team}</div>${cols.map((c, i) => cell(c, i === 5 ? 96 : 64)).join('')}</div>
        ${s.rows.map(r => { const hi = (s.hi || []).includes(r[1]), z = s.zones?.[r[0]];
          return `<div style="display:flex;align-items:center;height:${rh}px;margin-top:4px;background:${hi ? Y : 'rgba(0,0,0,.28)'};border-left:8px solid ${z ? zc[z] : 'transparent'};padding-left:10px;color:${hi ? K : W}">
            ${cell(r[0], 50, `font:800 ${rh * .4}px/1 Archivo`)}<div style="flex:1;display:flex;align-items:center;gap:14px;padding-left:10px;min-width:0">${badge(r[1], rh * .72)}<span class="anton" style="font-size:${rh * .46}px;line-height:1.35;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">${team(r[1]).name}</span></div>
            ${r.slice(2, 7).map(v => cell(v, 64, `font:600 ${rh * .4}px/1 Archivo`)).join('')}${cell(r[7], 96, `font-family:Anton;font-size:${rh * .55}px;${hi ? '' : `color:${Y}`}`)}</div>`; }).join('')}
        ${s.legend ? `<div style="display:flex;flex-wrap:wrap;gap:24px;margin-top:16px;font:700 18px/1 Archivo;letter-spacing:.08em;color:${T.tint}">${s.legend.map(([z, t]) => `<span style="display:flex;align-items:center;gap:8px"><span style="width:16px;height:16px;background:${zc[z]}"></span>${t}</span>`).join('')}</div>` : ''}
      </div>` + src(s.src, bottom(tall)) + swipe(bottom(tall));
  },

  // Statistik pemain: foto + angka besar 2 kolom.
  player: (s, tall) => bg(84) + logo() + credit(s.credit)
    + frame(tall ? 240 : 56, tall ? 200 : 140, tall ? 600 : 420, tall ? 700 : 500, s.photo, s.pos)
    + (tall ? '' : `<div style="position:absolute;left:520px;right:56px;top:170px">${kick(s.kick)}${H1(s.title, 64)}${s.sub ? `<p style="font:600 26px/1.35 Archivo;color:${T.tint};margin-top:14px">${s.sub}</p>` : ''}</div>`)
    + `<div style="position:absolute;left:56px;right:56px;top:${tall ? 960 : 690}px">${tall ? `${kick(s.kick)}${H1(s.title, 70)}${s.sub ? `<p style="font:600 28px/1.35 Archivo;color:${T.tint};margin:12px 0 0">${s.sub}</p>` : ''}` : ''}
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:${tall ? 34 : 0}px">${s.items.map(([n, t]) => `<div style="background:rgba(0,0,0,.28);border-top:6px solid ${Y};padding:18px 22px"><div class="anton" style="font-size:${tall ? 74 : 66}px;line-height:1;color:${Y}">${n}</div><div style="font:700 21px/1.3 Archivo;letter-spacing:.06em;color:${W};margin-top:8px;text-transform:uppercase">${t}</div></div>`).join('')}</div></div>`
    + src(s.src, bottom(tall)) + swipe(bottom(tall)),

  // Quote pelatih/pemain.
  quote: (s, tall) => photoBox('inset:0', s.photo, s.pos, TX.presser)
    + `<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.5) 0%,rgba(0,0,0,0) 20%,${T.dark}CC 50%,${T.dark} 78%)"></div>` + logo() + credit(s.credit)
    + `<div style="position:absolute;left:56px;right:56px;bottom:${tall ? 400 : 120}px">
        <div class="anton" style="font-size:220px;line-height:.6;color:${Y};height:110px">“</div>
        ${H1(s.quote, s.qs || (tall ? 76 : 68))}
        <div style="display:flex;align-items:center;gap:18px;margin-top:28px"><div style="width:60px;height:8px;background:${Y}"></div><div><div class="anton" style="font-size:36px;color:${W}">${s.name}</div><div style="font:600 22px/1.3 Archivo;color:${T.tint};margin-top:4px">${s.role || ''}</div></div></div>
      </div>` + src(s.src, tall ? 330 : 50) + (s.noSwipe ? '' : swipe(tall ? 330 : 50)),

  // Umum (sama seperti Feature).
  facts: (s, tall) => bg(70) + logo()
    + `<div style="position:absolute;left:56px;right:56px;top:${tall ? 260 : 150}px">${kick(s.kick)}${H1(s.title, 70)}</div>`
    + `<div style="position:absolute;left:56px;right:56px;top:${tall ? 640 : 430}px;display:flex;flex-direction:column;gap:${tall ? 34 : 26}px">${s.items.map(([n, t]) => `
        <div style="display:flex;gap:28px;align-items:center;background:rgba(0,0,0,.25);border-left:10px solid ${Y};padding:22px 26px">
          <div class="anton" style="font-size:${tall ? 60 : 54}px;line-height:1;color:${Y};width:${tall ? 300 : 280}px;flex:none">${n}</div>
          <div style="font:600 29px/1.35 Archivo;color:${W}">${t}</div></div>`).join('')}</div>`
    + src(s.src, bottom(tall)) + swipe(bottom(tall)),
  note: (s, tall) => bg(76) + logo()
    + `<div style="position:absolute;left:56px;right:56px;top:0;bottom:${tall ? 300 : 0}px;display:flex;flex-direction:column;justify-content:center">`
    + kick(s.kick) + (s.big ? `<div class="anton" style="font-size:${s.bs || 150}px;line-height:1;color:${Y};margin-bottom:18px">${s.big}</div>` : '') + H1(s.title, s.ts || 82)
    + (s.paras || []).map(body).join('') + `</div>` + src(s.src, bottom(tall)) + swipe(bottom(tall)),
  ask: (s, tall) => bg(84) + logo()
    + `<div style="position:absolute;left:56px;right:56px;top:0;bottom:${tall ? 300 : 0}px;display:flex;flex-direction:column;justify-content:center">`
    + kick(s.kick) + H1(s.title, s.ts || 100) + (s.body ? body(s.body) : '')
    + `<div style="display:flex;flex-wrap:wrap;gap:20px;margin-top:44px">${s.options.map((x, i) => `<div style="font-family:Anton;font-size:34px;padding:14px 24px;${i === 0 ? `background:${Y};color:${K}` : `border:4px solid ${Y};color:${Y}`}">${x}</div>`).join('')}</div>`
    + `<p style="font:700 26px/1.4 Archivo;color:${Y};margin-top:26px">${s.foot || TX.ask}</p></div>`,
};

(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  const sets = cfg.formats || [['IG-FB_1080x1350', 1080, 1350], ['TikTok_1080x1920', 1080, 1920]];
  for (const [dir, w, hh] of sets) {
    fs.mkdirSync(path.join(OUT, dir), { recursive: true });
    const tall = hh > 1500;
    const all = cfg.slides.map(s => L[s.layout](s, tall)).concat(cfg.noCTA ? [] : [BR.cta(w, hh, { tag: TAG, handle: HANDLE, lang: LANG })]);
    for (let i = 0; i < all.length; i++) {
      await p.setViewportSize({ width: w, height: hh });
      await p.setContent(`<!doctype html><html><head><meta charset="utf-8"><style>${FONTCSS}${BASE}</style></head><body><div style="position:relative;width:${w}px;height:${hh}px;overflow:hidden">${all[i]}</div></body></html>`);
      await p.evaluate(() => document.fonts.ready);
      await p.screenshot({ path: path.join(OUT, dir, `slide-${String(i + 1).padStart(2, '0')}.png`) });
    }
  }
  await b.close(); console.log('ok', OUT);
})().catch(e => { console.error(e); process.exit(1); });
