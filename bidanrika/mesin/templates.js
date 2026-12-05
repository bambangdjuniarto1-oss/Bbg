// Template konten Bidan Rika. Tiap layout: (d, tall) → HTML. tall=true → 1080x1920 (TikTok/Story), false → 1080x1350 (IG/FB).
const { C, illustration, logoH, logoStack, icon, blob, arc, sparkle, pattern, photo, SHAPES } = require('./brand');

const HANDLE = '@momandbabycarebidanrika';
const AREA = 'Cileungsi · Cibubur · Depok · Bekasi & sekitarnya';
// zona aman: 1920 punya UI TikTok/IG di atas & bawah
const G = tall => tall ? { top: 200, bot: 320, side: 72 } : { top: 60, bot: 56, side: 72 };
const abs = (s, h = '') => `<div style="position:absolute;${s}">${h}</div>`;
// teks judul: *kata* → warna terakota
const hl = t => String(t || '').replace(/\*(.+?)\*/g, '<span class="hl">$1</span>');
const md = t => String(t || '').replace(/\*\*(.+?)\*\*/g, '<b style="font-weight:800">$1</b>').replace(/\*(.+?)\*/g, '<i>$1</i>').replace(/\n/g, '<br>');

const pill = (txt, { bg = C.blush, fg = C.primaryDark, fs = 22, ic = null, border = null } = {}) => !txt ? '' :
  `<span style="display:inline-flex;align-items:center;gap:10px;background:${bg};color:${fg};font:800 ${fs}px/1 Nunito;letter-spacing:.14em;text-transform:uppercase;padding:${fs * .62}px ${fs * 1}px;border-radius:999px;${border ? `border:2px solid ${border};` : ''}white-space:nowrap">${ic ? icon(ic, fs * 1.25, fg, 2) : ''}${txt}</span>`;
const button = (txt, { bg = C.primary, fg = C.white, ic = 'wa', fs = 32 } = {}) =>
  `<span style="display:inline-flex;align-items:center;gap:16px;background:${bg};color:${fg};font:800 ${fs}px/1 Nunito;padding:${fs * .7}px ${fs * 1.3}px;border-radius:999px;box-shadow:0 10px 26px rgba(59,42,37,.16);white-space:nowrap">${ic ? icon(ic, fs * 1.3, fg, 1.9) : ''}${txt}</span>`;
const H = (txt, fs = 84, color = C.ink, extra = '') => `<h1 class="q" style="font-weight:700;font-size:${fs}px;line-height:1.08;letter-spacing:-.012em;color:${color};${extra}">${hl(txt)}</h1>`;
const P = (txt, fs = 34, color = C.muted, extra = '') => `<p style="font:400 ${fs}px/1.48 Nunito;color:${color};${extra}">${md(txt)}</p>`;

// latar cream + blob sudut
const bgCream = (tall, v = 0, base = C.cream) => {
  const H2 = tall ? 1920 : 1350;
  const sets = [
    blob(700, -170, 520, 480, C.blush, { k: 0, rot: 10 }) + blob(-200, H2 - 330, 460, 420, C.accentSoft, { k: 1, rot: -20, op: .8 }) + blob(930, H2 - 420, 120, 110, C.primarySoft, { k: 2, op: .7 }),
    blob(-180, -150, 480, 440, C.blush, { k: 2, rot: 30 }) + blob(760, H2 - 380, 480, 460, C.blush, { k: 0, rot: -10, op: .9 }) + blob(960, 300, 90, 84, C.accentSoft, { k: 1 }),
    blob(760, -120, 400, 380, C.accentSoft, { k: 1, rot: 15, op: .9 }) + blob(-160, H2 - 300, 420, 380, C.blush, { k: 0, rot: 40 }),
  ];
  return abs(`inset:0;background:${base}`) + sets[v % sets.length];
};
const header = (tall, { v = 'warna', right = '' } = {}) =>
  abs(`left:${G(tall).side}px;right:${G(tall).side}px;top:${G(tall).top}px;display:flex;align-items:center;justify-content:space-between;z-index:5`, `${logoH(34, v)}${right}`);
