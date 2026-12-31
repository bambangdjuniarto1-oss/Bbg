// Film "Claude Opus 5.6" — semua adegan digambar kode di canvas. renderAt(t) deterministik.
// Benang merah: satu kotak biru (piksel di logo Byte Insight) jadi kubus, layar, kepingan, satuan skor, lalu balik ke logo.
const W = 1080, H = 1920, C = { paper: '#F3F1EC', ink: '#0E0E10', ink2: '#1A1A1E', line: '#34343B', blue: '#1F4BFF', signal: '#FF5A1F', stone: '#E6E2D8', grey: '#5E5C57', fog: '#A3A09A' };
const cv = document.getElementById('c'), x = cv.getContext('2d');
const cl = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), mix = (a, b, k) => a + (b - a) * k, sg = (t, a, b) => cl((t - a) / (b - a));
const out = k => 1 - Math.pow(1 - k, 4), io = k => k < .5 ? 8 * k ** 4 : 1 - Math.pow(-2 * k + 2, 4) / 2, back = k => 1 + 2.2 * Math.pow(k - 1, 3) + 1.2 * Math.pow(k - 1, 2);
const rnd = n => { const s = Math.sin(n * 127.1 + 11.7) * 43758.5453; return s - Math.floor(s); };
const rect = (X, Y, w, h, f) => { x.fillStyle = f; x.fillRect(X, Y, w, h); };
const rr = (X, Y, w, h, r, f) => { x.beginPath(); x.roundRect(X, Y, w, h, r); x.fillStyle = f; x.fill(); };
function T(s, X, Y, size, o = {}) { x.save(); x.globalAlpha *= o.a ?? 1; x.font = `${o.w || 800} ${size}px ${o.f || 'Bricolage'}`; x.letterSpacing = (o.ls ?? (o.f ? 0 : -.03)) * size + 'px'; x.textAlign = o.al || 'left'; x.fillStyle = o.c || C.paper; x.textBaseline = 'alphabetic'; x.fillText(s, X, Y); const w = x.measureText(s).width; x.restore(); return w; }
const M = (s, X, Y, size, c, o = {}) => T(s.toUpperCase(), X, Y, size, { f: 'Plex Mono', w: 600, ls: .06, c, ...o });
const pop = (X, Y, k, fn) => { if (k <= 0) return; x.save(); x.translate(X, Y); x.scale(k, k); x.translate(-X, -Y); fn(); x.restore(); };
const clip = (X, Y, w, h, fn, r = 0) => { x.save(); x.beginPath(); x.roundRect(X, Y, w, h, r); x.clip(); fn(); x.restore(); };
const Bs = new Path2D('M27 17h14v66h-14z'), Bp = new Path2D('M52 39a22 22 0 1 1 0 44a22 22 0 1 1 0-44zM52 51a10 10 0 1 0 0 20a10 10 0 1 0 0-20z');
function mark(X, Y, s, tile, b, px) { x.save(); x.translate(X, Y); x.scale(s / 100, s / 100); x.beginPath(); x.roundRect(0, 0, 100, 100, 16); x.fillStyle = tile; x.fill(); x.fillStyle = b; x.fill(Bs); x.fill(Bp, 'evenodd'); if (px) { x.fillStyle = px; x.fillRect(64, 17, 15, 15); } x.restore(); }
const centang = (X, Y, s, c) => { x.strokeStyle = c; x.lineWidth = s * .16; x.lineCap = 'butt'; x.beginPath(); x.moveTo(X - s * .32, Y + s * .02); x.lineTo(X - s * .08, Y + s * .26); x.lineTo(X + s * .34, Y - s * .24); x.stroke(); };
const kursor = (X, Y, s = 1) => { x.save(); x.translate(X, Y); x.scale(s, s); x.beginPath(); [[0, 0], [0, 50], [12, 39], [20, 58], [30, 54], [22, 35], [38, 35]].forEach(p => x.lineTo(...p)); x.closePath(); x.fillStyle = C.ink; x.strokeStyle = '#fff'; x.lineWidth = 6; x.lineJoin = 'round'; x.stroke(); x.fill(); x.restore(); };

let A; // aset: laut1[], laut2[], kode, vo
window.siap = async a => { A = a; await Promise.all(['800 90px Bricolage', '700 40px Plex', '600 40px Plex', '600 20px "Plex Mono"', '500 20px "Plex Mono"'].map(f => document.fonts.load(f)));
  gambarPuzzle(); A.samp = document.createElement('canvas'); };
