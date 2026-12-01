import sys, re, html, urllib.request
UA={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36'}
def meta(h, prop):
    m = re.search(r'<meta[^>]+(?:property|name)=["\']%s["\'][^>]+content=["\']([^"\']+)' % re.escape(prop), h) or \
        re.search(r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+(?:property|name)=["\']%s["\']' % re.escape(prop), h)
    return html.unescape(m.group(1)) if m else None
for url in sys.argv[1:]:
    try:
        h = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30).read().decode('utf-8', 'ignore')
    except Exception as e:
        print('ERR', url, e); continue
    print('URL ', url)
    print('IMG ', meta(h, 'og:image'))
    txt = re.sub(r'<[^>]+>', ' ', h); txt = re.sub(r'\s+', ' ', html.unescape(txt))
    cands = set(re.findall(r'\((?:ANTARA FOTO|ANTARA|Dok\.?|Foto|FOTO|Sumber)[^)]{3,90}\)', txt))
    cands |= set(re.findall(r'(?:Foto|FOTO|Photo|Sumber foto)\s*:\s*[^.|]{3,70}', txt)[:6])
    cands |= set(re.findall(r'(?:Instagram|Dok\.|Dokumentasi|Courtesy)[^.|]{0,50}(?:Pictures|Production|Films?|Setpres|BPMI|Kemenperin|@\w+)', txt)[:4])
    for c in list(cands)[:10]: print('CRED', c.strip()[:120])
    print()
