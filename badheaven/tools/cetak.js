// File cetak BAD HEAVEN: PDF (bleed 3 mm) -> CMYK (nilai palet persis, tools/cmyk.py) + PNG preview 300 dpi (garis potong).
// node tools/cetak.js <out>
// Ukuran jadi (trim) dalam mm. Semua elemen vektor; teks minimal ±6 pt.
const fs = require('fs'); const path = require('path'); const { execFileSync } = require('child_process');
const { C, FONTS, logoFill, CARE } = require('./brand');
const OUT = path.resolve(process.argv[2]);
const B = 3; // bleed mm

const css = (w, h) => `${FONTS}
@page{size:${w + 2 * B}mm ${h + 2 * B}mm;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:${w + 2 * B}mm;height:${h + 2 * B}mm;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.sheet{position:relative;width:${w + 2 * B}mm;height:${h + 2 * B}mm;overflow:hidden}
.trim{position:absolute;left:${B}mm;top:${B}mm;width:${w}mm;height:${h}mm}
.hl{font-family:'Anybody';font-weight:900;text-transform:uppercase;line-height:.88;letter-spacing:-.01em}
.mono{font-family:'Plex Mono';font-weight:600;letter-spacing:.12em;text-transform:uppercase}
.txt{font-family:'Plex Mono';font-weight:400}
.svgfit svg{display:block;width:100%;height:auto}
.guide .cut{position:absolute;left:${B}mm;top:${B}mm;width:${w}mm;height:${h}mm;outline:.3mm dashed #00B7FF;z-index:99}
.guide .safe{position:absolute;left:${B + 3}mm;top:${B + 3}mm;width:${w - 6}mm;height:${h - 6}mm;outline:.2mm dotted #FF00AA;z-index:99}
`;
const L = (name, fill) => logoFill(name, fill);
const qr = (s, fg, bg) => `<div style="width:${s}mm;height:${s}mm;background:${bg};border:.4mm solid ${fg};display:flex;align-items:center;justify-content:center;text-align:center;font:600 5.5pt/1.2 'Plex Mono';color:${fg}">QR<br>[PLACEHOLDER]</div>`;
const barcode = (w, h, fg) => `<div style="width:${w}mm"><div style="height:${h}mm;background:repeating-linear-gradient(90deg,${fg} 0 .35mm,transparent .35mm .7mm,${fg} .7mm 1.4mm,transparent 1.4mm 1.8mm,${fg} 1.8mm 2mm,transparent 2mm 2.6mm)"></div><div style="font:400 5.5pt 'Plex Mono';color:${fg};margin-top:.6mm">[BARCODE / SKU]</div></div>`;
const care = (keys, col, s) => `<div style="display:flex;gap:1.6mm;color:${col}">${keys.map((k) => `<div style="width:${s}mm;height:${s}mm">${CARE[k]}</div>`).join('')}</div>`;

