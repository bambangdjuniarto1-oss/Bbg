// KnowByHours daily content renderer (Stabilo). Usage: node post.js <content.js> <outDir>
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const g = require('./gen.js');
const { FONTCSS, BASE, S, Y, K, W, G, sym, wm, lockup, chev, abs, bg, hlText, tag, swipe, frameCTA } = g;

const EXTRA = `
.kick{font:800 calc(24px*var(--u)) Archivo;letter-spacing:.16em;color:var(--muted)}
.ttl{font-family:Anton;text-transform:uppercase;line-height:1.04;font-size:calc(78px*var(--u));color:var(--fg);--hlb:${Y};--hlt:${K}}
.body{font:400 calc(34px*var(--u))/1.5 Archivo;color:var(--fg)}
.body b{font-weight:800}
.quote{border-left:calc(10px*var(--u)) solid ${Y};padding-left:calc(28px*var(--u));font:600 calc(33px*var(--u))/1.45 Archivo;color:var(--fg)}
.cite{font:600 calc(24px*var(--u))/1.4 Archivo;color:var(--muted);margin-top:calc(14px*var(--u))}
.big{font-family:Anton;line-height:.95;color:${Y};font-size:calc(170px*var(--u));letter-spacing:-.005em}
`;
const doc = (w, body) => `<!doctype html><html><head><meta charset="utf-8"><style>${FONTCSS}${BASE}${EXTRA}</style></head><body><div id="art" style="--u:${w / 1080};width:${w}px">${body}</div></body></html>`;

// ---------- layouts ----------
const marg = (w, h) => ({ m: Math.round(64 * w / 1080), mb: h / w > 1.6 ? 360 : Math.round(64 * w / 1080), mt: h / w > 1.6 ? 200 : Math.round(64 * w / 1080) });

