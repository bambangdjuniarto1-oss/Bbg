// Template sosial media BAD HEAVEN (palet C Rust & Ash, font Anybody + IBM Plex Mono).
// node tools/sosmed.js <folder-bahan> <folder-output>
// Semua data yang belum diketahui pakai placeholder [KURUNG SIKU].
const fs = require('fs'); const path = require('path'); const { execFileSync } = require('child_process');
const { C, baseCSS, concrete, grain, logo, logoFill } = require('./brand');
const [BAHAN, OUT] = process.argv.slice(2).map((p) => path.resolve(p));
const img = (n) => `url('file://${path.join(BAHAN, n)}')`;
const HANDLE = '@[HANDLE]';

// ---------- komponen ----------
const top = (dark = true) => `<div class="top"><div class="lg svgfit">${logoFill('BH_wordmark-line_white', dark ? C.dust : C.ink)}</div><span class="mono">${HANDLE}</span></div>`;
const foot = (txt, dark = true) => `<div class="foot mono" style="color:${dark ? C.dust : C.ink}"><span>${txt}</span><span>BADHEAVEN</span></div>`;
const tape = (txt, bg = C.rust, fg = C.ink, rot = -3) => `<div class="tape mono" style="background:${bg};color:${fg};transform:rotate(${rot}deg)">${txt}</div>`;
const fig = (n, txt) => `<div class="fig mono"><span>FIG. ${n}</span><span>${txt}</span></div>`;

const CSS = (w, h) => baseCSS(w, h) + `
.page{position:relative;width:${w}px;height:${h}px;overflow:hidden;display:flex;flex-direction:column;padding:${h > 1500 ? '230px 64px 330px' : '56px 64px 52px'}}
.top{display:flex;justify-content:space-between;align-items:center;position:relative;z-index:5}.top .lg{width:250px}.top .mono{font-size:20px}
.foot{display:flex;justify-content:space-between;font-size:18px;position:relative;z-index:5;padding-top:22px;border-top:2px solid currentColor}
.main{flex:1;position:relative;z-index:5;display:flex;flex-direction:column}
.tape{display:inline-block;font-size:26px;padding:12px 20px;align-self:flex-start}
.fig{display:flex;justify-content:space-between;font-size:17px;padding:12px 0 0;opacity:.85}
.frame{position:relative;flex:1;overflow:hidden;background:${C.ash}}
.frame .photo{filter:grayscale(.15) contrast(1.12) brightness(.92)}
.big{font-size:150px}.mid{font-size:96px}.sm{font-size:56px}
.body{font:400 26px/1.5 'Plex Mono'}
.cta{display:inline-flex;gap:14px;align-items:center;background:${C.dust};color:${C.ink};font:600 24px 'Plex Mono';letter-spacing:.12em;padding:18px 24px;text-transform:uppercase;align-self:flex-start}
.cta b{color:${C.rust}}
.rule{height:2px;background:currentColor;margin:26px 0}
.bg-con{background:${concrete()}}.bg-con-ash{background:${concrete(C.ash)}}.bg-con-ink{background:${concrete(C.ink)}}
.grain-mul{position:absolute;inset:0;background:${grain(0.4)};mix-blend-mode:multiply}
.reg{position:absolute;width:38px;height:38px;z-index:6}
.reg:before,.reg:after{content:'';position:absolute;background:${C.rust}}.reg:before{left:18px;top:0;width:2px;height:38px}.reg:after{top:18px;left:0;height:2px;width:38px}
`;
const shade = (a = .55, b = .0, c = .7) => `<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(11,11,11,${a}),rgba(11,11,11,${b}) 40%,rgba(11,11,11,${c}));z-index:2"></div>`;

