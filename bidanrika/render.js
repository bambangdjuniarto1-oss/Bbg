// Render satu konten dari config JSON → PNG IG/FB (1080x1350) + TikTok/Story (1080x1920)
// Pakai: node render.js konten/contoh/edukasi-laktasi.json [folder-output]
// Nama file: IG-FB_slide-01.png, TikTok_slide-01.png (atau IG-FB_COVER.png kalau slide punya "nama":"COVER")
const fs = require('fs'), path = require('path');
const { L } = require('./mesin/templates');
const S = require('./mesin/shot');

(async () => {
  const cfgPath = path.resolve(process.argv[2] || '');
  if (!fs.existsSync(cfgPath)) { console.error('Config tidak ditemukan. Contoh: node render.js konten/contoh/edukasi-laktasi.json'); process.exit(1); }
  const cfg = JSON.parse(fs.readFileSync(cfgPath, 'utf8'));
  const base = path.dirname(cfgPath);
  const out = path.resolve(process.argv[3] || path.join(__dirname, 'out', cfg.slug || path.basename(cfgPath, '.json')));
  const sizes = cfg.ukuran || ['IG-FB', 'TikTok'];
  const slides = cfg.slides || [cfg];
  const total = slides.length;
  for (const [i, s0] of slides.entries()) {
    const s = { ...s0 };
    if (!L[s.layout]) throw new Error(`layout "${s.layout}" tidak ada. Pilihan: ${Object.keys(L).join(', ')}`);
    // path foto relatif terhadap file config
    if (s.foto && !path.isAbsolute(s.foto)) s.foto = path.resolve(base, s.foto);
    if (s.page === undefined && total > 1 && i > 0) s.page = `${i + 1}/${total}`;
    const name = s.nama || `slide-${String(i + 1).padStart(2, '0')}`;
    for (const sz of sizes) {
      const tall = sz !== 'IG-FB';
      const f = path.join(out, `${sz}_${name}.png`);
      await S.canvas(f, 1080, tall ? 1920 : 1350, L[s.layout](s, tall));
      console.log('✓', path.relative(process.cwd(), f));
    }
  }
  if (cfg.caption) { fs.writeFileSync(path.join(out, '00 CAPTION.txt'), cfg.caption); console.log('✓ caption'); }
  await S.close();
})().catch(e => { console.error(e); process.exit(1); });