const footer = (tall, { page = '', color = C.muted, left = HANDLE } = {}) =>
  abs(`left:${G(tall).side}px;right:${G(tall).side}px;bottom:${G(tall).bot}px;display:flex;align-items:center;justify-content:space-between;font:700 22px/1 Nunito;letter-spacing:.06em;color:${color};z-index:5`,
    `<span>${left}</span><span>${page}</span>`);
// area konten di antara header & footer
const body = (tall, html, { top = 150, bot = 70, gap = 30, justify = 'flex-start', align = 'stretch', zoom = 1 } = {}) => zoom === 1
  ? abs(`left:${G(tall).side}px;right:${G(tall).side}px;top:${G(tall).top + top}px;bottom:${G(tall).bot + bot}px;display:flex;flex-direction:column;gap:${gap}px;justify-content:${justify};align-items:${align};z-index:3`, html)
  // zoom: perbesar isi (dipakai di 1920 supaya tidak terlalu kosong)
  : abs(`left:${G(tall).side}px;right:${G(tall).side}px;top:${G(tall).top + top}px;bottom:${G(tall).bot + bot}px;display:flex;flex-direction:column;justify-content:${justify};z-index:3`,
    `<div style="zoom:${zoom};width:calc(100% / ${zoom});display:flex;flex-direction:column;gap:${gap}px;align-items:${align}">${html}</div>`);
const frame = (src, shape = 'arch', { pos, label, ring = true, style = '' } = {}) =>
  `<div style="position:relative;flex:1;min-height:200px;${style}">
    ${ring ? `<div style="position:absolute;inset:-14px;border:3px solid ${C.primarySoft};border-radius:${SHAPES[shape]}"></div>` : ''}
    <div style="position:absolute;inset:0;border-radius:${SHAPES[shape]};overflow:hidden">${photo(src, { pos, label })}</div></div>`;

const L = {};

// ===== EDUKASI: cover =====
L.edu_cover = (d, tall) => bgCream(tall, 0) + header(tall, { right: pill(d.kategori || 'Edukasi', { ic: d.ikon || 'sumber' }) })
  + body(tall, `
    <div>${H(d.judul, d.fs || (tall ? 96 : 88))}${d.sub ? P(d.sub, 34, C.muted, 'margin-top:22px;max-width:900px') : ''}</div>
    <div style="position:relative;flex:1;display:flex;margin-top:${tall ? 30 : 10}px">
      ${frame(d.foto, d.bentuk || 'arch', { pos: d.pos })}
      ${abs('right:-10px;bottom:28px', button(d.geser || 'Geser', { bg: C.ink, ic: null, fs: 28 }).replace('</span>', `${icon('geser', 34, C.white, 2.2)}</span>`))}
      ${d.sumberSingkat ? abs(`left:28px;bottom:32px`, pill('Sumber: ' + d.sumberSingkat, { bg: 'rgba(255,255,255,.92)', fg: C.ink, fs: 18, ic: 'sertifikat' })) : ''}
    </div>`, { top: 120, bot: 20, gap: 34 })
  + sparkle(G(tall).side - 6, G(tall).top + 104, 34, C.primary, .8);

