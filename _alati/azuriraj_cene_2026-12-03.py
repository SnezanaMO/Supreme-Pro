# Ažuriranje products.js po tabeli klijenta (03.12.): cene, nazivi, novi artikli, brisanje.
import json, re, sys
import openpyxl

XL = sys.argv[1]
p = 'scripts/products.js'
t = open(p, encoding='utf-8').read()
a = t.index('window.SP_PRODUCTS = [') + len('window.SP_PRODUCTS = [')
b = t.index('\n];', a)
xs = [json.loads(l.strip().rstrip(',')) for l in t[a:b].split('\n') if l.strip()]
P = {x['id']: x for x in xs}
am = re.search(r'window.SP_ALIASES = (\{.*?\});', t, re.S)
ALI = json.loads(am.group(1))
A = {k: v[0] for k, v in ALI.items()}

ws = openpyxl.load_workbook(XL)['Proizvodi']
rows = list(ws.iter_rows(min_row=2, values_only=True))
log = []


def cena(v):
    if isinstance(v, (int, float)):
        return round(float(v), 2)
    return None          # „na upit“, „nema“, prazno -> Na upit


def norm(s):
    return (s or '').replace(' ', '').replace(',', '.').lower()


# ---------- 1) cene po šifri + pakovanju ----------
OBRISI = set()
posebno = {  # šifre kojima cenu određujemo ručno (vidi niže)
    'zastitna-traka-24mm-x-50m-3m', 'zastitna-traka-36mm-x-50m-3m', 'zastitna-traka-48mm-x-50m-3m',
    'krep-traka-4cr', 'traka-25mm-80-c-atlas', 'traka-48mm-80-c-atlas', 'traka-25mm-zelena-atlas',
    'traka-36mm-zelena-atlas', 'traka-zuta-25mm-80-c-smirdex', 'traka-zuta-48mm-80-c-smirdex',
    'dupla-traka-crs', 'dupla-traka-crs-2', 'bumper-sprej-crs', 'sundjer-za-poliranje-3m',
    'trizact-brusni-disk-3m-2', 'h67-bezbojni-lak-sprint',
} | {f'profi-plus-papir-ostalo{s}' for s in ['', '-2', '-3', '-4', '-5', '-6']}
for r in rows:
    s = r[8]
    if not s:
        continue
    if str(r[6]).strip().lower() == 'obrisi':
        OBRISI.add(A.get(s, s))
        continue
    if s in posebno:
        continue
    x = P[A.get(s, s)]
    vs = x['v']
    if len(vs) == 1:
        v = vs[0]
    else:
        m = [v for v in vs if norm(v['size']) == norm(r[2])]
        assert len(m) == 1, (s, r[2])
        v = m[0]
    nova = cena(r[6])
    if v['price'] != nova:
        log.append(f"{x['id']} [{v['size']}] {v['price']} -> {nova}")
        v['price'] = nova


def setp(i, size, price):
    for v in P[i]['v']:
        if v['size'] == size:
            log.append(f"{i} [{size}] {v['price']} -> {price}")
            v['price'] = price
            return
    raise KeyError((i, size))


# trake sa dimenzijama
setp('traka-80-c-atlas', '25 mm', 0.95); setp('traka-80-c-atlas', '48 mm', 2.3)
setp('traka-zelena-atlas', '25 mm', 1.3); setp('traka-zelena-atlas', '36 mm', 1.9)
setp('traka-zuta-80-c-smirdex', '25 mm', 1.15); setp('traka-zuta-80-c-smirdex', '48 mm', 2.6)
setp('dupla-traka-crs', '6 mm', 6.6); setp('dupla-traka-crs', '9 mm', 7.6)
P['dupla-traka-crs']['v'].append({"size": "12 mm", "price": 10.4, "img": "images/proizvodi/traka-dupla-9mm.webp"})
# 4CR krep traka: uska = 24 mm, široka = 36 mm (klijent), nova 18 mm
k = P['krep-traka-4cr']
k['name'] = '1126 Krep traka'
k['v'] = [{"size": "18 mm", "price": 0.95, "img": "images/proizvodi/traka-krep-25mm.webp"},
          {"size": "24 mm", "price": 1.35, "img": "images/proizvodi/traka-krep-25mm.webp"},
          {"size": "36 mm", "price": 2.75, "img": "images/proizvodi/traka-krep-36mm.webp"}]