const IMG = {}; window.muat = async (k, u) => { const i = new Image(); i.src = u; await i.decode(); IMG[k] = i; };

// ---------- 1. LAUT -> KODE ----------
const CW = 18, CH = 30, NX = 60, NY = 64;
function laut(t) {
  const im = IMG.laut; if (!im) return; x.drawImage(im, 0, 0, W, H);
  if (t < 1.8) { const g = x.createLinearGradient(0, 0, 0, 900); g.addColorStop(0, 'rgba(10,10,20,.5)'); g.addColorStop(1, 'rgba(10,10,20,0)'); x.fillStyle = g; x.fillRect(0, 0, W, 900);
    ['Laut ini', 'nggak pernah', 'ada.'].forEach((s, i) => { const k = out(sg(t, -.7 + i * .1, -.15 + i * .1)); clip(0, 262 + i * 142, W, 160, () => T(s, 72, 380 + i * 142 + (1 - k) * 150, 146, { c: '#fff', ls: -.035 })); }); }
  const f = sg(t, 1.72, 2.75); if (f <= 0) return;
  const s = A.samp; s.width = NX; s.height = NY; const q = s.getContext('2d', { willReadFrequently: true }); q.drawImage(im, 0, 0, NX, NY); const d = q.getImageData(0, 0, NX, NY).data;
  const m = sg(t, 2.9, 3.7), fr = NY - f * (NY + 16), sc = Math.floor(t * 9);
  x.font = `600 27px "Plex Mono"`; x.textAlign = 'left'; x.textBaseline = 'top'; x.letterSpacing = '0px';
  for (let j = 0; j < NY; j++) { const ln = A.kode[(j + sc) % A.kode.length]; for (let i = 0; i < NX; i++) {
    const e = j - fr - rnd(i * 7.3 + j * 91) * 14; if (e < 0) continue; const o = (j * NX + i) * 4; let r = d[o], g = d[o + 1], b = d[o + 2]; const kub = b > 120 && b > r * 1.9 && b > g * 1.9;
    x.fillStyle = e < 1.6 ? C.blue : C.ink; x.fillRect(i * CW, j * CH, CW + .5, CH + .5); if (e < 1.6) continue;
    const c = ln[i] || (kub ? '#' : ' '); if (c === ' ') continue;
    if (!kub) { r = mix(cl(r * 1.25, 40, 255), 96, m); g = mix(cl(g * 1.25, 40, 255), 96, m); b = mix(cl(b * 1.25, 40, 255), 106, m); } else { r = 60; g = 100; b = 255; }
    x.fillStyle = `rgb(${r | 0},${g | 0},${b | 0})`; x.fillText(c, i * CW, j * CH + 1); } }
}

// ---------- 2. RILIS ----------
function rilis(t) {
  rect(0, 0, W, H, C.blue); const k = out(sg(t, 4.55, 5.1));
  clip(0, 300, W, 190, () => T('Claude Opus', 66, 450 + (1 - k) * 170, 164, { c: '#fff', ls: -.045 }));
  const z = mix(1.04, 1, out(sg(t, 4.5, 7))); x.save(); x.translate(60, 1010); x.scale(z, z);
  x.font = '800 640px Bricolage'; x.letterSpacing = '-32px'; const w5 = x.measureText('5.').width, r = io(sg(t, 5.55, 6.15));
  x.beginPath(); x.rect(-60, -510, 1100, 560); x.clip(); const y0 = (1 - out(sg(t, 4.6, 5.2))) * 560;
  T('5.', 0, y0, 640, { c: '#fff', ls: -.05 }); T('5', w5, y0 - r * 600, 640, { c: 'rgba(255,255,255,.45)', ls: -.05 }); T('6', w5, y0 + (1 - r) * 600, 640, { c: '#fff', ls: -.05 }); x.restore();
  const a = out(sg(t, 6.75, 7.15)); x.save(); x.globalAlpha = a; x.translate(0, (1 - a) * 30); rect(72, 1096, 936, 3, 'rgba(255,255,255,.5)'); M('Rilis', 72, 1150, 24, 'rgba(255,255,255,.75)'); T('21 Des 2026', 72, 1222, 64, { c: '#fff' }); x.restore();
  const b = out(sg(t, 8.85, 9.25)); x.save(); x.globalAlpha = b; x.translate(0, (1 - b) * 30); M('Input / output, 1 jt token', 560, 1150, 24, 'rgba(255,255,255,.75)'); T('$4 / $20', 560, 1222, 64, { c: '#fff' });
  const s = sg(t, 9.7, 9.95); pop(690, 1290, back(s), () => { rr(560, 1254, 290, 58, 0, C.ink); M('Harga tetap', 584, 1293, 26, '#fff'); }); x.restore();
}

