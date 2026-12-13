// Preview fondasi brand: perbandingan logo, set logo, opsi palet, opsi font.
// node tools/fondasi.js <folder-bahan> <folder-output>
const fs = require('fs'); const path = require('path'); const { execFileSync } = require('child_process');
const { FONTS, grain, logo, logoFill } = require('./brand');
const [BAHAN, OUT] = process.argv.slice(2).map((p) => path.resolve(p));
fs.mkdirSync(OUT, { recursive: true });
const img = (n) => 'file://' + path.join(BAHAN, n);

const base = (w, bg = '#0B0B0B', fg = '#ECE8E1') => `<!doctype html><meta charset="utf-8"><style>${FONTS}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:${w}px;background:${bg};color:${fg};font-family:'Plex Mono',monospace}
.grain{position:absolute;inset:0;background:${grain(0.22)};pointer-events:none;mix-blend-mode:overlay}
.lbl{font:600 15px 'Plex Mono';letter-spacing:.14em;text-transform:uppercase;opacity:.65}
h1{font:900 64px/0.9 'Anybody';font-stretch:130%;letter-spacing:-.01em;text-transform:uppercase}
</style>`;

function render(name, html, w, h) {
  const f = path.join(OUT, name + '.html'); fs.writeFileSync(f, html);
  execFileSync('node', [path.join(__dirname, 'shot.js'), f, path.join(OUT, name + '.png'), w, h, 1]);
  console.log('ok', name);
}

// ---------- 01 perbandingan logo ----------
render('01_logo-perbandingan', base(2000, '#F2F0EC', '#0B0B0B') + `
<style>.c{display:grid;grid-template-columns:1fr 1fr 1fr;gap:28px;padding:60px}
.c div{background:#fff;aspect-ratio:1;display:flex;align-items:center;justify-content:center;overflow:hidden}
.c img{width:100%}.c .s{padding:5%}
.cap{display:grid;grid-template-columns:1fr 1fr 1fr;gap:28px;padding:0 60px;font:600 20px 'Plex Mono';letter-spacing:.06em}
.note{padding:28px 60px 0;font:400 19px/1.55 'Plex Mono';max-width:1700px}</style>
<div style="padding:60px 60px 0"><div class="lbl">BAD HEAVEN / FONDASI / 01</div><h1 style="margin-top:14px">Wordmark: asli vs vektor baru</h1></div>
<div class="c"><div><img src="${img('01-logo-wordmark.jpg')}"></div>
<div><div class="s" style="width:91.2%">${logo('BH_wordmark-stack_black')}</div></div>
<div><img src="file://${process.env.OVERLAY}"></div></div>
<div class="cap"><span>ASLI (JPG dari Drive)</span><span>BARU (SVG, font Anybody Black, OFL)</span><span>TUMPUK: hitam = sama · <b style="color:#D62828">merah</b> = cuma di asli · <b style="color:#285AE6">biru</b> = cuma di baru</span></div>
<div class="note">Kemiripan bentuk ≈ 84% (IoU piksel). BAD dibikin lebar (wdth 145), huruf HEAVEN disetel satu-satu biar lebarnya ngikutin aslinya, jarak antarhuruf dirapetin. Beda yang masih ada: huruf N sengaja dibikin sedikit lebih lebar dari aslinya biar diagonalnya nggak kurus, dan ujung A sedikit beda karena font aslinya beda. Kalau lo punya file asli (AI/SVG/PDF), kirim aja, nanti gue pakai itu.</div>
`, 2000, 1060);