// ---------- template ----------
const T = {
  // 1. NEW DROP / COMING SOON
  'new-drop': (w, h) => `<div class="page">
    <div class="photo" style="background-image:${img('08-photoshoot-rot.jpg')};background-position:center 35%"></div>${shade(.6, .05, .85)}
    ${top()}
    <div class="main" style="justify-content:flex-end">
      ${tape('COMING SOON — [TANGGAL] · [JAM] WIB')}
      <div class="hl big" style="margin-top:28px">NEW<br>DROP.</div>
      <div class="body" style="margin-top:22px;max-width:760px">Surga nggak pernah gratis. [NAMA PRODUK] rilis [TANGGAL].</div>
    </div>
    <div style="height:28px"></div>${foot('TIKTOK SHOP · SHOPEE · LINK DI BIO')}</div>`,

  // 2. PRODUCT FEATURE
  'product-feature': (w, h) => `<div class="page" style="background:${C.dust};color:${C.ink}">
    ${top(false)}
    <div class="main" style="margin-top:34px">
      <div class="frame"><div class="photo" style="background-image:${img('10-photoshoot-berlin-tangga.jpg')};background-position:center 48%"></div></div>
      ${fig('01', '[NAMA PRODUK]')}
      <div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:26px">
        <div class="hl mid" style="font-stretch:110%">[NAMA<br>PRODUK]</div>
        <div style="text-align:right"><div class="mono" style="font-size:20px;opacity:.7">MULAI</div><div class="hl sm" style="color:${C.rust}">[HARGA]</div></div>
      </div>
      <div class="body" style="font-size:22px;margin-top:20px;display:grid;grid-template-columns:repeat(3,auto);gap:8px 30px;justify-content:start">
        <span>BAHAN: [BAHAN]</span><span>GRAMASI: [GSM]</span><span>FIT: [FIT]</span></div>
    </div>
    <div style="height:28px"></div>${foot('CHECKOUT DI TIKTOK SHOP & SHOPEE', false)}</div>`,

  // 3. LOOKBOOK
  'lookbook': (w, h) => `<div class="page" style="background:${C.ink}">
    ${top()}
    <div class="main" style="margin-top:34px">
      <div class="frame" style="outline:2px solid ${C.dust};outline-offset:-2px">
        <div class="photo" style="background-image:${img('07-photoshoot-model.jpg')};background-position:62% 50%"></div>
        <div class="reg" style="top:18px;left:18px"></div><div class="reg" style="top:18px;right:18px"></div><div class="reg" style="bottom:18px;left:18px"></div><div class="reg" style="bottom:18px;right:18px"></div>
      </div>
      ${fig('[NO]', 'LOOKBOOK — [JUDUL KOLEKSI]')}
      <div class="hl mid" style="margin-top:22px">LOOKBOOK<span style="color:${C.rust}">.</span></div>
    </div>
    <div style="height:28px"></div>${foot('GESER UNTUK LIHAT SEMUA →')}</div>`,

  // 4. SIZE CHART
  'size-chart': (w, h) => `<div class="page bg-con" style="color:${C.ink}">
    ${top(false)}
    <div class="main" style="margin-top:50px">
      <div class="mono" style="font-size:22px">[NAMA PRODUK] — [FIT]</div>
      <div class="hl big" style="font-stretch:120%;margin-top:14px">SIZE<br>CHART</div>
      <table style="margin-top:44px;width:100%;border-collapse:collapse;font:600 30px 'Plex Mono';text-align:left">
        <tr style="background:${C.ink};color:${C.dust}"><th style="padding:18px 20px">UKURAN</th><th>LEBAR (CM)</th><th>PANJANG (CM)</th></tr>
        ${['[S]', '[M]', '[L]', '[XL]', '[XXL]'].map((s, i) => `<tr style="border-bottom:2px solid ${C.ink}"><td style="padding:20px">${s}</td><td>[—]</td><td>[—]</td></tr>`).join('')}
      </table>
      <div class="body" style="font-size:20px;margin-top:24px">Toleransi ±[X] cm. Diukur flat dari ketiak ke ketiak dan dari bahu ke bawah.</div>
    </div>
    ${foot('MASIH RAGU? DM AJA.', false)}</div>`,

  // 5. RESTOCK
  'restock': (w, h) => `<div class="page">
    <div class="photo" style="background-image:${img('09-photoshoot-berlin-lantai.jpg')};background-position:center 55%"></div>${shade(.65, .1, .85)}
    ${top()}
    <div class="main" style="justify-content:center">
      ${tape('RESTOCK', C.rust, C.ink, -2)}
      <div class="hl big" style="margin-top:26px">BACK<br>FROM<br>THE DEAD.</div>
      <div class="body" style="margin-top:24px">[NAMA PRODUK] — ukuran [UKURAN] balik lagi. Stok terbatas.</div>
    </div>
    ${foot('[TANGGAL] · [JAM] WIB')}</div>`,

  // 6. SOLD OUT
  'sold-out': (w, h) => `<div class="page">
    <div class="photo" style="background-image:${img('10-photoshoot-berlin-tangga.jpg')};filter:grayscale(1) contrast(1.1) brightness(.55)"></div>
    ${top()}
    <div class="main" style="justify-content:center;align-items:center">
      <div class="hl" style="font-size:205px;font-stretch:125%;background:${C.rust};color:${C.ink};padding:16px 34px 4px;transform:rotate(-7deg)">SOLD<br>OUT</div>
      <div class="body" style="margin-top:70px;text-align:center">Terima kasih udah ikut tenggelam.<br>Pantengin terus buat drop berikutnya.</div>
    </div>
    ${foot('[NAMA PRODUK]')}</div>`,

  // 7. PROMO
  'promo': (w, h) => `<div class="page" style="background:${C.rust};color:${C.ink}">
    <div class="grain-mul"></div>
    ${top(false)}
    <div class="main" style="justify-content:center">
      <div class="mono" style="font-size:26px">PARADISE ON SALE</div>
      <div class="hl" style="font-size:250px;font-stretch:100%;margin-top:10px;line-height:.82">[XX]%</div>
      <div class="hl mid" style="font-stretch:150%">OFF</div>
      <div class="rule"></div>
      <div class="body">[TANGGAL MULAI] – [TANGGAL SELESAI]<br>Pakai kode <b style="background:${C.ink};color:${C.rust};padding:2px 10px">[KODE]</b> di TikTok Shop &amp; Shopee.</div>
    </div>
    ${foot('S&K BERLAKU', false)}</div>`,

  // 8. UGC / TESTIMONI
  'testimoni': (w, h) => `<div class="page" style="background:${C.ash}">
    ${top()}
    <div class="main" style="margin-top:40px">
      <div style="display:flex;gap:34px;flex:1;min-height:0">
        <div class="frame" style="flex:1.1;outline:14px solid ${C.dust};outline-offset:-14px"><div class="photo" style="background-image:${img('07-photoshoot-model.jpg')};background-position:60% 50%;inset:14px"></div></div>
        <div style="flex:1;display:flex;flex-direction:column;justify-content:center">
          <div class="hl" style="font-size:180px;color:${C.rust};line-height:.6">“</div>
          <div class="body" style="font-size:30px">[TESTIMONI PEMBELI — kutip apa adanya, maksimal 2–3 kalimat.]</div>
          <div class="mono" style="font-size:22px;margin-top:30px;color:${C.concrete}">— @[USERNAME] · [UKURAN]</div>
        </div>
      </div>
    </div>
    <div style="height:28px"></div>${foot('TAG KAMI BIAR DI-REPOST: ' + HANDLE)}</div>`,

  // 9. GIVEAWAY
  'giveaway': (w, h) => `<div class="page" style="background:${C.ink}">
    <div class="photo" style="background-image:${img('08-photoshoot-rot.jpg')};opacity:.35;background-position:center 30%"></div>
    ${top()}
    <div class="main" style="justify-content:center">
      ${tape('GIVEAWAY', C.maroon, C.dust, -2)}
      <div class="hl big" style="margin-top:24px;font-stretch:110%">FREE<br>TICKET TO<br>PARADISE.</div>
      <div class="body" style="margin-top:30px;font-size:25px">01 — Follow ${HANDLE}<br>02 — Like &amp; save post ini<br>03 — Tag 3 teman yang pantas masuk surga<br>04 — [SYARAT LAIN]</div>
      <div class="cta" style="margin-top:34px">HADIAH: [HADIAH] <b>/</b> [JUMLAH] PEMENANG</div>
    </div>
    ${foot('BERAKHIR [TANGGAL] · PENGUMUMAN [TANGGAL]')}</div>`,

  // 10. QUOTE / TAGLINE
  'quote': (w, h) => `<div class="page bg-con-ash">
    ${top()}
    <div class="main" style="justify-content:center">
      <div class="hl" style="font-size:170px;font-stretch:95%;line-height:.86">ROT<br>IN YOUR<br>OWN<br><span style="color:${C.rust}">PARADISE.</span></div>
    </div>
    ${foot('BAD HEAVEN')}</div>`,
};

