// Generator BRAND KIT Bidan Rika → out/brandkit/
// Pakai: node brandkit.js            (palet default A)
//        PALET=B node brandkit.js    (bikin ulang semuanya dengan palet B)
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const B = require('./mesin/brand');
const { C, PALETTES, PAL_KEY, contrast, grade, illustration, wordmark, logoH, logoStack, logoRound, ICONS, icon, blob, pattern, sparkle, imgData } = B;
const { L, HANDLE, pill, button } = require('./mesin/templates');
const S = require('./mesin/shot');

const OUT = path.join(__dirname, 'out', 'brandkit');
const o = (...p) => path.join(OUT, ...p);
const TMP = o('_tmp');

// ---------- data contoh untuk mock-up ----------
const EX = {
  cover: { layout: 'edu_cover', kategori: 'Laktasi', ikon: 'laktasi', judul: 'Si Kecil sudah *cukup ASI* belum ya, Bun?', sub: 'Kenali tandanya dari popok, frekuensi menyusu, dan berat badan.', sumberSingkat: 'IDAI · WHO · Kemenkes' },
  cover2: { layout: 'edu_cover', kategori: 'Baby Massage', ikon: 'bayi', judul: '5 manfaat *pijat bayi* untuk Si Kecil', sub: 'Dan kapan sebaiknya ditunda dulu.', bentuk: 'blob', sumberSingkat: 'IDAI · jurnal' },
  cover3: { layout: 'edu_cover', kategori: 'Newborn Care', ikon: 'newborn', judul: 'Merawat *tali pusat* bayi baru lahir', sub: 'Cukup bersih & kering, Bun.', bentuk: 'round', sumberSingkat: 'Kemenkes · WHO' },
  isi: { layout: 'edu_isi', nomor: '1', kategori: 'Laktasi', ikon: 'laktasi', judul: 'Lihat dari *menyusu* & *popok*', teks: 'Di minggu-minggu awal, ini tanda yang paling gampang Bunda pantau:', poin: ['Menyusu **8–12 kali** dalam 24 jam', 'Mulai hari ke-5: popok basah **minimal 6 kali** sehari', 'Warna pipis bening atau kuning muda'], page: '2/5' },
  sumber: { layout: 'edu_sumber', sumber: ['Ikatan Dokter Anak Indonesia (IDAI). *Bagaimana Mengetahui Kecukupan ASI?* idai.or.id', 'World Health Organization. *Infant and young child feeding* — Fact sheet. who.int', 'Kementerian Kesehatan RI. *Buku Kesehatan Ibu dan Anak (KIA)*, 2023.'], page: '4/5' },
  cta: { layout: 'cta', judul: 'ASI terasa kurang lancar, Bun?', teks: 'Pijat laktasi di rumah dapat membantu Bunda lebih rileks & mendukung kelancaran ASI.', page: '5/5' },
  testi: { layout: 'testimoni', layanan: 'Pijat Laktasi', klien: 'Mama A.', lokasi: 'Cibubur · contoh tampilan', chat: [{ dari: 'klien', teks: 'Bu bidan, makasih ya kemarin. Badan jadi lebih enteng, tidur juga lebih nyenyak 🙏', jam: '08.12' }, { dari: 'bidan', teks: 'Alhamdulillah, ikut senang Bun. Jangan lupa minum air putih yang cukup ya 😊', jam: '08.20' }, { dari: 'klien', teks: 'Iya bu, nanti saya booking lagi buat Si Kecil pijat ya', jam: '08.25' }], kutipan: 'Badan jadi lebih *enteng*', catatan: 'CONTOH TAMPILAN — ganti dengan chat asli klien. Nama & nomor disamarkan.' },
  promo: { layout: 'promo', kicker: 'Promo akhir tahun', judul: 'Special Treatment Mom &amp; Baby', angka: '20%', item: [{ ikon: 'bayi', nama: 'Baby / Kid Massage', label: '11%' }, { ikon: 'mom', nama: 'Mom Treatment', label: '15%' }, { ikon: 'hati', nama: 'Paket 2 Treatment', ket: 'Bunda + Si Kecil', label: '20%' }], periode: '1–31 Desember 2026 (contoh)', syarat: 'Contoh syarat: berlaku untuk booking homecare. Kuota terbatas.' },
  layanan: { layout: 'layanan', sub: 'Bidan bersertifikat datang ke rumah. Harga masih contoh.', grup: [{ nama: 'Baby / Kid Spa', ikon: 'bayi', item: [['Pijat bayi', 'Rp ···'], ['Pijat terapi', 'Rp ···', 'kembung, pilek'], ['Baby swim', 'Rp ···'], ['Cukur bayi / tindik', 'Rp ···']] }, { nama: 'Newborn Care', ikon: 'newborn', item: [['Perawatan tali pusat & mandi', 'Rp ···'], ['Edukasi menyusui', 'Rp ···']] }, { nama: 'Mom Care', ikon: 'laktasi', item: [['Pijat laktasi / akuprelaktasi', 'Rp ···'], ['Pregnancy massage', 'Rp ···'], ['Postnatal care', 'Rp ···']] }] },
  reels: { layout: 'reels_cover', kategori: 'Baby Massage', ikon: 'pijat', judul: 'Kapan bayi boleh *mulai dipijat?*' },
  reels2: { layout: 'reels_cover', kategori: 'Pijat Laktasi', ikon: 'laktasi', judul: 'Satu sesi *pijat laktasi* di rumah' },
  story: { layout: 'story_booking' },
};
const HIGHLIGHTS = [['Pelayanan', 'rumah'], ['Newborn Care', 'newborn'], ['Baby Massage', 'bayi'], ['Kid Massage', 'anak'], ['Promo', 'promo']];