// ===== EDUKASI: isi =====
L.edu_isi = (d, tall) => {
  const pts = (d.poin || []).map(p => `<div style="display:flex;gap:22px;align-items:flex-start;background:${C.white};border-radius:28px;padding:26px 30px;box-shadow:0 6px 20px rgba(59,42,37,.05)">
      ${icon(d.ikonPoin || 'cek', 42, C.accentDark, 2)}<div style="font:600 34px/1.42 Nunito;color:${C.ink}">${md(p)}</div></div>`).join('');
  const call = d.dokter ? `<div style="display:flex;gap:22px;align-items:flex-start;background:${C.accentSoft};border-radius:28px;padding:28px 30px;border-left:10px solid ${C.accentDark}">
      ${icon('dokter', 48, C.accentDark, 2)}<div><div style="font:800 24px/1 Nunito;letter-spacing:.12em;text-transform:uppercase;color:${C.accentDark};margin-bottom:12px">${d.dokterJudul || 'Segera ke dokter / faskes bila'}</div>
      <div style="font:600 30px/1.42 Nunito;color:${C.ink}">${md(d.dokter)}</div></div></div>` : '';
  const pic = d.foto ? `<div style="position:relative;height:${tall ? 520 : 330}px;flex:none;border-radius:36px;overflow:hidden">${photo(d.foto, { pos: d.pos })}</div>` : '';
  return bgCream(tall, 1) + header(tall, { right: pill(d.kategori || 'Edukasi', { ic: d.ikon || 'sumber', fs: 20 }) })
    + body(tall, `
      <div style="display:flex;gap:28px;align-items:center">
        ${d.nomor ? `<div class="q" style="flex:none;width:104px;height:104px;border-radius:50%;background:${C.primary};color:${C.white};font-weight:700;font-size:52px;display:flex;align-items:center;justify-content:center">${d.nomor}</div>` : ''}
        ${H(d.judul, d.fs || 66)}</div>
      ${pic}
      ${d.teks ? P(d.teks, 35, C.ink) : ''}
      <div style="display:flex;flex-direction:column;gap:18px">${pts}</div>
      ${call}`, { top: 120, bot: 40, gap: tall ? 40 : 30, justify: 'center' })
    + footer(tall, { page: d.page || '' });
};

// ===== EDUKASI: sumber =====
L.edu_sumber = (d, tall) => bgCream(tall, 2) + header(tall)
  + body(tall, `
    <div style="display:flex;align-items:center;gap:22px">${icon('sumber', 70, C.primary, 1.8)}${H(d.judul || 'Sumber', 72)}</div>
    ${P(d.intro || 'Konten ini disusun dari sumber kesehatan resmi berikut:', 32, C.muted)}
    <div style="display:flex;flex-direction:column;gap:18px">${(d.sumber || []).map((s, i) => `
      <div style="display:flex;gap:24px;background:${C.white};border-radius:28px;padding:28px 32px">
        <div class="q" style="flex:none;font-weight:700;font-size:34px;color:${C.primary};width:40px">${i + 1}</div>
        <div style="font:600 29px/1.42 Nunito;color:${C.ink}">${md(s)}</div></div>`).join('')}</div>
    <div style="display:flex;gap:20px;align-items:flex-start;padding:26px 30px;border:2px dashed ${C.primarySoft};border-radius:28px;margin-top:6px">
      ${icon('sertifikat', 40, C.accentDark, 1.9)}<p style="font:italic 400 26px/1.5 Nunito;color:${C.muted}">${d.disclaimer || 'Konten ini untuk edukasi dan tidak menggantikan pemeriksaan langsung oleh bidan atau dokter. Bila ragu dengan kondisi Bunda atau Si Kecil, segera konsultasikan ke tenaga kesehatan.'}</p></div>`,
    { top: 140, bot: 50, gap: 30, justify: 'center' })
  + footer(tall, { page: d.page || '' });

