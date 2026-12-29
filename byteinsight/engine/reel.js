// Byte Insight — Reels 1080x1920, 30fps, HEVC. Video asli + suara asli, overlay brand.
// node engine/reel.js <config.js> <out.mp4>
// cfg: { segments:[{file,s,d,crop}], credit:'Video: ...',
//        look:'top' (logo kiri atas + kredit kanan atas, default) | 'simple' (watermark kecil tengah atas), wmTop,
//        bubble:{ style:'bubble'|'box', kick, text, size, until:5|'all', top, minW, credit, tail:'down'|'up', tailX },
//        endText (null = tanpa end card), crf (default 32), bright,
//        frame:{y,w} (video utuh 16:9 di tengah + latar blur), head:{kick,text,top,size} (judul tetap di atas),
//        notes:[{t0,t1,kick,text,top,size}] (kotak caption bergantian sesuai waktu) }
// Hasil wajib ≤ 3 MB: naikkan crf atau potong segmen kalau lebih.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const { C, HANDLE, doc, mark, word, lockup, watermark, S } = require('./brand.js');

// overlay PNG (dipakai juga oleh brandkit.js buat contoh)
const OV = {
  top: cfg => `<div style="position:absolute;left:0;right:0;top:0;height:240px;background:linear-gradient(rgba(0,0,0,.5),rgba(0,0,0,0))"></div>
    <div style="position:absolute;left:44px;top:56px">${watermark(26)}</div>
    ${cfg.credit ? `<div style="position:absolute;right:44px;top:62px;font:600 18px/1 'Plex Mono';letter-spacing:.06em;color:#fff;background:rgba(14,14,16,.6);padding:9px 12px;text-transform:uppercase">${cfg.credit}</div>` : ''}`,
  simple: cfg => `<div style="position:absolute;left:0;right:0;top:${cfg.wmTop || 150}px;display:flex;flex-direction:column;align-items:center;gap:10px;opacity:.95">${watermark(22)}
    ${cfg.credit ? `<div style="font:600 15px/1 'Plex Mono';letter-spacing:.06em;color:#fff;text-transform:uppercase;text-shadow:0 1px 4px rgba(0,0,0,.6)">${cfg.credit}</div>` : ''}</div>`,
  head: h => `<div style="position:absolute;left:64px;right:64px;top:${h.top || 270}px;display:flex;flex-direction:column;gap:18px;align-items:flex-start">
    ${h.kick ? `<div style="display:inline-flex;align-items:center;gap:10px;background:${C.signal};color:#fff;font:600 22px/1 'Plex Mono';letter-spacing:.12em;padding:11px 15px;text-transform:uppercase"><i style="width:11px;height:11px;background:#fff;display:block"></i>${h.kick}</div>` : ''}
    <p class="h" style="font-size:${h.size || 70}px;line-height:1.04;color:#fff;--hlb:${C.blue};--hlt:#fff;text-shadow:0 2px 18px rgba(0,0,0,.35)">${h.text}</p></div>`,
  // kotak caption: latar ink, garis kiri biru, cocok buat nutup teks bawaan video, bisa tampil sepanjang video
  box: b => `<div style="position:absolute;left:0;right:0;top:${b.top || 1040}px;display:flex;flex-direction:column;align-items:center;gap:12px">
    <div style="min-width:${b.minW || 0}px;max-width:920px;background:${b.bg || C.ink};border-left:12px solid ${C.blue};padding:24px 34px 26px;box-shadow:0 14px 40px rgba(0,0,0,.35)">
      ${b.kick ? `<div style="font:600 20px/1 'Plex Mono';letter-spacing:.12em;color:${C.signal};text-transform:uppercase;margin-bottom:12px">${b.kick}</div>` : ''}
      <p style="font:700 ${b.size || 42}px/1.28 Plex;color:#fff;--hlb:${C.blue};--hlt:#fff">${b.text}</p></div>
    ${b.credit ? `<div style="font:600 17px/1 'Plex Mono';color:#fff;background:rgba(14,14,16,.6);padding:7px 11px;text-transform:uppercase;letter-spacing:.05em">${b.credit}</div>` : ''}</div>`,
  // bubble hook: kotak paper bergaris ink tebal + ekor, muncul di detik awal
  bubble: b => { const tx = b.tailX || 140, up = b.tail === 'up';
    const tail = (c, o, sz) => `<div style="position:absolute;left:${tx + o}px;${up ? `top:-${sz}px` : `bottom:-${sz}px`};width:0;height:0;border-left:${sz * .7}px solid transparent;border-right:${sz * .7}px solid transparent;${up ? 'border-bottom' : 'border-top'}:${sz}px solid ${c}"></div>`;
    return `<div style="position:absolute;left:60px;right:60px;top:${b.top || 260}px"><div style="position:relative;background:${C.paper};border:7px solid ${C.ink};padding:32px 40px 38px;box-shadow:0 24px 70px rgba(0,0,0,.45)">
      ${b.kick ? `<div style="display:inline-flex;align-items:center;gap:10px;background:${C.ink};color:#fff;font:600 21px/1 'Plex Mono';letter-spacing:.12em;padding:10px 14px;margin-bottom:20px;text-transform:uppercase"><i style="width:11px;height:11px;background:${C.signal};display:block"></i>${b.kick}</div>` : ''}
      <p class="h" style="font-size:${b.size || 72}px;line-height:1.08;color:${C.ink}">${b.text}</p>
      <div style="position:absolute;right:-7px;top:-7px;width:44px;height:44px;background:${C.blue}"></div>
      ${tail(C.ink, 0, 46)}${tail(C.paper, 9, 34)}</div></div>`; },
  end: cfg => `<div style="position:absolute;inset:0;background:${C.ink}"></div>
    <div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:40px;padding-bottom:160px">
      ${mark(230, S.reverse)}${word(96, C.paper)}<div style="font:600 36px/1 Plex;color:${C.fog}">${HANDLE}</div>
      <p class="h" style="font-size:66px;color:#fff;text-align:center;margin-top:20px;--hlb:${C.blue}">${cfg.endText || 'Follow biar<br><span class="hl">nggak ketinggalan.</span>'}</p></div>`,
};