// item: [folder, nama file, lebar mm, tinggi mm, halaman[] (isi di dalam .trim, latar penuh bleed)]
const ITEMS = [
  ['05 Label & Hangtag', 'Label-leher_woven_50x20mm', 50, 20, [
    { bg: C.ink, html: `<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center"><div class="svgfit" style="width:34mm">${L('BH_wordmark-line_white', C.dust)}</div></div>` }]],
  ['05 Label & Hangtag', 'Label-leher_sablon-dalam_70x50mm', 70, 50, [
    { bg: '#FFFFFF', html: `<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;color:${C.ink}">
      <div class="svgfit" style="width:30mm">${L('BH_wordmark-stack_black', C.ink)}</div>
      <div class="hl" style="font-size:16pt;margin-top:3mm">[S]</div>
      <div class="mono" style="font-size:5.5pt;margin-top:2mm">[BAHAN] · MADE IN INDONESIA</div></div>` }]],
  ['05 Label & Hangtag', 'Label-ukuran_20x20mm', 20, 20, [
    { bg: C.ink, html: `<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;color:${C.dust}"><div class="hl" style="font-size:13pt;font-stretch:120%">[S]</div></div>` }]],
  ['05 Label & Hangtag', 'Care-label_30x90mm', 30, 90, [
    { bg: C.ink, html: `<div style="position:absolute;inset:0;padding:6mm 4mm;display:flex;flex-direction:column;align-items:center;color:${C.dust};text-align:center">
      <div class="svgfit" style="width:20mm">${L('BH_monogram-stack_white', C.dust)}</div>
      <div class="mono" style="font-size:6pt;margin-top:6mm;line-height:1.6">[BAHAN]<br>[KOMPOSISI %]</div>
      <div class="mono" style="font-size:6pt;margin-top:auto;line-height:1.6">MADE IN<br>INDONESIA</div></div>` },
    { bg: C.ink, html: `<div style="position:absolute;inset:0;padding:6mm 3.5mm;display:flex;flex-direction:column;align-items:center;color:${C.dust};text-align:center">
      ${care(['wash30', 'noBleach', 'noTumble'], C.dust, 6.5)}<div style="height:2mm"></div>${care(['ironLow', 'noDryClean', 'insideOut'], C.dust, 6.5)}
      <div class="txt" style="font-size:6pt;line-height:1.45;margin-top:5mm">Cuci terbalik, air dingin. Jangan setrika sablon. [KONFIRMASI CARA CUCI]</div>
      <div class="mono" style="font-size:5.5pt;margin-top:auto">[KODE PRODUKSI]</div></div>` }]],
  ['05 Label & Hangtag', 'Hangtag_55x90mm', 55, 90, [
    { name: 'depan', bg: C.ink, html: `<div style="position:absolute;inset:0;color:${C.dust}">
      <div class="hole" style="position:absolute;left:50%;top:8mm;width:5mm;height:5mm;margin-left:-2.5mm;border-radius:50%;border:.25mm solid ${C.rust}"></div>
      <div class="svgfit" style="position:absolute;left:7mm;right:7mm;top:24mm">${L('BH_wordmark-stack_white', C.dust)}</div>
      <div class="hl" style="position:absolute;left:7mm;bottom:15mm;font-size:13pt;color:${C.rust}">ROT IN<br>YOUR OWN<br>PARADISE.</div>
      <div class="mono" style="position:absolute;left:7mm;bottom:7mm;font-size:5.5pt;opacity:.7">STREETWEAR · INDONESIA</div></div>` },
    { name: 'belakang', bg: C.dust, html: `<div style="position:absolute;inset:0;color:${C.ink};padding:0 6mm">
      <div class="hole" style="position:absolute;left:50%;top:8mm;width:5mm;height:5mm;margin-left:-2.5mm;border-radius:50%;border:.25mm solid ${C.rust}"></div>
      <div class="mono" style="font-size:5.5pt;margin-top:18mm;opacity:.7">PRODUK</div><div class="hl" style="font-size:12pt;font-stretch:110%;margin-top:1mm">[NAMA PRODUK]</div>
      <div style="display:flex;gap:6mm;margin-top:5mm"><div><div class="mono" style="font-size:5.5pt;opacity:.7">UKURAN</div><div class="hl" style="font-size:16pt">[S]</div></div>
        <div><div class="mono" style="font-size:5.5pt;opacity:.7">HARGA</div><div class="hl" style="font-size:12pt;margin-top:1mm">[HARGA]</div></div></div>
      <div class="txt" style="font-size:6pt;margin-top:4mm;line-height:1.5">[BAHAN] · [GSM]<br>Made in Indonesia</div>
      <div style="position:absolute;left:6mm;right:6mm;bottom:7mm;display:flex;justify-content:space-between;align-items:flex-end">${barcode(24, 9, C.ink)}${qr(13, C.ink, C.dust)}</div></div>` }]],
  ['06 Packaging', 'Stiker-segel_bulat-50mm', 50, 50, [
    { bg: C.rust, round: true, html: `<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;color:${C.ink}">
      <div class="mono" style="font-size:5.5pt">SEALED IN</div><div class="svgfit" style="width:26mm;margin:2mm 0">${L('BH_wordmark-stack_black', C.ink)}</div><div class="mono" style="font-size:5.5pt">OPEN AT YOUR OWN RISK</div></div>` }]],
  ['06 Packaging', 'Kartu-terima-kasih_A6_105x148mm', 105, 148, [
    { name: 'depan', bg: C.ink, html: `<div style="position:absolute;inset:0;padding:10mm;color:${C.dust};display:flex;flex-direction:column">
      <div class="svgfit" style="width:30mm">${L('BH_wordmark-stack_white', C.dust)}</div>
      <div class="hl" style="font-size:34pt;margin-top:auto;font-stretch:110%">WELCOME<br>TO <span style="color:${C.rust}">BAD</span><br>HEAVEN.</div></div>` },
    { name: 'belakang', bg: C.dust, html: `<div style="position:absolute;inset:0;padding:10mm;color:${C.ink};display:flex;flex-direction:column">
      <div class="mono" style="font-size:7pt;color:${C.rust}">TERIMA KASIH</div>
      <div class="txt" style="font-size:9pt;line-height:1.6;margin-top:5mm">Lo baru aja beli sepotong surga yang nggak sempurna. Pakai sampai bosan, cuci terbalik, jangan setrika sablonnya.<br><br>Foto outfit lo &amp; tag kami — yang ke-repost dapat [BENEFIT].</div>
      <div style="margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end"><div class="mono" style="font-size:6.5pt;line-height:1.7">IG / TIKTOK @[HANDLE]<br>TIKTOK SHOP · SHOPEE: [NAMA TOKO]<br>WA [NOMOR WA]</div>${qr(18, C.ink, C.dust)}</div></div>` }]],
  ['06 Packaging', 'Polymailer_280x420mm', 280, 420, [
    { name: 'depan', bg: C.ink, html: `<div style="position:absolute;inset:0;color:${C.dust}">
      <div style="position:absolute;left:0;right:0;top:0;height:40mm;border-bottom:.6mm dashed ${C.concrete};display:flex;align-items:center;justify-content:center"><div class="mono" style="font-size:9pt;color:${C.concrete}">AREA PEREKAT / LIPAT</div></div>
      <div class="svgfit" style="position:absolute;left:50mm;right:50mm;top:130mm">${L('BH_wordmark-stack_white', C.dust)}</div>
      <div class="mono" style="position:absolute;left:0;right:0;top:225mm;text-align:center;font-size:14pt;color:${C.rust}">ROT IN YOUR OWN PARADISE</div>
      <div class="mono" style="position:absolute;left:20mm;bottom:20mm;font-size:9pt;line-height:1.7;color:${C.concrete}">@[HANDLE]<br>TIKTOK SHOP · SHOPEE</div>
      <div class="mono" style="position:absolute;right:20mm;bottom:20mm;font-size:9pt;color:${C.concrete}">HANDLE LIKE IT'S HOLY</div></div>` },
    { name: 'belakang', bg: C.ink, html: `<div style="position:absolute;inset:0;color:${C.dust}">
      <div style="position:absolute;left:30mm;right:30mm;top:70mm;height:120mm;border:.8mm solid ${C.concrete};display:flex;align-items:flex-start;padding:8mm"><div class="mono" style="font-size:10pt;color:${C.concrete}">AREA LABEL PENGIRIMAN</div></div>
      <div class="hl" style="position:absolute;left:30mm;bottom:40mm;font-size:60pt;line-height:.85">PARADISE<br><span style="color:${C.rust}">INSIDE.</span></div>
      <div class="svgfit" style="position:absolute;right:30mm;bottom:40mm;width:40mm">${L('BH_monogram-stack_white', C.dust)}</div></div>` }]],
  ['06 Packaging', 'Kartu-nama_90x55mm', 90, 55, [
    { name: 'depan', bg: C.ink, html: `<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center"><div class="svgfit" style="width:44mm">${L('BH_wordmark-stack_white', C.dust)}</div>
      <div style="position:absolute;left:-3mm;right:-3mm;bottom:-3mm;height:6mm;background:${C.rust}"></div></div>` },
    { name: 'belakang', bg: C.dust, html: `<div style="position:absolute;inset:0;padding:7mm;color:${C.ink};display:flex;flex-direction:column">
      <div class="hl" style="font-size:12pt;font-stretch:110%">[NAMA]</div><div class="mono" style="font-size:6pt;margin-top:1mm;color:${C.rust}">[JABATAN]</div>
      <div style="margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end"><div class="mono" style="font-size:6pt;line-height:1.75">WA [NOMOR]<br>[EMAIL]<br>@[HANDLE]<br>[KOTA], INDONESIA</div>
      <div class="svgfit" style="width:9mm">${L('BH_monogram-stack_black', C.ink)}</div></div></div>` }]],
];