// ---------- gaya halaman guideline ----------
const GW = 1600;
const sec = (no, title, sub, html) => `<div style="position:relative;background:${C.cream};padding:110px 120px 120px;overflow:hidden">
  ${blob(1240, -140, 480, 440, C.blush, { k: 0, rot: 10 })}${blob(-160, -100, 300, 280, C.accentSoft, { k: 1, op: .7 })}
  <div style="position:relative;display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:64px">
    <div><div style="font:800 22px/1 Nunito;letter-spacing:.24em;color:${C.primary}">${no} · BRAND GUIDELINE</div>
    <div class="q" style="font-weight:700;font-size:84px;line-height:1.05;color:${C.ink};margin-top:20px">${title}</div>
    ${sub ? `<p style="font:400 30px/1.5 Nunito;color:${C.muted};margin-top:18px;max-width:1080px">${sub}</p>` : ''}</div>
    ${logoH(30)}</div>
  <div style="position:relative">${html}</div></div>`;
const card = (html, extra = '') => `<div style="background:${C.white};border-radius:36px;padding:44px;${extra}">${html}</div>`;
const cap = t => `<div style="font:800 19px/1.3 Nunito;letter-spacing:.16em;text-transform:uppercase;color:${C.muted};margin-top:20px">${t}</div>`;
const h3 = t => `<div class="q" style="font-weight:700;font-size:40px;color:${C.ink};margin-bottom:22px">${t}</div>`;
const li = (t, ok = true) => `<div style="display:flex;gap:16px;align-items:flex-start;margin:12px 0">${icon(ok ? 'cek' : 'promo', 32, ok ? C.accentDark : C.primary, 2)}<div style="font:500 27px/1.45 Nunito;color:${C.ink}">${t}</div></div>`;
const no = t => `<div style="display:flex;gap:16px;align-items:flex-start;margin:12px 0"><svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="${C.primary}" stroke-width="2" stroke-linecap="round" style="flex:none"><circle cx="12" cy="12" r="8.5"/><path d="M9 9l6 6M15 9l-6 6"/></svg><div style="font:500 27px/1.45 Nunito;color:${C.ink}">${t}</div></div>`;
const thumb = (f, w, extra = '') => `<img src="${imgData(f)}" style="display:block;width:${w}px;border-radius:18px;box-shadow:0 14px 40px rgba(59,42,37,.12);${extra}">`;