function cover(w, h, c) {
  const { m, mb, mt } = marg(w, h), u = w / 1080, tall = h / w > 1.6;
  const deco = c.deco ? abs(`right:${-60 * u}px;top:${(tall ? 260 : 40) * u}px;font-family:Anton;font-size:${(tall ? 1100 : 900) * u}px;line-height:.8;color:${Y};opacity:.95`, c.deco) : '';
  const PAT = { sarung: `repeating-linear-gradient(0deg,rgba(255,225,77,.22) 0 ${46 * u}px,transparent ${46 * u}px ${150 * u}px),repeating-linear-gradient(90deg,rgba(255,225,77,.22) 0 ${46 * u}px,transparent ${46 * u}px ${150 * u}px),repeating-linear-gradient(0deg,rgba(255,255,255,.07) 0 ${6 * u}px,transparent ${6 * u}px ${25 * u}px),repeating-linear-gradient(90deg,rgba(255,255,255,.07) 0 ${6 * u}px,transparent ${6 * u}px ${25 * u}px)` };
  const back = c.img ? abs(`inset:0;background:url(${c.img}) ${c.pos || 'center'}/cover;filter:grayscale(1) contrast(1.1) brightness(.85)`)
    : abs(`inset:0;background:${PAT[c.pattern] || `repeating-linear-gradient(115deg,rgba(255,225,77,.07) 0 ${18 * u}px,transparent ${18 * u}px ${54 * u}px)`}`);
  return bg(K) + back + deco + (c.credit ? abs(`right:${m}px;top:${mt + 48 * u}px;font:600 ${15 * u}px/1.3 Archivo;color:rgba(255,255,255,.7);text-align:right;max-width:${420 * u}px`, c.credit) : '')
    + abs(`left:0;right:0;bottom:0;height:62%;background:linear-gradient(to bottom,rgba(11,11,12,0),rgba(11,11,12,.92) 45%,${K})`)
    + abs(`left:${m}px;top:${mt}px`, tag(c.tag, 24 * u)) + abs(`right:${m}px;top:${mt + 6 * u}px;font:600 ${22 * u}px/1 Archivo;letter-spacing:.12em;color:${G}`, c.date || '')
    + abs(`left:${m}px;right:${m}px;bottom:${mb + 130 * u}px`, hlText(c.headline, (c.hs || 104) * u, W, Y, K, 'line-height:1.04'))
    + abs(`left:0;right:0;bottom:${mb}px;display:flex;justify-content:center`, lockup(32 * u, S.reverse))
    + (c.swipe === false ? '' : abs(`right:${m}px;bottom:${mb}px;height:${46 * u}px;display:flex;align-items:center`, chev(22 * u, Y)));
}
function frame(w, h, c, inner) {
  const { m, mb, mt } = marg(w, h), u = w / 1080, dark = !!c.dark;
  const vars = `--fg:${dark ? W : K};--muted:${dark ? '#A9A9AE' : '#6B6B70'}`;
  return `<div style="position:absolute;inset:0;${vars}">` + bg(dark ? K : W)
    + abs(`left:${m}px;top:${mt}px`, lockup(26 * u, dark ? S.reverse : S.primary))
    + abs(`right:${m}px;top:${mt + 4 * u}px;font:800 ${22 * u}px/1 Archivo;letter-spacing:.12em;color:var(--muted)`, c.no || '')
    + abs(`left:${m}px;right:${m}px;top:${mt + 68 * u}px;height:${4 * u}px;background:var(--fg)`)
    + abs(`left:${m}px;right:${m}px;top:${mt + 140 * u}px;bottom:${mb + 110 * u}px;display:flex;flex-direction:column;justify-content:${c.align || 'center'};gap:${34 * u}px`, inner)
    + abs(`left:${m}px;right:${m + 280 * u}px;bottom:${mb}px;font:600 ${21 * u}px/1.35 Archivo;color:var(--muted)`, c.src ? `SUMBER: ${c.src}` : '')
    + (c.last ? '' : abs(`right:${m}px;bottom:${mb - 8 * u}px`, swipe(36 * u, dark ? 'light' : 'dark'))) + '</div>';
}
const L = {
  text: (w, h, c) => frame(w, h, c, `${c.kick ? `<div class="kick">${c.kick}</div>` : ''}<h2 class="ttl">${c.title}</h2>${(c.body || []).map(p => `<p class="body">${p}</p>`).join('')}${c.quote ? `<div><p class="quote">${c.quote}</p>${c.cite ? `<p class="cite">${c.cite}</p>` : ''}</div>` : ''}`),
  number: (w, h, c) => frame(w, h, { ...c, dark: true }, `<div class="kick">${c.kick}</div><div class="big" style="font-size:calc(${c.ns || 170}px*var(--u))">${c.num}</div>${(c.body || []).map(p => `<p class="body">${p}</p>`).join('')}`),
  timeline: (w, h, c) => frame(w, h, c, `<div class="kick">${c.kick}</div><h2 class="ttl" style="font-size:calc(64px*var(--u))">${c.title}</h2><div style="display:flex;flex-direction:column;gap:calc(26px*var(--u));margin-top:calc(10px*var(--u))">${c.items.map(([d, t, hi]) => `<div style="display:grid;grid-template-columns:calc(230px*var(--u)) 1fr;gap:calc(24px*var(--u));align-items:start"><span class="anton" style="font-size:calc(46px*var(--u));line-height:1;--hlb:${Y};--hlt:${K};color:var(--fg)">${hi ? `<span class="hl">${d}</span>` : d}</span><span class="body" style="font-size:calc(30px*var(--u));line-height:1.4">${t}</span></div>`).join('')}</div>${c.note ? `<p class="cite">${c.note}</p>` : ''}`),
  bars: (w, h, c) => { const max = Math.max(...c.items.map(i => i[1])); return frame(w, h, c, `<div class="kick">${c.kick}</div><h2 class="ttl" style="font-size:calc(64px*var(--u))">${c.title}</h2><div style="display:flex;flex-direction:column;gap:calc(30px*var(--u))">${c.items.map(([l, v, lab, hi]) => `<div><div style="font:800 calc(26px*var(--u)) Archivo;color:var(--fg);margin-bottom:calc(10px*var(--u))">${l}</div><div style="display:flex;align-items:center;gap:calc(18px*var(--u))"><div style="height:calc(64px*var(--u));width:${(v / max) * 72}%;background:${hi ? Y : 'var(--fg)'};border:calc(3px*var(--u)) solid var(--fg)"></div><span class="anton" style="font-size:calc(44px*var(--u));color:var(--fg)">${lab}</span></div></div>`).join('')}</div>${c.note ? `<p class="cite">${c.note}</p>` : ''}`); },
  cta: (w, h) => frameCTA(w, h),
  news: (w, h, c) => require('./news.js').newsPost(w, h, c),
  single: (w, h, c) => {
    const { m, mb, mt } = marg(w, h), u = w / 1080;
    return bg(c.bgc || Y) + abs(`left:${m}px;top:${mt}px`, tag(c.tag, 24 * u, { bgc: K, fg: Y })) + abs(`right:${m}px;top:${mt + 6 * u}px;font:600 ${22 * u}px/1 Archivo;letter-spacing:.12em;color:${K}`, c.date || '')
      + abs(`left:${m}px;right:${m}px;top:${mt + 120 * u}px;bottom:${mb + 120 * u}px;display:flex;flex-direction:column;justify-content:center;gap:${40 * u}px`,
        hlText(c.headline, (c.hs || 112) * u, K, K, Y, 'line-height:1.04') + (c.sub ? `<p style="font:800 ${36 * u}px/1.35 Archivo;color:${K}">${c.sub}</p>` : '')
        + (c.points ? `<div style="display:flex;flex-direction:column;gap:${18 * u}px;margin-top:${10 * u}px">${c.points.map(p => `<div style="display:flex;gap:${18 * u}px;align-items:flex-start"><div style="flex:none;width:${18 * u}px;height:${18 * u}px;background:${K};margin-top:${14 * u}px"></div><p style="font:400 ${32 * u}px/1.45 Archivo;color:${K}">${p}</p></div>`).join('')}</div>` : ''))
      + abs(`left:${m}px;right:${m + 380 * u}px;bottom:${mb}px;font:600 ${20 * u}px/1.35 Archivo;color:${K}`, c.src ? `SUMBER: ${c.src}` : '')
      + abs(`right:${m}px;bottom:${mb - 4 * u}px`, lockup(28 * u, S.onyellow));
  },
  photoSingle: (w, h, c) => {
    const { m, mb, mt } = marg(w, h), u = w / 1080, ph = Math.round(h * (h / w > 1.6 ? .40 : .42));
    return bg(K) + abs(`left:0;right:0;top:0;height:${ph}px;background:url(${c.img}) ${c.pos || 'center'}/cover;filter:grayscale(1) contrast(1.1)`)
      + abs(`left:0;right:0;top:${ph - 160 * u}px;height:${160 * u}px;background:linear-gradient(to bottom,rgba(11,11,12,0),${K})`)
      + abs(`left:${m}px;top:${mt}px`, tag(c.tag, 24 * u)) + abs(`right:${m}px;top:${mt + 6 * u}px;font:600 ${22 * u}px/1 Archivo;letter-spacing:.12em;color:#fff`, c.date || '')
      + abs(`left:${m}px;right:${m}px;top:${ph - 120 * u}px;bottom:${mb + 120 * u}px;display:flex;flex-direction:column;justify-content:flex-start;gap:${30 * u}px`,
        hlText(c.headline, (c.hs || 88) * u, W, Y, K, 'line-height:1.04')
        + `<div style="display:flex;flex-direction:column;gap:${16 * u}px">${c.points.map(([a, b]) => `<div style="display:grid;grid-template-columns:${190 * u}px 1fr;gap:${20 * u}px;align-items:baseline"><span class="anton" style="font-size:${34 * u}px;color:${Y};line-height:1.1">${a}</span><p style="font:400 ${29 * u}px/1.42 Archivo;color:#E6E6E8">${b}</p></div>`).join('')}</div>`)
      + abs(`left:${m}px;right:${m + 380 * u}px;bottom:${mb}px;font:600 ${18 * u}px/1.4 Archivo;color:#8A8A8F`, `SUMBER: ${c.src}<br>FOTO: ${c.credit}`)
      + abs(`right:${m}px;bottom:${mb}px`, lockup(26 * u, S.reverse));
  },
  storyPost: (w, h, c) => bg(Y) + abs('left:0;right:0;top:200px;display:flex;justify-content:center', lockup(34, S.onyellow))
    + abs('left:0;right:0;top:320px;text-align:center', hlText('<span class="hl">POST BARU!</span>', 140, K, K, Y))
    + abs(`left:160px;top:560px;width:760px;height:950px;background:${K}`) + abs(`left:140px;top:540px;width:760px;height:950px;border:10px solid ${K};background:url(${c.img}) center/cover`)
    + abs('left:0;right:0;top:1580px;display:flex;justify-content:center', `<div style="display:flex;align-items:center;gap:18px"><span class="anton" style="font-size:56px;color:${K}">${c.cta || 'CEK DI FEED'}</span>${chev(36, K)}</div>`),
  storyQuiz: (w, h, c) => bg(K) + abs(`inset:0;background:repeating-linear-gradient(115deg,rgba(255,225,77,.08) 0 18px,transparent 18px 54px)`)
    + abs('left:72px;top:210px', lockup(30, S.reverse)) + abs('left:72px;right:72px;top:420px', tag(c.tag, 26) + hlText(c.q, 104, W, Y, K, 'line-height:1.05;margin-top:40px'))
    + abs(`left:140px;right:140px;top:1050px;height:330px;border:6px dashed ${Y};display:flex;align-items:center;justify-content:center;font:800 24px/1.4 Archivo;letter-spacing:.14em;color:${Y};text-align:center`, 'TEMPEL STIKER<br>KUIS / POLLING DI SINI')
    + abs(`left:72px;right:72px;top:1460px;font:600 30px/1.4 Archivo;color:#CFCFD3;text-align:center`, c.hint || ''),
};

