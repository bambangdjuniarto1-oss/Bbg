// Brand guideline BAD HEAVEN (1920x1080 per halaman) -> PNG per halaman + 1 PDF.
// node tools/guideline.js <bahan> <kit-out>   (pakai hasil render sosmed/marketplace/cetak di <kit-out>)
const fs = require('fs'); const path = require('path');
const { C, PAL, baseCSS, concrete, grain, logo, logoFill, CARE } = require('./brand');
const [BAHAN, KIT] = process.argv.slice(2).map((p) => path.resolve(p));
const OUT = path.join(KIT, '07 Brand Guideline');
const img = (n) => `url('file://${path.join(BAHAN, n)}')`;
const kit = (p) => 'file://' + path.join(KIT, p);
const W = 1920, H = 1080;
const FEED = '03 Sosial Media/Template Feed 1080x1350 (IG-FB-Threads)/IG-FB-Threads_';
const PROD = '04 Marketplace/Template Foto Produk 1x1 (TikTok Shop & Shopee)/Produk_';

const CSS = baseCSS(W, H) + `
html,body{height:auto}
.pg{position:relative;width:${W}px;height:${H}px;overflow:hidden;padding:80px 96px;display:flex;flex-direction:column;page-break-after:always}
.hd{display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:46px}
.no{font:600 18px 'Plex Mono';letter-spacing:.14em;color:${C.rust}}
.ti{font:900 86px/.88 'Anybody';font-stretch:125%;text-transform:uppercase;margin-top:10px}
.lg{width:180px}
.p{font:400 21px/1.6 'Plex Mono';max-width:720px}
.k{font:600 15px 'Plex Mono';letter-spacing:.14em;text-transform:uppercase;opacity:.65}
.bg-con{background:${concrete()}}.bg-con-ash{background:${concrete(C.ash)}}
.box{position:relative;overflow:hidden}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:48px;flex:1;min-height:0}
`;
const head = (n, t, dark = true) => `<div class="hd"><div><div class="no">${String(n).padStart(2, '0')} / BAD HEAVEN BRAND GUIDELINE</div><div class="ti">${t}</div></div>
  <div class="lg svgfit">${logoFill('BH_wordmark-stack_white', dark ? C.dust : C.ink)}</div></div>`;

// mockup kaos boxy (SVG sederhana) dengan label leher & sablon
const tee = (fill, printSvg, label = true) => `<svg viewBox="0 0 600 560" width="100%" height="100%">
  <path d="M150 40 L230 18 Q300 60 370 18 L450 40 L590 120 L545 230 L470 200 L475 540 L125 540 L130 200 L55 230 L10 120 Z" fill="${fill}" stroke="rgba(255,255,255,.08)" stroke-width="2"/>
  <path d="M230 18 Q300 75 370 18" fill="none" stroke="rgba(255,255,255,.12)" stroke-width="6"/>
  ${label ? `<rect x="278" y="40" width="44" height="18" fill="${C.ink}" stroke="${C.ash}"/><g transform="translate(283 45) scale(.034)" fill="${C.dust}">${logo('BH_wordmark-line_white').match(/<g[\s\S]*<\/g>/)[0]}</g>` : ''}
  ${printSvg}</svg>`;

const P = [];
// 1 cover
P.push(`<div class="pg" style="padding:0">
  <div class="photo" style="background-image:${img('08-photoshoot-rot.jpg')};background-position:center 40%;filter:grayscale(.1) contrast(1.15) brightness(.6)"></div>
  <div style="position:absolute;left:96px;top:50%;transform:translateY(-50%);width:760px" class="svgfit">${logoFill('BH_wordmark-stack_white', C.dust)}</div>
  <div class="mono" style="position:absolute;left:96px;bottom:80px;font-size:20px">BRAND GUIDELINE · V1.0 · DESEMBER 2026</div>
  <div class="mono" style="position:absolute;right:96px;bottom:80px;font-size:20px;color:${C.rust}">ROT IN YOUR OWN PARADISE</div></div>`);