// ---------- 3. KOMPUTER ----------
const LOG = ['[ 0.00] memulai cpu virtual', '[ 0.41] memori 128 MB ... ok', '[ 1.08] memuat kernel linux', '[ 2.96] disk: /dev/vda ... ok', '[ 5.20] layar 1024x768', '[ 7.77] menjalankan desktop'];
const KODEVM = ['class CPU {', '  constructor(mem) {', '    this.reg = new Int32Array(32)', '    this.pc = 0x80000000', '  }', '  step() {', '    const op = this.mem.r32(this.pc)', '    switch (op & 0x7f) {', '      case 0x33: return this.alu(op)', '      case 0x03: return this.load(op)', '      case 0x63: return this.branch(op)', '    }', '  }', '}', 'const vm = new CPU(ram)', 'while (true) vm.step()'];
function jendela(X, Y, w, h, judul, o = 1) { x.save(); x.globalAlpha *= o; rr(X, Y, w, h, 18, C.ink2); x.save(); x.beginPath(); x.roundRect(X, Y, w, 64, [18, 18, 0, 0]); x.fillStyle = '#26262C'; x.fill(); x.restore();
  for (let i = 0; i < 3; i++) { x.beginPath(); x.arc(X + 34 + i * 30, Y + 32, 9, 0, 7); x.fillStyle = '#4A4A54'; x.fill(); } T(judul, X + 136, Y + 42, 28, { f: 'Plex', w: 600, c: C.paper }); x.restore(); }
const jam = s => { s = Math.max(0, s); return `${String(Math.floor(s / 60)).padStart(2, '0')}:${String(Math.floor(s % 60)).padStart(2, '0')}`; };
function desktop(X, Y, w, h, t, t0) { clip(X, Y, w, h, () => { const k = sg(t, t0, t0 + .25); x.globalAlpha = k; const im = IMG.wall; x.drawImage(im, 0, 330, 720, 720 * h / w, X, Y, w, h); rect(X, Y + h - 46, w, 46, 'rgba(14,14,16,.85)'); rect(X + 14, Y + h - 36, 26, 26, C.blue); M('10:42', X + w - 96, Y + h - 14, 22, '#fff');
    const w1 = back(sg(t, t0 + .3, t0 + .6)); pop(X + 240, Y + 150, w1, () => { rr(X + 40, Y + 36, 400, 236, 8, C.ink); rect(X + 40, Y + 36, 400, 34, '#33333B'); M('terminal', X + 54, Y + 60, 18, C.fog); ['$ uname', 'Linux', '$ echo halo', 'halo', '$ _'].forEach((s, i) => { if (t > t0 + .6 + i * .16) T(s, X + 58, Y + 106 + i * 34, 25, { f: 'Plex Mono', w: 500, c: i % 2 ? C.paper : '#8EA5FF' }); }); });
    const w2 = back(sg(t, t0 + .55, t0 + .85)); pop(X + 650, Y + 190, w2, () => { rr(X + 520, Y + 86, 300, 200, 8, C.paper); rect(X + 520, Y + 86, 300, 34, C.stone); M('berkas', X + 534, Y + 110, 18, C.grey); for (let i = 0; i < 6; i++) rr(X + 546 + (i % 3) * 88, Y + 140 + Math.floor(i / 3) * 70, 60, 46, 5, i === 1 ? C.signal : C.blue); }); }, 0); }