// carousel 3 slide (1080x1350)
const CAROUSEL = {
  'carousel-01': () => T['new-drop'](),
  'carousel-02': () => `<div class="page" style="background:${C.ink}">${top()}
    <div class="main" style="margin-top:34px">
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:20px;flex:1">
        <div class="frame"><div class="photo" style="background-image:${img('08-photoshoot-rot.jpg')};background-position:50% 50%;background-size:230%"></div></div>
        <div class="frame"><div class="photo" style="background-image:${img('09-photoshoot-berlin-lantai.jpg')};background-position:40% 60%;background-size:200%"></div></div>
      </div>
      ${fig('02', 'DETAIL — SABLON & BAHAN')}
      <div class="body" style="margin-top:20px">Bahan [BAHAN] [GSM]. Sablon [TEKNIK SABLON]. Potongan [FIT].</div>
    </div><div style="height:28px"></div>${foot('02 / 03')}</div>`,
  'carousel-03': () => `<div class="page" style="background:${C.dust};color:${C.ink}">${top(false)}
    <div class="main" style="justify-content:center">
      <div class="hl big" style="font-stretch:120%">GET IN<br>BEFORE<br>IT'S GONE.</div>
      <div class="rule"></div>
      <div class="body">[NAMA PRODUK] — [HARGA]<br>Ukuran [UKURAN]</div>
      <div class="cta" style="margin-top:34px;background:${C.ink};color:${C.dust}">CHECKOUT <b>→</b> TIKTOK SHOP · SHOPEE</div>
      <div class="mono" style="font-size:20px;margin-top:22px">LINK DI BIO · DM UNTUK TANYA</div>
    </div>${foot('03 / 03', false)}</div>`,
};