# 4CR 5185 dupla traka: 6 / 9 / 12 mm
d = P['5185-hs-akrilna-traka-9-mm-x-10-m-4cr']
d['name'] = '5185 HS akrilna dupla traka 10 m'
d['desc'] = 'Tanka dvostrana akrilna traka, rolna 10 m. Širine: 6 mm, 9 mm i 12 mm.'
d['v'] = [{"size": "6 mm", "price": 4.9, "img": "images/proizvodi/traka-dupla-9mm.webp"},
          {"size": "9 mm", "price": 6.35, "img": "images/proizvodi/traka-dupla-9mm.webp"},
          {"size": "12 mm", "price": 8.7, "img": "images/proizvodi/traka-dupla-9mm.webp"}]
# Profi Plus papir: klijent je redove označio dimenzijama -> cena po dimenziji iz opisa kartice
PAP = {'85cm x 150m': 17.3, '85cm x 50m': 5.8, '60cm x 150m': 11.5, '60cm x 50m': 3.9, '45cm x 150m': 8.2, '45cm x 50m': 2.9}
for s in ['', '-2', '-3', '-4', '-5', '-6']:
    x = P['profi-plus-papir-ostalo' + s]
    dim = x['desc'].split('Dimenzije: ')[1].strip()
    setp(x['id'], '1kom', PAP[dim])
    x['name'] = 'Profi Plus papir ' + dim.replace('cm x ', ' × ').replace('m', ' m').replace('  ', ' ')
P['premium-papir-ostalo']['name'] = 'Premium papir 85 × 150 m'
# 3M sunđeri: zeleni 50487 (slika sa fotografije) = 19,70; plavi F150 = 8,50; bijeli F150 je nov artikal
z = P['sundjer-za-poliranje-3m']; z['name'] = 'Sunđer za poliranje zeleni 50487'; setp(z['id'], '1kom', 19.7)
pl = P['reljefni-polir-sundjer-3m']; pl['name'] = 'F150 sunđer za poliranje plavi'
# Trizact: kartica -2 je P1500 (opis) -> 4,90; P8000 je nova kartica
setp('trizact-brusni-disk-3m-2', '1kom', 4.9); P['trizact-brusni-disk-3m-2']['name'] = 'Trizact brusni disk P1500'
# CRS Bumper: red „Bumper sprej 1L“ = nova kartica Bumper boja 1 L; sprej 400 ml ostaje bez cene
setp('bumper-sprej-crs', '400 ml', None)
# H67 1L: u tabeli 2,2 (verovatno greška) -> ostaje stara cena dok klijent ne potvrdi
setp('h67-bezbojni-lak-sprint', '5L', 92.9)

# ---------- 2) nazivi koje je klijent ispravio ----------
N = {
    'kubitron-kruzni-papir-3m': 'Kubitron kružni papir P80–P400',
    'kubitron-raspa-papir-3m': 'Kubitron raspa papir P80–P400',
    'kubitron-papir-za-kocku-3m': 'Kubitron papir za kocku 115×225 P80–P320',
    'trizact-brusni-disk-3m': 'Trizact brusni disk P1000 / P3000 / P5000 / P6000',
    'vodo-brusni-papir-3m': 'Wetordry 734 vodobrusni papir P400–P2500',
    'pro-cut-zicana-cetka-65-mm-beorol': 'PRO CUT čelična četka 65 mm',
    'posuda-sa-poklopcem-crs-2': 'Posuda sa poklopcem 1400 ml',
    'zastitni-papir-crs': 'Zaštitni papir 20 cm × 300 m',
    '2-premium-farecla': 'G3 1+2 Premium',
    'eco-herter-za-akrilni-lak-2-1-ranal': 'Eco herter za akrilni lak 2:1 brzi',
    '3300-pistolj-za-bazu-sagola': '3300 HVLP pištolj za bazu',
    '3300-pistolj-za-bazu-i-lak-sagola': '3300 TECH pištolj za bazu i lak',
    'antistaticko-crijevo-sagola': 'Crijevo za vazduh 11 m 8×15 mm',
    'rc1-regulator-protoka-vazduha-sagola': 'Manometar RC2',
    'keramicki-disk-150mm-p80-smirdex': 'Keramički disk 150 mm P100–P600',
    'keramicki-disk-150mm-smirdex': 'Keramički film disk P80–P500',
}
for i, n in N.items():
    log.append(f"naziv {i}: {P[i]['name']} -> {n}")
    P[i]['name'] = n
