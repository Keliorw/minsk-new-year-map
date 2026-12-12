# Сборка photos.js: проверенные фото (CityDog, Наша Ніва, СБ, Global Map, сайт «Дома Рождества», Wikimedia Commons)
# + фото Onliner (onliner_images.json). Фото не копируются в репозиторий — страница грузит их по ссылке с указанием источника.
import json
CD = 'https://stat2.city-dog.by/content/'
NN = 'https://nashaniva.com/img/'
E11 = CD + 'editor_images/2026/11_november/'
src = {
 'cd_loc': ('CityDog', 'https://citydog.io/post/photolokacyji-2026/'),
 'cd_osm': ('CityDog', 'https://citydog.io/post/zaden-newyear-photozones/'),
 'cd_pinky': ('CityDog', 'https://citydog.io/post/zaden-minsk-photozone/'),
 'cd_brovar': ('CityDog', 'https://citydog.io/post/zaden-minsk-novogodnjaja/'),
 'cd_green': ('CityDog', 'https://citydog.io/post/zaden-green-photo/'),
 'cd_komar': ('CityDog', 'https://citydog.io/post/zaden-komarovka-decorated/'),
 'cd_gum': ('CityDog', 'https://citydog.io/post/zaden-vitriny-teatry/'),
 'cd_avia': ('CityDog', 'https://citydog.io/post/aviamall-photo/'),
 'cd_gal': ('CityDog', 'https://citydog.io/post/zaden-galleria-photozone/'),
 'cd_tsum': ('CityDog', 'https://citydog.io/post/vitriny-cum/'),
 'nn_gal': ('Наша Ніва', 'https://nashaniva.com/ru/410866'),
 'nn_dana': ('Наша Ніва', 'https://nashaniva.com/ru/410235'),
 'nn_oct': ('Наша Ніва', 'https://nashaniva.com/ru/410667'),
 'nn_oct0': ('Наша Ніва / Onliner', 'https://nashaniva.com/ru/411029'),
 'sb_oct': ('СБ', 'https://www.sb.by/articles/fotoreportazh-shary-girlyandy-i-predvkushenie-prazdnika-v-minske-prodolzhaetsya-ustanovka-glavnoy-el.html'),
 'gm_nez': ('Global Map / Sputnik', 'https://globalmap.io/ru/posts/3221248'),
 'domrp': ('сайт «Дома Рождества»', 'https://domrp.by/'),
}
V = {  # place -> [(url, caption, source_key)]
 'oct': [('https://io.sb.by/storage01/iblock/fff/fff7c54d1fb37652c984d10698d149aa/a67a586aea48c71978197939ccf4a906.jpg', 'Ёлку наряжают, 8 декабря', 'sb_oct'),
         (NN + 'w732d4webp1/photos/z_2026_12/photo_2026-12-02_13-49-14-yxk5j.jpg.webp', 'Ёлку наряжают, 2 декабря', 'nn_oct'),
         (NN + 'w840d4webp1/photos/z_2025_12/2025-12-15165710-myw5u.jpg.webp', 'Так площадь выглядела с огнями в прошлом году', 'nn_oct0')],
 'nez': [('https://s.globalmap.io/images/2026/11/30/3221248/6cdebb0024f8b192981853e06921da734d7f1566470eb08d7e39e1843ce6cfd3.preview.webp', 'Монтаж ёлки, 30 ноября', 'gm_nez')],
 'komar': [(E11 + '26_43131/929890668_17930407311446725_5700004526091042346_n.jpg', 'Инсталляция в крытом павильоне', 'cd_komar'),
           (CD + '_posts/43131tdde8d539.jpg', '', 'cd_komar')],
 'gum': [(CD + '_posts/43063t392fef34.jpg', 'Витрина «Театральный экспресс»', 'cd_gum')],
 'tsum': [(E11 + '23_43099/917426781_17921435397526005_1491368254006256017_n.jpg', 'Вязаный декор у входа', 'cd_loc'),
          (E11 + '23_43099/922615600_17921435460526005_4327955540292086033_n.jpg', '', 'cd_loc'),
          (CD + '_posts/43091t92ff0db3.jpg', 'Витрина', 'cd_tsum')],
 'galleria': [(NN + 'w840d4webp1/photos/z_2026_12/img_6536_92b8e951f8-agbqv.jpg.webp', 'Инсталляция в атриуме', 'nn_gal'),
              (NN + 'w732d4webp1/photos/z_2026_12/img_6540_998b76a93c-b85s5.jpg.webp', 'Инсталляция в атриуме', 'nn_gal'),
              (CD + '_posts/43194tc0ad2b19.jpg', '', 'cd_gal')],
 'dana': [(NN + 'w840d4webp1/photos/z_2026_11/aa5d93221c94cac78bb966751b33ff7a-it94d.jpg.webp', '', 'nn_dana'),
          (NN + 'w732d4webp1/photos/z_2026_11/94c663a0ecbe31a887195cb5b5ed949c-987fa.jpg.webp', '', 'nn_dana'),
          (NN + 'w732d4webp1/photos/z_2026_11/fa25b94aac34c97a652c016115a83ccf-2ssxm.jpg.webp', '', 'nn_dana')],
 'green': [(CD + 'editor_images/2026/12_december/10_43245/945687213_17922952170530218_3966764743419501780_n.jpg', '', 'cd_green'),
           (CD + 'editor_images/2026/12_december/10_43245/946640461_17922952191530218_7559838496192962619_n.jpg', '', 'cd_green'),
           (CD + 'editor_images/2026/12_december/10_43245/948827367_17922952194530218_407763766404610567_n.jpg', '', 'cd_green')],
 'avia': [(E11 + '18_43057/906882378_18083237681562808_3924560801541476370_n.jpg', '', 'cd_avia'),
          (E11 + '18_43057/907303156_18083237654562808_6429168256771178237_n.jpg', '', 'cd_avia')],
 'pinky': [(CD + '_posts/43149t60eaf33d.jpg', 'Терраса: солнце, луна и облака', 'cd_pinky')],
 'osmolovka': [(CD + '_posts/43166t9b46b41f.jpg', 'Подоконники с ветками и конфетами', 'cd_osm')],
 'brovar': [(CD + '_posts/43023t9aef8990.jpg', '', 'cd_brovar'),
            (E11 + '23_43099/925701252_17997270018100365_537487792919580679_n.jpg', '', 'cd_loc'),
            (E11 + '23_43099/926850736_17991747972098139_2088726403643063030_n.jpg', '', 'cd_loc')],
 'louis': [(E11 + '23_43099/924982579_18642360061003016_6092738640323276155_n.jpg', '', 'cd_loc'),
           (E11 + '23_43099/916027431_18642360190003016_3646804622680966853_n.jpg', '', 'cd_loc')],
 'pigeon': [(E11 + '23_43099/923477132_18656861737045624_2983601224103183224_n.jpg', '', 'cd_loc'),
            (E11 + '23_43099/921867765_18656861860045624_7947123162910559381_n.jpg', '', 'cd_loc')],
 'bluebird': [(E11 + '23_43099/915693366_17941993323390745_9161999217185117253_n.jpg', '', 'cd_loc')],
 'domr': [('https://static.tildacdn.biz/tild6635-3864-4330-a638-633565323838/007_1.JPG', 'Фото прошлых сезонов', 'domrp'),
          ('https://static.tildacdn.biz/tild6139-6238-4832-b732-323939346535/407.JPG', 'Фото прошлых сезонов', 'domrp'),
          ('https://static.tildacdn.biz/tild3531-6166-4761-a265-396437363465/444.JPG', 'Фото прошлых сезонов', 'domrp')],
}
WM_CAP = {'lib': 'Здание библиотеки', 'ds': 'Дворец спорта', 'ratusha': 'Ратуша вечером', 'bolshoi': 'Здание театра',
          'cirk': 'Здание цирка', 'botsad': 'Оранжерея Ботанического сада', 'phil': 'Здание филармонии'}
