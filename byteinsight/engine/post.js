// Byte Insight — render carousel/post. node engine/post.js <config.js> <folderHasil>
// config: { slides:[{layout:'cover'|'isi'|'explainer'|'berita'|'banding'|'tips'|'quote'|'cta'|'reelcover', file?, ...}],
//           noCTA?, sizes?:['feed','tall'], caption?:'teks caption' }
// Hasil: IG-FB_slide-01.png (1080x1350) dan TikTok_slide-01.png (1080x1920). Slide dengan file:'COVER' jadi IG-FB_COVER.png.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const { doc } = require('./brand.js');
const { L } = require('./templates.js');
require('./chat.js'); // nambah layout chat & chatcover ke L
require('./iceberg.js'); // nambah layout gunung & level
require('./kover.js'); require('./skenario.js'); // cover padat berita/Reels

async function render(cfg, out) {
  fs.mkdirSync(out, { recursive: true });
  const slides = [...cfg.slides];
  if (!cfg.noCTA && !slides.some(s => s.layout === 'cta') && slides.length > 1) slides.push({ layout: 'cta', theme: cfg.ctaTheme, q: cfg.ctaQ });
  const total = slides.filter(s => !s.file).length;
  const sizes = cfg.sizes || ['feed', 'tall'];
  const b = await chromium.launch(); const p = await b.newPage();
  let n = 0; const files = [];
  for (const s of slides) {
    if (!L[s.layout]) throw new Error('layout tidak dikenal: ' + s.layout);
    const idx = s.file ? null : ++n;
    const c = { ...s }; if (idx && c.no === undefined && !['cover', 'cta', 'berita', 'reelcover', 'chatcover', 'thumb', 'gunung', 'kover', 'skenario', 'skenario2', 'skencover'].includes(s.layout)) c.no = `${String(idx).padStart(2, '0')} / ${String(total).padStart(2, '0')}`;
    if (idx === total) c.last = true;
    for (const z of (s.layout === 'reelcover' ? ['tall'] : sizes)) {
      const w = 1080, h = z === 'feed' ? 1350 : 1920;
      await p.setViewportSize({ width: w, height: h });
      await p.setContent(doc(w, h, L[s.layout](w, h, c)));
      await p.evaluate(() => document.fonts.ready);
      const pre = s.layout === 'reelcover' ? 'Reels' : (z === 'feed' ? 'IG-FB' : 'TikTok');
      const f = path.join(out, `${pre}_${s.file || 'slide-' + String(idx).padStart(2, '0')}.png`);
      await p.screenshot({ path: f }); files.push(f);
    }
  }
  await b.close();
  if (cfg.caption) fs.writeFileSync(path.join(out, '00 CAPTION.txt'), cfg.caption.trim() + '\n');
  return files;
}
module.exports = { render };
if (require.main === module) {
  const cfg = require(path.resolve(process.argv[2]));
  render(cfg, process.argv[3] || 'hasil/out').then(f => console.log(f.length + ' file →', process.argv[3])).catch(e => { console.error(e); process.exit(1); });
}
