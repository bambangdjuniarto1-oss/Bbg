// Build paket produk BYTE INSIGHT: file .txt prompt + panduan PDF (A4).
// Jalankan dari root repo:  node byteinsight/_build/build.js
// Contoh hasil (opsional): taruh 2–4 gambar .jpg/.png di byteinsight/<produk>/contoh/
// maka halaman "Contoh Hasil" otomatis ditambahkan.

const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const { BRAND, PRODUCTS } = require('./products');

const ROOT = path.resolve(__dirname, '..');
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

function extractPrompt(md) {
  const m = md.match(/=== START ===\n([\s\S]*?)\n=== END ===/);
  if (!m) throw new Error('START/END marker tidak ditemukan');
  return m[1].trim() + '\n';
}

const CSS = `
@page { size: A4; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
:root { --bg:#0A0D14; --panel:#121826; --line:#1F2838; --ink:#E9EEF6; --mute:#8592A8; --acc:#3FE0FF; --acc2:#A6FF4D; }
body { font-family: 'Inter', sans-serif; color: var(--ink); background: var(--bg); }
.mono { font-family: 'JetBrains Mono', monospace; }
.page { width: 210mm; height: 297mm; position: relative; overflow: hidden; padding: 22mm 20mm 24mm; page-break-after: always;
  background-color: var(--bg);
  background-image: radial-gradient(circle, #1A2232 1px, transparent 1.2px); background-size: 8mm 8mm; background-position: 4mm 4mm; }
.page:last-child { page-break-after: auto; }
.top { display:flex; justify-content:space-between; align-items:center; font-size: 9pt; color: var(--mute); }
.logo { font-family:'Inter'; font-weight: 800; letter-spacing: .02em; color: var(--ink); font-size: 11pt; display:flex; align-items:center; gap:2.2mm; }
.logo .sq { width: 3.4mm; height: 3.4mm; background: var(--acc); display:inline-block; }
.logo b { color: var(--acc); font-weight: 800; }
.foot { position:absolute; left:20mm; right:20mm; bottom:12mm; display:flex; justify-content:space-between; font-size:8pt; color: var(--mute); border-top:1px solid var(--line); padding-top:3mm; }
.kicker { font-family:'JetBrains Mono'; font-size: 9pt; color: var(--acc); letter-spacing: .12em; text-transform: uppercase; }
h1 { font-size: 40pt; line-height: 1.02; font-weight: 800; letter-spacing: -.02em; }
h2 { font-size: 26pt; line-height: 1.1; font-weight: 800; letter-spacing: -.01em; margin: 3mm 0 8mm; }
p { font-size: 11pt; line-height: 1.6; color: #C9D2E0; }
p + p { margin-top: 4mm; }
.cards { display:grid; grid-template-columns: 1fr 1fr; gap: 4mm; margin-top: 10mm; }
.card { background: var(--panel); border:1px solid var(--line); border-radius: 3mm; padding: 5mm; }
.card h3 { font-size: 11pt; font-weight: 700; margin-bottom: 2mm; color: var(--ink); }
.card h3::before { content: '// '; color: var(--acc); font-family:'JetBrains Mono'; }
.card p { font-size: 9.5pt; line-height: 1.5; color: var(--mute); }
.step { display:grid; grid-template-columns: 22mm 1fr; gap: 4mm; padding: 6mm 0; border-bottom: 1px solid var(--line); }
.step:last-child { border-bottom: 0; }
.step .n { font-family:'JetBrains Mono'; font-size: 26pt; font-weight: 700; color: var(--acc); line-height: 1; }
.step h3 { font-size: 13pt; font-weight: 700; margin-bottom: 1.5mm; }
.step p { font-size: 10.5pt; }
.chat { margin-top: 4mm; background:#0E131D; border:1px solid var(--line); border-radius: 3mm; padding: 4mm; font-family:'JetBrains Mono'; font-size: 8.5pt; color: var(--mute); }
.chat .row { display:flex; gap: 3mm; align-items:center; margin: 1.5mm 0; }
.chat .tag { padding: .8mm 2.4mm; border-radius: 1.5mm; background:#1A2232; color: var(--ink); }
.chat .tag.acc { background: var(--acc); color: #04121A; font-weight:700; }
.chat .file { border:1px dashed #33405A; padding: .8mm 2.4mm; border-radius: 1.5mm; }
table.out { width:100%; border-collapse: collapse; margin-top: 4mm; font-size: 9.5pt; }
table.out td { padding: 2.6mm 3mm; border-bottom: 1px solid var(--line); color: #C9D2E0; }
table.out td:first-child { font-family:'JetBrains Mono'; color: var(--acc); width: 22mm; font-weight:700; }
table.out td:nth-child(2) { font-weight:700; color: var(--ink); width: 52mm; }
ol.notes { list-style: none; counter-reset: n; margin-top: 4mm; }
ol.notes li { counter-increment: n; display:grid; grid-template-columns: 12mm 1fr; padding: 4mm 0; border-bottom: 1px solid var(--line); font-size: 10.5pt; line-height: 1.55; color:#C9D2E0; }
ol.notes li::before { content: counter(n, decimal-leading-zero); font-family:'JetBrains Mono'; color: var(--acc); font-weight:700; }
.pill { display:inline-block; font-family:'JetBrains Mono'; font-size: 9pt; border:1px solid var(--acc); color: var(--acc); padding: 1.2mm 3mm; border-radius: 10mm; margin-right: 2mm; }
.cover h1 { font-size: 54pt; margin-top: 4mm; }
.cover .sub { font-size: 14pt; color: #C9D2E0; margin-top: 6mm; }
.cover .mid { position:absolute; left:20mm; right:20mm; top: 92mm; }
.cover .code { font-family:'JetBrains Mono'; font-size: 220pt; font-weight: 800; color: transparent; -webkit-text-stroke: 1.2px #26344F; position:absolute; right: 10mm; bottom: 30mm; line-height: 1; }
.cover .lic { position:absolute; left:20mm; bottom: 24mm; font-size: 8pt; color: var(--mute); max-width: 110mm; line-height: 1.5; }
.dl { margin-top: 8mm; display:block; background: var(--acc); color:#04121A; font-weight:800; text-decoration:none; padding: 4.5mm 6mm; border-radius: 2.5mm; font-size: 11pt; }
.dl.off { background: var(--panel); color: var(--ink); border:1px solid var(--line); font-weight:600; }
.setup { display:grid; grid-template-columns: 1fr; gap: 4mm; margin-top: 6mm; }
.setup .card p { color:#C9D2E0; }
.grid-img { display:grid; grid-template-columns: 1fr 1fr; gap: 4mm; margin-top: 6mm; }
.grid-img img { width:100%; height: 100mm; object-fit: cover; border-radius: 2mm; border:1px solid var(--line); }
.thanks h1 { font-size: 46pt; }
`;