# pakovanja
P['eco-herter-za-akrilni-lak-2-1-ranal']['v'][0]['size'] = '0,5L'
for i, s in [('uni-poliesterski-kit-ranal', '1,8 kg'), ('profi-poliesterski-kit-ranal', '2 kg'),
             ('alu-filler-poliesterski-kit-ranal', '1,7 kg'), ('glass-micro-poliesterski-kit-ranal', '1,7 kg'),
             ('professional-poliesterski-kit-3-u-1-ranal', '1,9 kg'), ('repair-box-set-za-popravku-ranal', '250 g'),
             ('krep-traka-narandzasta-mirka', '36 mm')]:
    P[i]['v'][0]['size'] = s
# Smirdex rezna ploča: tri veličine
rp = P['rezna-ploca-inox-metal-smirdex']; img = rp['v'][0]['img']
rp['v'] = [{"size": "115 × 1 mm", "price": 1.1, "img": img}, {"size": "125 × 1 mm", "price": 1.3, "img": img},
           {"size": "180 × 1,6 mm", "price": 1.7, "img": img}]


# ---------- 3) proizvođač promenjen (3M/Ostalo -> 4CR): nova šifra + stara kao alias ----------
RN = {}


def preimenuj(stari, novi, brand, name):
    RN[stari] = novi
    x = P.pop(stari); x['id'] = novi; x['brand'] = brand; x['name'] = name; P[novi] = x
    ALI[stari] = [novi, 0]
    for k, v in ALI.items():
        if v[0] == stari:
            v[0] = novi


preimenuj('gumena-spahtla-3m', '2712-gumena-spahtla-4cr', '4cr', '2712 Gumena špahtla')
preimenuj('gumeni-disk-za-skidanje-naljepnica-ostalo', '3804-gumeni-disk-za-skidanje-naljepnica-4cr', '4cr',
          '3804 Gumeni disk za skidanje naljepnica')

# ---------- 4) brisanje ----------
for i in OBRISI:
    log.append(f"OBRISANO {i}: {P[i]['name']}")
    del P[i]
for k in [k for k, v in ALI.items() if v[0] in OBRISI]:
    del ALI[k]

# ---------- 5) novi artikli ----------
C = {'Crna': '#1c1d1f', 'Siva': '#8a8f95', 'Antracit': '#3b3e43', 'Bijela': '#f4f4f1', 'Crvena': '#b42a2f'}


def nov(i, brand, cat, name, desc, v, colors=None):
    assert i not in P, i
    x = {"id": i, "brand": brand, "cat": cat, "name": name, "desc": desc,
         "v": [{"size": s, "price": pr, "img": ""} for s, pr in v]}
    if colors:
        x["colors"] = [{"n": n, "c": c} for n, c in colors]
    P[i] = x
    log.append(f"NOVO {i}: {name}")


K = '1kom'
nov('f150-sundjer-za-poliranje-bijeli-3m', '3m', 'dodatna oprema', 'F150 sunđer za poliranje bijeli',
    'Sunđer za poliranje prečnika 150 mm, bijeli.', [(K, 8.5)])
nov('trizact-brusni-disk-p8000-3m', '3m', 'brus papir', 'Trizact brusni disk P8000',
    'Trizact brusni disk za završno brušenje prije poliranja. Granulacija: P8000.', [(K, 7.9)])
