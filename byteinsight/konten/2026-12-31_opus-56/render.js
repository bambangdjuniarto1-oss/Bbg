// node render.js <workdir> <out> [--still t1,t2,...] ; workdir berisi vo.json, l1/, l2/
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'); const { FONTCSS, BASE } = require('../../engine/brand.js');
const [wd, out, fl, ts] = process.argv.slice(2), FPS = 30, vo = JSON.parse(fs.readFileSync(wd + '/vo.json')), DUR = 52.6;
const uri = f => 'data:image/jpeg;base64,' + fs.readFileSync(f).toString('base64'), ada = d => fs.readdirSync(d).sort(), near = (d, i) => { const a = ada(d); return d + '/' + a[Math.max(0, Math.min(a.length - 1, a.filter(f => parseInt(f) <= i).length - 1))]; };
const kode = fs.readFileSync(path.join(__dirname, 'laut.glsl'), 'utf8').split('\n').join(' ').match(/.{1,60}/g);
(async () => {
  const b = await chromium.launch(), N = Math.round(DUR * FPS), jobs = fl === '--still' ? ts.split(',').map(t => Math.round(t * FPS)) : [...Array(N).keys()]; let q = 0; fs.mkdirSync(out, { recursive: true });
  await Promise.all([...Array(4)].map(async () => { const p = await b.newPage(); p.on('pageerror', e => { console.error(e); process.exit(1); }); await p.setContent(`<style>${FONTCSS}${BASE}</style><canvas id=c width=1080 height=1920></canvas><script>${fs.readFileSync(path.join(__dirname, 'film.js'), 'utf8')}</script>`);
    await p.evaluate(a => siap(a), { kode, vo }); await p.evaluate(u => muat('wall', u), uri(near(wd + '/l1', 60)));
    while (q < jobs.length) { const i = jobs[q++], t = i / FPS; if (t < 4.5) await p.evaluate(u => muat('laut', u), uri(near(wd + '/l1', i))); if (t > 44.8 && t < 50.4) await p.evaluate(u => muat('laut2', u), uri(near(wd + '/l2', i - 1344)));
      const u = await p.evaluate(t => { renderAt(t); return c.toDataURL('image/jpeg', .95); }, t); fs.writeFileSync(`${out}/${String(i).padStart(5, '0')}.jpg`, Buffer.from(u.split(',')[1], 'base64')); } }));
  await b.close();
})();