wm = json.load(open('commons_sel.json'))
onl = json.load(open('onliner_images.json'))
SKIP_ONL = {'minmagic', 'dinamo'}  # не фото самого места
out = {}
for pid, lst in V.items():
    out.setdefault(pid, []).extend({'u': u, 'c': c, 's': src[k][0], 'l': src[k][1]} for u, c, k in lst)
for pid, cap in WM_CAP.items():
    w = wm[pid]
    out.setdefault(pid, []).append({'u': w['url'], 'c': cap + ' (не новогоднее фото)', 's': f"Wikimedia Commons, {w['author']}, {w['lic']}", 'l': w['page']})
for pid, lst in onl.items():
    if pid in SKIP_ONL: continue
    for x in lst:
        out.setdefault(pid, []).append({'u': x['url'], 'c': '', 's': 'Onlíner', 'l': x['source']})
w = wm['ratusha']
out['vgorod'] = [{'u': w['url'], 'c': 'Ратуша на площади Свободы, концертный зал «Верхний город» рядом (не новогоднее фото)', 's': f"Wikimedia Commons, {w['author']}, {w['lic']}", 'l': w['page']}]
for pid in out: out[pid] = out[pid][:5]
open('photos.js', 'w').write('window.PHOTOS = ' + json.dumps(out, ensure_ascii=False, indent=1) + ';\n')
print(len(out), sum(len(v) for v in out.values()))
