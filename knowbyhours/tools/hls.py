import sys, urllib.request, urllib.parse, os
UA={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/124 Safari/537.36'}
def get(u): return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
url,out=sys.argv[1],sys.argv[2]
pl=get(url).decode()
lines=[l.strip() for l in pl.splitlines()]
init=[l for l in lines if l.startswith('#EXT-X-MAP')]
segs=[l for l in lines if l and not l.startswith('#')]
with open(out,'wb') as f:
    if init:
        uri=init[0].split('URI="')[1].split('"')[0]; f.write(get(urllib.parse.urljoin(url,uri)))
    for s in segs: f.write(get(urllib.parse.urljoin(url,s)))
print(out, len(segs), 'segments', os.path.getsize(out))