// 2 brand & suara
P.push(`<div class="pg">${head(1, 'Brand & suara')}
  <div class="grid2"><div>
    <div class="k">Ide besar</div><div class="hl" style="font-size:64px;margin:14px 0 26px">Surga yang<br>ironis &amp; gelap.</div>
    <div class="p">BAD HEAVEN adalah streetwear grafis: boxy, oversized, crop tee. "Paradise" bukan janji manis — dia sindiran. Visualnya monokrom, beton, low-key, dengan aksen oranye karat dan maroon.</div>
    <div class="k" style="margin-top:40px">Tagline yang sudah dipakai</div>
    <div class="p" style="margin-top:10px">Rot in your own paradise · When walls fall, paradise begins · Paradise</div></div>
  <div><div class="k">Tone of voice</div>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:16px">
    ${[['PERCAYA DIRI', 'Pendek, tegas, nggak minta maaf.'], ['GELAP & IRONIS', 'Main kata surga/neraka, tapi nggak lebay.'], ['SANTAI', 'Caption bahasa Indonesia sehari-hari.'], ['JELAS', 'Selalu ada hook + CTA (link di bio, TikTok Shop/Shopee, DM).']].map(([a, b]) => `<div style="background:${C.ash};padding:26px"><div class="mono" style="font-size:18px;color:${C.rust}">${a}</div><div class="p" style="font-size:19px;margin-top:10px">${b}</div></div>`).join('')}</div>
    <div class="k" style="margin-top:34px">Contoh</div>
    <div class="p" style="margin-top:10px;border-left:4px solid ${C.rust};padding-left:20px">"Surga versi kita nggak pakai pintu emas. Boxy tee hitam, drop Jumat 19.00 — checkout di TikTok Shop &amp; Shopee, link di bio."</div>
    <div class="p" style="margin-top:18px;opacity:.6;font-size:17px">Hindari: bahasa jualan generik ("Yuk kak dibeli!"), emoji berlebihan, kalimat panjang, terdengar seperti AI.</div></div></div></div>`);
// 3 logo
P.push(`<div class="pg">${head(2, 'Logo')}
  <div style="display:grid;grid-template-columns:1.3fr 1fr 1fr;gap:28px;flex:1;min-height:0">
    <div style="background:#fff;position:relative;display:flex;align-items:center;justify-content:center">
      <div style="position:relative;width:62%;outline:2px dashed ${C.rust};outline-offset:44px" class="svgfit">${logo('BH_wordmark-stack_black')}</div>
      <div class="k" style="position:absolute;left:20px;bottom:16px;color:${C.ink};opacity:1">UTAMA · CLEAR SPACE = ½ TINGGI HURUF "B" (GARIS PUTUS)</div></div>
    <div style="display:grid;grid-template-rows:1fr 1fr;gap:28px">
      <div style="background:${C.ink};outline:1px solid #333;display:flex;align-items:center;justify-content:center;position:relative"><div style="width:80%" class="svgfit">${logo('BH_wordmark-line_white')}</div><div class="k" style="position:absolute;left:16px;bottom:12px">SATU BARIS</div></div>
      <div style="background:${C.rust};display:flex;align-items:center;justify-content:center;position:relative"><div style="width:30%" class="svgfit">${logoFill('BH_monogram-stack_black', C.ink)}</div><div class="k" style="position:absolute;left:16px;bottom:12px;color:${C.ink};opacity:1">MONOGRAM BH</div></div></div>
    <div><div class="k">Ukuran minimum</div><div class="p" style="font-size:19px;margin-top:10px">Tumpuk: 18 mm / 120 px lebar<br>Satu baris: 30 mm / 200 px<br>Monogram: 8 mm / 48 px</div>
      <div class="k" style="margin-top:30px">Warna logo</div><div class="p" style="font-size:19px;margin-top:10px">Hitam di atas terang, Dust/putih di atas gelap. Boleh Ink di atas Rust. Jangan Rust di atas Maroon.</div>
      <div class="k" style="margin-top:30px">Jangan</div><div class="p" style="font-size:19px;margin-top:10px">✕ ditarik/dipenyetkan<br>✕ diberi outline, bayangan, gradien<br>✕ diubah jarak hurufnya<br>✕ ditaruh di foto yang ramai tanpa kotak/gelap<br>✕ diketik ulang pakai font lain</div>
      <div class="k" style="margin-top:30px">File</div><div class="p" style="font-size:17px;margin-top:10px">01 Logo → SVG hitam/putih + PNG</div></div></div></div>`);
// 4 warna
P.push(`<div class="pg">${head(3, 'Warna')}
  <div style="display:flex;gap:20px;flex:1">
  ${['ink', 'ash', 'concrete', 'dust', 'rust', 'maroon'].map((k) => `<div style="flex:${{ ink: 3, ash: 2, concrete: 1.6, dust: 1.6, rust: 1.2, maroon: 1 }[k]};display:flex;flex-direction:column">
    <div style="flex:1;background:${PAL[k].hex};outline:1px solid #333"></div>
    <div class="mono" style="font-size:18px;margin-top:16px">${PAL[k].name}</div><div class="p" style="font-size:16px;line-height:1.5;margin-top:4px">${PAL[k].hex}<br>${PAL[k].cmyk}</div></div>`).join('')}</div>
  <div class="p" style="max-width:none;font-size:17px;margin-top:30px;opacity:.75">Proporsi kira-kira: Ink/Ash 60% · Concrete/Dust 25% · Rust 10% · Maroon 5% (aksen grafis). Bidang hitam besar di cetak pakai rich black C60 M50 Y50 K100; teks kecil K100. Nilai CMYK wajib di-proof di percetakan.</div></div>`);