// ---------- 02 set logo ----------
const cell = (inner, bg, label, pad = '14%') => `<div class="cell" style="background:${bg}"><div class="in" style="padding:${pad}">${inner}</div><span class="t" style="color:${bg === '#0B0B0B' ? '#ECE8E1' : '#0B0B0B'}">${label}</span></div>`;
const circ = (name, label) => `<div class="pf"><div class="ring">${logo(name)}</div><span>${label}</span></div>`;
render('02_logo-set', base(2000) + `
<style>.g{display:grid;grid-template-columns:repeat(4,1fr);gap:20px;padding:40px 60px}
.cell{position:relative;aspect-ratio:1.25;display:flex;align-items:center;justify-content:center}
.cell .in{width:100%;height:100%;display:flex;align-items:center;justify-content:center}.cell svg{max-height:100%}
.t{position:absolute;left:16px;bottom:12px;font:600 13px 'Plex Mono';letter-spacing:.1em;opacity:.7}
.pfs{display:flex;gap:70px;padding:10px 60px 60px;align-items:flex-start}
.pf{display:flex;flex-direction:column;align-items:center;gap:18px;font:600 17px 'Plex Mono';letter-spacing:.06em;text-align:center;width:300px}
.ring{width:300px;height:300px;border-radius:50%;overflow:hidden;outline:2px solid #333}</style>
<div style="padding:60px 60px 0"><div class="lbl">BAD HEAVEN / FONDASI / 02</div><h1 style="margin-top:14px">Set logo</h1></div>
<div class="g">
${cell(logo('BH_wordmark-stack_black'), '#FFFFFF', 'WORDMARK UTAMA · HITAM')}
${cell(logo('BH_wordmark-stack_white'), '#0B0B0B', 'WORDMARK UTAMA · PUTIH')}
${cell(logo('BH_wordmark-line_black'), '#FFFFFF', 'SATU BARIS · HITAM', '8%')}
${cell(logo('BH_wordmark-line_white'), '#0B0B0B', 'SATU BARIS · PUTIH', '8%')}
${cell(logo('BH_monogram-stack_black'), '#FFFFFF', 'MONOGRAM BH TUMPUK', '22%')}
${cell(logo('BH_monogram-stack_white'), '#0B0B0B', 'MONOGRAM BH TUMPUK', '22%')}
${cell(logo('BH_monogram-pair_black'), '#FFFFFF', 'MONOGRAM BH SEJAJAR', '24%')}
${cell(logo('BH_monogram-pair_white'), '#0B0B0B', 'MONOGRAM BH SEJAJAR', '24%')}
</div>
<div style="padding:10px 60px 26px" class="lbl">Opsi foto profil (crop bulat IG/TikTok/FB) — pilih satu</div>
<div class="pfs">${circ('profil_A_stack', 'A · BH TUMPUK<br><span style="opacity:.6;font-weight:400">paling kebaca di ukuran kecil</span>')}
${circ('profil_B_wordmark', 'B · WORDMARK PENUH<br><span style="opacity:.6;font-weight:400">langsung kenal nama, agak kecil</span>')}
${circ('profil_C_halo', 'C · BH + HALO<br><span style="opacity:.6;font-weight:400">halo tipis = ironi "heaven"</span>')}
<div class="pf" style="width:520px;text-align:left;align-items:flex-start;font-weight:400;line-height:1.6;opacity:.8">Semua SVG vektor, hitam &amp; putih.<br>Clear space = tinggi huruf "B" × 0,5 di semua sisi.<br>Ukuran minimum: wordmark tumpuk 18 mm / 120 px lebar; satu baris 30 mm / 200 px; monogram 8 mm / 48 px.</div></div>
`, 2000, 1500);

