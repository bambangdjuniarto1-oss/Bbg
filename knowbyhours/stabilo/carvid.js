// KnowByHours carousel VIDEO slide (1080x1350, original audio + subtitles): node carvid.js <cfg.js> <out.mp4>
// Layout: header 0-230 (name/role), footage 230-930, subtitles 930-1290, footer 1290-1350.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const { FONTCSS, BASE, S, Y, K, W, lockup } = require('./gen.js');
const cfg = require(path.resolve(process.argv[2])), OUT = process.argv[3];
const TMP = path.join(path.dirname(OUT), '_cvtmp_' + path.basename(OUT, '.mp4')); fs.mkdirSync(TMP, { recursive: true });
const WD = 1080, HT = 1350, FY = 230, FH = 700, CY = 945, CH = 330;
const doc = (w, h, body) => `<!doctype html><html><head><meta charset="utf-8"><style>${FONTCSS}${BASE}</style></head><body><div style="position:relative;width:${w}px;height:${h}px;overflow:hidden">${body}</div></body></html>`;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  const png = async (f, w, h, body, tr) => { await p.setViewportSize({ width: w, height: h }); await p.setContent(doc(w, h, body)); await p.evaluate(() => document.fonts.ready); await p.screenshot({ path: f, omitBackground: !!tr }); };
  await png(path.join(TMP, 'base.png'), WD, HT, `<div style="position:absolute;inset:0;background:${cfg.bgcss || K}"></div>${cfg.overlay || ''}
    <div style="position:absolute;left:44px;top:38px">${lockup(24, S.reverse)}</div>
    <div style="position:absolute;right:44px;top:40px;font:800 22px/1 Archivo;color:#8A8A8F;letter-spacing:.1em">${cfg.no || ''}</div>
    <div style="position:absolute;left:44px;right:44px;top:92px;height:124px;display:flex;flex-direction:column;justify-content:center;gap:10px">
      <div style="font:800 22px/1.2 Archivo;letter-spacing:.14em;color:${Y};text-transform:uppercase">${cfg.role}</div>
      <p class="anton" style="font-size:${cfg.nameSize || 68}px;line-height:1.05;color:${W}">${cfg.name}</p></div>
    <div style="position:absolute;left:0;right:0;top:${FY + FH}px;height:6px;background:${Y}"></div>
    <div style="position:absolute;left:44px;right:44px;bottom:22px;font:600 17px/1.3 Archivo;color:#8A8A8F;letter-spacing:.06em;text-transform:uppercase;display:flex;justify-content:space-between"><span>${cfg.footer || ''}</span><span style="color:${Y}">${cfg.swipe === false ? '' : 'GESER →'}</span></div>`);
  await png(path.join(TMP, 'credit.png'), WD, 60, `<div style="position:absolute;right:20px;top:14px;font:700 17px/1 Archivo;letter-spacing:.08em;color:#fff;background:rgba(11,11,12,.6);padding:8px 12px;text-transform:uppercase">${cfg.credit}</div>`, true);
  for (let i = 0; i < cfg.captions.length; i++) {
    const c = cfg.captions[i];
    await png(path.join(TMP, `cap${i}.png`), WD, CH, `<div style="position:absolute;left:52px;right:52px;top:0;bottom:0;display:flex;align-items:center;justify-content:center;text-align:center">
      <p class="anton" style="font-size:${c.size || 56}px;line-height:1.2;color:${W};--hlb:${Y};--hlt:${K}">${c.text}</p></div>`, true);
  }
  await b.close();
  const segs = cfg.segments, total = +segs.reduce((a, s) => a + s.d, 0).toFixed(2);
  const args = ['-y', '-loglevel', 'error'];
  segs.forEach(s => args.push('-ss', String(s.s), '-t', String(s.d), '-i', s.file));
  const iBase = segs.length; args.push('-loop', '1', '-t', String(total), '-i', path.join(TMP, 'base.png'));
  const iCred = iBase + 1; args.push('-loop', '1', '-t', String(total), '-i', path.join(TMP, 'credit.png'));
  const iCap0 = iCred + 1; cfg.captions.forEach((c, i) => args.push('-loop', '1', '-t', String(total), '-i', path.join(TMP, `cap${i}.png`)));
  const f = [];
  segs.forEach((s, i) => {
    const fw = Math.round(WD * (s.fit || 1) / 2) * 2;
    f.push(`[${i}:v]fps=30,${s.crop ? `crop=${s.crop},` : ''}setsar=1,split[a${i}][b${i}]`);
    f.push(`[a${i}]scale=${WD}:${FH}:force_original_aspect_ratio=increase,crop=${WD}:${FH},boxblur=28:2,eq=brightness=-0.14[bg${i}]`);
    f.push(`[b${i}]scale=${fw}:-2,crop='min(iw,${WD})':'min(ih,${FH})',eq=brightness=${cfg.bright || 0.03}:saturation=1.08[fg${i}]`);
    f.push(`[bg${i}][fg${i}]overlay=(W-w)/2:(H-h)/2,setsar=1[v${i}]`);
    f.push(`[${i}:a]aresample=44100,aformat=sample_fmts=fltp:channel_layouts=stereo,asetpts=PTS-STARTPTS,apad,atrim=0:${s.d},afade=t=in:d=0.06,afade=t=out:st=${Math.max(0, s.d - 0.15)}:d=0.15[sa${i}]`);
  });
  f.push(`${segs.map((s, i) => `[v${i}]`).join('')}concat=n=${segs.length}:v=1:a=0[mid]`);
  f.push(`${segs.map((s, i) => `[sa${i}]`).join('')}concat=n=${segs.length}:v=0:a=1,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100[aout]`);
  f.push(`[${iBase}:v]fps=30,format=yuv420p[base]`, `[base][mid]overlay=0:${FY}[m1]`, `[m1][${iCred}:v]overlay=0:${FY + FH - 58}[m2]`);
  let last = 'm2';
  cfg.captions.forEach((c, i) => {
    f.push(`[${iCap0 + i}:v]format=rgba,fade=t=in:st=${c.a}:d=0.2:alpha=1[c${i}]`);
    f.push(`[${last}][c${i}]overlay=0:${CY}:enable='between(t,${c.a},${c.b})'[o${i}]`); last = `o${i}`;
  });
  f.push(`color=c=0xFFE14D:s=${WD}x8:r=30:d=${total}[bar]`, `[${last}][bar]overlay=x='-${WD}+${WD}*t/${total}':y=0,format=yuv420p[vout]`);
  args.push('-filter_complex', f.join(';'), '-map', '[vout]', '-map', '[aout]', '-t', String(total),
    '-c:v', 'libx265', '-preset', 'slow', '-crf', String(cfg.crf || 30), '-tag:v', 'hvc1', '-x265-params', 'log-level=error',
    '-c:a', 'aac', '-b:a', '96k', '-movflags', '+faststart', OUT);
  execFileSync('ffmpeg', args, { stdio: 'inherit' });
  fs.rmSync(TMP, { recursive: true, force: true });
  console.log('ok', OUT, (fs.statSync(OUT).size / 1e6).toFixed(2) + 'MB', total + 's');
})().catch(e => { console.error(e); process.exit(1); });
