// render adegan laut ke JPG: node laut.js <outdir> <t0> <frames> <senja0> <senja1> [step]
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const [out, t0, n, d0, d1, step = 1] = process.argv.slice(2).map((v, i) => i ? +v : v); fs.mkdirSync(out, { recursive: true });
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage();
  await p.setContent('<canvas id=c width=720 height=1280></canvas>');
  const err = await p.evaluate(fs_ => { const g = window.g = c.getContext('webgl', { preserveDrawingBuffer: true }), P = window.P = g.createProgram(); let e = '';
    for (const [t, s] of [[g.VERTEX_SHADER, 'attribute vec2 a;void main(){gl_Position=vec4(a,0,1);}'], [g.FRAGMENT_SHADER, fs_]]) { const h = g.createShader(t); g.shaderSource(h, s); g.compileShader(h); e += g.getShaderInfoLog(h) || ''; g.attachShader(P, h); }
    g.linkProgram(P); g.useProgram(P); g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW); g.enableVertexAttribArray(0); g.vertexAttribPointer(0, 2, g.FLOAT, false, 0, 0); return e; }, fs.readFileSync(path.join(__dirname, 'laut.glsl'), 'utf8'));
  if (err) throw new Error(err);
  const s = Date.now();
  for (let i = 0; i < n; i += step) { const u = await p.evaluate(([T, D]) => { g.uniform2f(g.getUniformLocation(P, 'R'), 720, 1280); g.uniform1f(g.getUniformLocation(P, 'T'), T); g.uniform1f(g.getUniformLocation(P, 'D'), D); g.drawArrays(g.TRIANGLES, 0, 3); return c.toDataURL('image/jpeg', .93); }, [t0 + i / 30, d0 + (d1 - d0) * i / n]);
    fs.writeFileSync(`${out}/${String(i).padStart(4, '0')}.jpg`, Buffer.from(u.split(',')[1], 'base64')); }
  console.log('ms/frame', (Date.now() - s) / Math.ceil(n / step)); await b.close();
})();