nov('flex-disk-plavi-3m', '3m', 'brus papir', 'Flex disk plavi P400–P2000',
    'Fleksibilni brusni disk za fino brušenje. Granulacije: P400 – P2000.', [(K, 3.75)])
nov('filter-za-masku-06911-3m', '3m', 'dodatna oprema', 'Filter za masku 06911',
    'Filter za 3M zaštitnu masku, šifra 06911.', [(K, 7.8)])
nov('polumaska-6200-6300-3m', '3m', 'dodatna oprema', 'Polumaska 6200 / 6300',
    '3M polumaska za višekratnu upotrebu: 6200 srednja veličina (M), 6300 velika (L). Filteri se kupuju posebno.',
    [('6200 (M)', 22.4), ('6300 (L)', 22.4)])
nov('plasticni-nosac-filtera-3m', '3m', 'dodatna oprema', 'Plastični nosač filtera',
    'Plastični nosač filtera za 3M zaštitnu masku.', [(K, 2.8)])

nov('1151-antistaticka-folija-4cr', '4cr', 'dodatna oprema', '1151 Antistatička folija 4 × 150 m',
    'Antistatička zaštitna folija za prekrivanje vozila, 4 × 150 m.', [(K, 33.3)])
nov('6160-antisilikonske-krpe-4cr', '4cr', 'dodatna oprema', '6160 Antisilikonske krpe',
    'Antisilikonske krpe za čišćenje površine prije farbanja, kutija od 150 listova.', [('150 listova', 33.5)])
nov('0505-akrilni-razredjivac-4cr', '4cr', 'razredjivac', '0505 Akrilni razrjeđivač',
    'Akrilni razrjeđivač za 2K akrilne proizvode.', [('1L', 6.85)])
nov('1205-sundjerasta-traka-4cr', '4cr', 'dodatna oprema', '1205 Sunđerasta traka 13 mm × 50 m',
    'Sunđerasta traka za maskiranje otvora i ivica, 13 mm × 50 m.', [(K, 16.9)])
nov('1206-t-traka-4cr', '4cr', 'dodatna oprema', '1206 T-traka pjenasta 25 m',
    'Pjenasta T-traka za maskiranje procjepa i otvora, 25 m.', [(K, 16.9)])
nov('1195-keder-traka-4cr', '4cr', 'dodatna oprema', '1195 Keder traka 10 m × 50 mm',
    'Traka za podizanje gumenih lajsni (keder) pri maskiranju, 10 m × 50 mm.', [(K, 12.8)])
nov('1210-traka-za-uspricavanje-4cr', '4cr', 'dodatna oprema', '1210 Traka za ušpricavanje 20 mm × 5 m',
    'Traka 20 mm × 5 m.', [(K, 9.4)])
nov('1310-zastita-parking-senzora-4cr', '4cr', 'dodatna oprema', '1310 Zaštita parking senzora 18 mm',
    'Zaštita parking senzora prečnika 18 mm pri farbanju, pakovanje 60 komada.', [('60 kom', 11.9)])
nov('5500-izolaciona-ploca-4cr', '4cr', 'dodatna oprema', '5500 Izolaciona ploča 50 × 50',
    'Izolaciona ploča 50 × 50.', [(K, 6.8)])
nov('3610-obostrani-sundjer-4cr', '4cr', 'brus papir', '3610 Obostrani brusni sunđer',
    'Obostrani brusni sunđer. Braon P400–P500, zeleni P600–P800, ljubičasti P1000–P1200.', [(K, 1.1)],
    [('Braon (P400–P500)', '#7b4a2b'), ('Zeleni (P600–P800)', '#3e8f4a'), ('Ljubičasti (P1000–P1200)', '#7b4fa6')])
nov('3600-soft-pad-brusni-sundjer-4cr', '4cr', 'brus papir', '3600 Soft pad brusni sunđer super fine',
    'Mekani brusni sunđer 140 × 115 mm, super fine granulacija.', [(K, 0.8)])