// ===== CTA (penutup carousel / post) =====
L.cta = (d, tall) => abs(`inset:0;background:${C.primary}`)
  + blob(-220, -200, 640, 600, C.primaryDark, { k: 0, op: .35 }) + blob(700, (tall ? 1920 : 1350) - 420, 560, 520, C.primarySoft, { k: 1, op: .35 })
  + arc(640, tall ? 260 : 120, 420, C.white, { op: .45, rot: 12 })
  + body(tall, `
    ${logoStack(54, 'putih')}
    <div style="text-align:center">${H(d.judul || 'Butuh bantuan bidan di rumah, Bun?', d.fs || 70, C.white)}
    ${P(d.teks || 'Bidan Rika siap datang ke rumah. Ceritakan dulu kondisi Bunda & Si Kecil lewat WhatsApp, ya.', 33, 'rgba(255,255,255,.92)', 'margin-top:24px')}</div>
    ${button(d.tombol || 'Booking via WhatsApp', { bg: C.white, fg: C.primaryDark, ic: 'wa', fs: 34 })}
    ${d.wa ? `<div style="font:800 34px/1 Nunito;color:${C.white};letter-spacing:.04em">${d.wa}</div>` : ''}
    ${d.simpan === false ? '' : `<div style="display:flex;gap:26px">${[['simpan', 'Simpan'], ['bagikan', 'Bagikan ke Ayah']].map(([i, t]) =>
      `<span style="display:inline-flex;align-items:center;gap:12px;border:2px solid rgba(255,255,255,.6);color:${C.white};font:700 26px/1 Nunito;padding:16px 26px;border-radius:999px">${icon(i, 30, C.white, 1.9)}${d[i + 'Teks'] || t}</span>`).join('')}</div>`}
    <div style="display:flex;align-items:center;gap:12px;font:700 24px/1.3 Nunito;color:rgba(255,255,255,.9)">${icon('rumah', 32, C.white, 1.8)}Homecare only · ${AREA}</div>`,
    { top: 0, bot: 30, gap: tall ? 56 : 38, justify: 'center', align: 'center' })
  + footer(tall, { color: 'rgba(255,255,255,.75)', page: d.page || '' });

// ===== TESTIMONI (chat disamarkan) =====
L.testimoni = (d, tall) => {
  const bubbles = (d.chat || []).map(m => {
    const me = m.dari === 'bidan';
    return `<div style="display:flex;justify-content:${me ? 'flex-end' : 'flex-start'}"><div style="max-width:82%;background:${me ? C.blush : C.cream};border-radius:${me ? '26px 26px 6px 26px' : '26px 26px 26px 6px'};padding:18px 24px 12px">
      <div style="font:500 29px/1.42 Nunito;color:${C.ink}">${md(m.teks)}</div>
      <div style="font:600 17px/1 Nunito;color:${C.muted};text-align:right;margin-top:8px">${m.jam || ''}</div></div></div>`;
  }).join('');
  const nama = d.klien || 'Mama D.';
  return bgCream(tall, 1, C.blush) + abs(`inset:0`, pattern(1080, tall ? 1920 : 1350, { bg: 'transparent', seed: 7, dense: .7 })).replace('position:absolute;inset:0"', 'position:absolute;inset:0;opacity:.35"')
    + header(tall, { right: pill('Testimoni', { bg: C.white, ic: 'hati', fs: 20 }) })
    + body(tall, `
      <div style="text-align:center">${H(d.judul || 'Cerita *Bunda*', 76)}
        <div style="margin-top:18px">${pill(d.layanan || 'Pijat Laktasi', { bg: C.primary, fg: C.white, fs: 22 })}</div></div>
      <div style="background:${C.white};border-radius:40px;padding:0 0 22px;box-shadow:0 18px 50px rgba(59,42,37,.10);overflow:hidden">
        <div style="display:flex;align-items:center;gap:18px;padding:22px 28px;border-bottom:2px solid ${C.sand}">
          <div class="q" style="width:64px;height:64px;border-radius:50%;background:${C.accentSoft};color:${C.accentDark};font-weight:700;font-size:30px;display:flex;align-items:center;justify-content:center">${nama.replace(/^Mama\s*/i, '').charAt(0) || 'M'}</div>
          <div><div style="font:800 28px/1.1 Nunito;color:${C.ink}">${nama}</div><div style="font:600 22px/1.3 Nunito;color:${C.muted}">${d.lokasi || ''}</div></div>
          <div style="margin-left:auto;display:flex;gap:4px">${Array(d.bintang || 5).fill(icon('bintang', 30, '#E3A857', 1)).join('')}</div></div>
        <div style="display:flex;flex-direction:column;gap:14px;padding:24px 26px 0">${bubbles}</div></div>
      ${d.kutipan ? `<div style="display:flex;gap:16px;align-items:flex-start;justify-content:center">${icon('kutip', 54, C.primary)}<div class="q" style="font-weight:700;font-size:40px;line-height:1.25;color:${C.primaryDark};text-align:center;max-width:800px">${hl(d.kutipan)}</div></div>` : ''}
      <p style="font:italic 400 21px/1.4 Nunito;color:${C.muted};text-align:center">${d.catatan || 'Nama & nomor klien disamarkan. Pengalaman tiap Bunda bisa berbeda.'}</p>`,
      { top: 120, bot: 50, gap: tall ? 40 : 28, justify: 'center' })
    + footer(tall, { left: 'Booking via WhatsApp · link di bio', page: HANDLE });
};