// ---------- video scenes (CSS animations, captured frame-by-frame) ----------
const ANIM = `
@keyframes up{from{transform:translateY(60px);opacity:0}to{transform:none;opacity:1}}
@keyframes sweep{0%{background-size:0% 100%;color:#FFFFFF}60%{color:#FFFFFF}100%{background-size:100% 100%;color:${K}}}
@keyframes pop{0%{transform:scale(.6);opacity:0}70%{transform:scale(1.06);opacity:1}100%{transform:scale(1)}}
@keyframes zoom{from{transform:scale(1)}to{transform:scale(1.08)}}
.a-up{animation:up .5s cubic-bezier(.2,.8,.2,1) both}
.a-pop{animation:pop .55s cubic-bezier(.2,.8,.2,1) both}
.vhl{background:linear-gradient(${Y},${Y}) no-repeat 0 0/0% 100%;color:${K};padding:0 .08em;animation:sweep .45s ease-out both;-webkit-box-decoration-break:clone;box-decoration-break:clone}
`;
function scene(sc, i, n) {
  // sc: {t: seconds, kick, text (may contain <hl>), big, small, end}
  const d = (x) => `animation-delay:${x}s`;
  const txt = (sc.text || '').replace(/<hl>/g, `<span class="vhl" style="animation-delay:.55s">`).replace(/<\/hl>/g, '</span>');
  let inner;
  if (sc.end) inner = `<div style="position:absolute;inset:0;background:${Y}"></div><div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:50px;padding-bottom:200px"><div class="a-pop">${sym(220, { tile: K, k: Y, dot: Y })}</div><div class="a-up" style="${d(.3)}">${wm(110, S.onyellow)}</div><p class="anton a-up" style="${d(.6)};font-size:64px;color:${K};text-align:center;line-height:1.1">FOLLOW<br>BIAR NGGAK KETINGGALAN</p></div>`;
  else inner = `<div style="position:absolute;inset:0;background:${K}"></div>${sc.img ? `<div style="position:absolute;inset:-5%;background:url(data:image/jpeg;base64,${fs.readFileSync(sc.img).toString('base64')}) center/cover;animation:zoom ${sc.t}s linear both"></div><div style="position:absolute;inset:0;background:linear-gradient(rgba(11,11,12,.55),rgba(11,11,12,.75) 60%,rgba(11,11,12,.92))"></div>${sc.credit ? `<p style="position:absolute;right:40px;top:260px;font:600 20px/1.3 Archivo;color:rgba(255,255,255,.8);letter-spacing:.06em;text-transform:uppercase">${sc.credit}</p>` : ''}` : `<div style="position:absolute;inset:-5%;background:repeating-linear-gradient(115deg,rgba(255,225,77,.07) 0 18px,transparent 18px 54px);animation:zoom ${sc.t}s linear both"></div>`}
    <div style="position:absolute;left:80px;right:110px;top:380px;bottom:520px;display:flex;flex-direction:column;justify-content:center;gap:44px">
      ${sc.kick ? `<div class="a-up">${tag(sc.kick, 28)}</div>` : ''}
      ${sc.big ? `<div class="anton a-pop" style="${d(.15)};font-size:${sc.bs || 210}px;line-height:.95;color:${Y}">${sc.big}</div>` : ''}
      ${txt ? `<p class="anton a-up" style="${d(sc.big ? .4 : .15)};font-size:${sc.ts || 100}px;line-height:1.06;color:${W}">${txt}</p>` : ''}
      ${sc.small ? `<p class="a-up" style="${d(.8)};font:400 40px/1.45 Archivo;color:#D9D9DC">${sc.small}</p>` : ''}
    </div>
    <div style="position:absolute;left:0;right:0;top:200px;display:flex;justify-content:center">${lockup(30, S.reverse)}</div>
    ${sc.src ? `<p style="position:absolute;left:80px;right:110px;bottom:420px;font:600 24px/1.35 Archivo;color:#8A8A8F">SUMBER: ${sc.src}</p>` : ''}`;
  return `<div style="position:absolute;inset:0;overflow:hidden">${inner}</div><div id="prog" style="position:absolute;left:0;top:0;height:12px;background:${Y};width:0"></div>`;
}