// highlight cover 1080x1920 (ikon di lingkaran tengah)
const HL = [['NEW', 'NEW'], ['LOOKBOOK', 'LOOK'], ['SIZE', 'SIZE'], ['ORDER', 'ORDER'], ['TESTI', 'TESTI'], ['INFO', 'INFO']];
const hlCover = (t, i) => `<div class="page ${i % 2 ? 'bg-con-ash' : 'bg-con-ink'}" style="align-items:center;justify-content:center;padding:0">
  <div style="width:720px;height:720px;border-radius:50%;background:${i % 2 ? C.rust : C.ash};display:flex;flex-direction:column;align-items:center;justify-content:center;position:relative;z-index:5">
    <div style="width:150px" class="svgfit">${logoFill('BH_monogram-stack_white', i % 2 ? C.ink : C.dust)}</div>
    <div class="hl" style="font-size:${t.length > 5 ? 78 : 112}px;font-stretch:${t.length > 5 ? 105 : 125}%;margin-top:30px;color:${i % 2 ? C.ink : C.dust}">${t}</div>
  </div></div>`;

// profil & cover
const PROFILE = () => `<div class="page" style="background:${C.ink};padding:0;align-items:center;justify-content:center">
  <div style="width:700px" class="svgfit">${logoFill('BH_wordmark-stack_white', C.dust)}</div></div>`;