function komputer(t) {
  rect(0, 0, W, H, C.ink); M('Tes 1 · komputer di dalam browser', 72, 296, 27, C.fog); M('ilustrasi', 1008, 296, 22, '#77777F', { al: 'right' }); const sp = io(sg(t, 16.95, 17.45)), X = 72, w = 936;
  // jendela 5.6 (yang utama)
  const y = mix(334, 756, sp), h = mix(860, 452, sp); const e = out(sg(t, 11.6, 12.1)); x.save(); x.translate(0, (1 - e) * 200); x.globalAlpha = e;
  jendela(X, y, w, h, sp > .5 ? 'Claude Opus 5.6' : 'komputer-virtual.html');
  clip(X, y + 64, w, h - 64, () => {
    if (t < 17.3) { const n = Math.max(0, (t - 12) * 78); let u = 0; KODEVM.forEach((s, i) => { const a = Math.min(s.length, Math.floor(n - u)); u += s.length; if (a > 0) { T(String(i + 1).padStart(2, ' '), X + 32, y + 118 + i * 41, 27, { f: 'Plex Mono', w: 500, c: '#55555F', a: 1 - sp }); T(s.slice(0, a), X + 90, y + 118 + i * 41, 27, { f: 'Plex Mono', w: 500, c: /class|const|case|switch|while|return/.test(s) ? '#8EA5FF' : C.paper, a: 1 - sp }); if (a < s.length) rect(X + 90 + a * 16.2, y + 94 + i * 41, 16, 31, C.blue); } }); }
    if (t > 17.2 && t < 19.1) LOG.forEach((s, i) => { if (t > 17.4 + i * .24) T(s, X + 34, y + 122 + i * 46, 31, { f: 'Plex Mono', w: 500, c: C.paper }); });
    if (t >= 19) desktop(X, y + 64, w, h - 64, t, 19); });
  x.restore();
  // hitung mundur: besar saat "10 menit", lalu nempel di tiap jendela
  const b = sg(t, 15.05, 15.35); if (b > 0 && sp < 1) { x.save(); x.globalAlpha = 1 - sg(t, 16.95, 17.15); const k = back(b); pop(540, 830, k, () => { rr(180, 660, 720, 300, 0, C.blue); T(jam(600 - Math.max(0, t - 15.5) * 26), 540, 878, 236, { c: '#fff', al: 'center', ls: -.05 }); M('batas waktu', 540, 930, 26, '#fff', { al: 'center' }); }); x.restore(); }
  if (sp > 0) { x.save(); x.globalAlpha = sp; const j = jam(600 - 40 - (t - 17) * 95); T(j, X + w - 28, y + 44, 32, { f: 'Plex Mono', w: 600, c: '#8EA5FF', al: 'right' });
    // 5.5 menyerah
    const off = sg(t, 18.05, 18.3), hh = 380; x.translate(0, (1 - sp) * -120); jendela(X, 334, w, hh, 'Claude Opus 5.5', 1 - off * .45); T(jam(Math.max(262, 560 - (t - 17) * 290)), X + w - 28, 378, 32, { f: 'Plex Mono', w: 600, c: C.fog, al: 'right' });
    const ket = '> batas waktunya nggak cukup.'; T(ket.slice(0, Math.floor(sg(t, 17.35, 17.95) * ket.length)), X + 34, 460, 33, { f: 'Plex Mono', w: 500, c: C.fog });
    pop(X + w / 2, 590, back(sg(t, 18.1, 18.4)), () => { rect(X + w / 2 - 290, 532, 580, 116, C.signal); T('Tidak selesai', X + w / 2, 612, 74, { al: 'center', c: '#fff' }); }); x.restore(); }
  // 3 dari 5
  for (let i = 0; i < 5; i++) { const k = back(sg(t, 20.1 + i * .1, 20.4 + i * .1)); pop(112 + i * 96, 1278, k, () => { if (i < 3) { rect(72 + i * 96, 1238, 80, 80, C.blue); centang(112 + i * 96, 1278, 58, '#fff'); } else { x.strokeStyle = '#55555F'; x.lineWidth = 5; x.strokeRect(74.5 + i * 96, 1240.5, 75, 75); } }); }
  const q = out(sg(t, 20.5, 20.8)); if (q) { T('3 dari 5', 1008, 1300, 92, { al: 'right', a: q }); }
}