(async () => {
  fs.rmSync(OUT, { recursive: true, force: true });
  fs.mkdirSync(TMP, { recursive: true });
  console.log('Palet aktif:', PAL_KEY, C.nama);

  // ===== 01 LOGO =====
  const LG = '01_Logo';
  const logos = [
    ['Logo-Utama', logoStack(110)], ['Logo-Horizontal', logoH(110)],
    ['Logo-Utama_Putih', logoStack(110, 'putih')], ['Logo-Horizontal_Putih', logoH(110, 'putih')],
    ['Logo-Horizontal_1warna-Gelap', logoH(110, 'gelap')],
  ];
  for (const [n, h] of logos) {
    await S.element(o(LG, 'PNG-transparan', n + '.png'), h, { pad: 10 });
    const dark = n.includes('Putih');
    await S.element(o(LG, 'PNG-latar', n + '.png'), h, { pad: 90, bg: dark ? C.primary : C.cream });
  }
  await S.canvas(o(LG, 'Logo-Ikon-Bulat_Foto-Profil.png'), 1080, 1080, logoRound(1080), { transparent: true });
  await S.canvas(o(LG, 'Logo-Ikon-Bulat_Putih.png'), 1080, 1080, logoRound(1080, 'putih'), { transparent: true });
  // watermark: putih 1 warna, transparan 60% — taruh di pojok foto/video
  await S.element(o(LG, 'Logo-Watermark_Putih.png'), `<div style="opacity:.6">${logoH(80, 'putih')}</div>`, { pad: 6 });
  await S.element(o(LG, 'Logo-Watermark_Terakota.png'), `<div style="opacity:.55">${logoH(80, 'terakota')}</div>`, { pad: 6 });
  fs.writeFileSync(o(LG, 'Ilustrasi-Tangan_vektor.svg'), illustration(705));

  // ===== 02 WARNA: palet aktif + papan 3 opsi =====
  const sw = [['Terakota (utama)', C.primary], ['Terakota Tua (teks/tombol)', C.primaryDark], ['Cream (latar)', C.cream], ['Blush (latar 2)', C.blush], ['Sage (aksen)', C.accent], ['Sage Tua (teks aksen)', C.accentDark], ['Cokelat Tua (teks)', C.ink], ['Abu Hangat (teks 2)', C.muted]];
  const pairs = [['Cokelat Tua di Cream', C.ink, C.cream], ['Abu Hangat di Cream', C.muted, C.cream], ['Terakota Tua di Cream', C.primaryDark, C.cream], ['Putih di Terakota Tua', C.white, C.primaryDark], ['Putih di Terakota', C.white, C.primary], ['Terakota di Cream', C.primary, C.cream], ['Sage Tua di Sage Muda', C.accentDark, C.accentSoft]];
  // render mini contoh untuk tiap opsi palet (proses terpisah supaya env PALET berlaku)
  for (const k of Object.keys(PALETTES)) {
    execFileSync(process.execPath, [path.join(__dirname, 'mesin', 'mini.js'), TMP], { env: { ...process.env, PALET: k }, stdio: 'inherit' });
  }
  const optCard = k => { const p = PALETTES[k]; return `<div style="flex:1;min-width:0;background:${C.white};border-radius:40px;padding:34px;${k === 'A' ? `outline:6px solid ${C.primary};` : ''}">
    <div style="display:flex;justify-content:space-between;align-items:center"><div class="q" style="font-weight:700;font-size:46px;color:${p.ink}">Opsi ${k}</div>${k === 'A' ? pill('Rekomendasi', { bg: p.primary, fg: '#fff', fs: 18 }) : ''}</div>
    <div class="q" style="font-weight:700;font-size:32px;color:${p.primaryDark};margin-top:6px">${p.nama}</div>
    <p style="font:400 23px/1.45 Nunito;color:${p.muted};margin:10px 0 24px;min-height:68px">${p.ket}</p>
    <div style="display:flex;border-radius:22px;overflow:hidden;height:120px">${[p.primary, p.primaryDark, p.cream, p.blush, p.accent, p.ink].map(c => `<div style="flex:1;background:${c}"></div>`).join('')}</div>
    <div style="display:flex;gap:6px;margin-top:10px">${[p.primary, p.primaryDark, p.cream, p.blush, p.accent, p.ink].map(c => `<div style="flex:1;font:700 12px/1 Nunito;color:${p.muted};text-align:center">${c}</div>`).join('')}</div>
    <div style="display:flex;gap:16px;margin-top:30px">${thumb(path.join(TMP, `mini-${k}-cover.png`), 172)}${thumb(path.join(TMP, `mini-${k}-cta.png`), 172)}</div></div>`; };
  await S.longpage(o('02_Warna', 'Pilihan-Palet_A-B-C.png'), GW, sec('02', 'Pilih warna utama', 'Tiga arah warna, semuanya turunan dari logo. Template otomatis ikut warna yang dipilih. Rekomendasi: Opsi A.',
    `<div style="display:flex;gap:24px">${Object.keys(PALETTES).map(optCard).join('')}</div>`));

  // ===== 03 ELEMEN: ikon, pola, ornamen =====
  const iconNames = { bayi: 'Pijat bayi', anak: 'Kid massage', pijat: 'Pijat / terapi', newborn: 'Newborn care', laktasi: 'Laktasi', hamil: 'Pregnancy', nifas: 'Postpartum', mom: 'Mom treatment', renang: 'Baby swim', cukur: 'Cukur bayi', tindik: 'Tindik', rumah: 'Homecare', wa: 'WhatsApp', lokasi: 'Area', kalender: 'Jadwal', sertifikat: 'Bersertifikat', dokter: 'Ke dokter', sumber: 'Sumber', promo: 'Promo', hati: 'Testimoni', simpan: 'Simpan', bagikan: 'Bagikan', jam: 'Durasi', bintang: 'Rating' };
  for (const n of Object.keys(iconNames)) await S.element(o('03_Elemen', 'Ikon', `ikon-${n}.png`), icon(n, 240, C.primary, 1.7), { pad: 20, scale: 1 });
  await S.canvas(o('03_Elemen', 'Pola_1080x1350.png'), 1080, 1350, pattern(1080, 1350));
  await S.canvas(o('03_Elemen', 'Pola_1080x1920.png'), 1080, 1920, pattern(1080, 1920, { seed: 11 }));
  for (const [i, c] of [C.primary, C.blush, C.accentSoft, C.primarySoft].entries())
    await S.element(o('03_Elemen', 'Ornamen', `blob-${i + 1}.png`), `<div style="position:relative;width:400px;height:380px">${blob(0, 0, 400, 380, c, { k: i })}</div>`, { scale: 1 });
  await S.element(o('03_Elemen', 'Ornamen', 'sparkle.png'), `<div style="position:relative;width:200px;height:200px">${sparkle(0, 0, 200, C.primary)}</div>`, { scale: 1 });

  // ===== 05 HIGHLIGHT =====
  for (const [label, ic] of HIGHLIGHTS) await S.canvas(o('05_Highlight', `Highlight_${label.replace(/ /g, '-')}.png`), 1080, 1920, L.highlight({ ikon: ic }, true));

  // ===== 06 CONTOH TEMPLATE (2 ukuran) =====
  const T6 = (n, sz) => o('06_Contoh-Template', `${n}_${sz}.png`);
  for (const [n, d] of Object.entries(EX)) {
    if (n === 'story') { await S.canvas(T6('story-booking', 'Story_1080x1920'), 1080, 1920, L[d.layout](d, true)); continue; }
    await S.canvas(T6(n, 'IG-FB_1080x1350'), 1080, 1350, L[d.layout](d, false));
    if (!['cover2', 'cover3', 'reels2'].includes(n)) await S.canvas(T6(n, 'TikTok_1080x1920'), 1080, 1920, L[d.layout](d, true));
  }

  // ===== 04 GUIDELINE (halaman per bagian) =====
  const G = (n, html) => S.longpage(o('00_Brand-Guideline', n + '.png'), GW, html);
  // 1. cover + logo
  await G('01_Logo', `<div style="position:relative;height:1000px;background:${C.cream};overflow:hidden">
      ${blob(1000, -200, 820, 760, C.blush, { k: 0, rot: 12 })}${blob(-260, 620, 640, 600, C.accentSoft, { k: 1, op: .8 })}${blob(1300, 760, 200, 190, C.primarySoft, { k: 2 })}
      <div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:50px">${logoStack(130)}
      <div style="font:800 26px/1 Nunito;letter-spacing:.3em;color:${C.primaryDark}">BRAND GUIDELINE · 2026</div></div></div>`
    + sec('01', 'Logo', 'Logo lama tetap dipakai: ilustrasi tangan Bunda menggenggam tangan Si Kecil + tulisan “Bidan Rika”. Versi di sini digambar ulang sementara dari screenshot — nanti diganti file logo asli.', `
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:30px">
        ${card(`<div style="height:360px;display:flex;align-items:center;justify-content:center">${logoStack(70)}</div>${cap('Utama (bertumpuk) — cover, CTA, brand kit')}`)}
        ${card(`<div style="height:360px;display:flex;align-items:center;justify-content:center">${logoH(70)}</div>${cap('Horizontal — header template, banner')}`)}
        ${card(`<div style="height:360px;display:flex;align-items:center;justify-content:center;gap:50px">${logoRound(300)}<div style="width:140px;height:140px;border-radius:50%;overflow:hidden;box-shadow:0 0 0 3px ${C.sand}">${logoRound(140)}</div></div>${cap('Ikon bulat — foto profil IG/TikTok/WA')}`)}
        ${card(`<div style="height:360px;display:flex;align-items:center;justify-content:center;background:${C.primary};border-radius:24px">${logoH(64, 'putih')}</div>${cap('Versi putih — di atas terakota atau foto')}`)}
        ${card(`<div style="height:360px;position:relative;border-radius:24px;overflow:hidden">${B.photo('', { label: 'Foto / video' })}<div style="position:absolute;right:26px;bottom:24px;opacity:.75">${logoH(34, 'putih')}</div></div>${cap('Watermark — pojok bawah, opasitas 60%')}`)}
        ${card(`<div style="font:800 22px/1 Nunito;letter-spacing:.14em;color:${C.primary};margin-bottom:10px">ATURAN PAKAI</div>
          ${li('Beri ruang kosong minimal setinggi huruf “B” di sekeliling logo.')}${li('Ukuran terkecil: lebar 240 px (horizontal) atau 110 px (ikon bulat).')}${no('Jangan ubah warna di luar palet, beri bayangan, atau ditarik gepeng.')}${no('Jangan taruh logo warna di atas foto ramai — pakai versi putih.')}`)}
      </div>`));
  // 2. warna & font
  await G('02_Warna-Font', sec('02', 'Warna & Font', `Palet ${PAL_KEY} · ${C.nama}. Hangat seperti logo, cream supaya bersih, sage sebagai aksen yang menenangkan & terasa “medis-natural”.`, `
    <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:24px">${sw.map(([n, c]) => `<div style="background:${C.white};border-radius:30px;overflow:hidden"><div style="height:200px;background:${c};${c === C.cream ? `border-bottom:2px solid ${C.sand}` : ''}"></div><div style="padding:22px 24px"><div style="font:800 24px/1.2 Nunito;color:${C.ink}">${n}</div><div style="font:700 26px/1.4 Nunito;color:${C.muted};letter-spacing:.04em">${c}</div></div></div>`).join('')}</div>
    <div style="margin-top:44px">${card(`${h3('Cek kontras teks (WCAG)')}
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:16px 40px">${pairs.map(([n, f, b]) => { const r = contrast(f, b), g = grade(r); return `<div style="display:flex;align-items:center;gap:20px">
        <div style="flex:none;width:96px;height:64px;border-radius:16px;background:${b};color:${f};display:flex;align-items:center;justify-content:center;font:800 30px/1 Nunito;${b === C.cream ? `border:2px solid ${C.sand}` : ''}">Aa</div>
        <div style="flex:1;font:600 25px/1.3 Nunito;color:${C.ink}">${n}</div>
        <div style="font:800 25px/1 Nunito;color:${C.ink};width:90px;text-align:right">${r.toFixed(1)}:1</div>
        <div style="width:150px">${pill(g, { bg: g === 'Gagal' ? '#F6D5D0' : g === 'AA besar' ? C.blush : C.accentSoft, fg: g === 'Gagal' ? '#A33A2A' : g === 'AA besar' ? C.primaryDark : C.accentDark, fs: 17 })}</div></div>`; }).join('')}</div>
      <p style="font:400 24px/1.5 Nunito;color:${C.muted};margin-top:26px">Teks isi & teks kecil: pakai <b>Cokelat Tua</b> atau <b>Terakota Tua</b>. Terakota biasa hanya untuk judul besar (≥ 48 px), ikon, dan aksen. Teks putih di tombol → latar Terakota Tua.</p>`)}</div>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:30px;margin-top:44px">
      ${card(`<div style="font:800 20px/1 Nunito;letter-spacing:.16em;color:${C.primary}">JUDUL & WORDMARK</div>
        <div class="q" style="font-weight:700;font-size:120px;line-height:1.1;color:${C.ink};margin-top:16px">Quicksand</div>
        <div class="q" style="font-weight:700;font-size:44px;line-height:1.25;color:${C.ink};margin-top:10px">Si Kecil sudah <span class="hl">cukup ASI</span> belum ya, Bun?</div>
        <p style="font:400 24px/1.5 Nunito;color:${C.muted};margin-top:20px">Bold 700 untuk judul, SemiBold 600 untuk sub-judul. Bentuknya bulat & ramah — sama dengan tulisan di logo. Google Fonts, lisensi OFL.</p>`)}
      ${card(`<div style="font:800 20px/1 Nunito;letter-spacing:.16em;color:${C.primary}">TEKS ISI</div>
        <div style="font:800 120px/1.1 Nunito;color:${C.ink};margin-top:16px">Nunito</div>
        <p style="font:400 32px/1.5 Nunito;color:${C.ink};margin-top:10px">Bunda bisa memantau tandanya sendiri di rumah: <b style="font-weight:800">menyusu 8–12 kali</b> sehari dan popok basah minimal 6 kali.</p>
        <p style="font:400 24px/1.5 Nunito;color:${C.muted};margin-top:20px">Regular 400 untuk paragraf, ExtraBold 800 untuk label & tombol. Ukuran minimum di post: 26 px.</p>`)}</div>
    <div style="margin-top:30px">${card(`<div style="display:flex;gap:60px;align-items:center">
      ${[['Judul', 'q', 700, 84], ['Sub-judul', 'q', 600, 48], ['Isi', '', 400, 34], ['Label', '', 800, 22]].map(([n, cl, w, s]) => `<div><div class="${cl}" style="font-weight:${w};font-size:${s}px;line-height:1.1;color:${C.ink};${n === 'Label' ? 'letter-spacing:.14em;text-transform:uppercase;' : ''}${cl ? '' : 'font-family:Nunito;'}">${n === 'Label' ? 'Edukasi' : 'Bunda'}</div>${cap(`${n} · ${cl ? 'Quicksand' : 'Nunito'} ${w} · ${s}px`)}</div>`).join('')}</div>
      <p style="font:400 24px/1.5 Nunito;color:${C.muted};margin-top:26px">Font script/tulisan tangan tidak dipakai lagi supaya mudah dibaca. Di Canva, Quicksand & Nunito sudah tersedia.</p>`)}</div>`));
  // 3. elemen & foto
  await G('03_Elemen-Foto', sec('03', 'Elemen Grafis & Foto', 'Bentuk organik dari blob di logo, ikon garis tipis yang membulat, dan foto dokumentasi asli yang terang.', `
    ${card(`${h3('Ikon layanan')}<div style="display:grid;grid-template-columns:repeat(8,1fr);gap:28px 16px">${Object.entries(iconNames).map(([n, t]) => `<div style="display:flex;flex-direction:column;align-items:center;gap:12px"><div style="width:110px;height:110px;border-radius:50%;background:${C.blush};display:flex;align-items:center;justify-content:center">${icon(n, 60, C.primary, 1.7)}</div><div style="font:700 19px/1.2 Nunito;color:${C.muted};text-align:center">${t}</div></div>`).join('')}</div>`)}
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:30px;margin-top:30px">
      ${card(`${h3('Ornamen & pola')}<div style="position:relative;height:330px;border-radius:24px;overflow:hidden">${pattern(700, 330, { seed: 9, dense: 1.6 })}</div>
        <div style="position:relative;height:150px;margin-top:24px">${blob(0, 10, 140, 130, C.primary, { k: 0 })}${blob(170, 10, 140, 130, C.blush, { k: 1 })}${blob(340, 10, 140, 130, C.accentSoft, { k: 2 })}${blob(510, 10, 140, 130, C.primarySoft, { k: 0, rot: 90 })}</div>
        <p style="font:400 24px/1.5 Nunito;color:${C.muted}">Blob ditaruh di sudut, sebagian keluar bidang. Maksimal 3 blob per desain. Bingkai foto: lengkung (arch), sudut bulat, atau blob.</p>`)}
      ${card(`${h3('Bingkai foto')}<div style="display:flex;gap:24px;height:330px">${['arch', 'round', 'blob'].map(s => `<div style="flex:1;position:relative;border-radius:${B.SHAPES[s]};overflow:hidden">${B.photo('', { label: s })}</div>`).join('')}</div>
        <div style="margin-top:24px">${li('Pakai <b>dokumentasi asli</b> Bidan Rika: tangan bidan saat memijat, Si Kecil tenang, suasana rumah klien.')}${li('Cahaya terang alami (dekat jendela), tone hangat, latar rapi. Minimal 720p.')}${li('Wajah bayi/klien hanya dari file yang dikirim & sudah ada izin orang tua.')}${no('Tanpa foto stok, watermark, atau gambar AI. Hindari filter berat & warna neon.')}</div>`)}</div>`));
  // 4. template
  const T = n => o('06_Contoh-Template', n);
  await G('04_Template', sec('04', 'Template', 'Semua template dirender otomatis dari config JSON dalam dua ukuran: IG/FB 1080×1350 dan TikTok/Story 1080×1920.', `
    <div style="display:grid;grid-template-columns:repeat(5,1fr);gap:22px">${[['cover', 'Edukasi · cover'], ['isi', 'Edukasi · isi'], ['sumber', 'Edukasi · sumber'], ['cta', 'Edukasi · CTA'], ['testi', 'Testimoni']].map(([n, t]) => `<div>${thumb(T(`${n}_IG-FB_1080x1350.png`), 248)}${cap(t)}</div>`).join('')}</div>
    <div style="display:grid;grid-template-columns:repeat(5,1fr);gap:22px;margin-top:44px">${[['promo', 'Promo / diskon'], ['layanan', 'Layanan & harga'], ['reels', 'Cover Reels']].map(([n, t]) => `<div>${thumb(T(`${n}_IG-FB_1080x1350.png`), 248)}${cap(t)}</div>`).join('')}
      ${[['story-booking_Story', 'Story booking'], ['isi_TikTok', 'Versi 1920 (TikTok)']].map(([n, t]) => `<div>${thumb(T(`${n}_1080x1920.png`), 248)}${cap(t)}</div>`).join('')}</div>
    <div style="margin-top:44px">${card(`${h3('Cover highlight')}<div style="display:flex;gap:40px">${HIGHLIGHTS.map(([l]) => `<div style="display:flex;flex-direction:column;align-items:center;gap:14px"><div style="width:170px;height:170px;border-radius:50%;overflow:hidden;box-shadow:0 0 0 5px ${C.white},0 0 0 7px ${C.sand}"><img src="${imgData(o('05_Highlight', `Highlight_${l.replace(/ /g, '-')}.png`))}" style="width:170px;height:302px;object-fit:cover;margin-top:-66px"></div><div style="font:600 24px/1 Nunito;color:${C.ink}">${l}</div></div>`).join('')}</div>`)}</div>`));
  // 5. grid feed
  const grid = ['cover', 'testi', 'reels', 'promo', 'cover2', 'cta', 'reels2', 'layanan', 'cover3'];
  await G('05_Grid-Feed', sec('05', 'Simulasi Grid Feed', 'Pola selang-seling: edukasi (cream) · testimoni (blush) · reels (foto) · promo/CTA (terakota). Warna & font sama di semua post, jadi feed terlihat satu keluarga.', `
    <div style="display:flex;gap:60px;align-items:flex-start">
      <div style="flex:none;width:860px;background:${C.white};border-radius:40px;padding:34px 0 0;box-shadow:0 20px 60px rgba(59,42,37,.10);overflow:hidden">
        <div style="display:flex;align-items:center;gap:30px;padding:0 34px 26px"><div style="width:150px;height:150px;border-radius:50%;overflow:hidden;box-shadow:0 0 0 3px ${C.sand}">${logoRound(150)}</div>
          <div><div style="font:800 30px/1.2 Nunito;color:${C.ink}">momandbabycarebidanrika</div><div style="font:600 22px/1.45 Nunito;color:${C.muted};margin-top:6px">Professional Mom &amp; Baby Care<br>Baby / Kid Spa · Newborn Care · Laktasi<br>Homecare · Cileungsi–Cibubur dsk</div></div></div>
        <div style="display:flex;gap:22px;padding:0 34px 24px">${HIGHLIGHTS.map(([l]) => `<div style="display:flex;flex-direction:column;align-items:center;gap:8px"><div style="width:110px;height:110px;border-radius:50%;overflow:hidden;box-shadow:0 0 0 3px ${C.white},0 0 0 5px ${C.sand}"><img src="${imgData(o('05_Highlight', `Highlight_${l.replace(/ /g, '-')}.png`))}" style="width:110px;height:196px;object-fit:cover;margin-top:-43px"></div><div style="font:600 17px/1 Nunito;color:${C.ink}">${l}</div></div>`).join('')}</div>
        <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:3px">${grid.map(n => `<div style="aspect-ratio:3/4;overflow:hidden"><img src="${imgData(T(`${n}_IG-FB_1080x1350.png`))}" style="width:100%;height:100%;object-fit:cover"></div>`).join('')}</div></div>
      <div style="flex:1">${card(`${h3('Ritme posting')}${li('<b>Edukasi</b> 2–3× seminggu (carousel, ada sumber).')}${li('<b>Reels</b> dokumentasi treatment 1–2× seminggu, video asli.')}${li('<b>Testimoni</b> 1× seminggu, nama klien disamarkan.')}${li('<b>Promo / layanan</b> secukupnya, jangan berturut-turut.')}`)}
        <div style="margin-top:30px">${card(`${h3('Catatan grid')}${li('Profil IG memotong post jadi 3:4. Taruh judul di tengah — template sudah aman.')}${li('Selang-seling latar terang (cream) dan gelap (terakota/foto) supaya tidak monoton.')}${no('Jangan pakai template Canva lain yang beda font/warna.')}`)}</div></div></div>`));
  // 6. suara brand
  await G('06_Suara-Brand', sec('06', 'Suara Brand', 'Seperti bidan berpengalaman yang dekat: hangat, lembut, menenangkan — tidak menggurui, tidak lebay, tidak terdengar seperti iklan.', `
    <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:30px">
      ${card(`${h3('Sapaan')}${li('<b>Bunda / Bun</b> untuk ibu')}${li('<b>Ayah</b> untuk bapak')}${li('<b>Si Kecil</b> untuk bayi/anak')}${li('Bidan Rika menyebut diri: <b>“Bidan Rika”</b> atau <b>“kami”</b>')}${no('“Moms”, “Mommy”, “kamu”, “adek” di teks resmi')}`)}
      ${card(`${h3('Gaya bahasa')}${li('Kalimat pendek, satu ide per kalimat.')}${li('Emoji secukupnya: 🤍 💛 🌿 🙏 (maks 3–4 per caption).')}${li('Kata aman: <b>membantu, dapat mendukung, bisa</b>.')}${no('Janji hasil: “pasti deras”, “menyembuhkan”, “dijamin”.')}`)}
      ${card(`${h3('Wajib di konten')}${li('<b>Hook</b> di kalimat pertama.')}${li('<b>CTA</b> di akhir: booking WA atau simpan/bagikan.')}${li('Edukasi: <b>min. 2 sumber</b> (Kemenkes, IDAI, WHO/UNICEF, jurnal).')}${li('Kondisi serius: sebut <b>kapan harus ke dokter/faskes</b>.')}`)}</div>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:30px;margin-top:30px">
      ${card(`${h3('Contoh hook')}${['“Si Kecil sudah cukup ASI belum ya, Bun?”', '“Bun, payudara terasa penuh dan nyeri setelah melahirkan?”', '“Kapan bayi boleh mulai dipijat? Ini jawabannya.”', '“Perut Si Kecil kembung dan rewel tiap sore?”', '“Mitos atau fakta: cukur gundul bikin rambut lebih tebal?”'].map(t => `<div class="q" style="font-weight:600;font-size:30px;line-height:1.35;color:${C.ink};padding:14px 0;border-bottom:2px dashed ${C.sand}">${t}</div>`).join('')}`)}
      ${card(`${h3('Contoh CTA')}${['“Simpan dulu, biar nggak lupa ya, Bun 🤍”', '“Bagikan ke Ayah, biar sama-sama paham.”', '“Mau Bidan Rika datang ke rumah? Chat WhatsApp di bio, ya.”', '“Jadwal minggu ini masih ada. Booking via WA sekarang.”', '“Ada pertanyaan? Tulis di kolom komentar, nanti Bidan Rika jawab.”'].map(t => `<div class="q" style="font-weight:600;font-size:30px;line-height:1.35;color:${C.ink};padding:14px 0;border-bottom:2px dashed ${C.sand}">${t}</div>`).join('')}`)}</div>
    <div style="margin-top:30px">${card(`${h3('Contoh caption edukasi')}<div style="font:400 27px/1.6 Nunito;color:${C.ink};white-space:pre-line;background:${C.cream};border-radius:24px;padding:34px 40px">Bun, gimana cara tahu Si Kecil sudah cukup ASI? 🤍

Banyak Bunda khawatir ASI-nya kurang. Padahal, tandanya bisa dipantau sendiri di rumah:
• Menyusu 8–12 kali dalam 24 jam
• Mulai hari ke-5, popok basah minimal 6 kali sehari
• Berat lahir biasanya kembali dalam ±2 minggu

Kalau pipis Si Kecil kurang dari 6 kali sehari setelah hari ke-5, atau ia sangat lemas dan susah dibangunkan, segera periksakan ke dokter/faskes terdekat ya.

Simpan dulu postingan ini dan bagikan ke Ayah 💛

Sumber: IDAI; WHO; Kemenkes RI (Buku KIA 2023)
📍 Homecare Cileungsi · Cibubur · Depok · Bekasi & sekitarnya
💬 Booking via WhatsApp (link di bio)
#pijatlaktasi #asieksklusif #bidanhomecare #pijatbayicibubur</div>`)}</div>`));

  fs.rmSync(TMP, { recursive: true, force: true });
  await S.close();
  console.log('Selesai →', path.relative(process.cwd(), OUT));
})().catch(e => { console.error(e); process.exit(1); });