const FB_COVER = (guide) => `<div class="page" style="background:${C.ink};padding:0">
  <div class="photo" style="background-image:${img('08-photoshoot-rot.jpg')};background-position:center 38%;filter:grayscale(.1) contrast(1.15) brightness(.75)"></div>
  <div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(11,11,11,.0) 20%,rgba(11,11,11,.75) 50%,rgba(11,11,11,.0) 80%);z-index:2"></div>
  <div style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:520px;z-index:5;text-align:center">
    <div class="svgfit">${logoFill('BH_wordmark-stack_white', C.dust)}</div>
    <div class="mono" style="font-size:17px;margin-top:22px">ROT IN YOUR OWN PARADISE</div></div>
  ${guide ? `<div style="position:absolute;left:${(1640 - 1100) / 2}px;top:${(624 - 360) / 2}px;width:1100px;height:360px;outline:4px dashed ${C.rust};z-index:9"></div>
  <div class="mono" style="position:absolute;left:${(1640 - 1100) / 2 + 12}px;top:${(624 - 360) / 2 + 10}px;font-size:16px;color:${C.rust};z-index:9">AREA AMAN MOBILE (± 1100×360)</div>` : ''}</div>`;
const TT_COVER = () => `<div class="page">
  <div class="photo" style="background-image:${img('08-photoshoot-rot.jpg')};background-position:center 40%;filter:brightness(.45) contrast(1.1)"></div>
  ${top()}
  <div class="main" style="justify-content:center">
    ${tape('[EPISODE / SERI]')}
    <div class="hl big" style="margin-top:26px">[JUDUL<br>VIDEO]</div>
  </div>${foot(HANDLE)}</div>`;

// ---------- render ----------
const jobs = [];
const add = (dir, name, w, h, body) => jobs.push({ dir, name, w, h, html: `<!doctype html><meta charset="utf-8"><style>${CSS(w, h)}</style>${body}<div class="grain"></div>` });
const FEED = '03 Sosial Media/Template Feed 1080x1350 (IG-FB-Threads)';
const STORY = '03 Sosial Media/Template Story-Reels 1080x1920 (IG-FB-TikTok)';
Object.entries(T).forEach(([k, f], i) => {
  const n = String(i + 1).padStart(2, '0');
  add(FEED, `IG-FB-Threads_${n}-${k}`, 1080, 1350, f(1080, 1350));
  add(STORY, `Story_${n}-${k}`, 1080, 1920, f(1080, 1920));
});
Object.entries(CAROUSEL).forEach(([k, f], i) => add('03 Sosial Media/Carousel 1080x1350', `IG-FB_slide-0${i + 1}`, 1080, 1350, f()));
HL.forEach(([t], i) => add('03 Sosial Media/Highlight Cover IG', `Highlight_0${i + 1}-${t}`, 1080, 1920, hlCover(t, i)));
add('03 Sosial Media/Profil & Cover', 'Profil_IG-FB-TikTok-Threads_1080', 1080, 1080, PROFILE());
add('03 Sosial Media/Profil & Cover', 'FB_cover_1640x624', 1640, 624, FB_COVER(false));
add('03 Sosial Media/Profil & Cover', 'FB_cover_1640x624_panduan-area-aman', 1640, 624, FB_COVER(true));
add('03 Sosial Media/Profil & Cover', 'TikTok_cover-video_1080x1920', 1080, 1920, TT_COVER());

(async () => {
  const { chromium } = require('playwright');
  const b = await chromium.launch(); const p = await b.newPage();
  const only = process.env.ONLY;
  for (const j of jobs) {
    if (only && !j.name.includes(only)) continue;
    const d = path.join(OUT, j.dir); fs.mkdirSync(d, { recursive: true });
    await p.setViewportSize({ width: j.w, height: j.h });
    const f = path.join(d, '.' + j.name + '.html'); fs.writeFileSync(f, j.html);
    await p.goto('file://' + f); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(80);
    await p.screenshot({ path: path.join(d, j.name + '.png') }); fs.unlinkSync(f);
  }
  await b.close(); console.log('rendered', jobs.length);
})();