// ---------- 4. PUZZLE ----------
let PZ, PC = []; const N = 5, P = 144;
function gambarPuzzle() { const c = PZ = document.createElement('canvas'); c.width = c.height = 720; const g = c.getContext('2d'); let l = g.createLinearGradient(0, 0, 0, 430); l.addColorStop(0, '#1B2A78'); l.addColorStop(.55, '#D9566B'); l.addColorStop(1, '#FFC27A'); g.fillStyle = l; g.fillRect(0, 0, 720, 720);
  g.fillStyle = '#FFE9BE'; g.beginPath(); g.arc(500, 250, 74, 0, 7); g.fill(); for (let i = 0; i < 40; i++) { g.fillStyle = 'rgba(255,255,255,.7)'; g.fillRect(rnd(i) * 720, rnd(i + 99) * 150, 3, 3); }
  g.fillStyle = 'rgba(255,220,190,.5)'; [[60, 210, 230], [150, 236, 200], [430, 330, 260], [20, 330, 180]].forEach(([a, b, w]) => { g.beginPath(); g.roundRect(a, b, w, 15, 8); g.fill(); });
  g.fillStyle = '#54376F'; g.beginPath(); g.moveTo(-20, 470); g.quadraticCurveTo(140, 400, 236, 190); g.lineTo(262, 204); g.lineTo(290, 188); g.quadraticCurveTo(390, 400, 620, 470); g.fill(); g.fillStyle = '#6E4683'; g.beginPath(); g.moveTo(262, 204); g.lineTo(290, 188); g.quadraticCurveTo(390, 400, 620, 470); g.lineTo(330, 470); g.fill();
  g.fillStyle = 'rgba(255,214,196,.85)'; [[262, 164, 24], [284, 134, 32], [318, 104, 40], [362, 82, 30]].forEach(([a, b, r]) => { g.beginPath(); g.arc(a, b, r, 0, 7); g.fill(); });
  const col = ['#2B4A5E', '#2F6B5E', '#3E8A5B', '#63A551', '#8FBF4B', '#5B9A4A', '#2F7A4F', '#1E5A48', '#123F3C']; col.forEach((k, i) => { const y = 432 + i * 34; g.fillStyle = k; g.beginPath(); g.moveTo(0, y + Math.sin(i * 1.7) * 16); g.bezierCurveTo(200, y - 34 + i * 5, 420, y + 48 - i * 4, 720, y - 12 + Math.cos(i) * 18); g.lineTo(720, 720); g.lineTo(0, 720); g.fill(); g.strokeStyle = 'rgba(255,225,160,.55)'; g.lineWidth = 3; g.stroke(); });
  g.fillStyle = '#7A3B2E'; g.fillRect(126, 520, 84, 50); g.fillStyle = '#C4552F'; g.beginPath(); g.moveTo(106, 526); g.lineTo(168, 472); g.lineTo(230, 526); g.fill(); g.fillStyle = '#FFD98A'; g.fillRect(156, 538, 24, 32);
  for (const [a, b, s] of [[560, 640, 1.25], [630, 610, .95]]) { g.strokeStyle = '#1B2A2E'; g.lineWidth = 11 * s; g.beginPath(); g.moveTo(a, b + 80); g.quadraticCurveTo(a + 6, b - 40, a - 22 * s, b - 150 * s); g.stroke(); for (let i = 0; i < 7; i++) { const q = -2.9 + i * .47; g.lineWidth = 9 * s; g.beginPath(); g.moveTo(a - 22 * s, b - 150 * s); g.quadraticCurveTo(a - 22 * s + Math.cos(q) * 55 * s, b - 160 * s + Math.sin(q) * 60 * s, a - 22 * s + Math.cos(q) * 98 * s, b - 126 * s + Math.sin(q) * 52 * s); g.stroke(); } }
  const S = (i, j, v) => rnd(i * 3.1 + j * 17 + v * 50) > .5 ? 1 : -1;
  for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) { const p = new Path2D(), a = i * P, b = j * P, sisi = (x0, y0, x1, y1, s) => { if (!s) return p.lineTo(x1, y1); const dx = x1 - x0, dy = y1 - y0, nx = dy, ny = -dx, q = (u, v) => [x0 + dx * u + nx * v * s, y0 + dy * u + ny * v * s];
      p.lineTo(...q(.38, 0)); p.bezierCurveTo(...q(.45, .03), ...q(.3, .22), ...q(.5, .23)); p.bezierCurveTo(...q(.7, .22), ...q(.55, .03), ...q(.62, 0)); p.lineTo(x1, y1); };
    p.moveTo(a, b); sisi(a, b, a + P, b, j ? -S(i, j, 0) : 0); sisi(a + P, b, a + P, b + P, i < N - 1 ? S(i + 1, j, 1) : 0); sisi(a + P, b + P, a, b + P, j < N - 1 ? S(i, j + 1, 0) : 0); sisi(a, b + P, a, b, i ? -S(i, j, 1) : 0); p.closePath();
    PC.push({ p, i, j, r: rnd(i * 5 + j * 31 + 4) }); }
  PC.sort((a, b) => a.r - b.r).forEach((o, n) => { o.n = n; const an = n * 2.399; o.sx = 540 + Math.cos(an) * (300 + rnd(n) * 70) - (o.i + .5) * P; o.sy = 815 + Math.sin(an) * (270 + rnd(n + 40) * 95) - (o.j + .5) * P; }); }
