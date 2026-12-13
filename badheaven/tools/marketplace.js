// Aset marketplace TikTok Shop & Shopee. node tools/marketplace.js <bahan> <out>
// Spesifikasi (cek Desember 2026, halaman edukasi seller resmi; konfirmasi lagi di panel upload):
//  Shopee Dekorasi Toko: banner toko 2:1 2000x1000 / 16:9 2000x1125 / 1:1 2000x2000; banner foto tunggal lebar 1200,
//    tinggi 100–2200; banner interaktif lebar 1200, tinggi 100–1200; rangkaian banner lebar 1200, tinggi 100–900; maks 2 MB JPG/PNG/GIF.
//  TikTok Shop (seller-id.tokopedia.com): logo toko < 1 MB; foto produk 1:1, min 600x600, maks 10 MB, maks 9 foto.
const path = require('path');
const { C, baseCSS, concrete, grain, logoFill, CARE, renderJobs } = require('./brand');
const [BAHAN, OUT] = process.argv.slice(2).map((p) => path.resolve(p));
const img = (n) => `url('file://${path.join(BAHAN, n)}')`;
const CSS = (w, h) => baseCSS(w, h) + `
.pg{position:relative;width:${w}px;height:${h}px;overflow:hidden}
.bg-con{background:${concrete()}}.bg-con-ash{background:${concrete(C.ash)}}
.tag{position:absolute;font:600 22px 'Plex Mono';letter-spacing:.12em;text-transform:uppercase;padding:10px 16px}
.lgc{position:absolute;width:150px}
.body{font:400 26px/1.5 'Plex Mono'}
.call{position:absolute;font:600 20px 'Plex Mono';letter-spacing:.1em;background:${C.dust};color:${C.ink};padding:8px 12px;text-transform:uppercase}
.dot{position:absolute;width:22px;height:22px;border-radius:50%;background:${C.rust};outline:4px solid ${C.dust}}
`;
const jobs = [];
const add = (dir, name, w, h, body, ext = '.jpg') => jobs.push({ dir, name, w, h, ext, html: `<!doctype html><meta charset="utf-8"><style>${CSS(w, h)}</style>${body}<div class="grain"></div>` });
const MP = '04 Marketplace';

// logo toko (1:1, dipakai Shopee & TikTok Shop)
add(MP + '/Logo Toko', 'Logo-toko_1080x1080', 1080, 1080, `<div class="pg" style="background:${C.ink};display:flex;align-items:center;justify-content:center"><div class="svgfit" style="width:680px">${logoFill('BH_wordmark-stack_white', C.dust)}</div></div>`, '.png');

// foto produk 1:1
const P = MP + '/Template Foto Produk 1x1 (TikTok Shop & Shopee)';
add(P, 'Produk_01-foto-utama', 1080, 1080, `<div class="pg" style="background:${C.ash}">
  <div class="photo" style="background-image:${img('08-photoshoot-rot.jpg')};background-position:center 42%"></div>
  <div class="lgc svgfit" style="top:36px;left:36px;width:170px;background:${C.ink};padding:14px">${logoFill('BH_wordmark-stack_white', C.dust)}</div>
  <div class="tag" style="right:36px;bottom:36px;background:${C.rust};color:${C.ink}">[NAMA PRODUK]</div></div>`);
add(P, 'Produk_02-detail', 1080, 1080, `<div class="pg" style="background:${C.ink};display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:10px;padding:10px">
  <div style="position:relative;grid-row:span 2;overflow:hidden"><div class="photo" style="background-image:${img('10-photoshoot-berlin-tangga.jpg')};background-position:center 50%"></div>
    <div class="call" style="left:20px;bottom:20px">TAMPAK DEPAN</div></div>
  <div style="position:relative;overflow:hidden"><div class="photo" style="background-image:${img('10-photoshoot-berlin-tangga.jpg')};background-size:300%;background-position:52% 52%"></div><div class="call" style="left:16px;bottom:16px">SABLON [TEKNIK]</div></div>
  <div style="position:relative;overflow:hidden"><div class="photo" style="background-image:${img('08-photoshoot-rot.jpg')};background-size:330%;background-position:50% 36%"></div><div class="call" style="left:16px;bottom:16px">KERAH & LABEL</div></div></div>`);
add(P, 'Produk_03-size-chart', 1080, 1080, `<div class="pg bg-con" style="color:${C.ink};padding:64px">
  <div style="display:flex;justify-content:space-between;align-items:flex-start"><div class="hl" style="font-size:120px;font-stretch:120%">SIZE<br>CHART</div><div class="svgfit" style="width:170px">${logoFill('BH_wordmark-stack_black', C.ink)}</div></div>
  <div class="mono" style="font-size:22px;margin-top:20px">[NAMA PRODUK] — [FIT] · DALAM CM</div>
  <table style="margin-top:30px;width:100%;border-collapse:collapse;font:600 30px 'Plex Mono';text-align:left">
    <tr style="background:${C.ink};color:${C.dust}"><th style="padding:16px 20px">UKURAN</th><th>LEBAR</th><th>PANJANG</th><th>LENGAN</th></tr>
    ${['[S]', '[M]', '[L]', '[XL]', '[XXL]'].map((s) => `<tr style="border-bottom:2px solid ${C.ink}"><td style="padding:17px 20px">${s}</td><td>[—]</td><td>[—]</td><td>[—]</td></tr>`).join('')}
  </table>
  <div class="body" style="font-size:20px;margin-top:22px">Toleransi ±[X] cm · diukur flat · model [TINGGI] cm pakai [UKURAN]</div></div>`);
