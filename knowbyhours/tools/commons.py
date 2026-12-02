import sys, json, urllib.parse, urllib.request, re
UA = {'User-Agent': 'KBH-content-tool/1.0 (contact via site)'}
def api(params):
    url = 'https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode({**params, 'format': 'json'})
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30))
def search(q, n=12):
    d = api({'action': 'query', 'generator': 'search', 'gsrsearch': q + ' filetype:bitmap', 'gsrnamespace': 6, 'gsrlimit': n,
             'prop': 'imageinfo', 'iiprop': 'url|size|extmetadata', 'iiurlwidth': 1600})
    out = []
    for p in (d.get('query', {}).get('pages', {}) or {}).values():
        ii = p['imageinfo'][0]; m = ii.get('extmetadata', {})
        lic = m.get('LicenseShortName', {}).get('value', '')
        art = re.sub('<[^>]+>', '', m.get('Artist', {}).get('value', '')).strip()
        out.append((p['title'], lic, ii['width'], ii['height'], art[:40], ii.get('thumburl')))
    return out
for q in sys.argv[1:]:
    print('==', q)
    for t in search(q):
        ok = re.match(r'(CC0|Public domain|CC BY \d|CC BY-SA \d)', t[1])
        print(('OK ' if ok else '-- ') + ' | '.join(map(str, t[:5])))