nov('7550-set-za-odstranjivanje-prasine-4cr', '4cr', 'dodatna oprema', '7550 Set za odstranjivanje prašine (ogrlica)',
    'Set za odstranjivanje prašine sa ogrlicom.', [(K, 14.9)])
nov('7550-zamjenske-igle-4cr', '4cr', 'dodatna oprema', '7550 Zamjenske igle za odstranjivanje prašine',
    'Zamjenske igle za set za odstranjivanje prašine 7550.', [(K, 9.5)])
nov('5910-pistolj-za-diht-masu-4cr', '4cr', 'alat', '5910 Pištolj za diht masu',
    'Pištolj za nanošenje diht mase.', [(K, 191.1)])
nov('5635-rucni-pistolj-za-ljepak-4cr', '4cr', 'alat', '5635 Ručni pištolj za aplikaciju ljepka',
    'Ručni pištolj za nanošenje ljepka iz kartuše.', [(K, 33.1)])
nov('7220-hs-mat-lak-4cr', '4cr', 'lak', '7220 HS mat lak', '2K HS mat bezbojni lak.', [('1L', 29.5)])
nov('5655-sredstvo-za-ciscenje-plastike-4cr', '4cr', 'dodatna oprema', '5655 Sredstvo za čišćenje plastike',
    'Sredstvo za čišćenje i odmašćivanje plastičnih djelova prije farbanja.', [('1L', 7.4)])
nov('7422-kontrol-sprej-4cr', '4cr', 'sprej', '7422 Kontrol sprej',
    'Kontrolni sprej za otkrivanje neravnina pri brušenju.', [(K, 5.9)])
nov('7425-temperaturni-sprej-4cr', '4cr', 'sprej', '7425 Temperaturni sprej',
    'Sprej otporan na visoke temperature.', [('400 ml', 6.8)], [('Siva', C['Siva']), ('Crna', C['Crna'])])
nov('7430-sprej-za-felge-4cr', '4cr', 'sprej', '7430 Sprej za felge', 'Sprej za felge.', [('400 ml', 4.9)])
nov('7435-bezbojni-lak-sprej-4cr', '4cr', 'sprej', '7435 Bezbojni lak u spreju', 'Bezbojni lak u spreju.', [('400 ml', 4.8)])
nov('5125-tufer-za-prajmer-4cr', '4cr', 'dodatna oprema', '5125 Tufer za nanošenje prajmera',
    'Tufer (aplikator) za nanošenje prajmera.', [(K, 0.4)])
nov('6620-presovani-sundjer-4cr', '4cr', 'dodatna oprema', '6620 Presovani sunđer', 'Presovani sunđer.', [(K, 2.9)])
nov('6745-rukavice-4cr', '4cr', 'dodatna oprema', '6745 Rukavice deblje plave', 'Deblje plave zaštitne rukavice.',
    [('L', 15.8), ('XL', 15.8)])

nov('bumper-boja-1l-crs', 'crs', 'ostalo', 'Bumper boja 1 L', 'Boja za branike i plastične djelove, limenka 1 L.',
    [('1L', 18.9)], [('Crna', C['Crna']), ('Antracit', C['Antracit'])])
nov('structure-sprej-crs', 'crs', 'sprej', 'Structure sprej', 'Strukturni sprej za plastične djelove.', [(K, 7.8)],
    [('Crna', C['Crna']), ('Antracit', C['Antracit'])])
nov('pps-ulosci-650ml-crs', 'crs', 'dodatna oprema', 'PPS ulošci 650 ml', 'Ulošci za sistem pripreme boje, 650 ml.', [(K, 47.8)])
nov('folija-5x120m-crs', 'crs', 'dodatna oprema', 'Zaštitna folija 5 × 120 m', 'Zaštitna folija za prekrivanje vozila, 5 × 120 m.', [(K, 34.2)])
nov('odijelo-za-farbanje-crs', 'crs', 'dodatna oprema', 'Odijelo za farbanje', 'Zaštitno odijelo za farbanje.',
    [('L', 18.9), ('XL', 18.9), ('XXL', 18.9)])
