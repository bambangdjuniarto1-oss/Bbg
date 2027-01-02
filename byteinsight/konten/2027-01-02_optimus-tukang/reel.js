// Reels dari 6 klip: 5 video AI (@Optimus_RH) + 1 asli (Musk). node reel.js <dir klip 1-6.mp4> <workdir> <master.mp4> (lalu enkode.sh)
const { chromium } = require('playwright'), fs = require('fs'), { execFileSync } = require('child_process'); const { FONTCSS, BASE } = require('../../engine/brand.js'); const [, , src, wd, out] = process.argv;
const Y = 500, H = 1300, INK = '#0E0E10';
// [klip, mulai, lama, filter potong ke 1080x1300]
const K = [
  [1, .1, 3.9, `crop=1020:900:30:0,scale=1080:-2:flags=lanczos,pad=1080:${H}:0:0:0x0E0E10`],
  [2, .5, 3.8, 'crop=718:864:181:190'],
  [3, .6, 4.6, "crop=754:908:64:192"],
  [4, 0, 4, "crop=754:908:'52+110*t/4':192"],
  [5, .3, 5.5, "crop=734:883:172:247"],
  [6, 0, 7.4, 'crop=606:728:330:235'],
  [4, 6.7, 4.4, "crop=754:908:'200-60*t/4.4':192"]].map(k => [k[0], k[1], k[2], /pad=/.test(k[3]) ? k[3] : k[3] + `,scale=1080:${H}:flags=lanczos,unsharp=5:5:.5:3:3:0`]);
const T = [0]; K.forEach(k => T.push(+(T[T.length - 1] + k[2]).toFixed(3))); const DUR = T[K.length];
const logo = s => `<svg width=${s} height=${s} viewBox="0 0 100 100"><rect width=100 height=100 rx=17 fill="#fff"/><path fill="#0E0E10" d="M27 17h14v66h-14z"/><path fill="#0E0E10" fill-rule="evenodd" d="M52 39a22 22 0 1 0 0 44a22 22 0 1 0 0-44zM52 51a10 10 0 1 1 0 20a10 10 0 1 1 0-20z"/><rect x=64 y=17 width=15 height=15 fill="#1F4BFF"/></svg>`;
const hl = (s, c, t) => s.replace(/\*(.+?)\*/g, `<span style="background:${c};color:${t};padding:0 14px 6px;white-space:nowrap">$1</span>`);
const kepala = (lbl, j, asli) => `<div style="position:absolute;left:0;right:0;top:0;height:${Y}px;background:${INK}"></div><div style="position:absolute;left:60px;right:60px;top:150px;display:flex;justify-content:space-between;align-items:center;color:#fff"><div style="display:flex;gap:14px;align-items:center">${logo(52)}<span class=h style="font-size:42px;font-weight:700;letter-spacing:-.045em">byte insight</span></div><span class=mono style="font-size:25px;font-weight:600;letter-spacing:.02em;padding:9px 16px;background:${asli ? '#1F4BFF' : '#FF5A1F'};color:${asli ? '#fff' : INK}">${lbl}</span></div><div class=h style="position:absolute;left:60px;right:40px;top:244px;height:236px;display:flex;align-items:center;color:#fff;font-size:88px;font-weight:800;letter-spacing:-.045em;line-height:1.14"><div>${hl(j, asli ? '#1F4BFF' : '#FF5A1F', asli ? '#fff' : INK)}</div></div>`;
const not = (t, y = 1330, z = 50, w = 880) => `<div style="position:absolute;left:60px;top:${y}px;width:${w}px;background:#fff;color:${INK};border-left:12px solid #1F4BFF;padding:20px 30px 25px;box-sizing:border-box"><div class=h style="font-size:${z}px;font-weight:700;letter-spacing:-.03em;line-height:1.14">${t.replace(/\*(.+?)\*/g, '<span style="color:#1F4BFF">$1</span>')}</div></div>`;
const AI = 'Video AI: @Optimus_RH', cap = `<div style="position:absolute;left:652px;top:${Y}px;width:428px;height:452px;background:#FF5A1F;color:${INK};display:flex;flex-direction:column;justify-content:center;padding-left:34px;box-sizing:border-box"><div class=h style="font-size:150px;font-weight:800;letter-spacing:-.06em;line-height:.88">Video<br>AI</div><div class=mono style="font-size:28px;font-weight:600;margin-top:30px">Bukan rekaman asli</div></div>`;
const L = [
  [T[0], T[1], kepala(AI, 'Robot Tesla gantikan<br>*tukang bangunan?*') + cap],
  [T[1], T[2], kepala(AI, 'Pasang paving,<br>*satu per satu*')],
  [T[2], T[3], kepala(AI, 'Pasang dinding gipsum,<br>*pakai egrang*')],
  [T[3], T[4], kepala(AI, 'Gelar karpet,<br>*kompak barengan*')],
  [T[4], T[5], kepala(AI, 'Gotong pipa bareng,<br>*ada yang numpang jalan*')],
  [T[5], T[6], kepala('Video asli: Tesla', 'Nah, cuma ini<br>*yang asli*', 1)],
  [T[6], DUR, kepala(AI, 'Pekerjaan mana yang<br>*boleh diambil robot?*')],
  [.35, T[1], not('Lima klip di video ini buatan AI.<br>*Cuma satu yang asli.*', 1400, 62, 960), 1],
  [T[1] + .3, T[2], not('Pembuatnya akun penggemar,<br>*bukan Tesla*.'), 1],
  [T[2] + .3, T[3], not('Aslinya, Tesla baru masuk *tahap produksi awal* robot ini.'), 1],
  [T[3] + .3, T[4], not('Pengiriman ke luar Tesla ditargetkan *akhir 2027*.'), 1],
  [T[5] + .2, T[5] + 3.35, not('Elon Musk: “Banyak teman saya tanya, *kapan bisa punya Optimus?*”'), 1],
  [T[5] + 3.35, T[5] + 6.0, not('“Saya jawab, *ya…*”'), 1],
  [T[5] + 6.0, T[6], not('“*Mungkin sekitar setahun lagi.*”'), 1],
  [T[6] + .3, DUR, not('Tulis di komentar: *PAVING, GIPSUM, KARPET,* atau *PIPA*.'), 1]];
