"""Generate semua file logo BAD HEAVEN (SVG) ke badheaven/logo/.
Jalankan dari folder badheaven/:  python3 tools/logo.py"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import wordmark as W

FONT = 'fonts/Anybody-Variable.woff2'
INK, PAPER = '#0B0B0B', '#FFFFFF'
CAP, GAP, TRACK = 268, 19, 0.03
# lebar huruf HEAVEN dicocokkan dengan wordmark asli (01-logo-wordmark.jpg)
TARGETS = {'H': 190 * 1.03, 'E': 157 * 1.03, 'N': 188 * 1.03}
MINW = {'N': 66}  # N di bawah ~60 diagonalnya jadi terlalu tipis

def stack():
    return W.stack_custom(FONT, 900, width=1144, cap=CAP, gap=GAP, track=TRACK, targets=TARGETS, minw=MINW)

def oneline(wdth=118):
    return W.oneline(FONT, 900, cap=CAP, track=TRACK, wdth=wdth, space=0.30)

def mono_stack():
    """B di atas H, dua-duanya dijustify ke lebar yang sama -> blok kotak (gema wordmark tumpuk)."""
    w = 2 * CAP + GAP
    out = []
    for i, t in enumerate('BH'):
        wd = W.fit(FONT, t, w, 900, CAP, TRACK, 50, 150)
        d, _ = W.line(FONT, t, wd, 900, CAP, TRACK)
        out.append(f'<path transform="translate(0 {i*(CAP+GAP)})" d="{d}"/>')
    return out, w, 2 * CAP + GAP

def mono_pair(wdth=112):
    d, w = W.line(FONT, 'BH', wdth, 900, CAP, TRACK)
    return [f'<path d="{d}"/>'], w, CAP

import re
def save(name, svg):
    # bulatkan koordinat ke 1 desimal (cukup presisi, file jauh lebih kecil)
    svg = re.sub(r'-?\d+\.\d+', lambda m: ('%.1f' % float(m.group())).rstrip('0').rstrip('.'), svg)
    open(f'logo/{name}.svg', 'w').write(svg)

def boxed(paths, w, h, fg, bg, padk):
    """Taruh logo di tengah kanvas persegi berwarna (untuk foto profil)."""
    S = max(w, h) * (1 + 2 * padk)
    tx, ty = (S - w) / 2, (S - h) / 2
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S:.2f} {S:.2f}" width="1080" height="1080">'
            f'<rect width="{S:.2f}" height="{S:.2f}" fill="{bg}"/><g fill="{fg}" transform="translate({tx:.2f} {ty:.2f})">'
            + ''.join(paths) + '</g></svg>')

def halo(paths, w, h, fg, bg):
    """Monogram BH dengan halo tipis di atasnya (ironi 'heaven'), di kanvas persegi."""
    S = w * 1.9
    tx, ty = (S - w) / 2, (S - h) / 2 + h * 0.18
    rx, ry = w * 0.36, h * 0.11
    cx, cy = S / 2, ty - h * 0.26
    sw = h * 0.07
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S:.2f} {S:.2f}" width="1080" height="1080">'
            f'<rect width="{S:.2f}" height="{S:.2f}" fill="{bg}"/>'
            f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="{rx:.2f}" ry="{ry:.2f}" fill="none" stroke="{fg}" stroke-width="{sw:.2f}"/>'
            f'<g fill="{fg}" transform="translate({tx:.2f} {ty:.2f})">' + ''.join(paths) + '</g></svg>')

if __name__ == '__main__':
    p, w, h, info = stack(); print('stack', info)
    for nm, fg in [('black', INK), ('white', PAPER)]:
        save(f'BH_wordmark-stack_{nm}', W.svg(p, w, h, fill=fg))
    p, w, h = oneline()
    for nm, fg in [('black', INK), ('white', PAPER)]:
        save(f'BH_wordmark-line_{nm}', W.svg(p, w, h, fill=fg))
    ms = mono_stack(); mp = mono_pair()
    for nm, fg in [('black', INK), ('white', PAPER)]:
        save(f'BH_monogram-stack_{nm}', W.svg(ms[0], ms[1], ms[2], fill=fg))
        save(f'BH_monogram-pair_{nm}', W.svg(mp[0], mp[1], mp[2], fill=fg))
    # opsi foto profil (dipilih user)
    save('profil_A_stack', boxed(*ms, PAPER, INK, 0.34))
    save('profil_B_wordmark', boxed(*stack()[:3], PAPER, INK, 0.16))
    save('profil_C_halo', halo(*mp, PAPER, INK))
    print('ok')
