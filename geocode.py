import json, time, urllib.request, urllib.parse, math, sys
sys.path.insert(0, '.')
from places import PLACES
UA = {'User-Agent': 'minsk-ny-map/1.0'}
def geo(q):
    url = 'https://nominatim.openstreetmap.org/search?' + urllib.parse.urlencode({'q': q, 'format': 'json', 'limit': 1, 'countrycodes': 'by'})
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=20) as r:
        d = json.load(r)
    return (float(d[0]['lat']), float(d[0]['lon']), d[0]['display_name'][:70]) if d else None
out = {}
for p in PLACES:
    try: g = geo(p['addr'])
    except Exception as e: g = None; print('ERR', p['id'], e)
    time.sleep(1.1)
    m = (p.get('lat'), p.get('lon'))
    dist = None
    if g and m[0]:
        dist = round(math.hypot((g[0]-m[0])*111000, (g[1]-m[1])*65000))
    print(f"{p['id']:10} manual={m} geo={g[:2] if g else None} d={dist}m  {g[2] if g else ''}")
    out[p['id']] = g[:2] if g else None
json.dump(out, open('geo.json', 'w'), ensure_ascii=False, indent=1)
