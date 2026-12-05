// Render cover + CTA kecil dengan palet dari env PALET (dipakai papan pilihan palet di brandkit.js)
const path = require('path');
const { PAL_KEY } = require('./brand');
const { L } = require('./templates');
const S = require('./shot');
(async () => {
  const dir = process.argv[2];
  const cover = { kategori: 'Laktasi', ikon: 'laktasi', judul: 'Si Kecil sudah *cukup ASI* belum ya, Bun?', sub: 'Kenali tandanya dari popok & frekuensi menyusu.', sumberSingkat: 'IDAI · WHO' };
  await S.canvas(path.join(dir, `mini-${PAL_KEY}-cover.png`), 1080, 1350, L.edu_cover(cover, false), { scale: .5 });
  await S.canvas(path.join(dir, `mini-${PAL_KEY}-cta.png`), 1080, 1350, L.cta({ judul: 'ASI terasa kurang lancar, Bun?' }, false), { scale: .5 });
  await S.close();
})();