function keping(o, X, Y, s = 1, angkat = 0) { x.save(); x.translate(X, Y); x.scale(s, s); if (angkat) { x.shadowColor = 'rgba(14,14,16,.45)'; x.shadowBlur = 40; x.shadowOffsetY = 24; } x.fillStyle = '#888'; x.fill(o.p); x.shadowColor = 'transparent'; x.clip(o.p); x.drawImage(PZ, 0, 0); x.restore(); x.save(); x.translate(X, Y); x.scale(s, s); x.lineWidth = 2.5; x.strokeStyle = 'rgba(14,14,16,.5)'; x.stroke(o.p); x.restore(); }
function puzzle(t) {
  rect(0, 0, W, H, C.paper); M('Tes 2 · puzzle pakai mouse', 72, 296, 27, C.grey); M('ilustrasi', 1008, 296, 22, C.grey, { al: 'right' }); const g = io(sg(t, 25.62, 26.05)), BX = 180, BY = 410;
  if (g < 1) { x.save(); x.globalAlpha = 1 - g; x.lineWidth = 4; x.strokeStyle = '#C9C4B8'; x.setLineDash([14, 12]); x.strokeRect(BX, BY, 720, 720); x.setLineDash([]); let cur = null; const t0 = 22.5, dt = .115;
    const L = PC.map(o => { const k = sg(t, t0 + o.n * dt, t0 + o.n * dt + .3); return { o, k }; }); L.filter(l => l.k >= 1).forEach(l => keping(l.o, BX, BY));
    [...L].reverse().filter(l => l.k <= 0).forEach(l => { const m = out(sg(t, 21.85 + l.o.n * .012, 22.3 + l.o.n * .012)); keping(l.o, mix(BX, l.o.sx, m), mix(BY, l.o.sy, m)); });
    L.filter(l => l.k > 0 && l.k < 1).forEach(l => { const e = io(l.k), a = mix(l.o.sx, BX, e), b = mix(l.o.sy, BY, e); keping(l.o, a, b, 1, 1); cur = cur || [a + (l.o.i + .5) * P, b + (l.o.j + .5) * P]; });
    if (!cur) cur = t < 23 ? [mix(980, 560, out(sg(t, 21.9, 22.5))), mix(1300, 760, out(sg(t, 21.9, 22.5)))] : [780, 1010]; kursor(...cur, 1.5);  x.restore(); }
  if (g > 0) [0, 1].forEach(r => { const y0 = r ? 800 : 340, a = r ? sg(t, 27.35, 27.6) : g; if (!a) return; x.save(); x.globalAlpha = a; T(r ? 'Opus 5.6' : 'Opus 5.5', 72, y0 + 92, 84, { c: r ? C.blue : C.grey });
    T(r ? `${Math.floor(cl((t - 27.75) / .19 + 1, 0, 5))}/5` : '0/5', 1008, y0 + 100, 150, { c: r ? C.blue : C.grey, al: 'right' });
    for (let i = 0; i < 5; i++) { const X = 72 + i * 192, Y = y0 + 150, k = r ? back(sg(t, 27.6 + i * .19, 27.85 + i * .19)) : back(sg(t, 25.95 + i * .09, 26.25 + i * .09)); rect(X, Y, 168, 168, C.stone); if (r) { pop(X + 84, Y + 84, k, () => { x.drawImage(PZ, X, Y, 168, 168); }); if (k > .9) { rect(X + 112, Y + 112, 56, 56, C.blue); centang(X + 140, Y + 140, 40, '#fff'); } }
      else { x.save(); x.filter = 'grayscale(1)'; x.globalAlpha *= cl(k); PC.forEach(o => { if (rnd(o.n * 3 + i * 13) > .56) keping(o, X, Y, 168 / 720); }); x.restore(); } }
    T(r ? 'Selesai dalam 13–17 menit' : 'Nggak ada yang selesai', 72, y0 + 388, 40, { f: 'Plex', w: 700, c: r ? C.ink : C.grey, a: r ? sg(t, 28.6, 28.8) : 1 }); x.restore(); });
}