(async () => {
  const { chromium } = require('playwright');
  const b = await chromium.launch(); const p = await b.newPage();
  for (const [dir, name, w, h, pages] of ITEMS) {
    const d = path.join(OUT, dir); fs.mkdirSync(d, { recursive: true });
    const sheet = (pg, guide) => `<div class="sheet ${guide ? 'guide' : ''}" style="background:${pg.round && guide ? '#fff' : pg.bg}">
      ${pg.round && guide ? `<div style="position:absolute;left:0;top:0;width:${w + 2 * B}mm;height:${h + 2 * B}mm;border-radius:50%;background:${pg.bg}"></div>` : ''}
      <div class="trim">${pg.html}</div>${guide ? `<div class="cut" style="${pg.round ? 'border-radius:50%' : ''}"></div><div class="safe" style="${pg.round ? 'border-radius:50%' : ''}"></div>` : ''}</div>`;
    const multi = pages.length > 1;
    for (const [i, pg] of pages.entries()) {
      const suf = multi ? '_' + (pg.name || `hal-${i + 1}`) : '';
      const html = (guide) => `<!doctype html><meta charset="utf-8"><style>${css(w, h)}</style>${sheet(pg, guide)}`;
      const tmp = path.join(d, `.${name}${suf}.html`);
      // PDF RGB -> CMYK
      fs.writeFileSync(tmp, html(false)); await p.goto('file://' + tmp); await p.evaluate(() => document.fonts.ready);
      const rgb = path.join(d, `.${name}${suf}_rgb.pdf`);
      await p.pdf({ path: rgb, width: `${w + 2 * B}mm`, height: `${h + 2 * B}mm`, printBackground: true, preferCSSPageSize: true });
      execFileSync('python3', [path.join(__dirname, 'cmyk.py'), rgb, path.join(d, `${name}${suf}.pdf`)]);
      fs.unlinkSync(rgb);
      // PNG preview 300 dpi dengan garis potong (biru) & area aman (pink)
      const pxw = Math.round((w + 2 * B) / 25.4 * 300), pxh = Math.round((h + 2 * B) / 25.4 * 300);
      fs.writeFileSync(tmp, html(true));
      await p.setViewportSize({ width: Math.round((w + 2 * B) / 25.4 * 96), height: Math.round((h + 2 * B) / 25.4 * 96) });
      const pp = await b.newPage({ viewport: { width: Math.round((w + 2 * B) / 25.4 * 96), height: Math.round((h + 2 * B) / 25.4 * 96) }, deviceScaleFactor: Math.min(300 / 96, 4000 / Math.max(pxw, pxh) * 300 / 96) });
      await pp.goto('file://' + tmp); await pp.evaluate(() => document.fonts.ready);
      await pp.screenshot({ path: path.join(d, `${name}${suf}_preview.png`) }); await pp.close();
      fs.unlinkSync(tmp);
      console.log('ok', name + suf);
    }
  }
  await b.close();
})();
