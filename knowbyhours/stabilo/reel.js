// KnowByHours real-footage Reel builder: node reel.js <config.js> <out.mp4>
// Layout 1080x1920: top band (hook) 0-400, footage 400-1500, bottom band captions 1500-1920, end card.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const { FONTCSS, BASE, S, Y, K, W, sym, wm, lockup } = require('./gen.js');
const cfg = require(path.resolve(process.argv[2]));
const OUT = process.argv[3];
const TMP = path.join(path.dirname(OUT), '_reeltmp_' + path.basename(OUT, '.mp4'));
fs.mkdirSync(TMP, { recursive: true });
const doc = (w, h, body) => `<!doctype html><html><head><meta charset="utf-8"><style>${FONTCSS}${BASE}</style></head><body><div id="art" style="position:relative;width:${w}px;height:${h}px;overflow:hidden">${body}</div></body></html>`;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  async function png(file, w, h, body, transparent) {
    await p.setViewportSize({ width: w, height: h }); await p.setContent(doc(w, h, body));
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: file, omitBackground: !!transparent });
  }
  // base frame
  await png(path.join(TMP, 'base.png'), 1080, 1920, `<div style="position:absolute;inset:0;background:${K}"></div>
    <div style="position:absolute;left:48px;top:44px">${lockup(28, S.reverse)}</div>
    <div style="position:absolute;left:48px;right:48px;top:118px;height:262px;display:flex;align-items:center">
      <p class="anton" style="font-size:${cfg.hookSize || 92}px;line-height:1.2;color:${W};--hlb:${Y};--hlt:${K}">${cfg.hook}</p></div>
    <div style="position:absolute;left:0;right:0;top:1500px;height:6px;background:${Y}"></div>
    <div style="position:absolute;left:48px;right:48px;bottom:34px;font:600 19px/1.3 Archivo;color:#8A8A8F;letter-spacing:.06em;text-transform:uppercase">${cfg.footer || ''}</div>`);
  // credit tag over footage
  await png(path.join(TMP, 'credit.png'), 1080, 60, `<div style="position:absolute;right:24px;top:14px;font:700 19px/1 Archivo;letter-spacing:.08em;color:#fff;background:rgba(11,11,12,.55);padding:8px 12px;text-transform:uppercase">${cfg.credit}</div>`, true);
  // captions
  for (let i = 0; i < cfg.captions.length; i++) {
    const c = cfg.captions[i];
    await png(path.join(TMP, `cap${i}.png`), 1080, 300, `<div style="position:absolute;left:56px;right:56px;top:0;bottom:0;display:flex;align-items:center;justify-content:center;text-align:center">
      <p class="anton" style="font-size:${c.size || 68}px;line-height:1.18;color:${W};--hlb:${Y};--hlt:${K}">${c.text}</p></div>`, true);
  }
  const tags = cfg.tags || [];
  for (let i = 0; i < tags.length; i++) {
    await png(path.join(TMP, `tag${i}.png`), 1080, 90, `<div style="position:absolute;left:32px;top:10px;display:flex;align-items:stretch;font:800 24px/1 Archivo;letter-spacing:.06em;text-transform:uppercase">
      <span style="background:${Y};color:${K};padding:14px 16px;font-family:Anton;font-weight:400;font-size:30px;letter-spacing:.02em">${tags[i].name}</span>
      <span style="background:rgba(11,11,12,.85);color:#fff;padding:17px 16px 0">${tags[i].role}</span></div>`, true);
  }
  // end card
  await png(path.join(TMP, 'end.png'), 1080, 1920, `<div style="position:absolute;inset:0;background:${Y}"></div>
    <div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:50px;padding-bottom:200px">
      ${sym(220, { tile: K, k: Y, dot: Y })}${wm(110, S.onyellow)}
      <p class="anton" style="font-size:64px;color:${K};text-align:center;line-height:1.1">${cfg.endText || 'FOLLOW<br>BIAR NGGAK KETINGGALAN'}</p></div>`);
  await b.close();

  // ffmpeg graph
  const segs = cfg.segments; const total = segs.reduce((a, s) => a + s.d, 0), END = 2.5, D = total + END;
  const args = ['-y', '-loglevel', 'error'];
  segs.forEach(s => args.push('-ss', String(s.s), '-t', String(s.d), '-i', s.file));
  const iBase = segs.length; args.push('-loop', '1', '-t', String(total), '-i', path.join(TMP, 'base.png'));
  const iCred = iBase + 1; args.push('-loop', '1', '-t', String(total), '-i', path.join(TMP, 'credit.png'));
  const iCap0 = iCred + 1; cfg.captions.forEach((c, i) => args.push('-loop', '1', '-t', String(total), '-i', path.join(TMP, `cap${i}.png`)));
  const iEnd = iCap0 + cfg.captions.length; args.push('-loop', '1', '-t', String(END), '-i', path.join(TMP, 'end.png'));
  const iTag0 = iEnd + 1; tags.forEach((t, i) => args.push('-loop', '1', '-t', String(total), '-i', path.join(TMP, `tag${i}.png`)));
  const iAud = iTag0 + tags.length; args.push('-f', 'lavfi', '-t', String(D), '-i', 'anullsrc=r=44100:cl=stereo');
  let f = [];
  segs.forEach((s, i) => {
    const pre = `[${i}:v]fps=30,${s.crop ? `crop=${s.crop},` : ''}setsar=1`;
    const eq = `eq=brightness=${s.bright != null ? s.bright : (cfg.bright || 0.03)}:saturation=1.08`;
    if (s.fit) { // contained footage over blurred copy of itself
      const fw = Math.round(1080 * s.fit / 2) * 2;
      f.push(`${pre},split[a${i}][b${i}]`);
      f.push(`[a${i}]scale=1080:1100:force_original_aspect_ratio=increase,crop=1080:1100,boxblur=28:2,eq=brightness=-0.14:saturation=1.1[bg${i}]`);
      f.push(`[b${i}]scale=${fw}:-2,crop='min(iw,1080)':'min(ih,1100)',${eq}[fg${i}]`);
      f.push(`[bg${i}][fg${i}]overlay=(W-w)/2:(H-h)/2,setsar=1[v${i}]`);
    } else f.push(`${pre},scale=-2:1100,crop=1080:1100:${s.x != null ? s.x : '(iw-1080)/2'}:0,setsar=1,${eq}[v${i}]`);
  });
  f.push(`${segs.map((s, i) => `[v${i}]`).join('')}concat=n=${segs.length}:v=1:a=0[mid]`);
  f.push(`[${iBase}:v]fps=30,format=yuv420p[base]`);
  f.push(`[base][mid]overlay=0:400[m1]`);
  f.push(`[m1][${iCred}:v]overlay=0:400[m2]`);
  let last = 'm2';
  cfg.captions.forEach((c, i) => {
    f.push(`[${iCap0 + i}:v]format=rgba,fade=t=in:st=${c.a}:d=0.25:alpha=1[c${i}]`);
    f.push(`[${last}][c${i}]overlay=0:1520:enable='between(t,${c.a},${c.b})'[o${i}]`); last = `o${i}`;
  });
  tags.forEach((t, i) => {
    f.push(`[${iTag0 + i}:v]format=rgba,fade=t=in:st=${t.a}:d=0.3:alpha=1[t${i}]`);
    f.push(`[${last}][t${i}]overlay=0:1395:enable='between(t,${t.a},${t.b})'[q${i}]`); last = `q${i}`;
  });
  f.push(`color=c=0xFFE14D:s=1080x12:r=30:d=${total}[bar]`);
  f.push(`[${last}][bar]overlay=x='-1080+1080*t/${total}':y=0[main]`);
  f.push(`[${iEnd}:v]fps=30,format=yuv420p,setsar=1[endv]`);
  f.push(`[main][endv]concat=n=2:v=1:a=0,format=yuv420p[vout]`);
  let amap = `${iAud}:a`;
  if (cfg.audio) {
    segs.forEach((s, i) => f.push(`[${i}:a]aresample=44100,aformat=sample_fmts=fltp:channel_layouts=stereo,asetpts=PTS-STARTPTS,apad,atrim=0:${s.d},afade=t=in:d=0.06,afade=t=out:st=${Math.max(0, s.d - 0.12)}:d=0.12[sa${i}]`));
    f.push(`[${iAud}:a]atrim=0:${END},asetpts=PTS-STARTPTS[sae]`);
    f.push(`${segs.map((s, i) => `[sa${i}]`).join('')}[sae]concat=n=${segs.length + 1}:v=0:a=1,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100[aout]`);
    amap = '[aout]';
  }
  args.push('-filter_complex', f.join(';'), '-map', '[vout]', '-map', amap, '-t', String(D),
    '-c:v', 'libx265', '-preset', 'slow', '-crf', String(cfg.crf || 26), '-tag:v', 'hvc1', '-x265-params', 'log-level=error',
    '-c:a', 'aac', '-b:a', cfg.audio ? '96k' : '64k', '-movflags', '+faststart', OUT);
  execFileSync('ffmpeg', args, { stdio: 'inherit' });
  console.log('ok', OUT, (fs.statSync(OUT).size / 1e6).toFixed(2) + 'MB', D + 's');
})().catch(e => { console.error(e); process.exit(1); });