// ---------- 03 palet ----------
const PALETS = [
  { id: 'A', name: 'CONCRETE NOIR', note: 'Monokrom + oranye safety dari railing di foto. Paling dekat ke photoshoot.', ink: '#0B0B0B', paper: '#ECE8E1', acc: '#FF4F1A', acc2: '#8E8B85',
    sw: [['Ink Black', '#0B0B0B', 'C60 M50 Y50 K100'], ['Bone', '#ECE8E1', 'C5 M6 Y9 K0'], ['Concrete', '#8E8B85', 'C0 M2 Y6 K48'], ['Safety Orange', '#FF4F1A', 'C0 M80 Y95 K0']] },
  { id: 'B', name: 'BLOOD PARADISE', note: 'Monokrom + merah darah/maroon dari grafis kaos (PARADISE, script Bad Heaven).', ink: '#0B0B0B', paper: '#F3F0EA', acc: '#B3121B', acc2: '#5C0F14',
    sw: [['Ink Black', '#0B0B0B', 'C60 M50 Y50 K100'], ['Paper', '#F3F0EA', 'C3 M4 Y7 K0'], ['Blood Red', '#B3121B', 'C10 M100 Y95 K5'], ['Maroon', '#5C0F14', 'C30 M95 Y85 K45'], ['Ash', '#3B3A38', 'C0 M3 Y5 K82']] },
  { id: 'C', name: 'RUST & ASH', note: 'Gabungan: oranye buat foto/UI, maroon buat aksen grafis, abu beton jadi dasar.', ink: '#0B0B0B', paper: '#E4E0D8', acc: '#E8501E', acc2: '#6B1218',
    sw: [['Ink Black', '#0B0B0B', 'C60 M50 Y50 K100'], ['Ash', '#2A2928', 'C0 M4 Y6 K88'], ['Concrete', '#A6A29A', 'C0 M2 Y8 K38'], ['Rust Orange', '#E8501E', 'C0 M78 Y92 K3'], ['Maroon', '#6B1218', 'C25 M95 Y85 K35']] },
];
const palPanel = (P) => `
<div class="pal">
  <div class="ph"><span class="lbl">OPSI ${P.id}</span><h2>${P.name}</h2><p>${P.note}</p></div>
  <div class="sws">${P.sw.map(([n, h, c]) => `<div class="sw"><div class="chip" style="background:${h}"></div><b>${n}</b><span>${h}</span><span>${c}</span></div>`).join('')}</div>
  <div class="apps">
    <div class="post" style="background:${P.ink}">
      <div class="photo" style="background-image:url('${img('08-photoshoot-rot.jpg')}')"></div>
      <div class="grain"></div>
      <div class="tag" style="background:${P.acc};color:${P.id === 'B' ? P.paper : '#0B0B0B'}">NEW DROP</div>
      <div class="hl" style="color:${P.paper}">ROT IN YOUR<br>OWN PARADISE</div>
      <div class="bar" style="background:${P.paper};color:${P.ink}"><span>BOXY TEE — BLACK</span><span>[HARGA]</span></div>
      <div class="lg">${logoFill('BH_wordmark-stack_white', P.paper)}</div>
    </div>
    <div class="col">
      <div class="hang" style="background:${P.paper};color:${P.ink}">
        <div class="hole" style="background:${P.ink === '#0B0B0B' ? '#141414' : P.ink}"></div>
        <div style="width:70%;margin:46px auto 0">${logoFill('BH_wordmark-stack_black', P.ink)}</div>
        <div class="hl2" style="color:${P.acc2 === '#8E8B85' ? P.acc : P.acc2}">PARADISE<br>IS A LIE.</div>
        <div class="meta">SIZE [UKURAN]<br>[HARGA]</div>
      </div>
      <div class="stk" style="background:${P.acc};color:${P.ink}"><div style="width:62%">${logoFill('BH_monogram-stack_black', P.ink)}</div></div>
    </div>
  </div>
</div>`;
render('03_palet-opsi', base(2400, '#161616') + `
<style>.pals{display:grid;grid-template-columns:repeat(3,1fr);gap:36px;padding:40px 60px 60px}
.pal{background:#0F0F0F;padding:30px;outline:1px solid #2a2a2a}
.ph h2{font:900 44px/1 'Anybody';font-stretch:125%;margin:8px 0 10px}.ph p{font:400 15px/1.5 'Plex Mono';opacity:.75;min-height:46px}
.sws{display:flex;gap:10px;margin:22px 0}.sw{flex:1;display:flex;flex-direction:column;gap:3px;font:400 11.5px/1.35 'Plex Mono'}
.sw b{font-weight:600;font-size:12.5px;margin-top:6px}.chip{height:86px;outline:1px solid #333}
.apps{display:flex;gap:16px}
.post{position:relative;width:432px;height:540px;overflow:hidden;flex:none}
.photo{position:absolute;inset:0;background-size:cover;background-position:center 40%;filter:grayscale(.15) contrast(1.1)}
.post .tag{position:absolute;top:22px;left:22px;font:600 14px 'Plex Mono';letter-spacing:.14em;padding:6px 10px}
.post .hl{position:absolute;left:22px;bottom:96px;font:900 46px/.9 'Anybody';font-stretch:112%;letter-spacing:-.01em}
.post .bar{position:absolute;left:0;right:0;bottom:0;display:flex;justify-content:space-between;padding:16px 22px;font:600 14px 'Plex Mono';letter-spacing:.08em}
.post .lg{position:absolute;top:16px;right:16px;width:104px;background:#0B0B0B;padding:10px}
.col{display:flex;flex-direction:column;gap:16px;flex:1}
.hang{position:relative;height:360px;padding:0 18px}
.hole{position:absolute;top:14px;left:50%;width:16px;height:16px;border-radius:50%;transform:translateX(-50%)}
.hl2{font:900 30px/.92 'Anybody';font-stretch:100%;margin-top:30px}
.meta{position:absolute;bottom:16px;left:18px;font:600 12px/1.5 'Plex Mono';letter-spacing:.08em}
.stk{width:150px;height:150px;border-radius:50%;display:flex;align-items:center;justify-content:center;align-self:center}</style>
<div style="padding:60px 60px 0"><div class="lbl">BAD HEAVEN / FONDASI / 03</div><h1 style="margin-top:14px">Opsi palet</h1></div>
<div class="pals">${PALETS.map(palPanel).join('')}</div>
<div style="padding:0 60px 50px;font:400 15px 'Plex Mono';opacity:.6">Nilai CMYK = titik awal untuk percetakan (coated). Wajib minta proof/cek di percetakan sebelum cetak massal. Hitam blok besar pakai rich black (C60 M50 Y50 K100), teks kecil pakai K100.</div>
`, 2400, 1240);