function shell(p, inner, n, total) {
  return `<section class="page">
  <div class="top"><div class="logo"><span class="sq"></span><span>BYTE<b>.INSIGHT</b></span></div><div class="mono">${p.code} · ${esc(p.title)}</div></div>
  ${inner}
  <div class="foot"><span>${esc(BRAND.handle)}</span><span class="mono">${String(n).padStart(2, '0')} / ${String(total).padStart(2, '0')}</span></div>
</section>`;
}

function pages(p, samples) {
  const list = [];
  // 1 Cover
  list.push(() => `<section class="page cover">
  <div class="top"><div class="logo"><span class="sq"></span><span>BYTE<b>.INSIGHT</b></span></div><div class="mono">AI PROMPT SYSTEM · v1.0</div></div>
  <div class="mid">
    <div class="kicker">${p.code} — System Prompt</div>
    <h1>${esc(p.title)}</h1>
    <div class="sub">${esc(p.subtitle)}</div>
    <div style="margin-top:10mm"><span class="pill">ChatGPT</span><span class="pill">Claude</span><span class="pill">Gemini</span></div>
  </div>
  <div class="code">${p.code.split('-')[1]}</div>
  <div class="lic">Produk ini untuk pemakaian pribadi pembeli. Dilarang menjual ulang, membagikan, atau menyebarkan file prompt dalam bentuk apa pun tanpa izin tertulis dari ${BRAND.name}.</div>
  <div class="foot"><span>${esc(BRAND.handle)}</span><span class="mono">01</span></div>
</section>`);
  // 2 About
  list.push((n, t) => shell(p, `<div style="margin-top:14mm"><div class="kicker">Tentang</div><h2>Apa ini?</h2>
    ${p.about.map((a) => `<p>${esc(a)}</p>`).join('')}
    <div class="cards">${p.edge.map(([h, d]) => `<div class="card"><h3>${esc(h)}</h3><p>${esc(d)}</p></div>`).join('')}</div></div>`, n, t));
  // 3 Download + steps 1-2
  const dl = BRAND.downloadUrl
    ? `<a class="dl" href="${esc(BRAND.downloadUrl)}">↓ Klik untuk unduh file prompt</a>`
    : `<div class="dl off">File prompt: <span class="mono">${esc(p.promptFile)}</span> (ada di dalam paket ini)</div>`;
  const stepHtml = (i) => `<div class="step"><div class="n">0${i + 1}</div><div><h3>${esc(p.steps[i][0])}</h3><p>${esc(p.steps[i][1])}</p>${i === 1 ? `<div class="chat"><div class="row"><span class="file">▣ ${esc(p.chatDemo.file)}</span></div><div class="row"><span class="tag acc">${esc(p.chatDemo.user)}</span><span>↵ kirim</span></div></div>` : ''}</div></div>`;
  list.push((n, t) => shell(p, `<div style="margin-top:14mm"><div class="kicker">Cara Pakai</div><h2>Mulai dalam 5 langkah</h2>${dl}<div style="margin-top:6mm">${stepHtml(0)}${stepHtml(1)}</div>
    <div class="card" style="margin-top:8mm"><h3>Yang kamu butuhkan</h3><p>1. Akun ChatGPT, Claude, atau Gemini yang bisa membaca gambar (versi gratis juga bisa).<br>2. Akses image model: Nano Banana (Gemini), ChatGPT Image, atau tool lain yang menerima foto lampiran.<br>3. ${esc(p.need)}</p></div></div>`, n, t));
  // 4 Steps 3-5 + outputs
  list.push((n, t) => shell(p, `<div style="margin-top:14mm"><div class="kicker">Cara Pakai</div>
    ${stepHtml(2)}
    <table class="out">${p.outputs.map((o) => `<tr><td>${esc(o[0])}</td><td>${esc(o[1])}</td><td>${esc(o[2])}</td></tr>`).join('')}</table>
    <div style="margin-top:4mm">${stepHtml(3)}${stepHtml(4)}</div></div>`, n, t));
  // 5 Setup permanent
  list.push((n, t) => shell(p, `<div style="margin-top:14mm"><div class="kicker">Bonus Setup</div><h2>Pasang sekali, pakai terus</h2>
    <p>Supaya tidak perlu menempel prompt setiap kali, simpan prompt sebagai instruksi tetap. Cukup ketik <span class="mono" style="color:var(--acc)">${esc(p.command)}</span> dan upload foto.</p>
    <div class="setup">
      <div class="card"><h3>ChatGPT — Custom GPT</h3><p>Explore GPTs → Create → Configure. Tempel isi prompt ke kolom Instructions. Beri nama, misalnya "${esc(p.title)}", lalu simpan sebagai Only me.</p></div>
      <div class="card"><h3>Claude — Project</h3><p>Projects → Create project. Buka "Set project instructions", tempel isi prompt, lalu simpan. Setiap chat baru di project itu langsung siap dipakai.</p></div>
      <div class="card"><h3>Gemini — Gem</h3><p>Gem manager → New Gem. Tempel isi prompt ke kolom Instructions, lalu simpan.</p></div>
    </div>
    <p style="margin-top:8mm;color:var(--mute);font-size:9.5pt">Catatan: proses generate gambar tetap dilakukan di chat terpisah (image model), sesuai langkah 04.</p></div>`, n, t));
  // 6 Notes
  list.push((n, t) => shell(p, `<div style="margin-top:14mm"><div class="kicker">Tips</div><h2>Catatan penting</h2><ol class="notes">${p.notes.map((x) => `<li>${esc(x)}</li>`).join('')}</ol></div>`, n, t));
  // 7 Samples (optional)
  if (samples.length) {
    list.push((n, t) => shell(p, `<div style="margin-top:14mm"><div class="kicker">Hasil</div><h2>Contoh hasil generate</h2><div class="grid-img">${samples.slice(0, 4).map((s) => `<img src="${s}">`).join('')}</div></div>`, n, t));
  }
  // 8 Thanks
  list.push((n, t) => shell(p, `<div class="thanks" style="margin-top:60mm"><div class="kicker">Terima kasih</div><h1>Selamat berkarya.</h1>
    <p style="margin-top:8mm;max-width:140mm">Terima kasih sudah memakai ${esc(p.title)}. Semoga prompt ini mempercepat kerjamu dan membuat foto produkmu naik kelas.</p>
    <p style="max-width:140mm">Kalau hasilnya bermanfaat, tag dan follow ${esc(BRAND.handle)} di Instagram & TikTok untuk prompt dan tools AI lainnya.</p>
    <div class="card" style="margin-top:14mm"><h3>Lisensi</h3><p>Gambar hasil generate boleh kamu pakai untuk keperluan pribadi maupun komersial. File prompt hanya untuk pembeli dan tidak boleh dijual ulang, dibagikan, atau dipublikasikan ulang tanpa izin tertulis dari ${BRAND.name}.</p></div></div>`, n, t));
  const total = list.length;
  return list.map((f, i) => f(i + 1, total)).join('\n');
}

