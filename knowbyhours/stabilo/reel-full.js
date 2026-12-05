// KnowByHours full-screen Reel: the original footage fills 1080x1920, a hook bubble shows only at the start
// (default 5 s), logo + credit stay small on top, optional end card. node reel-full.js <cfg.js> <out.mp4>
// cfg: {tag:'FOOTBALL' (opsional, logo sub-brand), handle, segments:[{file,s,d,crop}], credit, bubble:{kick,text,size,until,top,tail:'down'|'up',tailX}, endText|null, crf, bright}
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const { FONTCSS, BASE, S, Y, K, W, sym, wm, lockup, tagLockup } = require('./gen.js');
const cfg = require(path.resolve(process.argv[2])), OUT = process.argv[3];
const TMP = path.join(path.dirname(OUT), '_fulltmp_' + path.basename(OUT, '.mp4')); fs.mkdirSync(TMP, { recursive: true });
const doc = (w, h, body) => `<!doctype html><html><head><meta charset="utf-8"><style>${FONTCSS}${BASE}</style></head><body><div style="position:relative;width:${w}px;height:${h}px;overflow:hidden">${body}</div></body></html>`;
const bub = cfg.bubble, UNTIL = bub.until || 5, TOP = bub.top || 230;

(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  const png = async (f, w, h, body, tr = true) => { await p.setViewportSize({ width: w, height: h }); await p.setContent(doc(w, h, body)); await p.evaluate(() => document.fonts.ready); await p.screenshot({ path: path.join(TMP, f), omitBackground: tr }); };
  // persistent brand layer: soft top shade, logo, credit
  await png('top.png', 1080, 1920, `<div style="position:absolute;left:0;right:0;top:0;height:220px;background:linear-gradient(rgba(0,0,0,.45),rgba(0,0,0,0))"></div>
    <div style="position:absolute;left:44px;top:48px">${cfg.tag ? tagLockup(26, S.reverse, cfg.tag) : lockup(26, S.reverse)}</div>
    <div style="position:absolute;right:44px;top:54px;font:700 19px/1 Archivo;letter-spacing:.08em;color:#fff;background:rgba(11,11,12,.55);padding:9px 12px;text-transform:uppercase">${cfg.credit}</div>`);
  // hook bubble (white speech bubble; tail points down by default, 'up' when the bubble sits below the speaker)
  await png('bubble.png', 1080, 1920, `<div style="position:absolute;left:60px;right:60px;top:${TOP}px">
    <div style="position:relative;background:${W};border-radius:34px;padding:34px 40px 40px;box-shadow:0 24px 70px rgba(0,0,0,.45);border:6px solid ${K}">
      ${bub.kick ? `<div style="display:inline-block;background:${K};color:${Y};font:800 22px/1 Archivo;letter-spacing:.14em;padding:10px 14px;margin-bottom:22px;text-transform:uppercase">${bub.kick}</div>` : ''}
      <p class="anton" style="font-size:${bub.size || 76}px;line-height:1.14;color:${K};--hlb:${Y};--hlt:${K}">${bub.text}</p>
      ${bub.tail === 'up'
        ? `<div style="position:absolute;left:${bub.tailX || 120}px;top:-46px;width:0;height:0;border-left:30px solid transparent;border-right:30px solid transparent;border-bottom:46px solid ${K}"></div>
      <div style="position:absolute;left:${(bub.tailX || 120) + 8}px;top:-34px;width:0;height:0;border-left:22px solid transparent;border-right:22px solid transparent;border-bottom:34px solid ${W}"></div>`
        : `<div style="position:absolute;left:${bub.tailX || 120}px;bottom:-46px;width:0;height:0;border-left:30px solid transparent;border-right:30px solid transparent;border-top:46px solid ${K}"></div>
      <div style="position:absolute;left:${(bub.tailX || 120) + 8}px;bottom:-34px;width:0;height:0;border-left:22px solid transparent;border-right:22px solid transparent;border-top:34px solid ${W}"></div>`}
    </div></div>`);
  if (cfg.endText !== null) await png('end.png', 1080, 1920, `<div style="position:absolute;inset:0;background:${Y}"></div>
    <div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:50px;padding-bottom:200px">
      ${sym(220, { tile: K, k: Y, dot: Y })}${wm(110, S.onyellow)}${cfg.tag ? `<div style="font:800 44px/1 Archivo;letter-spacing:.3em;color:${K};border:6px solid ${K};padding:16px 20px 14px 32px;margin-top:-20px">${cfg.tag}</div>` : ''}${cfg.handle ? `<div style="font:600 40px/1 Archivo;color:${K};margin-top:-20px">${cfg.handle}</div>` : ''}
      <p class="anton" style="font-size:64px;color:${K};text-align:center;line-height:1.1">${cfg.endText || 'FOLLOW<br>BIAR NGGAK KETINGGALAN'}</p></div>`, false);
  await b.close();

  const segs = cfg.segments, total = +segs.reduce((a, s) => a + s.d, 0).toFixed(2), END = cfg.endText === null ? 0 : 2.0, D = total + END;
  const a = ['-y', '-loglevel', 'error'];
  segs.forEach(s => a.push('-ss', String(s.s), '-t', String(s.d), '-i', s.file));
  const iTop = segs.length; a.push('-loop', '1', '-t', String(total), '-i', path.join(TMP, 'top.png'));
  const iBub = iTop + 1; a.push('-loop', '1', '-t', String(total), '-i', path.join(TMP, 'bubble.png'));
  const iEnd = iBub + 1; if (END) a.push('-loop', '1', '-t', String(END), '-i', path.join(TMP, 'end.png'));
  const iSil = END ? iEnd + 1 : iEnd; a.push('-f', 'lavfi', '-t', String(D), '-i', 'anullsrc=r=44100:cl=stereo');
  const f = [];
  segs.forEach((s, i) => {
    f.push(`[${i}:v]fps=30,${s.crop ? `crop=${s.crop},` : ''}scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,eq=brightness=${cfg.bright || 0.02}:saturation=1.05[v${i}]`);
    f.push(`[${i}:a]aresample=44100,aformat=sample_fmts=fltp:channel_layouts=stereo,asetpts=PTS-STARTPTS,apad,atrim=0:${s.d},afade=t=in:d=0.06,afade=t=out:st=${Math.max(0, s.d - 0.12)}:d=0.12[sa${i}]`);
  });
  f.push(`${segs.map((s, i) => `[v${i}]`).join('')}concat=n=${segs.length}:v=1:a=0,format=yuv420p[mid]`);
  f.push(`[mid][${iTop}:v]overlay=0:0[m1]`);
  f.push(`[${iBub}:v]format=rgba,fade=t=in:st=0.1:d=0.3:alpha=1,fade=t=out:st=${UNTIL - 0.35}:d=0.35:alpha=1[bb]`);
  f.push(`[m1][bb]overlay=0:0:enable='lt(t,${UNTIL})'[m2]`);
  if (END) { f.push(`[${iEnd}:v]fps=30,format=yuv420p,setsar=1[endv]`, `[m2][endv]concat=n=2:v=1:a=0,format=yuv420p[vout]`); }
  else f.push(`[m2]format=yuv420p[vout]`);
  f.push(`[${iSil}:a]atrim=0:${END || 0.01},asetpts=PTS-STARTPTS[sae]`);
  f.push(`${segs.map((s, i) => `[sa${i}]`).join('')}${END ? '[sae]' : ''}concat=n=${segs.length + (END ? 1 : 0)}:v=0:a=1,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100[aout]`);
  a.push('-filter_complex', f.join(';'), '-map', '[vout]', '-map', '[aout]', '-t', String(D),
    '-c:v', 'libx265', '-preset', 'slow', '-crf', String(cfg.crf || 30), '-tag:v', 'hvc1', '-x265-params', 'log-level=error',
    '-c:a', 'aac', '-b:a', '80k', '-movflags', '+faststart', OUT);
  execFileSync('ffmpeg', a, { stdio: 'inherit' });
  fs.rmSync(TMP, { recursive: true, force: true });
  console.log('ok', OUT, (fs.statSync(OUT).size / 1e6).toFixed(2) + 'MB', D + 's');
})().catch(e => { console.error(e); process.exit(1); });
