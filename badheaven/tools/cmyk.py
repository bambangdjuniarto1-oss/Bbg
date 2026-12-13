"""Ubah PDF RGB (dari Chromium) jadi PDF CMYK dengan nilai CMYK brand yang persis.
python3 tools/cmyk.py in.pdf out.pdf
- Warna palet -> nilai CMYK resmi (lihat PALET).  Hitam: teks = K100, bidang = rich black C60 M50 Y50 K100.
- Putih -> 0/0/0/0.  Warna lain -> konversi sederhana dengan GCR penuh (K maksimal)."""
import sys, pikepdf
from pikepdf import Operator, Name

PALET = {  # hex: (c, m, y, k) dalam %
    '0B0B0B': (60, 50, 50, 100), '2A2928': (0, 4, 6, 88), 'A6A29A': (0, 2, 8, 38),
    'E8501E': (0, 78, 92, 3), '6B1218': (25, 95, 85, 35), 'E4E0D8': (3, 4, 8, 6), 'FFFFFF': (0, 0, 0, 0),
}
PAL = [(tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)), v) for h, v in PALET.items()]

def to_cmyk(r, g, b, text):
    for (pr, pg, pb), v in PAL:
        if abs(r - pr) < .012 and abs(g - pg) < .012 and abs(b - pb) < .012:
            if v == (60, 50, 50, 100) and text: v = (0, 0, 0, 100)
            return [x / 100 for x in v]
    k = 1 - max(r, g, b)
    if k >= .999: return [0, 0, 0, 1]
    return [(1 - r - k) / (1 - k), (1 - g - k) / (1 - k), (1 - b - k) / (1 - k), k]

seen = set()
def convert(obj, pdf):
    if obj.objgen in seen and obj.objgen != (0, 0): return
    seen.add(obj.objgen)
    ops = pikepdf.parse_content_stream(obj)
    out = []; intext = False
    for operands, op in ops:
        o = str(op)
        if o == 'BT': intext = True
        elif o == 'ET': intext = False
        if o in ('rg', 'RG'):
            c = to_cmyk(*[float(x) for x in operands], intext)
            out.append(([round(x, 4) for x in c], Operator('k' if o == 'rg' else 'K')))
        elif o in ('g', 'G'):
            v = float(operands[0]); c = to_cmyk(v, v, v, intext)
            out.append(([round(x, 4) for x in c], Operator('k' if o == 'g' else 'K')))
        else:
            out.append((operands, op))
    data = pikepdf.unparse_content_stream(out)
    if isinstance(obj, pikepdf.Page): obj.obj.Contents = pdf.make_stream(data)
    else: obj.write(data)

def walk_resources(res, pdf):
    if res is None: return
    for _, xo in (res.get('/XObject') or {}).items():
        if xo.get('/Subtype') == '/Form':
            convert(xo, pdf); walk_resources(xo.get('/Resources'), pdf)
    for _, f in (res.get('/Font') or {}).items():
        if f.get('/Subtype') == '/Type3':
            for _, cp in f.CharProcs.items(): convert(cp, pdf)
            walk_resources(f.get('/Resources'), pdf)
    for _, sh in (res.get('/Shading') or {}).items():
        print('peringatan: ada shading/gradien RGB, tidak dikonversi', file=sys.stderr)

pdf = pikepdf.open(sys.argv[1])
for page in pdf.pages:
    convert(page, pdf); walk_resources(page.Resources, pdf)
    page.Resources.ProcSet = pikepdf.Array([Name.PDF, Name.Text])
pdf.save(sys.argv[2])