// 5 tipografi
P.push(`<div class="pg" style="background:${C.dust};color:${C.ink}">${head(4, 'Tipografi', false)}
  <div class="grid2"><div>
    <div class="k">Judul — Anybody Black (OFL)</div>
    <div class="hl" style="font-size:150px;font-stretch:120%;margin-top:14px">AaBbCc</div>
    <div class="hl" style="font-size:60px;font-stretch:100%;margin-top:20px">ROT IN YOUR OWN PARADISE</div>
    <div class="p" style="margin-top:20px;font-size:18px">Selalu kapital, rapat (-1%), interlinea 0,88. Lebar (font-stretch) 95–130%: lebar buat kata pendek, normal buat kalimat.</div></div>
  <div><div class="k">Teks, label, harga — IBM Plex Mono (OFL)</div>
    <div style="font:600 110px 'Plex Mono';margin-top:14px">Aa 01</div>
    <div class="mono" style="font-size:24px;margin-top:20px">LABEL · KAPITAL · SPASI 0,14 EM</div>
    <div class="p" style="margin-top:16px">Body regular 400, ukuran nyaman 18–26 px di sosmed; minimal 6 pt di cetak.</div>
    <div class="p" style="margin-top:28px;font-size:17px;opacity:.7">Logo tidak diketik — selalu pakai file SVG. Font tersedia gratis (Google Fonts / npm @fontsource).</div></div></div></div>`);
// 6 elemen grafis
P.push(`<div class="pg">${head(5, 'Elemen grafis')}
  <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:24px;flex:1">
    <div class="box bg-con" style="display:flex;align-items:flex-end;padding:18px"><span class="k" style="color:${C.ink};opacity:1">TEKSTUR BETON</span></div>
    <div class="box" style="background:${C.ash};display:flex;align-items:flex-end;padding:18px"><div class="grain" style="mix-blend-mode:normal;opacity:1"></div><span class="k">GRAIN (OVERLAY)</span></div>
    <div class="box" style="background:${C.ink};display:flex;flex-direction:column;justify-content:center;gap:28px;padding:30px">
      <div class="mono" style="background:${C.rust};color:${C.ink};font-size:22px;padding:10px 16px;align-self:flex-start;transform:rotate(-3deg)">TAPE / LABEL</div>
      <div class="mono" style="background:${C.maroon};color:${C.dust};font-size:22px;padding:10px 16px;align-self:flex-start;transform:rotate(2deg)">GIVEAWAY</div><span class="k">TAPE MIRING ±3°</span></div>
    <div class="box" style="background:${C.ink};padding:26px;display:flex;flex-direction:column">
      <div style="flex:1;position:relative;outline:2px solid ${C.dust};outline-offset:-2px;overflow:hidden"><div class="photo" style="background-image:${img('10-photoshoot-berlin-tangga.jpg')}"></div></div>
      <div class="mono" style="display:flex;justify-content:space-between;font-size:14px;padding-top:10px"><span>FIG. 01</span><span>FRAME ZINE</span></div></div>
  </div>
  <div class="p" style="max-width:none;margin-top:28px;font-size:17px;opacity:.75">Garis 2 px di atas footer, tanda registrasi (+) oranye di sudut foto, label "FIG. 0X" ala zine. Jangan tambah elemen kekerasan baru (senjata, darah) di aset brand.</div></div>`);
// 7 foto
P.push(`<div class="pg">${head(6, 'Gaya foto')}
  <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:20px;flex:1;min-height:0">
  ${['07-photoshoot-model.jpg', '08-photoshoot-rot.jpg', '09-photoshoot-berlin-lantai.jpg', '10-photoshoot-berlin-tangga.jpg'].map((f) => `<div class="box"><div class="photo" style="background-image:${img(f)}"></div></div>`).join('')}</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:48px;margin-top:28px">
    <div class="p" style="font-size:18px;max-width:none"><b style="color:${C.rust}">YA:</b> low-key, kontras tinggi, beton/tangga/lantai, flat lay, street, aksen railing oranye, cahaya keras dari samping. Foto asli, bukan studio terang.</div>
    <div class="p" style="font-size:18px;max-width:none"><b style="color:${C.rust}">CATATAN IKLAN & MARKETPLACE:</b> desain bergambar senjata/uang (PARADISE, BAD HEAVEN grunge) berisiko ditolak Meta Ads, TikTok Shop, Shopee. Pakai tampak belakang, detail, atau crop untuk listing &amp; iklan.</div></div></div>`);