// ---------- 5. SKOR ----------
const SK = [['Claude', 'Opus 5.6', 65], ['Claude', 'Fable 5.2', 62], ['GPT-6.3', 'Astra', 61], ['Gemini 4', 'Neon', 59], ['Claude', 'Opus 5.5', 55]];
function skor(t) {
  rect(0, 0, W, H, C.ink); M('AA Intelligence Index v5.1', 72, 296, 27, C.fog); M('1 kotak = 1 poin', 1008, 296, 22, '#77777F', { al: 'right' }); const hi = io(sg(t, 33.95, 34.4)), by = 1196;
  clip(0, 330, W, 1100, () => SK.forEach(([a, b, v], c) => { const X = 72 + c * 194; let n = 0; for (let i = 0; i < v; i++) { const t0 = 30.1 + c * .3 + i * .034, k = sg(t, t0, t0 + .34); if (!k) break; const e = k * k, Y = by - (Math.floor(i / 4) + 1) * 40; if (k >= 1) n++; rect(X + (i % 4) * 40, mix(280, Y, e), 35, 35, c ? (hi > 0 ? `rgb(${mix(150, 58, hi)},${mix(147, 58, hi)},${mix(142, 66, hi)})` : '#96938E') : C.blue); }
    const top = by - Math.ceil(v / 4) * 40; if (n) { const big = c ? 0 : hi; T(String(n), X, top - 22, mix(74, 146, big), { c: c ? mix(1, 0, hi) > .5 ? C.paper : '#8A8A92' : '#fff' }); }
    const l = out(sg(t, 29.9 + c * .08, 30.3 + c * .08)); T(a, X, by + 48, 35, { f: 'Plex', w: 700, c: c && hi > .5 ? C.fog : '#fff', a: l }); T(b, X, by + 88, 35, { f: 'Plex', w: 700, c: c && hi > .5 ? C.fog : '#fff', a: l }); }));
}

// ---------- 6. TAPI ----------
function tapi(t) {
  rect(0, 0, W, H, C.signal); const u = io(sg(t, 41.45, 41.95)); x.save(); x.globalAlpha = 1 - sg(t, 41.3, 41.5); x.translate(0, -u * 200);
  ['Bukan juara', 'di semua hal.'].forEach((s, i) => { const k = out(sg(t, 36.2 + i * .12, 36.6 + i * .12)); clip(0, 268 + i * 120, W, 136, () => T(s, 68, 372 + i * 120 + (1 - k) * 140, 126, { c: C.ink, ls: -.04 })); });
  M('AutomationBench 1.5 · otomasi bisnis', 72, 580, 27, C.ink, { a: sg(t, 38.1, 38.4) });
  [['Gemini 4 Neon', 71, C.ink, 39.3], ['Claude Opus 5.6', 63, '#fff', 38.4]].forEach(([n, v, c, t0], i) => { const Y = 640 + i * 310, k = out(sg(t, t0, t0 + .9)); if (!k) return; T(n, 72, Y + 64, 60, { c }); T(Math.round(v * k) + '%', 1008, Y + 82, 132, { c, al: 'right' }); rect(72, Y + 112, 936, 116, 'rgba(14,14,16,.14)'); rect(72, Y + 112, 936 * v / 100 * k, 116, c); }); x.restore();
  if (u > 0) { x.save(); x.translate(0, (1 - u) * 900); T('Siapa yang', 68, 372, 126, { c: C.ink, ls: -.04 }); T('ngetes?', 68, 492, 126, { c: C.ink, ls: -.04 }); rect(72, 560, 936, 650, C.ink);
    [['Komputer virtual', 'Anthropic', 1], ['Puzzle', 'Anthropic', 1], ['Indeks kecerdasan', 'Artificial Analysis', 0]].forEach(([a, b, own], i) => { const Y = 560 + i * 216; if (i) rect(112, Y, 856, 3, C.line); const k = out(sg(t, 42 + i * .32, 42.4 + i * .32)); M(a, 112, Y + 74, 27, C.fog, { a: k }); clip(100, Y + 88, 880, 100, () => T(b, 112, Y + 158 + (1 - k) * 90, 76, { c: own ? C.signal : '#fff' })); }); x.restore(); }
}

