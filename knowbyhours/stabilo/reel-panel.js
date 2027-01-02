// Reels panel: hook di panel atas, video asli di bawah (cocok buat sumber 4:5 / klip pendek yang perlu di-loop).
// node stabilo/reel-panel.js <cfg.js> <outDir>  -> Reels_1080x1920.mp4 + Reels_COVER.png/.jpg
// cfg: {file, crop:[w,h,x,y], loops, hook, hookSize, credit, crf, cover:{t, title, size, tag, tagBottom}}
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs'), path = require('path');
const { FONTCSS, BASE, S, Y, K, W, lockup } = require('./gen.js');
const c = require(path.resolve(process.argv[2])), OUT = process.argv[3];
fs.mkdirSync(OUT, { recursive: true });
const ff = a => execFileSync('ffmpeg', ['-y', '-loglevel', 'error', ...a]);
const [cw, ch, cx, cy] = c.crop, vh = Math.round(1080 * ch / cw / 2) * 2, top = 1920 - vh;
const crop = `crop=${cw}:${ch}:${cx}:${cy},scale=1080:${vh}:flags=lanczos,unsharp=5:5:0.5`;
const chip = `<div style="position:absolute;left:36px;top:${top + 28}px;font:600 22px/1 Archivo;color:#fff;background:rgba(11,11,12,.6);padding:9px 14px;border-radius:10px">${c.credit}</div>`;
const page = (inner, bg) => `<!doctype html><html><head><meta charset="utf-8"><style>${FONTCSS}${BASE} html,body{background:transparent!important;margin:0}</style></head><body><div style="position:relative;width:1080px;height:1920px;overflow:hidden;--u:1;${bg ? `background:${bg}` : ''}">${inner}</div></body></html>`;
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  const shot = async (h, f, o = {}) => { await p.setContent(h); await p.evaluate(() => document.fonts.ready); await p.screenshot({ path: f, ...o }); };
  const ov = path.join(OUT, '.ov.png'), fr = path.join(OUT, '.fr.png');
  await shot(page(`<div style="position:absolute;inset:0 0 auto 0;height:${top}px;background:${K};border-bottom:8px solid ${Y};box-sizing:border-box"></div>
    <div style="position:absolute;left:56px;top:150px">${lockup(28, S.reverse)}</div>
    <p class="anton" style="position:absolute;left:56px;right:56px;top:225px;height:${top - 255}px;display:flex;align-items:center;font-size:${c.hookSize || 92}px;line-height:1.3;color:${W};--hlb:${Y};--hlt:${K}"><span>${c.hook}</span></p>${chip}`), ov, { omitBackground: true });
  const D = +execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', c.file]);
  ff(['-stream_loop', String((c.loops || 1) - 1), '-i', c.file, '-i', ov, '-filter_complex',
    `[0:v]${crop},pad=1080:1920:0:${top},fps=30[v];[v][1:v]overlay,format=yuv420p[o];[0:a]loudnorm=I=-15:TP=-1.5[a]`,
    '-map', '[o]', '-map', '[a]', '-t', String(D * (c.loops || 1)), '-c:v', 'libx265', '-preset', 'medium', '-crf', String(c.crf || 26), '-tag:v', 'hvc1', '-x265-params', 'log-level=error',
    '-c:a', 'aac', '-b:a', '128k', '-ar', '48000', '-movflags', '+faststart', path.join(OUT, 'Reels_1080x1920.mp4')]);
  if (c.cover) {
    const v = c.cover;
    ff(['-ss', String(v.t), '-i', c.file, '-frames:v', '1', '-vf', crop, fr]);
    const im = 'data:image/png;base64,' + fs.readFileSync(fr).toString('base64');
    await shot(page(`<img src="${im}" style="position:absolute;left:0;top:${top}px;width:1080px">
      <div style="position:absolute;inset:0;background:linear-gradient(180deg,transparent 62%,rgba(0,0,0,.75) 100%)"></div>
      <div style="position:absolute;inset:0 0 auto 0;height:${top}px;background:${Y}"></div>
      <p class="anton" style="position:absolute;left:0;right:0;top:${v.titleTop || 262}px;text-align:center;font-size:${v.size || 190}px;line-height:1;color:${K};white-space:nowrap">${v.title}</p>
      <div style="position:absolute;left:0;right:0;top:${v.tagTop || 1400}px;text-align:center"><span class="anton" style="display:inline-block;background:${K};color:${Y};font-size:${v.tagSize || 84}px;line-height:1.1;padding:20px 36px;transform:rotate(-3deg);border:8px solid ${Y}">${v.tag}</span></div>
      <div style="position:absolute;left:0;right:0;top:1590px;display:flex;justify-content:center">${lockup(28, S.reverse)}</div>${chip}`, K), path.join(OUT, 'Reels_COVER.png'));
    ff(['-i', path.join(OUT, 'Reels_COVER.png'), '-q:v', '2', path.join(OUT, 'Reels_COVER.jpg')]);
  }
  await b.close(); [ov, fr].forEach(f => fs.rmSync(f, { force: true }));
  console.log('ok', (fs.statSync(path.join(OUT, 'Reels_1080x1920.mp4')).size / 1e6).toFixed(2) + 'MB');
})().catch(e => { console.error(e); process.exit(1); });