async function overlays(cfg, TMP) {
  const b = await chromium.launch(); const p = await b.newPage();
  const png = async (f, body, tr = true) => { await p.setViewportSize({ width: 1080, height: 1920 }); await p.setContent(doc(1080, 1920, body)); await p.evaluate(() => document.fonts.ready); await p.screenshot({ path: path.join(TMP, f), omitBackground: tr }); };
  await png('top.png', (cfg.look === 'simple' ? OV.simple : OV.top)(cfg) + (cfg.head ? OV.head(cfg.head) : ''));
  for (const [j, n] of (cfg.notes || []).entries()) await png(`note${j}.png`, OV.box(n));
  if (cfg.bubble) await png('bubble.png', (cfg.bubble.style === 'box' ? OV.box : OV.bubble)(cfg.bubble));
  if (cfg.endText !== null) await png('end.png', OV.end(cfg), false);
  await b.close();
}

async function build(cfg, OUT) {
  const TMP = path.join(path.dirname(OUT), '_reeltmp_' + path.basename(OUT, '.mp4')); fs.mkdirSync(TMP, { recursive: true });
  await overlays(cfg, TMP);
  const bub = cfg.bubble, segs = cfg.segments, total = +segs.reduce((a, s) => a + s.d, 0).toFixed(2), END = cfg.endText === null ? 0 : 2.0, D = total + END;
  const UNTIL = !bub ? 0 : bub.until === 'all' ? total : (bub.until || 5);
  const a = ['-y', '-loglevel', 'error'];
  segs.forEach(s => a.push('-ss', String(s.s), '-t', String(s.d), '-i', s.file));
  const iTop = segs.length; a.push('-loop', '1', '-t', String(total), '-i', path.join(TMP, 'top.png'));
  let i = iTop + 1; const iBub = bub ? i++ : -1; if (bub) a.push('-loop', '1', '-t', String(total), '-i', path.join(TMP, 'bubble.png'));
  const notes = cfg.notes || [], iNote = notes.map(() => i++); notes.forEach((n, j) => a.push('-loop', '1', '-t', String(total), '-i', path.join(TMP, `note${j}.png`)));
  const iEnd = END ? i++ : -1; if (END) a.push('-loop', '1', '-t', String(END), '-i', path.join(TMP, 'end.png'));
  const iSil = END ? i++ : -1; if (END) a.push('-f', 'lavfi', '-t', String(D), '-i', 'anullsrc=r=44100:cl=stereo');
  const f = [];
  segs.forEach((s, k) => {
    if (cfg.frame) f.push(`[${k}:v]fps=30,${s.crop ? `crop=${s.crop},` : ''}eq=brightness=${cfg.bright || 0.02}:saturation=1.06,split[a${k}][b${k}]`,
      `[a${k}]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=28:4,eq=brightness=-0.28:saturation=1.2[bg${k}]`,
      `[b${k}]scale=${cfg.frame.w || 1080}:-2:flags=lanczos[fg${k}]`, `[bg${k}][fg${k}]overlay=${Math.round((1080 - (cfg.frame.w || 1080)) / 2)}:${cfg.frame.y || 620},setsar=1[v${k}]`);
    else f.push(`[${k}:v]fps=30,${s.crop ? `crop=${s.crop},` : ''}scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,eq=brightness=${cfg.bright || 0.02}:saturation=1.04[v${k}]`);
    f.push(`[${k}:a]aresample=44100,aformat=sample_fmts=fltp:channel_layouts=stereo,asetpts=PTS-STARTPTS,apad,atrim=0:${s.d},afade=t=in:d=0.06,afade=t=out:st=${Math.max(0, s.d - 0.12)}:d=0.12[sa${k}]`);
  });
  f.push(`${segs.map((s, k) => `[v${k}]`).join('')}concat=n=${segs.length}:v=1:a=0,format=yuv420p[mid]`, `[mid][${iTop}:v]overlay=0:0[m1]`);
  if (bub) {
    f.push(`[${iBub}:v]format=rgba,fade=t=in:st=0:d=${bub.until === 'all' ? 0.01 : 0.3}:alpha=1${bub.until === 'all' ? '' : `,fade=t=out:st=${UNTIL - 0.35}:d=0.35:alpha=1`}[bb]`);
    f.push(`[m1][bb]overlay=0:0:enable='lt(t,${UNTIL})'[m2]`);
  } else f.push(`[m1]null[m2]`);
  notes.forEach((n, j) => { const prev = j ? `m2n${j - 1}` : 'm2', nx = `m2n${j}`;
    f.push(`[${iNote[j]}:v]format=rgba,fade=t=in:st=${n.t0}:d=0.25:alpha=1[nb${j}]`, `[${prev}][nb${j}]overlay=0:0:enable='between(t,${n.t0},${n.t1})'[${nx}]`); });
  f.push(`[${notes.length ? `m2n${notes.length - 1}` : 'm2'}]null[m3]`);
  if (END) f.push(`[${iEnd}:v]fps=30,format=yuv420p,setsar=1[endv]`, `[m3][endv]concat=n=2:v=1:a=0,format=yuv420p[vout]`, `[${iSil}:a]atrim=0:${END},asetpts=PTS-STARTPTS[sae]`);
  else f.push(`[m3]format=yuv420p[vout]`);
  f.push(`${segs.map((s, k) => `[sa${k}]`).join('')}${END ? '[sae]' : ''}concat=n=${segs.length + (END ? 1 : 0)}:v=0:a=1,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100[aout]`);
  a.push('-filter_complex', f.join(';'), '-map', '[vout]', '-map', '[aout]', '-t', String(D),
    '-c:v', 'libx265', '-preset', 'slow', '-crf', String(cfg.crf || 32), '-tag:v', 'hvc1', '-x265-params', 'log-level=error',
    '-c:a', 'aac', '-b:a', '80k', '-movflags', '+faststart', OUT);
  execFileSync('ffmpeg', a, { stdio: 'inherit' });
  fs.rmSync(TMP, { recursive: true, force: true });
  const mb = fs.statSync(OUT).size / 1e6;
  console.log('ok', OUT, mb.toFixed(2) + 'MB', D + 's', mb > 3 ? '⚠ LEBIH DARI 3 MB: naikkan crf / potong' : '');
}
module.exports = { OV, build };
if (require.main === module) build(require(path.resolve(process.argv[2])), process.argv[3]).catch(e => { console.error(e); process.exit(1); });
