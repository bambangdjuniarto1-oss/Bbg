"""Bangun wordmark BAD HEAVEN jadi SVG vektor dari outline font OFL.
Tiap baris dijustify ke lebar yang sama dengan mengatur sumbu wdth font variabel."""
import io, sys, json
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

_cache = {}
def instance(path, wdth, wght):
    key = (path, round(wdth, 2), wght)
    if key not in _cache:
        f = TTFont(path)
        axes = {a.axisTag for a in f['fvar'].axes}
        loc = {'wght': wght}
        if 'wdth' in axes: loc['wdth'] = wdth
        _cache[key] = instantiateVariableFont(f, loc)
    return _cache[key]

from fontTools.pens.basePen import BasePen
class _Flat(BasePen):
    def __init__(self, gs):
        super().__init__(gs); self.polys=[]; self.cur=[]
    def _moveTo(self, p): self.cur=[p]
    def _lineTo(self, p): self.cur.append(p)
    def _curveToOne(self, a, b, c):
        p0=self.cur[-1]
        for i in range(1,17):
            t=i/16; mt=1-t
            self.cur.append((mt**3*p0[0]+3*mt*mt*t*a[0]+3*mt*t*t*b[0]+t**3*c[0], mt**3*p0[1]+3*mt*mt*t*a[1]+3*mt*t*t*b[1]+t**3*c[1]))
    def _qCurveToOne(self, a, b):
        p0=self.cur[-1]
        for i in range(1,17):
            t=i/16; mt=1-t
            self.cur.append((mt*mt*p0[0]+2*mt*t*a[0]+t*t*b[0], mt*mt*p0[1]+2*mt*t*a[1]+t*t*b[1]))
    def _closePath(self):
        if self.cur: self.polys.append(self.cur); self.cur=[]
    _endPath=_closePath

def _profile(g, gs, capu, n=60):
    """min/max ink x per horizontal band (font units). None where empty."""
    fp=_Flat(gs); g.draw(fp)
    L=[None]*n; R=[None]*n
    for k in range(n):
        y=(k+0.5)/n*capu; xs=[]
        for poly in fp.polys:
            for (x1,y1),(x2,y2) in zip(poly, poly[1:]+poly[:1]):
                if (y1<=y<y2) or (y2<=y<y1):
                    xs.append(x1+(y-y1)*(x2-x1)/(y2-y1))
        if xs: L[k]=min(xs); R[k]=max(xs)
    return L,R

def ink_width(path, ch, wdth, wght, cap):
    f = instance(path, wdth, wght); gs = f.getGlyphSet()
    capu = f['OS/2'].sCapHeight
    bp = BoundsPen(gs); gs[f.getBestCmap()[ord(ch)]].draw(bp)
    return (bp.bounds[2] - bp.bounds[0]) * cap / capu

def fit_glyph(path, ch, target, wght, cap, lo, hi):
    for _ in range(25):
        m = (lo + hi) / 2
        if ink_width(path, ch, m, wght, cap) > target: hi = m
        else: lo = m
    return lo

def line(path, text, wdth, wght, cap, track, optical=True):
    if not optical: return _line_plain(path, text, wdth, wght, cap, track)
    f = instance(path, wdth[0] if isinstance(wdth, (list, tuple)) else wdth, wght)
    gs = f.getGlyphSet(); cmap = f.getBestCmap()
    capu = f['OS/2'].sCapHeight or f['head'].unitsPerEm * 0.7
    s = cap / capu
    gap = track * capu
    off = 0.0; d = []; prevR = None; prevoff = 0.0; right = 0.0
    for i, ch in enumerate(text):
        if isinstance(wdth, (list, tuple)):
            f = instance(path, wdth[i], wght); gs = f.getGlyphSet(); cmap = f.getBestCmap()
        g = gs[cmap[ord(ch)]]
        L, R = _profile(g, gs, capu)
        if prevR is None:
            off = -min(v for v in L if v is not None)
        else:
            need = max(prevoff + pr - l for pr, l in zip(prevR, L) if pr is not None and l is not None)
            off = need + gap
        pen = SVGPathPen(gs)
        g.draw(TransformPen(pen, (s, 0, 0, -s, off * s, cap)))
        d.append(pen.getCommands())
        right = max(right, off + max(v for v in R if v is not None))
        prevR, prevoff = R, off
    return ' '.join(d), right * s