// ===== PROMO / DISKON =====
L.promo = (d, tall) => {
  const items = (d.item || []).map(it => `<div style="display:flex;align-items:center;gap:22px;background:${C.white};border-radius:26px;padding:${tall ? 20 : 14}px 26px">
      <div style="flex:none;width:${tall ? 70 : 62}px;height:${tall ? 70 : 62}px;border-radius:50%;background:${C.blush};display:flex;align-items:center;justify-content:center">${icon(it.ikon || 'bayi', 40, C.primary, 1.8)}</div>
      <div style="flex:1"><div style="font:800 30px/1.2 Nunito;color:${C.ink}">${it.nama}</div>${it.ket ? `<div style="font:600 23px/1.3 Nunito;color:${C.muted};margin-top:4px">${it.ket}</div>` : ''}</div>
      ${it.label ? `<span class="q" style="background:${C.primary};color:${C.white};font-weight:700;font-size:30px;padding:12px 22px;border-radius:999px;white-space:nowrap">${it.label}</span>` : ''}</div>`).join('');
  const archH = tall ? 760 : 500;
  return bgCream(tall, 2)
    + abs(`left:${G(tall).side - 12}px;right:${G(tall).side - 12}px;top:${G(tall).top + 96}px;height:${archH}px;background:${C.primary};border-radius:999px 999px 48px 48px;overflow:hidden`,
      blob(-120, archH - 260, 380, 360, C.primaryDark, { op: .35 }) + blob(700, 120, 300, 280, C.primarySoft, { k: 2, op: .3 }) + arc(110, 40, 700, C.white, { op: .35 }))
    + header(tall, { right: pill(d.kategori || 'Promo', { ic: 'promo', fs: 20 }) })
    + abs(`left:${G(tall).side}px;right:${G(tall).side}px;top:${G(tall).top + 96}px;height:${archH}px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;color:${C.white};z-index:3;padding-top:${tall ? 90 : 60}px`, `
      <div style="font:800 24px/1 Nunito;letter-spacing:.22em;text-transform:uppercase;opacity:.9">${d.kicker || 'Promo spesial'}</div>
      <div class="q" style="font-weight:700;font-size:${tall ? 66 : 54}px;line-height:1.1;margin-top:16px;max-width:${tall ? 820 : 740}px">${d.judul || ''}</div>
      <div style="display:flex;align-items:flex-start;justify-content:center;gap:10px;margin-top:${tall ? 18 : 6}px">
        <span style="font:800 34px/1 Nunito;margin-top:${tall ? 54 : 44}px">${d.awalan || 'Diskon s.d.'}</span>
        <span class="q" style="font-weight:700;font-size:${tall ? 230 : 170}px;line-height:1;letter-spacing:-.03em">${d.angka || '20%'}</span></div>`)
    + body(tall, `
      <div style="display:flex;flex-direction:column;gap:16px">${items}</div>
      <div style="display:flex;align-items:center;justify-content:center;gap:14px;font:800 28px/1.2 Nunito;color:${C.ink}">${icon('kalender', 36, C.primary, 1.9)}${d.periode || ''}</div>
      <div style="text-align:center">${button(d.tombol || 'Klaim promo via WhatsApp', { fs: 30 })}</div>
      ${d.syarat ? `<p style="font:400 21px/1.4 Nunito;color:${C.muted};text-align:center">${md(d.syarat)}</p>` : ''}`,
      { top: 96 + archH + (tall ? 50 : 24), bot: -20, gap: tall ? 30 : 16, justify: 'flex-start' })
    + '';
};