(async () => {
  const content = require(path.resolve(process.argv[2]));
  const OUT = process.argv[3];
  const browser = await chromium.launch();
  const page = await (await browser.newContext({ deviceScaleFactor: 1 })).newPage();
  async function png(file, w, h, html) {
    fs.mkdirSync(path.dirname(file), { recursive: true });
    await page.setViewportSize({ width: w, height: h });
    await page.setContent(doc(w, `<div style="position:relative;width:${w}px;height:${h}px;overflow:hidden">${html}</div>`));
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: file, clip: { x: 0, y: 0, width: w, height: h } });
  }
  const sizes = { 'IG-FB_1080x1350': [1080, 1350], 'TikTok_1080x1920': [1080, 1920] };
  for (const post of content.posts) {
    const dir = path.join(OUT, post.folder);
    if (post.type === 'carousel' || post.type === 'single') {
      for (const [sz, [w, h]] of Object.entries(sizes)) {
        for (let i = 0; i < post.slides.length; i++) {
          const s = { ...post.slides[i] }; if (s.imgFile) s.img = 'data:image/jpeg;base64,' + fs.readFileSync(s.imgFile).toString('base64');
          const html = s.layout === 'cover' ? cover(w, h, s) : L[s.layout](w, h, { ...s, no: post.type === 'carousel' ? `${i + 1}/${post.slides.length}` : '' });
          await png(path.join(dir, sz, post.type === 'single' ? `${post.slug}.png` : `slide-${String(i + 1).padStart(2, '0')}.png`), w, h, html);
        }
      }
    }
    if (post.type === 'story') {
      for (let i = 0; i < post.slides.length; i++) {
        const s = { ...post.slides[i] };
        if (s.imgFrom) s.img = 'data:image/png;base64,' + fs.readFileSync(path.join(OUT, s.imgFrom)).toString('base64');
        await png(path.join(dir, `story-${String(i + 1).padStart(2, '0')}.png`), 1080, 1920, L[s.layout](1080, 1920, s));
      }
    }
    if (post.type === 'video') {
      fs.mkdirSync(dir, { recursive: true });
      const file = path.join(dir, `${post.slug}_1080x1920.mp4`), fps = 30;
      const total = post.scenes.reduce((a, s) => a + s.t, 0);
      const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-i', '-', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-shortest',
        ...(process.env.VCODEC === 'hevc' ? ['-c:v', 'libx265', '-preset', 'slow', '-crf', process.env.CRF || '26', '-tag:v', 'hvc1', '-x265-params', 'log-level=error'] : ['-c:v', 'libx264', '-preset', 'medium', '-crf', '24']), '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '64k', '-movflags', '+faststart', file]);
      ff.stderr.on('data', d => process.stderr.write(d));
      await page.setViewportSize({ width: 1080, height: 1920 });
      let elapsed = 0;
      for (let i = 0; i < post.scenes.length; i++) {
        const sc = post.scenes[i];
        await page.setContent(`<!doctype html><html><head><meta charset="utf-8"><style>${FONTCSS}${BASE}${ANIM}</style></head><body><div id="art" style="position:relative;width:1080px;height:1920px">${scene(sc, i, post.scenes.length)}</div></body></html>`);
        await page.evaluate(() => document.fonts.ready);
        const frames = Math.round(sc.t * fps);
        for (let f = 0; f < frames; f++) {
          const t = f / fps, gt = elapsed + t;
          await page.evaluate(([t, p]) => { document.getAnimations().forEach(a => { a.pause(); a.currentTime = t * 1000; }); document.getElementById('prog').style.width = (p * 100) + '%'; }, [t, gt / total]);
          const buf = await page.screenshot({ type: 'jpeg', quality: 88 });
          if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
        }
        elapsed += sc.t;
      }
      ff.stdin.end(); await new Promise(r => ff.on('close', r));
      // cover frame for Reels/TikTok/Shorts
      await png(path.join(dir, `${post.slug}_cover_1080x1920.png`), 1080, 1920, cover(1080, 1920, post.cover));
    }
    console.log('done', post.folder);
  }
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