(async () => { const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); await p.setContent(`<style>${FONTCSS}${BASE} html,body{background:transparent!important;margin:0}</style><div id=x></div>`);
  for (const [i, l] of L.entries()) { await p.evaluate(h => { x.innerHTML = h; }, l[2]); await p.evaluate(() => document.fonts.ready); await p.screenshot({ path: `${wd}/l${i}.png`, omitBackground: true }); } await b.close();
  const a = ['-y', '-loglevel', 'error']; for (let i = 1; i < 7; i++) a.push('-i', `${src}/${i}.mp4`); L.forEach((l, i) => a.push('-loop', '1', '-framerate', '30', '-t', (l[1] - l[0]).toFixed(3), '-i', `${wd}/l${i}.png`));
  let f = '[3:v]split[v3a][v3b];[3:a]asplit[a3a][a3b]', n4 = 0;
  K.forEach(([c, s, d, v], i) => { const t = c === 4 ? 'ab'[n4++] : 0, iv = t ? `[v3${t}]` : `[${c - 1}:v]`, ia = t ? `[a3${t}]` : `[${c - 1}:a]`;
    f += `;${iv}trim=${s}:${s + d},setpts=PTS-STARTPTS,${v},setsar=1,fps=30,format=yuv444p[k${i}];${ia}atrim=${s}:${s + d},asetpts=PTS-STARTPTS,aresample=48000,loudnorm=I=${c === 6 ? -14 : -17}:TP=-2,aresample=48000,afade=in:d=0.06,afade=out:st=${(d - .08).toFixed(2)}:d=0.08,apad,atrim=0:${d}[s${i}]`; });
  f += `;${K.map((_, i) => `[k${i}][s${i}]`).join('')}concat=n=${K.length}:v=1:a=1[kv][ka];[kv]pad=1080:1920:0:${Y}:0x0E0E10[b0]`;
  L.forEach(([s, e, , fd], i) => { f += `;[${i + 6}:v]format=rgba${fd ? `,fade=in:st=0:d=0.14:alpha=1` : ''},setpts=PTS+${s.toFixed(3)}/TB[t${i}];[b${i}][t${i}]overlay=x='${fd ? `-46*pow(1-min(max((t-${s})/0.28,0),1),3)` : 0}':y=0:eof_action=pass:enable='between(t,${s},${(e - .001).toFixed(3)})':format=yuv444[b${i + 1}]`; });
  f += `;[b${L.length}]format=yuv420p[v];[ka]alimiter=limit=0.84:level=disabled,afade=out:st=${DUR - .5}:d=0.5[a]`;
  a.push('-filter_complex', f, '-map', '[v]', '-map', '[a]', '-t', String(DUR), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '11', '-c:a', 'pcm_s16le', out); execFileSync('ffmpeg', a, { stdio: 'inherit' }); console.log(DUR, T.join(' ')); })();