// ===== LAYANAN & PRICELIST =====
L.layanan = (d, tall) => {
  const groups = (d.grup || []).map(g => `<div style="background:${C.white};border-radius:32px;padding:${tall ? 30 : 24}px 30px">
      <div style="display:flex;align-items:center;gap:16px;margin-bottom:${tall ? 16 : 10}px">
        <div style="flex:none;width:58px;height:58px;border-radius:50%;background:${C.blush};display:flex;align-items:center;justify-content:center">${icon(g.ikon || 'bayi', 34, C.primary, 1.8)}</div>
        <div class="q" style="font-weight:700;font-size:36px;color:${C.primaryDark}">${g.nama}</div></div>
      ${(g.item || []).map(([n, h, k]) => `<div style="display:flex;align-items:baseline;gap:12px;padding:${tall ? 11 : 7}px 0">
        <div style="font:700 28px/1.25 Nunito;color:${C.ink}">${n}${k ? `<span style="font:600 21px/1 Nunito;color:${C.muted}"> · ${k}</span>` : ''}</div>
        <div style="flex:1;border-bottom:3px dotted ${C.primarySoft};transform:translateY(-6px)"></div>
        <div class="q" style="font-weight:700;font-size:30px;color:${C.ink};white-space:nowrap">${h}</div></div>`).join('')}</div>`).join('');
  return bgCream(tall, 0) + header(tall, { right: pill('Homecare only', { ic: 'rumah', fs: 20, bg: C.accentSoft, fg: C.accentDark }) })
    + body(tall, `
      <div>${H(d.judul || 'Layanan & *Harga*', 74)}${P(d.sub || 'Bidan bersertifikat datang ke rumah Bunda.', 30, C.muted, 'margin-top:12px')}</div>
      <div style="display:flex;flex-direction:column;gap:${tall ? 24 : 16}px">${groups}</div>
      <div style="display:flex;align-items:center;gap:14px;font:600 22px/1.4 Nunito;color:${C.muted}">${icon('lokasi', 30, C.primary, 1.8)}${d.catatan || AREA}</div>`,
      { top: 120, bot: 50, gap: tall ? 34 : 22, justify: tall ? 'center' : 'flex-start' })
    + footer(tall, { left: 'Booking via WhatsApp · link di bio', page: d.page || '' });
};

// ===== COVER REELS =====
L.reels_cover = (d, tall) => {
  const h = tall ? 1920 : 1350;
  return abs('inset:0', photo(d.foto, { pos: d.pos, label: 'Foto / frame video asli' }))
    + abs(`left:0;right:0;bottom:0;height:${h * .55}px;background:linear-gradient(to bottom,rgba(59,42,37,0),rgba(59,42,37,.55))`)
    + abs(`left:0;right:0;top:0;height:${tall ? 520 : 300}px;background:linear-gradient(to top,rgba(59,42,37,0),rgba(59,42,37,.45))`)
    + abs(`left:${G(tall).side}px;top:${G(tall).top}px;z-index:4`, logoH(34, 'putih'))
    // kartu judul ditaruh di tengah supaya aman saat dipotong 3:4 di grid profil
    + abs(`left:${G(tall).side}px;right:${G(tall).side}px;top:${tall ? 1060 : 820}px;z-index:4;display:flex;flex-direction:column;align-items:flex-start;gap:20px`, `
      ${pill(d.kategori || 'Reels', { bg: C.primary, fg: C.white, ic: d.ikon || 'pijat', fs: 22 })}
      <div style="background:${C.cream};border-radius:36px;padding:30px 38px;box-shadow:0 18px 50px rgba(0,0,0,.18)">${H(d.judul || '', d.fs || 64)}</div>`);
};