nov('noz-za-foliju-crs', 'crs', 'alat', 'Nož za foliju', 'Nož za sječenje zaštitne folije.', [(K, 2)])
nov('filter-za-lonac-crs', 'crs', 'dodatna oprema', 'Filter za lonac', 'Filter za lonac pištolja.', [(K, 1)])
nov('podni-filter-crs', 'crs', 'dodatna oprema', 'Podni filter 0,8 × 20 m', 'Podni filter za kabinu, 0,8 × 20 m.', [(K, 55.9)])
nov('obostrana-spuzva-crs', 'crs', 'brus papir', 'Obostrana spužva', 'Obostrana brusna spužva.', [(K, 0.85)],
    [('Zelena', '#3e8f4a'), ('Plava', '#2f6fb5'), ('Bež', '#d8c3a0'), ('Žuta', '#f2c830'), ('Narandžasta', '#e8792b')])
nov('bocice-50ml-crs', 'crs', 'dodatna oprema', 'Bočice 50 ml', 'Plastične bočice 50 ml.', [(K, 0.8)])

nov('2k-bijela-boja-erlac', 'erlac', 'ostalo', '2K bijela boja', '2K bijela boja.', [('4L', 17.3)])

nov('cyclonic-brusni-disk-norton', 'norton', 'brus papir', 'Cyclonic brusni disk', 'Norton Cyclonic brusni disk.', [(K, 0.65)],
    [('Plava', '#2f6fb5'), ('Zelena', '#3e8f4a'), ('Crvena', C['Crvena']), ('Narandžasta', '#e8792b'),
     ('Roze (fuksija)', '#d63384'), ('Tirkizna', '#2bb3b1')])
nov('maska-sa-2-filtera-norton', 'norton', 'dodatna oprema', 'Maska sa 2 filtera', 'Zaštitna maska sa dva filtera.', [(K, 32.3)])
nov('predfilter-za-masku-norton', 'norton', 'dodatna oprema', 'Predfilter za masku', 'Predfilter za zaštitnu masku.', [(K, 2.9)])

nov('flap-disk-smirdex', 'smirdex', 'brus papir', 'Flap disk P40–P120', 'Lamelni brusni disk. Granulacije: P40 – P120.', [(K, 2.1)])
nov('keramicki-papir-za-raspu-smirdex', 'smirdex', 'brus papir', 'Keramički papir za raspu P80–P400',
    'Keramički brusni papir za raspu. Granulacije: P80 – P400.', [(K, 0.8)])
nov('brusni-papir-smirdex', 'smirdex', 'brus papir', 'Brusni papir P60–P400', 'Brusni papir. Granulacije: P60 – P400.', [(K, 0.85)])

nov('tvrda-podloga-981-600-rupes', 'rupes', 'dodatna oprema', 'Tvrda podloga za mašinu 981.600', 'Tvrda podloga (nosač) za mašinu, šifra 981.600.', [(K, 34.5)])
nov('elektricna-slajferica-42aes-rupes', 'rupes', 'alat', 'Električna šlajferica 42AES', 'Rupes električna šlajferica 42AES.', [(K, 461)])
nov('krzno-plavo-f150-rupes', 'rupes', 'dodatna oprema', 'F150 krzno za poliranje plavo', 'Plavo krzno za poliranje prečnika 150 mm.', [(K, 15.9)])
nov('da-coarse-polir-pasta-rupes', 'rupes', 'polir pasta', 'DA Coarse polir pasta', 'Rupes gruba polir pasta za ekscentrične mašine.', [('1000 ml', 49.8)])

for kod, pr in [('7-530', 16.15), ('7-535', 20.1), ('7-539', 25)]:
    nov(f'{kod}-binder-ppg', 'ppg', 'prajmer', f'{kod} Binder', f'Selemix binder {kod}.', [('25kg', pr)])
nov('6-550-ubrzivac-ppg', 'ppg', 'ostalo', '6-550 Ubrzivač', 'Selemix ubrzivač 6-550.', [('1L', 36.8)])