(async () => {
  const browser = await chromium.launch();
  for (const p of PRODUCTS) {
    const dir = path.join(ROOT, p.slug);
    const md = fs.readFileSync(path.join(dir, p.promptFile.replace(/\.txt$/, '.md')), 'utf8');
    fs.writeFileSync(path.join(dir, p.promptFile), extractPrompt(md));

    const sDir = path.join(dir, 'contoh');
    const samples = fs.existsSync(sDir)
      ? fs.readdirSync(sDir).filter((f) => /\.(jpe?g|png|webp)$/i.test(f)).sort().map((f) => 'file://' + path.join(sDir, f))
      : [];

    const html = `<!DOCTYPE html><html lang="id"><head><meta charset="utf-8"><style>${CSS}</style></head><body>${pages(p, samples)}</body></html>`;
    const htmlPath = path.join(__dirname, `${p.slug}.html`);
    fs.writeFileSync(htmlPath, html);
    const page = await browser.newPage();
    await page.goto('file://' + htmlPath);
    await page.evaluate(() => document.fonts.ready);
    const out = path.join(dir, `BYTE-INSIGHT_${p.title.replace(/\s+/g, '-')}_Panduan.pdf`);
    await page.pdf({ path: out, format: 'A4', printBackground: true, preferCSSPageSize: true });
    await page.close();
    console.log('✓', path.relative(ROOT, out));
  }
  await browser.close();
})();