// 8 mockup kaos & hangtag
P.push(`<div class="pg bg-con-ash">${head(7, 'Penerapan: kaos & label')}
  <div style="display:grid;grid-template-columns:1fr 1fr 0.8fr;gap:40px;flex:1;min-height:0;align-items:center">
    <div style="height:100%">${tee(C.ink, `<text x="300" y="250" text-anchor="middle" font-family="Anybody" font-weight="900" font-size="26" fill="${C.dust}" style="font-stretch:100%">ROT IN YOUR OWN PARADISE</text>`)}</div>
    <div style="height:100%">${tee(C.dust, `<g transform="translate(225 150) scale(.13)" fill="${C.ink}">${logo('BH_wordmark-stack_black').match(/<g[\s\S]*<\/g>/)[0]}</g>`)}</div>
    <div style="display:flex;gap:24px;align-items:flex-start;justify-content:center">
      <img src="${kit('05 Label & Hangtag/Hangtag_55x90mm_depan_preview.png')}" style="width:46%;transform:rotate(-4deg);box-shadow:0 20px 40px rgba(0,0,0,.5)">
      <img src="${kit('05 Label & Hangtag/Hangtag_55x90mm_belakang_preview.png')}" style="width:46%;transform:rotate(3deg) translateY(40px);box-shadow:0 20px 40px rgba(0,0,0,.5)"></div></div>
  <div class="p" style="max-width:none;font-size:16px;opacity:.7;margin-top:16px">Mockup ilustrasi. Label leher woven 50×20 mm (Ink + Dust) menggantikan label vendor. Hangtag 55×90 mm, lubang tali Ø5 mm.</div></div>`);
// 9 feed IG 9 grid
const nine = ['01-new-drop', '10-quote', '03-lookbook', '02-product-feature', '07-promo', '05-restock', '08-testimoni', '04-size-chart', '06-sold-out'];
P.push(`<div class="pg">${head(8, 'Penerapan: feed Instagram')}
  <div style="display:flex;gap:70px;flex:1;min-height:0;align-items:flex-start">
    <div style="width:430px;background:${C.ink};outline:2px solid #333;border-radius:34px;padding:20px 12px;flex:none">
      <div style="display:flex;align-items:center;gap:20px;padding:0 10px 18px">
        <div style="width:96px;height:96px;border-radius:50%;overflow:hidden;flex:none"><img src="${kit('03 Sosial Media/Profil & Cover/Profil_IG-FB-TikTok-Threads_1080.png')}" style="width:100%"></div>
        <div><div class="mono" style="font-size:16px">@[HANDLE]</div><div class="p" style="font-size:13px;line-height:1.5;margin-top:6px">Rot in your own paradise.<br>Streetwear · TikTok Shop &amp; Shopee ↓</div></div></div>
      <div style="display:flex;gap:14px;padding:0 10px 16px">${['NEW', 'LOOK', 'SIZE', 'ORDER', 'TESTI'].map((t, i) => `<div style="width:54px;height:54px;border-radius:50%;background:${i % 2 ? C.rust : C.ash};outline:2px solid #444;outline-offset:3px;display:flex;align-items:center;justify-content:center;font:900 11px Anybody;color:${i % 2 ? C.ink : C.dust}">${t}</div>`).join('')}</div>
      <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:3px">${nine.map((n) => `<div style="aspect-ratio:4/5;background:url('${kit(FEED + n + '.png')}') center/cover"></div>`).join('')}</div></div>
    <div class="p" style="font-size:19px">Ritme feed: selang-seling foto produk gelap, poster tipografi, dan satu blok oranye (promo) per 9 post. Rasio post 4:5 (1080×1350) — grid IG menampilkan potongan 3:4 di tengah, jadi teks penting jangan terlalu mepet atas/bawah.</div></div></div>`);