const careRow = Object.entries({ wash30: 'CUCI MAKS 30°C', insideOut: 'BALIK SAAT CUCI', noBleach: 'JANGAN DIPUTIHKAN', noTumble: 'JANGAN DI-DRYER', ironLow: 'SETRIKA RENDAH, HINDARI SABLON', noDryClean: 'JANGAN DRY CLEAN' })
  .map(([k, t]) => `<div style="display:flex;align-items:center;gap:20px;font:600 22px 'Plex Mono';letter-spacing:.06em"><div style="width:58px;height:58px;color:${C.dust}">${CARE[k]}</div>${t}</div>`).join('');
add(P, 'Produk_04-info-bahan-care', 1080, 1080, `<div class="pg" style="background:${C.ink};padding:64px;display:flex;flex-direction:column">
  <div class="mono" style="font-size:22px;color:${C.rust}">INFO BAHAN & PERAWATAN</div>
  <div class="hl" style="font-size:96px;font-stretch:115%;margin-top:14px">BUILT TO<br>ROT SLOWLY.</div>
  <div class="body" style="margin-top:30px;display:grid;grid-template-columns:auto 1fr;gap:6px 30px;font-size:25px"><b>BAHAN</b><span>[BAHAN]</span><b>GRAMASI</b><span>[GSM]</span><b>SABLON</b><span>[TEKNIK SABLON]</span><b>FIT</b><span>[FIT]</span></div>
  <div style="height:2px;background:${C.dust};margin:34px 0 28px"></div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px 30px">${careRow}</div>
  <div class="mono" style="font-size:16px;margin-top:auto;opacity:.6">[KONFIRMASI CARA CUCI] · MADE IN INDONESIA</div></div>`);

// banner Shopee
const banner = (w, h, promo) => `<div class="pg" style="background:${C.ink}">
  <div class="photo" style="background-image:${img('08-photoshoot-rot.jpg')};left:${w * 0.45}px;background-position:center 38%"></div>
  <div style="position:absolute;inset:0;background:linear-gradient(90deg,${C.ink} 42%,rgba(11,11,11,0) 70%)"></div>
  <div style="position:absolute;left:${w * 0.05}px;top:50%;transform:translateY(-50%);width:${w * 0.42}px">
    ${promo ? `<div class="mono" style="font-size:${w * 0.016}px;color:${C.rust}">${promo.k}</div>
      <div class="hl" style="font-size:${w * 0.11}px;font-stretch:110%;margin-top:${w * 0.006}px">${promo.big}</div>
      <div class="hl" style="font-size:${w * 0.034}px;font-stretch:130%;color:${C.rust}">${promo.sub}</div>
      <div class="mono" style="font-size:${w * 0.014}px;margin-top:${w * 0.014}px">${promo.small}</div>`
    : `<div class="svgfit" style="width:${w * 0.27}px">${logoFill('BH_wordmark-stack_white', C.dust)}</div>
      <div class="mono" style="font-size:${w * 0.014}px;margin-top:${w * 0.02}px">ROT IN YOUR OWN PARADISE</div>
      <div class="mono" style="font-size:${w * 0.012}px;margin-top:${w * 0.008}px;color:${C.concrete}">STREETWEAR · BOXY & CROP TEE</div>`}
  </div></div>`;
const S = MP + '/Shopee Dekorasi Toko';
add(S, 'Shopee_banner-toko_2000x1000', 2000, 1000, banner(2000, 1000));
add(S, 'Shopee_banner-foto-tunggal_1200x600', 1200, 600, banner(1200, 600));
const P1212 = { k: '12.12 · [TANGGAL] · [JAM]', big: '[XX]% OFF', sub: 'PARADISE ON SALE', small: 'KODE [KODE] · S&K BERLAKU' };
add(MP + '/Banner Promo', 'Promo-12.12_Shopee_1200x600', 1200, 600, banner(1200, 600, P1212));
add(MP + '/Banner Promo', 'Promo-12.12_banner-toko_2000x1000', 2000, 1000, banner(2000, 1000, P1212));
add(MP + '/Banner Promo', 'Promo-12.12_1x1_1080', 1080, 1080, `<div class="pg" style="background:${C.rust};color:${C.ink};padding:70px;display:flex;flex-direction:column">
  <div class="grain"></div><div style="display:flex;justify-content:space-between"><div class="hl" style="font-size:150px;font-stretch:120%">12.12</div><div class="svgfit" style="width:170px">${logoFill('BH_wordmark-stack_black', C.ink)}</div></div>
  <div style="margin-top:auto"><div class="mono" style="font-size:26px">PARADISE ON SALE</div><div class="hl" style="font-size:230px;line-height:.85">[XX]%</div><div class="hl" style="font-size:90px;font-stretch:150%">OFF</div>
  <div class="body" style="margin-top:20px">[TANGGAL] · kode <b style="background:${C.ink};color:${C.rust};padding:2px 10px">[KODE]</b></div></div></div>`);

renderJobs(jobs, OUT);