// ---------- 7. AKHIR ----------
function akhir(t) {
  const e = io(sg(t, 49.75, 50.3)); if (IMG.laut2) x.drawImage(IMG.laut2, 0, 0, W, H); const g = x.createLinearGradient(0, 0, 0, 1000); g.addColorStop(0, 'rgba(8,8,16,.55)'); g.addColorStop(1, 'rgba(8,8,16,0)'); x.fillStyle = g; x.fillRect(0, 0, W, 1000);
  ['Berani', 'serahin kerjaan', 'ke AI?'].forEach((s, i) => { const k = out(sg(t, 45.1 + i * .13, 45.6 + i * .13)); clip(0, 262 + i * 128, W, 146, () => T(s, 68, 372 + i * 128 + (1 - k) * 150, 130, { c: '#fff', ls: -.04 })); });
  [['BERANI', C.blue, 48.15], ['BELUM', C.signal, 48.75]].forEach(([s, c, t0], i) => pop(301 + i * 478, 1340, back(sg(t, t0, t0 + .3)), () => { rect(72 + i * 478, 1262, 458, 156, c); T(s, 301 + i * 478, 1374, 100, { al: 'center', c: '#fff' }); }));
  if (e > 0) { rect(0, H * (1 - e), W, H, C.ink); if (e >= 1 || t > 50.1) { const s = 300, X = 390, Y = 560, k = out(sg(t, 50.15, 50.55)); x.save(); x.globalAlpha = k; mark(X, Y, s, C.paper, C.ink, null); T('byte insight', 540, 1010, 128, { al: 'center', ls: -.035 }); T('@ai.byteinsight', 540, 1082, 44, { al: 'center', f: 'Plex', w: 600, c: C.fog });
      T('Visual: kode yang ditulis Claude Opus 5.6', 540, 1220, 31, { al: 'center', f: 'Plex', w: 600, c: C.paper }); T('Suara: AI (Supertonic 3)', 540, 1264, 31, { al: 'center', f: 'Plex', w: 600, c: C.paper }); T('Sumber: Anthropic, Artificial Analysis', 540, 1308, 31, { al: 'center', f: 'Plex', w: 600, c: C.fog }); x.restore();
      const q = io(sg(t, 50.3, 50.85)), z = mix(150, 45, q); x.save(); x.translate(mix(-120, X + 192 + 22.5, q), mix(1300, Y + 51 + 22.5, q) - Math.sin(q * 3.14) * 260); x.rotate((1 - q) * -4.7); rect(-z / 2, -z / 2, z, z, C.blue); x.restore(); } }
}

// ---------- susunan ----------
const AD = [[0, laut], [4.42, rilis, C.blue, 540, 1010], [11.6, komputer, C.ink, 700, 930], [21.72, puzzle, C.paper, 300, 1278], [29.6, skor, C.ink, 540, 1040], [36.02, tapi, C.signal, 150, 900], [44.88, akhir, C.ink, 540, 1200]];
function caption(t) { let s = null, l0; for (const l of A.vo.lines) { if (t < l.t0 - .06 || t > l.t1 + .22) continue; const n = l.cap.reduce((a, b) => a + b.length, 0); let u = l.t0; for (const c of l.cap) { const d = (l.t1 - l.t0) * c.length / n; if (t >= u - .06) { s = c; l0 = u; } u += d; } }
  if (!s || t < 1.7 || t > 49.7 || s.startsWith('Jawab')) return; x.save(); x.font = '700 45px Plex'; x.letterSpacing = '0px'; const w = x.measureText(s).width, k = out(sg(t, l0 - .06, l0 + .12)); x.translate(0, (1 - k) * 14); rect(540 - w / 2 - 30, 1392, w + 60, 88, t > 44.9 || t < 4.42 ? C.paper : t > 4.42 && t < 11.6 ? C.ink : (t > 21.72 && t < 29.6) || t > 36.02 ? C.ink : C.paper);
  T(s, 540, 1452, 45, { f: 'Plex', w: 700, al: 'center', c: (t < 4.42 || t > 44.9 || (t >= 11.6 && t < 21.72) || (t >= 29.6 && t < 36.02)) ? C.ink : '#fff' }); x.restore(); }
function kepala(t) { if (t > 49.75 || (t > 2.1 && t < 4.42)) return; const i = AD.filter(a => a[0] <= t).length - 1, d = i === 3 || i === 5 ? C.ink : '#fff'; mark(72, 158, 58, d, d === C.ink ? [C.paper, , C.signal][0] : C.ink, C.blue); if (i === 5) mark(72, 158, 58, C.ink, C.paper, C.blue); T('byte insight', 146, 202, 46, { c: d, ls: -.035 }); if (i) M('Byte Brief', 1008, 198, 25, d, { al: 'right' }); }
window.renderAt = t => { x.setTransform(1, 0, 0, 1, 0, 0); x.globalAlpha = 1; rect(0, 0, W, H, C.ink); const i = AD.filter(a => a[0] <= t).length - 1; AD[i][1](t); kepala(t); caption(t);
  const nx = AD[i + 1]; if (nx) { const k = sg(t, nx[0] - .34, nx[0]); if (k > 0) { const e = k ** 3, s = mix(30, 2700, e); x.save(); x.translate(mix(nx[3], 540, e), mix(nx[4], 960, e)); x.rotate((1 - k) * .9); rect(-s / 2, -s / 2, s, s, nx[2]); x.restore(); } } };
