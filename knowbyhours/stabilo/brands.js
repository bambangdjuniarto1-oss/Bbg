// Brand untuk stabilo/football.js. Pilih lewat cfg.brand ('kbh' default, 'priden').
// Tiap brand bisa mengganti: warna aksen (accent) + warna teks di atas aksen (ink), logo pojok kiri atas, dan slide CTA.
const { S, Y, K, W, tagLockup, frameCTA } = require('./gen.js');

// ---------- Priden Blue (khusus Persib Bandung) ----------
const PB = { blue: '#123C8C', blue2: '#1D55B8', deep: '#08204F', white: '#FFFFFF' };
// grid ala logo PRDN: garis gelap tipis di atas biru bertekstur
const pridenGrid = (cell = 54) => `linear-gradient(rgba(3,14,40,.55) 2px,transparent 2px) 0 0/${cell}px ${cell}px,linear-gradient(90deg,rgba(3,14,40,.55) 2px,transparent 2px) 0 0/${cell}px ${cell}px`;
// wordmark: PRDN tebal + "BLUE." kecil di kiri bawah (sesuai logo)
const pridenMark = (fs, color = PB.white) => `<div style="display:inline-flex;flex-direction:column;line-height:1;color:${color}">
  <span style="font:800 ${fs}px/0.9 Archivo;letter-spacing:-.01em">PRDN</span>
  <span style="font:600 ${Math.round(fs * .24)}px/1 Archivo;letter-spacing:.02em;margin-top:${Math.round(fs * .08)}px">BLUE.</span></div>`;

module.exports = {
  kbh: {
    accent: Y, ink: K,
    logo: tag => tagLockup(26, S.reverse, tag),
    cta: (w, h, o) => frameCTA(w, h, o),
  },
  priden: {
    accent: PB.white, ink: PB.blue, colors: PB, mark: pridenMark, grid: pridenGrid,
    handle: '@pridenblue.football',
    logo: () => `<div style="background:${PB.blue};padding:12px 16px 10px;box-shadow:0 6px 18px rgba(0,0,0,.35);background-image:${pridenGrid(14)}">${pridenMark(34)}</div>`,
    cta: (w, h, o = {}) => {
      const u = Math.min(w, h) / 1080, id = o.lang !== 'en';
      const act = (l) => `<div style="font:800 ${24 * u}px/1 Archivo;letter-spacing:.14em;color:${PB.blue};background:${PB.white};padding:${16 * u}px ${22 * u}px">${l}</div>`;
      return `<div style="position:absolute;inset:0;background:${PB.blue}"></div>
        <div style="position:absolute;inset:0;background:${pridenGrid(Math.round(72 * u))}"></div>
        <div style="position:absolute;inset:0;background:radial-gradient(80% 60% at 70% 20%,rgba(255,255,255,.10),transparent 70%)"></div>
        <div style="position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;padding:0 ${90 * u}px;gap:${54 * u}px">
          ${pridenMark(Math.round(250 * u))}
          <div style="font:800 ${54 * u}px/1.15 Archivo;color:${PB.white}">${id ? 'Kabar Persib,<br>tiap hari.' : 'Persib news,<br>every day.'}</div>
          <div style="display:flex;gap:${16 * u}px;flex-wrap:wrap">${(id ? ['SIMPAN', 'BAGIKAN', 'KOMENTAR'] : ['SAVE', 'SHARE', 'COMMENT']).map(act).join('')}</div>
          <div style="font:600 ${30 * u}px/1 Archivo;color:${PB.white}">${id ? 'Follow' : 'Follow'} ${o.handle || '@pridenblue.football'}</div>
        </div>`;
    },
  },
};