def _line_plain(path, text, wdth, wght, cap, track):
    """Return (svg path d, width px, ink bbox) for text with cap height `cap` px.
    track = gap between glyph inks in units of cap height (ink-to-ink spacing)."""
    f = instance(path, wdth, wght)
    gs = f.getGlyphSet(); cmap = f.getBestCmap()
    capu = f['OS/2'].sCapHeight or f['head'].unitsPerEm * 0.7
    s = cap / capu
    x = 0.0; d = []
    for i, ch in enumerate(text):
        g = gs[cmap[ord(ch)]]
        bp = BoundsPen(gs); g.draw(bp); xmin, ymin, xmax, ymax = bp.bounds
        # place so ink starts at x
        pen = SVGPathPen(gs)
        tp = TransformPen(pen, (s, 0, 0, -s, x - xmin * s, cap))
        g.draw(tp)
        d.append(pen.getCommands())
        x += (xmax - xmin) * s + (track * cap if i < len(text) - 1 else 0)
    return ' '.join(d), x

def fit(path, text, width, wght, cap, track, lo, hi):
    for _ in range(30):
        mid = (lo + hi) / 2
        _, w = line(path, text, mid, wght, cap, track)
        if w > width: hi = mid
        else: lo = mid
    return lo

def stack_custom(path, wght, width=1144, cap=268, gap=19, track=0.04, rng=(50, 150), targets=None, minw=None):
    """BAD dijustify penuh; HEAVEN: H/E/N dipaskan ke lebar target, A & V mengisi sisa."""
    out = []
    wd = fit(path, 'BAD', width, wght, cap, track, *rng)
    d, _ = line(path, 'BAD', wd, wght, cap, track)
    out.append(f'<path d="{d}"/>'); info = {'BAD': round(wd, 1)}
    fixed = {c: fit_glyph(path, c, targets[c], wght, cap, *rng) for c in 'HEN'}
    if minw:
        for c, v in minw.items(): fixed[c] = max(fixed[c], v)
    lo, hi = rng
    for _ in range(25):
        m = (lo + hi) / 2
        ws = [fixed['H'], fixed['E'], m, m, fixed['E'], fixed['N']]
        _, w = line(path, 'HEAVEN', ws, wght, cap, track)
        if w > width: hi = m
        else: lo = m
    ws = [fixed['H'], fixed['E'], lo, lo, fixed['E'], fixed['N']]
    d, _ = line(path, 'HEAVEN', ws, wght, cap, track)
    out.append(f'<path transform="translate(0 {cap + gap})" d="{d}"/>')
    info['HEAVEN'] = [round(v, 1) for v in ws]
    return out, width, 2 * cap + gap, info

def stack(path, wght, width=1144, cap=268, gap=19, track=0.04, rng=(50, 150), hscale=False):
    """Wordmark tumpuk. Kalau font tidak punya wdth, pakai skala horizontal."""
    out = []; y = 0; info = {}
    for t in ['BAD', 'HEAVEN']:
        if hscale:
            d, w = line(path, t, 100, wght, cap, track)
            sx = width / w
            out.append(f'<path transform="translate(0 {y}) scale({sx:.4f} 1)" d="{d}"/>')
            info[t] = round(sx, 3)
        else:
            wd = fit(path, t, width, wght, cap, track, *rng)
            d, w = line(path, t, wd, wght, cap, track)
            out.append(f'<path transform="translate(0 {y})" d="{d}"/>')
            info[t] = round(wd, 1)
        y += cap + gap
    h = y - gap
    return out, width, h, info

def oneline(path, wght, cap=268, track=0.04, wdth=100, space=0.32):
    d1, w1 = line(path, 'BAD', wdth, wght, cap, track)
    d2, w2 = line(path, 'HEAVEN', wdth, wght, cap, track)
    sp = space * cap
    return [f'<path d="{d1}"/>', f'<path transform="translate({w1+sp:.2f} 0)" d="{d2}"/>'], w1 + sp + w2, cap

def svg(paths, w, h, fill='#0B0B0B', pad=0, bg=None):
    W, H = w + 2 * pad, h + 2 * pad
    b = f'<rect width="{W:.2f}" height="{H:.2f}" fill="{bg}"/>' if bg else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.2f} {H:.2f}" width="{W:.0f}" height="{H:.0f}">'
            f'{b}<g fill="{fill}" transform="translate({pad} {pad})">' + ''.join(paths) + '</g></svg>')