nov('plafonski-filter-sagola', 'sagola', 'dodatna oprema', 'Plafonski filter', 'Plafonski filter za kabinu.', [(K, 18.6)])
nov('lonac-za-pistolj-sagola', 'sagola', 'dodatna oprema', 'Lonac za pištolj', 'Lonac (posuda) za pištolj za farbanje.', [(K, 49.8)])

nov('1101-antisilikon-kcc', 'kcc', 'antisilikon', '1101 Antisilikon', 'Sredstvo za odmašćivanje i uklanjanje silikona.', [('1L', 5.9)])
nov('5200-herter-normal-kcc', 'kcc', 'herter', '5200 Herter normal', 'Herter normal.', [('0,5L', 9.9)])
nov('4100-filer-sivi-kcc', 'kcc', 'filer', '4100 Filer sivi 4:1', '2K filer sivi, odnos miješanja 4:1.', [('1L', 11.45)])
nov('2143-plastik-prajmer-kcc', 'kcc', 'prajmer', '2143 Plastik prajmer', 'Prajmer za plastiku.', [('1L', 12.9)])
nov('fiber-kit-kcc', 'kcc', 'kit', 'Fiber kit', 'Poliesterski kit sa staklenim vlaknima.', [('1,55 kg', 11.4)])
nov('3100-galvanic-kit-kcc', 'kcc', 'kit', '3100 Galvanic plastični kit', 'Poliesterski kit 3100 Galvanic.', [('2,4 kg', 13.65)])
nov('power-kit-zuti-kcc', 'kcc', 'kit', 'Power plastični kit žuti', 'Poliesterski kit Power, žuti.', [('2,4 kg', 12.2)])
nov('plastobit-kcc', 'kcc', 'bitumenska masa', 'Plastobit', 'Zaštita od kamenčića.', [('1L', 5.5)],
    [('Crna', C['Crna']), ('Siva', C['Siva']), ('Bijela', C['Bijela'])])

nov('infracrvena-lampa-ostalo', 'ostalo', 'alat', 'Infracrvena lampa', 'Infracrvena lampa za sušenje.', [('3 štapa', 680), ('2 štapa', 350)])
nov('kotur-za-crijevo-ostalo', 'ostalo', 'dodatna oprema', 'Kotur za crijevo', 'Kotur (namotač) za crijevo.', [(K, 68.5)])
nov('stalak-za-branike-ostalo', 'ostalo', 'dodatna oprema', 'Stalak za branike X', 'Stalak za branike X.', [(K, 75)])
nov('kolica-za-alat-ostalo', 'ostalo', 'alat', 'Kolica za alat', 'Kolica za alat.', [(K, 75.5)])
nov('masina-za-pranje-pistolja-ostalo', 'ostalo', 'alat', 'Mašina za pranje pištolja', 'Mašina za pranje pištolja za farbanje.', [(K, None)])

# ---------- upis ----------
# redosled: postojeći kako su bili, novi po proizvođaču posle poslednjeg proizvoda tog proizvođača
stari = [RN.get(x['id'], x['id']) for x in xs]
red = [i for i in stari if i in P]
for i, x in P.items():
    if i in red:
        continue
    poz = max([k for k, j in enumerate(red) if P[j]['brand'] == x['brand']], default=len(red) - 1)
    red.insert(poz + 1, i)
# preimenovani (nova šifra) ostaju na starom mestu
body = '\n' + ',\n'.join('  ' + json.dumps(P[i], ensure_ascii=False) for i in red)
t = t[:a] + body + t[b:]
t = t.replace(am.group(1), json.dumps(ALI, ensure_ascii=False))
t = t.replace('duck: "Duck Tape", "hb-body": "HB Body", spontex: "Spontex", ostalo: "Ostalo"',
              'duck: "Duck Tape", "hb-body": "HB Body", spontex: "Spontex", kcc: "KCC", norton: "Norton", ostalo: "Ostalo"')
open(p, 'w', encoding='utf-8').write(t)
print('\n'.join(log))
print('ukupno proizvoda', len(P))