// 10 halaman toko
P.push(`<div class="pg" style="background:${C.dust};color:${C.ink}">${head(9, 'Penerapan: halaman toko', false)}
  <div style="display:flex;gap:60px;flex:1;min-height:0">
    <div style="width:340px;align-self:flex-start;background:#fff;border-radius:30px;outline:10px solid ${C.ink};overflow:hidden;flex:none">
      <img src="${kit('04 Marketplace/Shopee Dekorasi Toko/Shopee_banner-foto-tunggal_1200x600.jpg')}" style="width:100%;display:block">
      <div style="display:flex;align-items:center;gap:14px;padding:14px"><img src="${kit('04 Marketplace/Logo Toko/Logo-toko_1080x1080.png')}" style="width:58px;border-radius:50%"><div><div class="mono" style="font-size:14px">[NAMA TOKO]</div><div class="txt" style="font:400 11px 'Plex Mono';opacity:.6">[KOTA] · [RATING]</div></div></div>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;padding:0 10px">${['01-foto-utama', '02-detail', '03-size-chart', '04-info-bahan-care'].map((n) => `<div><img src="${kit(PROD + n + '.jpg')}" style="width:100%;display:block"><div style="font:600 11px 'Plex Mono';padding:6px 2px">[NAMA PRODUK]<br><span style="color:${C.rust}">[HARGA]</span></div></div>`).join('')}</div></div>
    <div><div class="k" style="opacity:1">Ukuran yang dipakai</div>
      <div class="p" style="font-size:18px;margin-top:12px;max-width:820px">Logo toko 1080×1080 (TikTok Shop: file &lt; 1 MB).<br>Foto produk 1:1, 1080×1080 (TikTok Shop min. 600×600, maks 9 foto).<br>Shopee Dekorasi Toko: banner toko 2000×1000 (2:1); banner foto tunggal lebar 1200 px; semua file maks 2 MB.<br>Urutan foto: 1 foto utama bersih → 2 detail → 3 size chart → 4 bahan &amp; perawatan.</div>
      <div class="p" style="font-size:16px;margin-top:20px;opacity:.7;max-width:820px">Spesifikasi diambil dari halaman edukasi seller resmi (Des 2026). Platform bisa berubah — cek panel upload sebelum mengunggah. Banner dekorasi TikTok Shop belum ada angka resmi.</div></div></div></div>`);
// 11 packaging
P.push(`<div class="pg bg-con-ash">${head(10, 'Label & packaging')}
  <div style="display:flex;gap:30px;align-items:flex-end;flex:1;min-height:0;justify-content:center">
    ${[['05 Label & Hangtag/Label-leher_woven_50x20mm_preview.png', 150, 'LABEL LEHER 50×20'], ['05 Label & Hangtag/Label-ukuran_20x20mm_preview.png', 70, 'UKURAN 20×20'], ['05 Label & Hangtag/Care-label_30x90mm_hal-2_preview.png', 110, 'CARE 30×90'], ['06 Packaging/Stiker-segel_bulat-50mm_preview.png', 170, 'STIKER Ø50'], ['06 Packaging/Kartu-nama_90x55mm_depan_preview.png', 270, 'KARTU NAMA 90×55'], ['06 Packaging/Kartu-terima-kasih_A6_105x148mm_depan_preview.png', 260, 'KARTU A6'], ['06 Packaging/Polymailer_280x420mm_depan_preview.png', 380, 'POLYMAILER 28×42 CM']]
      .map(([f, w, t]) => `<div style="display:flex;flex-direction:column;align-items:center;gap:14px"><img src="${kit(f)}" style="width:${w}px;box-shadow:0 16px 30px rgba(0,0,0,.45)"><span class="k">${t}</span></div>`).join('')}</div>
  <div class="p" style="max-width:none;font-size:16px;opacity:.7;margin-top:24px">File cetak: PDF CMYK, bleed 3 mm, ukuran jadi tercantum di nama file. Preview PNG 300 dpi: garis biru = potong, pink = area aman. Ukuran polymailer &amp; label bisa disesuaikan dengan vendor.</div></div>`);

(async () => {
  const { chromium } = require('playwright');
  fs.mkdirSync(OUT, { recursive: true });
  const html = `<!doctype html><meta charset="utf-8"><style>${CSS}@page{size:${W}px ${H}px;margin:0}</style>${P.join('')}<div></div>`;
  const f = path.join(OUT, '.guideline.html'); fs.writeFileSync(f, html);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: W, height: H } });
  await p.goto('file://' + f); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  const pages = await p.$$('.pg');
  for (const [i, el] of pages.entries()) await el.screenshot({ path: path.join(OUT, `Guideline_hal-${String(i + 1).padStart(2, '0')}.png`) });
  await p.pdf({ path: path.join(OUT, 'BAD-HEAVEN_Brand-Guideline.pdf'), width: W + 'px', height: H + 'px', printBackground: true });
  fs.unlinkSync(f); await b.close(); console.log('pages', pages.length);
})();
