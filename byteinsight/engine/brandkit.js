// Byte Insight — generator brand kit lengkap. node engine/brandkit.js [folderHasil]
// Hasil: 01_Logo, 02_Template_IG-FB, 03_Template_TikTok-Story, 04_Reels, 05_Highlight, 06_Guideline
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const B = require('./brand.js'), { C, HANDLE, S, mark, word, lockup, stacked, watermark, ab, pill, doc, img64 } = B;
const { L } = require('./templates.js'), { OV } = require('./reel.js'), { render } = require('./post.js');
const OUT = path.resolve(process.argv[2] || 'hasil/brand-kit');
const ROOT = path.join(__dirname, '..');
const sub = d => { const p = path.join(OUT, d); fs.mkdirSync(p, { recursive: true }); return p; };
const SAMPLE = path.join(ROOT, 'bahan', 'contoh-frame.jpg'); // frame video milik sendiri (opsional) buat contoh Reels
const hasSample = fs.existsSync(SAMPLE);

// ---------- ikon highlight (garis, 24x24) ----------
const IC = {
  'Byte-Brief': '<rect x="3" y="4" width="18" height="16"/><path d="M7 9h10M7 13h10M7 17h6"/>',
  'AI': '<path d="M12 3l2.2 6.8L21 12l-6.8 2.2L12 21l-2.2-6.8L3 12l6.8-2.2z"/>',
  'Tools': '<rect x="3" y="3" width="7.5" height="7.5"/><rect x="13.5" y="3" width="7.5" height="7.5"/><rect x="3" y="13.5" width="7.5" height="7.5"/><rect x="13.5" y="13.5" width="7.5" height="7.5"/>',
  'Tips': '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/>',
  'Gadget': '<rect x="6.5" y="2.5" width="11" height="19" rx="1.5"/><path d="M10.5 18.5h3"/>',
  'Aman-Digital': '<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
  'Coba-Langsung': '<path d="M7 4.5v15l12.5-7.5z"/>',
  'Tanya': '<path d="M4 4h16v12H10l-6 4z"/><path d="M9.8 8.6a2.3 2.3 0 1 1 3 2.2c-.6.2-.8.6-.8 1.2M12 14.2v.1"/>',
};
const icon = (k, s, col) => `<svg width="${s}" height="${s}" viewBox="0 0 24 24" fill="none" stroke="${col}" stroke-width="1.9" stroke-linejoin="round" stroke-linecap="square">${IC[k]}</svg>`;

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const br = await chromium.launch();
  const page = async (dsf = 1) => br.newPage({ deviceScaleFactor: dsf });
  // render elemen (#art > first child) jadi PNG transparan / berlatar
  const p4 = await page(4);
  async function el(file, html, bg) {
    await p4.setViewportSize({ width: 2000, height: 1200 });
    await p4.setContent(doc(2000, 1200, `<div id="x" style="position:absolute;left:0;top:0;display:inline-block;padding:${bg ? '60px 70px' : '10px'};${bg ? 'background:' + bg : ''}">${html}</div>`));
    await p4.evaluate(() => document.fonts.ready);
    await p4.locator('#x').screenshot({ path: file, omitBackground: !bg });
  }
  const p1 = await page(1);
  async function full(file, w, h, body, tr = false) {
    await p1.setViewportSize({ width: w, height: h }); await p1.setContent(doc(w, h, body));
    await p1.evaluate(() => document.fonts.ready); await p1.screenshot({ path: file, omitBackground: tr });
  }

  // ===== 01 LOGO =====
  const LG = sub('01_Logo'), cut = path.join(LG, 'Cutout_PNG'), lat = path.join(LG, 'Latar_PNG'); fs.mkdirSync(cut, { recursive: true }); fs.mkdirSync(lat, { recursive: true });
  const V = [['Primary_latar-terang', S.primary, C.paper], ['Reverse_latar-gelap', S.reverse, C.ink], ['OnBlue_latar-biru', S.white, C.blue], ['Putih_satu-warna', S.white, '#3A3A3E'], ['Hitam_satu-warna', S.black, '#FFFFFF']];
  for (const [n, sc, bg] of V) {
    await el(path.join(cut, `BI_Logo-Utama_${n}.png`), stacked(60, sc));
    await el(path.join(lat, `BI_Logo-Utama_${n}.png`), stacked(60, sc), bg);
    await el(path.join(cut, `BI_Logo-Horizontal_${n}.png`), lockup(60, sc));
    await el(path.join(lat, `BI_Logo-Horizontal_${n}.png`), lockup(60, sc), bg);
    await el(path.join(cut, `BI_Ikon_${n}.png`), mark(160, sc));
  }
  fs.writeFileSync(path.join(LG, 'BI_Ikon_Primary.svg'), mark(512, S.primary).replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" '));
  fs.writeFileSync(path.join(LG, 'BI_Ikon_Reverse.svg'), mark(512, S.reverse).replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" '));
  // foto profil 1080x1080 (aman dipotong lingkaran)
  const pp = (bg, sc) => `<div style="position:absolute;inset:0;background:${bg};display:flex;align-items:center;justify-content:center">${mark(640, { ...sc, round: 0 })}</div>`;
  await full(path.join(LG, 'BI_FotoProfil_Ink_1080.png'), 1080, 1080, pp(C.ink, { tile: C.ink, b: C.paper, px: C.blue }));
  await full(path.join(LG, 'BI_FotoProfil_Biru_1080.png'), 1080, 1080, pp(C.blue, { tile: C.blue, b: '#fff', px: C.ink }));
  await full(path.join(LG, 'BI_FotoProfil_Paper_1080.png'), 1080, 1080, pp(C.paper, { tile: C.paper, b: C.ink, px: C.blue }));
  // watermark Reels (transparan, dipakai di pojok/tengah atas video)
  await el(path.join(LG, 'BI_Watermark-Reels_Putih.png'), watermark(26));
  await el(path.join(LG, 'BI_Watermark-Reels_Handle.png'), watermark(26, true));

  // ===== 02/03 TEMPLATE =====
  const tdir = path.join(OUT, '_tmp_tpl');
  await render(require(path.join(ROOT, 'konten/contoh/semua-template.js')), tdir);
  const TF = sub('02_Template_IG-FB_1080x1350'), TT = sub('03_Template_TikTok-Story_1080x1920');
  for (const f of fs.readdirSync(tdir)) {
    if (f.startsWith('IG-FB_')) fs.renameSync(path.join(tdir, f), path.join(TF, f));
    else if (f.startsWith('TikTok_')) fs.renameSync(path.join(tdir, f), path.join(TT, f));
  }

  // ===== 04 REELS =====
  const RL = sub('04_Reels');
  const frameBg = hasSample ? `<div style="position:absolute;inset:0;background:url(${img64(SAMPLE)}) center 30%/cover"></div>`
    : `<div style="position:absolute;inset:0;background:repeating-linear-gradient(135deg,#2a2a2e 0 18px,#232327 18px 36px)"></div><div class="mono" style="position:absolute;left:0;right:0;top:880px;text-align:center;font-size:26px;color:#77777c">FRAME VIDEO ASLI</div>`;
  const rc = { img: hasSample ? SAMPLE : 'slot', pos: 'center 30%', series: 'Coba Langsung', headline: 'Fitur baru ini <span class="hl">beneran</span> kepake?', dek: 'Gue tes seharian, ini hasilnya.' };
  await full(path.join(RL, 'Reels_COVER_foto.png'), 1080, 1920, L.reelcover(1080, 1920, rc));
  await full(path.join(RL, 'Reels_COVER_teks.png'), 1080, 1920, L.reelcover(1080, 1920, { series: 'Byte Brief', headline: 'Judul cover Reels <span class="hl">tanpa foto</span>', dek: 'Buat Reels screen recording.' }));
  const ovs = [
    ['Overlay_Bubble-Hook.png', OV.top({ credit: 'Video: sumber' }) + OV.bubble({ kick: 'Coba Langsung', text: 'Fitur ini <span class="hl">beneran</span> berguna, atau cuma gimmick?', top: 1000, tail: 'up', tailX: 420 })],
    ['Overlay_Kotak-Caption.png', OV.simple({ credit: 'Video: sumber' }) + OV.box({ kick: 'Byte Brief', text: 'Kotak caption sepanjang video, bisa buat nutup teks bawaan.', minW: 800, top: 1080, credit: 'Video: sumber' })],
    ['Overlay_End-Card.png', OV.end({})],
  ];
  for (const [f, h] of ovs) await full(path.join(RL, f), 1080, 1920, (f.includes('End') ? '' : frameBg) + h);
  await full(path.join(RL, 'Bubble-Hook_transparan.png'), 1080, 1920, OV.bubble({ kick: 'Coba Langsung', text: 'Fitur ini <span class="hl">beneran</span> berguna, atau cuma gimmick?', top: 1000, tail: 'up', tailX: 420 }), true);
  await full(path.join(RL, 'Kotak-Caption_transparan.png'), 1080, 1920, OV.box({ kick: 'Byte Brief', text: 'Kotak caption sepanjang video.', minW: 800, top: 1080 }), true);

  // ===== 05 HIGHLIGHT =====
  const HL = sub('05_Highlight');
  for (const k of Object.keys(IC)) {
    await full(path.join(HL, `Highlight_${k}.png`), 1080, 1920, `<div style="position:absolute;inset:0;background:${C.ink}"></div>
      <div style="position:absolute;left:240px;top:660px;width:600px;height:600px;display:flex;align-items:center;justify-content:center">${icon(k, 300, C.paper)}</div>
      <div style="position:absolute;left:640px;top:760px;width:46px;height:46px;background:${C.blue}"></div>`);
  }

  // ===== 06 GUIDELINE =====
  const GL = sub('06_Guideline');
  const toUrl = f => img64(f);
  const tf = f => toUrl(path.join(TF, f)), tt = f => toUrl(path.join(TT, f));
  const page_ = (n, title, body) => `<div style="position:absolute;inset:0;background:${C.paper}"></div>
    <div style="position:absolute;left:90px;right:90px;top:70px;display:flex;justify-content:space-between;align-items:center">${lockup(30)}<span class="mono" style="font-size:20px;color:${C.grey}">Brand Guideline · ${String(n).padStart(2, '0')}</span></div>
    <div style="position:absolute;left:90px;right:90px;top:140px;height:6px;background:${C.ink}"></div>
    <div style="position:absolute;left:90px;right:90px;top:190px"><h1 class="h" style="font-size:84px;color:${C.ink}">${title}</h1></div>
    <div style="position:absolute;left:90px;right:90px;top:330px;bottom:90px">${body}</div>`;
  const W = 1600, Hh = 2000;
  const txt = (t, s = 26, col = C.ink, w = 400) => `<p style="font:${w} ${s}px/1.5 Plex;color:${col}">${t}</p>`;
  const lab = t => `<div class="mono" style="font-size:18px;color:${C.signal};margin-bottom:12px">${t}</div>`;

  // 1. Logo
  await full(path.join(GL, 'Guideline_01_Logo.png'), W, 1700, page_(1, 'Logo', `
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:30px">
      <div style="background:#fff;height:520px;display:flex;align-items:center;justify-content:center">${stacked(64)}</div>
      <div style="background:${C.ink};height:520px;display:flex;align-items:center;justify-content:center">${stacked(64, S.reverse)}</div>
      <div style="background:${C.blue};height:200px;display:flex;align-items:center;justify-content:center">${lockup(48, S.white)}</div>
      <div style="background:${C.stone};height:200px;display:flex;align-items:center;justify-content:center">${lockup(48, S.black)}</div></div>
    <div style="display:grid;grid-template-columns:1.1fr 1fr;gap:50px;margin-top:50px">
      <div>${lab('Konsep')}${txt('Huruf <b>b</b> geometris di dalam tile, plus satu <b>piksel biru</b> di kanan atas: satu byte informasi yang bikin lo "ngeh". Wordmark huruf kecil biar kerasa santai tapi tegas, kayak redaksi media digital.')}
        <div style="margin-top:30px">${lab('Aturan')}${txt('• Jarak aman di sekeliling logo minimal setinggi piksel biru.<br>• Ukuran minimal: ikon 48 px, horizontal 200 px lebar.<br>• Jangan ubah warna piksel selain biru, putih, atau hitam.<br>• Jangan diberi efek gradien, glow, atau bayangan berat (kecuali watermark Reels).<br>• Di atas foto, pakai versi Reverse atau watermark putih.')}</div></div>
      <div style="display:flex;flex-direction:column;gap:30px">
        <div style="display:flex;gap:30px;align-items:flex-end">${mark(200)}<div style="width:200px;height:200px;border-radius:50%;overflow:hidden;background:${C.ink};display:flex;align-items:center;justify-content:center">${mark(130, { ...S.primary, round: 0 })}</div><div>${lab('Foto profil')}${txt('Ikon di lingkaran, latar ink.', 22, C.grey)}</div></div>
        <div style="background:#444 linear-gradient(135deg,#555,#2b2b2e);padding:40px;display:flex;gap:40px;align-items:center">${watermark(26)}${watermark(22, true)}</div>${txt('Watermark Reels: putih, kecil, bayangan halus.', 22, C.grey)}</div></div>`));

  // 2. Warna & font
  const sw = [['Paper', C.paper, 'Latar utama terang', '#0E0E10'], ['Ink', C.ink, 'Teks & latar gelap', '#fff'], ['Electric', C.blue, 'Aksen utama, highlight', '#fff'], ['Signal', C.signal, 'Breaking / label BARU', '#fff'], ['Stone', C.stone, 'Panel di latar terang', '#0E0E10'], ['Grey', C.grey, 'Teks sekunder', '#fff']];
  await full(path.join(GL, 'Guideline_02_Warna-Font.png'), W, 1330, page_(2, 'Warna &amp; Font', `
    <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:24px">${sw.map(([n, h, d, f]) => `<div style="background:${h};height:220px;padding:26px;display:flex;flex-direction:column;justify-content:space-between;border:1px solid #0001"><span class="h" style="font-size:40px;color:${f}">${n}</span><div style="font:500 20px/1.4 'Plex Mono';color:${f}">${h}<br><span style="font-family:Plex;opacity:.8">${d}</span></div></div>`).join('')}</div>
    <div style="margin-top:24px;display:flex;height:40px">${[[C.paper, 50], [C.ink, 30], [C.blue, 12], [C.signal, 4], [C.stone, 4]].map(([c, w]) => `<div style="flex:${w};background:${c};border:1px solid #0001"></div>`).join('')}</div>
    ${txt('Proporsi: Paper 50% · Ink 30% · Electric 12% · Signal ≤ 4% (cuma buat yang mendesak) · Stone 4%.', 22, C.grey)}
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:50px;margin-top:60px">
      <div>${lab('Judul — Bricolage Grotesque ExtraBold')}<div class="h" style="font-size:110px;color:${C.ink}">Aa Bb 26</div><div class="h" style="font-size:44px;color:${C.ink};margin-top:16px">Judul tegas, rapat,<br><span class="hl">kata kunci di-highlight.</span></div></div>
      <div>${lab('Isi — IBM Plex Sans')}<div style="font:400 30px/1.5 Plex;color:${C.ink}">Teks isi enak dibaca di layar HP. Pakai <b>tebal</b> buat poin penting, jangan semua kalimat.</div>
        <div style="margin-top:34px">${lab('Label — IBM Plex Mono')}<div class="mono" style="font-size:24px;color:${C.ink}">SUMBER · 02 / 06 · BARU</div></div>
        <div style="margin-top:34px">${txt('Semua font berlisensi SIL Open Font License (OFL), aman buat komersial. File ada di <b>byteinsight/fonts/</b>.', 22, C.grey)}</div></div></div>`));

  // 3. Template overview
  const tfs = fs.readdirSync(TF).filter(f => f.endsWith('.png')).sort();
  await full(path.join(GL, 'Guideline_03_Template.png'), W, 1640, page_(3, 'Template', `
    <div style="display:grid;grid-template-columns:repeat(5,1fr);gap:20px">${tfs.map(f => `<div><img src="${tf(f)}" style="width:100%;display:block;box-shadow:0 4px 18px #0002"><div class="mono" style="font-size:15px;color:${C.grey};margin-top:8px">${f.replace('IG-FB_', '').replace('.png', '').replace(/^\d\d_/, '')}</div></div>`).join('')}</div>
    <div style="display:grid;grid-template-columns:repeat(5,1fr);gap:20px;margin-top:40px">${['01_Cover-terang', '05_Berita-singkat', '07_Tips'].map(f => `<img src="${tt('TikTok_' + f + '.png')}" style="width:100%;display:block;box-shadow:0 4px 18px #0002">`).join('')}<img src="${img64(path.join(RL, 'Reels_COVER_foto.png'))}" style="width:100%;display:block"><div>${lab('Zona aman')}${txt('Feed 1080×1350: margin 72 px.<br>TikTok/Story 1080×1920: atas 210, bawah 380, kanan 140 (tombol TikTok).<br>Cover Reels: teks di tengah 1080×1440 biar aman di grid 3:4.', 20, C.grey)}</div></div>`));

  // 4. Feed 9 grid
  const gdir = path.join(OUT, '_tmp_grid');
  const grid = [
    { layout: 'cover', series: 'Byte Brief', date: '', headline: 'Berita tech hari ini, <span class="hl">dalam 1 menit.</span>', swipe: false },
    { layout: 'reelcover', img: hasSample ? SAMPLE : 'slot', pos: 'center 30%', series: 'Coba Langsung', headline: 'Tes langsung, <span class="hl">tanpa gimmick</span>' },
    { layout: 'cover', theme: 'ink', series: 'Kenapa Penting?', headline: 'Kenapa update ini <span class="hl">ngaruh</span> ke HP lo?' },
    { layout: 'cover', theme: 'blue', series: 'Tools Minggu Ini', headline: '3 tools AI buat kerja yang <span class="hl">gratis.</span>' },
    { layout: 'cover', series: 'Cek Fakta Tekno', headline: 'Mode gelap <span class="hl">nggak selalu</span> hemat baterai.' },
    { layout: 'reelcover', series: 'Byte Brief', headline: 'Rilis baru, <span class="hl">ini bedanya</span>' },
    { layout: 'cover', theme: 'signal', series: 'Breaking', headline: 'Judul breaking news di sini.' },
    { layout: 'cover', theme: 'ink', img: 'slot', imgMode: 'top', series: 'Adu Spek', headline: 'Produk A vs Produk B: <span class="hl">pilih mana?</span>' },
    { layout: 'cover', series: 'Aman Digital', headline: 'Cek dulu, password lo <span class="hl">pernah bocor?</span>' },
  ].map((s, i) => ({ ...s, file: 'g' + i, swipe: false }));
  await render({ noCTA: true, sizes: ['feed'], slides: grid }, gdir);
  const gimg = grid.map((s, i) => img64(path.join(gdir, `${s.layout === 'reelcover' ? 'Reels' : 'IG-FB'}_g${i}.png`)));
  await full(path.join(GL, 'Guideline_04_Feed-9-Grid.png'), W, 1720, page_(4, 'Simulasi Feed', `
    <div style="display:grid;grid-template-columns:720px 1fr;gap:60px">
      <div style="background:#fff;padding:30px 0 0;box-shadow:0 10px 40px #0002">
        <div style="display:flex;align-items:center;gap:30px;padding:0 30px 26px">${`<div style="width:130px;height:130px;border-radius:50%;overflow:hidden;background:${C.ink};display:flex;align-items:center;justify-content:center">${mark(84, { ...S.primary, round: 0 })}</div>`}
          <div><div style="font:700 28px Plex">ai.byteinsight</div><div style="font:600 22px Plex;margin-top:6px">Byte Insight | Media Teknologi &amp; AI</div><div style="font:400 20px/1.4 Plex;color:#555;margin-top:4px">Berita tech &amp; AI · Ulasan tools · Tips yang langsung kepake</div></div></div>
        <div style="display:flex;gap:26px;padding:0 30px 24px">${['Byte-Brief', 'AI', 'Tools', 'Tips', 'Aman-Digital'].map(k => `<div style="text-align:center"><div style="width:96px;height:96px;border-radius:50%;background:${C.ink};display:flex;align-items:center;justify-content:center;outline:2px solid #ddd;outline-offset:3px;position:relative">${icon(k, 46, C.paper)}<i style="position:absolute;left:58px;top:24px;width:9px;height:9px;background:${C.blue}"></i></div><div style="font:400 15px Plex;margin-top:8px">${k.replace('-', ' ')}</div></div>`).join('')}</div>
        <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:3px">${gimg.map((g, i) => `<div style="aspect-ratio:3/4;background:url(${g}) center/${grid[i].layout === 'reelcover' ? 'cover' : '106.7% auto'} no-repeat"></div>`).join('')}</div></div>
      <div>${lab('Ritme feed')}${txt('Selang-seling latar <b>Paper</b>, <b>Ink</b>, dan <b>Electric</b> biar grid nggak monoton. Cover Reels pakai frame video asli. <b>Signal</b> (oranye) cuma buat breaking, maksimal 1 dari 9.')}
        <div style="margin-top:36px">${lab('Series tetap')}${[['Byte Brief', 'Berita tech & AI singkat, harian'], ['Kenapa Penting?', 'Explainer: dampaknya ke kita'], ['Tools Minggu Ini', 'Ulasan tools & aplikasi'], ['Coba Langsung', 'Reels demo / screen recording'], ['Adu Spek', 'Perbandingan produk & harga resmi'], ['Cek Fakta Tekno', 'Mitos vs fakta teknologi'], ['Aman Digital', 'Tips keamanan akun & data']].map(([a, b]) => `<div style="display:flex;gap:16px;padding:12px 0;border-bottom:2px solid ${C.stone}">${pill(a, 17, C.ink, '#fff', C.signal)}<span style="font:400 21px/1.4 Plex;color:${C.grey}">${b}</span></div>`).join('')}</div>
        <div style="margin-top:36px">${lab('Grid IG 3:4')}${txt('Feed 4:5 dipotong kiri-kanan di grid. Taruh judul agak ke tengah, jangan mepet pinggir.', 22, C.grey)}</div></div></div>`));

  // 5. Suara brand
  const col = (t, items) => `<div>${lab(t)}${items.map(x => `<div style="font:400 24px/1.45 Plex;color:${C.ink};padding:14px 0;border-bottom:2px solid ${C.stone}">${x}</div>`).join('')}</div>`;
  await full(path.join(GL, 'Guideline_05_Suara-Brand.png'), W, 1780, page_(5, 'Suara Brand', `
    <div style="background:${C.ink};color:#fff;padding:40px 44px"><div class="mono" style="font-size:18px;color:${C.signal};margin-bottom:12px">Posisi</div>
      <div class="h" style="font-size:46px;line-height:1.15;color:#fff">Media teknologi &amp; AI yang ngejelasin <span class="hl">kenapa itu penting</span> buat lo, bukan cuma ikut-ikutan rame.</div></div>
    <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:24px;margin-top:34px">${[['Kayak teman yang ngerti tech', 'Santai pakai "lo/gue", tapi rapi dan nggak lebay.'], ['Cepat, tapi dicek', 'Fakta minimal 2 sumber, sumber selalu ditulis.'], ['Punya sudut pandang', 'Selalu ada "jadi buat lo artinya apa".']].map(([a, b]) => `<div style="background:${C.stone};padding:26px"><div class="h" style="font-size:30px;color:${C.ink};line-height:1.15">${a}</div>${txt(b, 21, C.grey)}</div>`).join('')}</div>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:50px;margin-top:40px">
      ${col('Contoh hook (pancing komen)', ['Lo masih pakai password yang sama di semua akun?', 'AI ini bisa bikin video dari satu foto. Serem atau keren?', 'HP flagship atau HP kelas menengah: lo tim mana?', 'Satu setting ini bikin baterai lo awet… atau malah boros.', 'Jawab satu kata: AI favorit lo apa?'])}
      ${col('Contoh CTA', ['Simpan dulu, nanti lo butuh.', 'Kirim ke teman yang masih gaptek soal ini.', 'Tulis "MAU" di komen, gue bikin tutorial lengkapnya.', 'Tim A atau tim B? Jawab di komen.', `Follow ${HANDLE} biar update tech lo nggak ketinggalan.`])}</div>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:50px;margin-top:40px">
      <div>${lab('Struktur caption')}${txt('1. Hook (1 baris)<br>2. Inti 2–4 kalimat + "kenapa penting"<br>3. CTA (pertanyaan atau ajakan simpan)<br>4. Sumber: …  ·  Foto/Video: …<br>5. Maks 5 hashtag', 23)}</div>
      <div>${lab('Hindari')}${txt('✕ Clickbait yang isinya nggak sesuai judul<br>✕ Bahasa kaku kayak rilis pers<br>✕ Klaim spek/harga tanpa sumber resmi<br>✕ Foto Getty/Shutterstock/Reuters/AP/AFP<br>✕ Gambar AI yang diaku foto asli', 23)}</div></div>`));

  // 6. Reels, highlight, kredit
  const hl = Object.keys(IC);
  await full(path.join(GL, 'Guideline_06_Reels-Highlight.png'), W, 1790, page_(6, 'Reels, Highlight &amp; Kredit', `
    <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:22px">${['Reels_COVER_foto', 'Overlay_Bubble-Hook', 'Overlay_Kotak-Caption', 'Overlay_End-Card'].map(f => `<div><img src="${img64(path.join(RL, f + '.png'))}" style="width:100%;display:block;box-shadow:0 4px 18px #0002"><div class="mono" style="font-size:15px;color:${C.grey};margin-top:8px">${f.replace('Overlay_', '').replace('Reels_', '')}</div></div>`).join('')}</div>
    ${txt('Reels = video asli + suara asli (voiceover, screen recording, demo). Bubble hook muncul 3–5 detik pertama; kotak caption bisa tampil sepanjang video. Maks 3 MB, HEVC 30 fps.', 22, C.grey, 400)}
    <div style="margin-top:40px">${lab('Cover highlight')}<div style="display:flex;gap:34px;flex-wrap:wrap">${hl.map(k => `<div style="text-align:center"><div style="width:130px;height:130px;border-radius:50%;background:${C.ink};display:flex;align-items:center;justify-content:center;position:relative">${icon(k, 62, C.paper)}<i style="position:absolute;left:78px;top:33px;width:11px;height:11px;background:${C.blue}"></i></div><div style="font:400 18px Plex;margin-top:10px">${k.replace('-', ' ')}</div></div>`).join('')}</div></div>
    <div style="margin-top:44px;display:grid;grid-template-columns:1fr 1fr;gap:50px">
      <div>${lab('Kredit foto / video')}${txt('Tulis <b>di gambar</b> (label kecil Plex Mono) <b>dan di caption</b>. Contoh: "Foto: Press kit Samsung", "Video: YouTube @nama-channel", "Foto: Wikimedia Commons / nama (CC BY-SA 4.0)".', 22)}</div>
      <div>${lab('Sumber yang dipakai')}${txt('Rilis &amp; blog resmi perusahaan, dokumentasi, media teknologi kredibel. Spek dan harga dari situs resmi. Minimal 2 sumber per fakta.', 22)}</div></div>`));
  await br.close();
  fs.rmSync(tdir, { recursive: true, force: true }); fs.rmSync(gdir, { recursive: true, force: true });
  console.log('brand kit →', OUT);
})().catch(e => { console.error(e); process.exit(1); });
