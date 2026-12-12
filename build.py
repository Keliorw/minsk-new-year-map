import json, sys
sys.path.insert(0, '.')
from places import PLACES
geo = json.load(open('geo.json'))
# ручные поправки там, где геокодер промахнулся или нашёл не тот объект
FIX = {
    'vgorod': (53.90395, 27.55430),   # КЗ «Верхний город», пл. Свободы 19 (геокодер нашёл деревню Раков)
    'ds': (53.90815, 27.54830),       # сам Дворец спорта
    'manifest': (53.91790, 27.57900), # сквер «Манифест», Кульман 1/8
    'dinamo': (53.89670, 27.56000),   # верхняя площадка стадиона
    'domr': (53.91530, 27.56600),     # тот же дом, что Louis Prima — чуть сдвинут, чтобы метки не слиплись
}
out = []
for p in PLACES:
    if p['id'] in FIX: lat, lon = FIX[p['id']]
    elif geo.get(p['id']): lat, lon = geo[p['id']]
    else: lat, lon = p['lat'], p['lon']
    st = p['status']
    if st.startswith(('Открыто', 'Идёт')): state = 'open'
    elif p['cat'] == 'city' or 'Фотозоны уже' in st or 'монтируются' in st: state = 'partial'
    else: state = 'soon'
    if p['cat'] == 'city' and st.startswith(('Фотозона установлена',)): state = 'open'
    d = {k: p.get(k) for k in ('id', 'cat', 'name', 'addr', 'status', 'when', 'desc', 'tip', 'ig')}
    d.update(lat=round(lat, 6), lon=round(lon, 6), state=state)
    out.append(d)
open('data.js', 'w').write('window.PLACES = ' + json.dumps(out, ensure_ascii=False, indent=1) + ';\n')
from collections import Counter
print(len(out), Counter(o['state'] for o in out), Counter(o['cat'] for o in out))