// ---------- 04 font ----------
const PAIRS = [
  { id: 'A', name: 'INDUSTRIAL LABEL', fonts: 'Anybody (judul) + IBM Plex Mono (teks & label)',
    hl: "font:900 60px/.9 'Anybody';font-stretch:115%;letter-spacing:-.015em", sub: "font:900 26px/1 'Anybody';font-stretch:150%",
    body: "font:400 17px/1.5 'Plex Mono'", lab: "font:600 13px 'Plex Mono';letter-spacing:.14em" },
  { id: 'B', name: 'POSTER / ZINE', fonts: 'Big Shoulders Display (judul) + Inter Tight (teks)',
    hl: "font:900 98px/.84 'Big Shoulders';letter-spacing:0", sub: "font:800 30px/1 'Big Shoulders';letter-spacing:.04em",
    body: "font:400 18px/1.5 'Inter Tight'", lab: "font:600 13px 'Inter Tight';letter-spacing:.16em" },
  { id: 'C', name: 'IRONIC PARADISE', fonts: 'Bodoni Moda (aksen serif) + Space Grotesk (teks)',
    hl: "font:italic 800 80px/.9 'Bodoni Moda';letter-spacing:-.02em", sub: "font:700 24px/1 'Space Grotesk';letter-spacing:.1em",
    body: "font:400 17px/1.5 'Space Grotesk'", lab: "font:500 13px 'Space Grotesk';letter-spacing:.16em" },
];
const pairPanel = (P) => `
<div class="pr">
  <div class="ph"><span class="lbl">OPSI ${P.id}</span><h2>${P.name}</h2><p>${P.fonts}</p></div>
  <div class="spec"><div style="${P.hl};font-size:120px;line-height:1;flex:none">Aa</div><div style="${P.body};opacity:.75">ABCDEFGHIJKLMNOPQRSTUVWXYZ<br>abcdefghijklmnopqrstuvwxyz 0123456789</div></div>
  <div class="mock">
    <div class="photo" style="background-image:url('${img('10-photoshoot-berlin-tangga.jpg')}')"></div><div class="shade"></div><div class="grain"></div>
    <div class="lb" style="${P.lab}">BAD HEAVEN — FW26</div>
    <div class="h" style="${P.hl}">When walls fall,<br>paradise begins.</div>
    <div class="s" style="${P.sub}">BERLIN TEE</div>
  </div>
  <div class="cap" style="${P.body}"><div style="${P.lab};opacity:.6;margin-bottom:10px">CAPTION / BODY</div>Surga versi kita nggak pakai pintu emas. Boxy tee hitam, sablon depan, potongan oversized. Drop Jumat 19.00 — checkout di TikTok Shop &amp; Shopee, link di bio.</div>
</div>`;
render('04_font-opsi', base(2400, '#ECE8E1', '#0B0B0B') + `
<style>.prs{display:grid;grid-template-columns:repeat(3,1fr);gap:36px;padding:40px 60px 60px}
.pr{background:#F6F4F0;padding:30px;outline:1px solid #d6d2ca}
.ph h2{font:900 44px/1 'Anybody';font-stretch:125%;margin:8px 0 8px}.ph p{font:600 15px/1.5 'Plex Mono';opacity:.75}
.spec{display:flex;gap:22px;align-items:center;margin:20px 0 22px}
.mock{position:relative;height:520px;overflow:hidden;background:#0B0B0B;color:#ECE8E1}
.mock .photo{position:absolute;inset:0;background-size:cover;background-position:center 55%;filter:grayscale(1) contrast(1.15) brightness(.8)}
.mock .shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.65),rgba(0,0,0,0) 45%,rgba(0,0,0,.6))}
.mock .lb{position:absolute;top:24px;left:26px}.mock .h{position:absolute;top:62px;left:26px;right:26px}
.mock .s{position:absolute;bottom:26px;left:26px;background:#ECE8E1;color:#0B0B0B;padding:8px 12px}
.cap{margin-top:22px;min-height:150px}</style>
<div style="padding:60px 60px 0"><div class="lbl">BAD HEAVEN / FONDASI / 04</div><h1 style="margin-top:14px">Opsi pasangan font (semua OFL)</h1></div>
<div class="prs">${PAIRS.map(pairPanel).join('')}</div>
<div style="padding:0 60px 50px;font:400 15px 'Plex Mono';opacity:.6">Logo tetap wordmark (Anybody Black). Font di atas buat judul konten, caption di gambar, label, hangtag, dan marketplace.</div>
`, 2400, 1330);