// ===== STORY BOOKING =====
L.story_booking = (d, tall) => {
  const steps = (d.langkah || ['Chat WhatsApp Bidan Rika', 'Pilih layanan & jadwal', 'Bidan datang ke rumah Bunda']).map((s, i) => `
    <div style="display:flex;align-items:center;gap:24px;background:${C.white};border-radius:30px;padding:24px 28px">
      <div class="q" style="flex:none;width:66px;height:66px;border-radius:50%;background:${C.primary};color:${C.white};font-weight:700;font-size:34px;display:flex;align-items:center;justify-content:center">${i + 1}</div>
      <div style="font:700 31px/1.3 Nunito;color:${C.ink}">${s}</div>${icon(['wa', 'kalender', 'rumah'][i] || 'cek', 46, C.primarySoft, 1.8).replace('display:block;', 'display:block;margin-left:auto;')}</div>`).join('');
  return bgCream(tall, 1) + header(tall)
    + body(tall, `
      <div style="text-align:center">
        ${pill(d.kicker || 'Jadwal minggu ini masih ada', { bg: C.accentSoft, fg: C.accentDark, ic: 'kalender', fs: 21 })}
        ${H(d.judul || 'Booking *Homecare*', tall ? 92 : 76, C.ink, 'margin-top:26px')}
        ${P(d.sub || 'Bidan datang ke rumah, Bunda & Si Kecil cukup istirahat.', 32, C.muted, 'margin-top:16px')}</div>
      <div style="display:flex;flex-direction:column;gap:16px">${steps}</div>
      <div style="display:flex;flex-wrap:wrap;gap:12px;justify-content:center">${(d.area || ['Cileungsi', 'Cibubur', 'Depok', 'Bekasi', '& sekitarnya']).map(a => pill(a, { bg: C.blush, fg: C.primaryDark, fs: 19 })).join('')}</div>
      <div style="text-align:center">${button(d.tombol || 'Chat WhatsApp sekarang', { fs: 32 })}${d.wa ? `<div style="font:800 30px/1 Nunito;color:${C.ink};margin-top:18px">${d.wa}</div>` : ''}</div>
      ${d.stiker === false ? '' : `<div style="height:${tall ? 170 : 110}px;border:3px dashed ${C.primarySoft};border-radius:30px;display:flex;align-items:center;justify-content:center;font:700 22px/1 Nunito;letter-spacing:.12em;text-transform:uppercase;color:${C.primarySoft}">Tempel stiker link di sini</div>`}`,
      { top: 110, bot: 20, gap: tall ? 36 : 24, justify: 'center' });
};

// ===== COVER HIGHLIGHT (1080x1920, ikon di tengah) =====
L.highlight = (d, tall) => {
  const h = tall ? 1920 : 1350, s = 620;
  return abs(`inset:0;background:${d.bg || C.blush}`)
    + abs(`left:${(1080 - s) / 2}px;top:${(h - s) / 2}px;width:${s}px;height:${s}px;border-radius:50%;background:${d.lingkaran || C.primary};display:flex;align-items:center;justify-content:center`,
      icon(d.ikon || 'bayi', 300, d.warnaIkon || C.white, 1.5))
    + blob((1080 - s) / 2 + s - 150, (h - s) / 2 - 10, 130, 120, C.accentSoft, { k: 1, op: .95 })
    + (d.label ? abs(`left:0;right:0;top:${(h + s) / 2 + 60}px;text-align:center`, `<span class="q" style="font-weight:700;font-size:64px;color:${C.primaryDark}">${d.label}</span>`) : '');
};

module.exports = { L, HANDLE, AREA, pill, button, H, P, hl };
