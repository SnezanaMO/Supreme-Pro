# Šabloni za slike proizvoda

Prazan šablon (pravi ga ChatGPT: isti ugao i svetlo, samo logo proizvođača) + upis teksta alatom `sablon_tekst.py`.

ChatGPT ne ume providnu pozadinu: tražiti jednobojnu svetlosivu („Plain solid light gray background, no shadow, no gradient, no floor“), pa pozadinu ukloniti ovde (flood fill od ivica, prag po razlici od boje pozadine, GaussianBlur 0.6–0.8 na alfa kanalu).

    python3 sablon_tekst.py SABLON IZLAZ '{"lines":[[tekst, font, px, [r,g,b], centar_y, centar_x, (max_sirina)], ...], "band":[y0, y1]}'

- **Tekst UVEK savijati po valjku limenke** (korisnica odmah primeti ravan tekst): u spec dodati `"cyl": {"cx": sredina limenke, "r": pola širine tela, "b": [[y1, b1], [y2, b2]]}`. b = koliko je red na samoj ivici limenke viši nego na sredini; meri se na natpisu šablona (npr. „STANDOX · WUPPERTAL · GERMANY“) i na donjoj ivici limenke (alfa). Standox vrednosti su u `standox_slike.py`.
- Standox slike se prave jednom komandom: `python3 _alati/sabloni/standox_slike.py` (svi natpisi su u toj skripti)
- Sprint kitovi: `python3 _alati/sabloni/sprint_slike.py` (šablon `sablon-sprint-kit.webp`; šifra i težina levo dole ispod pruga, naziv desno ispod oznake PUTTY; savijenost b 127 na plavoj liniji y 755, 194 na dnu)
- 4CR slike isto: `python3 _alati/sabloni/4cr_slike.py` (25 slika; kesa 1155 je ravna i nije u skripti). Savijenost svakog 4CR oblika je u `CYL` u toj skripti.
- Fontovi: B = LiberationSans-Bold.ttf, R = LiberationSans-Regular.ttf (/usr/share/fonts/truetype/liberation/)
- `band` = deo slike po kom tekst prati senčenje limenke (obično crna traka)
- Šabloni imaju providnu pozadinu: limenku meriti po alfa kanalu
- Primer celog postupka: `primer_flasa.py` (pravi slike u `izlaz/`)

## Položaji teksta (slike 1254 x 1254)

**sablon-4cr-kit.webp** (kit limenka) — band [700, 960]
- broj: B 78, [246,72,5], y 748, x 627
- naziv: B 50, [244,244,244], y 820
- engleski: R 30, [200,200,200], y 866
- težina: B 36, [244,244,244], y 920

**sablon-4cr-sprej.webp** (sprej) — band [880, 1120], x 627
- broj: B 96, [24,24,24], y 792, max 270
- naziv: B 36–38, [240,240,240], y 910, max 270
- nemački podnaslov: R 25, [222,222,222], y 950
- engleski: R 20, [180,180,180], y 990, max 250
- pakovanje: B 40, [240,240,240], y 1098
- naziv u dva reda: y 900 i 941, podnaslov R 23 y 980, engleski y 1014

**sablon-4cr-flasa.webp** (visoka flaša 1000 ml) — band [810, 1150], x 627
- broj: B 124, [24,24,24], y 682, max 300
- naziv: B 40, [240,240,240], y 852, max 320
- podnaslov: R 28, [222,222,222], y 894, max 320
- engleski: R 21, [180,180,180], y 936, max 300
- pakovanje: B 46, [240,240,240], y 1108

**sablon-4cr-kartusa.webp** (dupla kartuša 50 ml, 5625) — band [750, 1140], x 627
- broj: B 116, [24,24,24], y 670, max 280
- naziv: B 38, [240,240,240], y 814, max 320
- podnaslov: R 28, [222,222,222], y 858
- engleski: R 21, [180,180,180], y 898, max 300
- pakovanje: B 46, [240,240,240], y 1086

**sablon-4cr-limenka-1l-srebrna.webp** (srebrna limenka 1 L sa crvenim čepom: herteri 0407, 0610) — band [760, 1130], x 627
- broj: B 126, [24,24,24], y 645, max 460 (odmah ispod loga, kao na pravoj limenci)
- naziv: B 50, [240,240,240], y 812, max 460
- podnaslov: R 34, [222,222,222], y 860
- engleski: R 26, [180,180,180], y 904 (bez podnaslova: engleski R 34, [210,210,210], y 860)
- pakovanje: B 54, [240,240,240], y 1078 („1 Liter“)

**sablon-4cr-limenka-250ml-srebrna.webp** (srebrna limenka 250 ml sa belim čepom) — band [905, 1100], x 627
- broj: B 94, [24,24,24], y 802, max 420
- naziv: B 44, y 948 · podnaslov: R 30, y 991 · engleski: R 23, [180,180,180], y 1027
- pakovanje: B 48, y 1126 („250 ml“)
- Gornja ivica crne trake je zakrivljena (na sredini y 888, sa strane ~855)

**sablon-4cr-kesa.webp** (zaštitna folija u kesi, 1155) — kao kitovi: broj narandžast na crnom, x 620, "shade": false
- broj: B 92, [246,72,5], y 690 · naziv: B 52, [244,244,244], y 775 · engleski: R 34, [200,200,200], y 825 · dimenzija: B 46, y 960

**sablon-4cr-flasica-30ml.webp** (aluminijumska flašica 30 ml, 5122) — kao kitovi, x 655, band [920, 1180]
- broj: B 78, [246,72,5], y 968 · naziv: B 44, [244,244,244], y 1040 · pakovanje: B 42, y 1135

**sablon-4cr-flasa-500ml-srebrna.webp** (providna flaša 0,5 L, srebrno-crna etiketa, 0410) — band [870, 1120], x 627
- broj: B 64, [24,24,24], y 806, max 200 (malo mesta između loga i trake)
- naziv: B 44, y 905 · podnaslov: R 30, y 948 · engleski: R 22, [180,180,180], y 984 · pakovanje: B 44, y 1095

**sablon-4cr-limenka-500ml-niska.webp** (niska srebrna limenka 500 ml sa crvenim čepom, 0451-1) — band [830, 1090], x 625
- broj: B 90, [24,24,24], y 748, max 420
- naziv: B 54, y 870 · podnaslov: R 36, y 918 · engleski: R 27, [180,180,180], y 962 · pakovanje: B 54, y 1060

**Standox limenka 1 L (sve boje iz JEDNOG zelenog šablona)** — `sablon-standox-1l-zelena.webp`
- Druge boje talasa pravi `promeni_boju.py` (zadržava senke i odsjaje), ne ChatGPT:
  - plava (6500): `python3 promeni_boju.py sablon-standox-1l-zelena.webp sablon-standox-1l-plava.webp "20,85,175" "90,128,195" "186,203,238"`
  - narandžasta (6600): `"236,110,30" "243,150,80" "250,205,165"` → `sablon-standox-1l-narandzasta.webp`
  - roze-crvena (Xtreme: K9600, 4580): `"205,15,65" "220,70,110" "240,165,185"` → `sablon-standox-1l-roze.webp`; za hertere crveni čep: `sablon-standox-1l-roze-crveni-cep.webp`
- SAV tekst centriran na x 633 (sredina Standox loga, ne limenke!), "shade": false
- naziv (1. red): B 46–50, boja talasa za tekst: zelena [118,170,30], plava [40,72,155], narandžasta [214,100,30], roze [200,20,70]; y 572–580
- 2. i 3. red naziva: B 40 (ili B 36 za duge), y ~617 i ~660
- prevodi: R 32–34, [120,125,130], redovi na ~38–40 px; desno ne preko talasa (talas na x 850 počinje na y 741)
- broj: `/usr/share/fonts/opentype/inter/InterDisplay-Black.otf`, 93 px, [28,28,28], y 1021, x 633, max 340, širina slova 1.05 (8. element reda)
- Pakovanje se NE piše (zvanične Standox etikete ga nemaju na prednjoj strani)
- ChatGPT je zeleni šablon dao kao 1024x1536 sa višom limenkom: isečeno i svedeno na odnos 1,78 (kao zvanična Standox slika), visina 1190, dno y 1218
- Alati: `ukloni_pozadinu.py SLIKA IZLAZ [prag] [odnos]` (jednobojna pozadina → providna, kvadrat 1254); `sablon_tekst.py` (8. element reda = širina slova)

**sablon-standox-herter-zuta.webp** (Standox herter 0,5 L, crveni čep, žuto-zeleni talas) — logo sredina x 625, "shade": false
- HÄRTER: B 46, [160,172,18], y 472 · HARDENER / DURCISSEUR: R 32, [120,125,130], y 514 i 550
- veliki natpis (npr. „VOC EASY 20-30“): B 64, [40,40,40], y 1015, x 592, max 410 (levo od Axalta loga na x 837)

**Master (ChatGPT limenke + tačan tekst sa fotografija iz radnje)** — `python3 _alati/sabloni/master_slike.py`
- `sablon-master-1l-pravougaona-{plavi,crveni,beli}-cep.webp`: pravougaona 1 L, prednja strana RAVNA (tekst ravan), zelena zona y 835–1062, sredina x 637; čep prebojen iz plavog
- `sablon-master-1l-visoka-plavi-cep.webp`: visoka okrugla 1 L (Diacril bez teksta), tekst savijen: cyl cx 626.5, r 219.5, b [[830,28],[1225,49]]
- tekst crn [22,24,22] kao na etiketi; tanke linije između jezika: red `["__LINIJA__", "", debljina, boja, y, x, dužina]`
- NE pisati UFI, PROD.DATE, BATCH (menjaju se po seriji)
- sablon_tekst.py dodatno: `["__PRAVOUGAONIK__", "", visina, boja, y, x, širina, zaobljenje]`, `["__ZASTAVA__", "it"|"uk"|"fr", visina, _, y, x_levo, širina]`, levo poravnanje: 9. element "l" (y je osnovna linija slova; za red sa podebljanim i običnim delom)
- `sablon-master-kofa-4l.webp`, `sablon-master-body-{sivi,crni}-cep.webp`, `sablon-master-bocica-mp400.webp`, `sablon-master-remover-750ml.webp`: pozadina ChatGPT slika nije jednobojna (senka, prelaz) → isečeno po izmerenim ivicama (redovi + kriva dna), ne flood fill
- `sablon-master-dichemspray-crni-cep.webp` (sprej 400 ml): natpis kurzivom (font `fontovi/Yellowtail-Regular.woff`, sličan rukopisu sa limenke) u srebrnom pravougaoniku x 450–805, y 822–1037; savijeno: cyl cx 626.5, r 197.5, b [[825,15],[1037,24]]. Srebrni čep (920): `python3 prebojaj_cep_srebrni.py sablon-master-dichemspray-crni-cep.webp sablon-master-dichemspray-srebrni-cep.webp`
- `sablon-master-tack-rag-kesa.webp` (kesa, ravna, bez savijanja): ANTISTATIC / TACK RAG levo ispod loga, pilule CAR PAINT / AUTOMOBILE / GENERAL CLEANING / DUSTING desno od crvene pruge do šava (x 1162)

- Unihard 500/600 i Acrilux 500 Plus: pravougaone limenke, tekst ravan, crn; funkcija `redovi()` u `master_slike.py` ima raspored za 1 L (kao Acrimatt), 0,5 L (y 790–1006, x 628) i 2,5 L (naziv i brzina u jednom redu, y 862; malo mesta iznad MADE IN ITALY)
- Sigil Metal kartuša 310 ml: beli tekst, savijeno cyl cx 626, r 98, b [[600,15],[1216,36]]; naziv B 34 y 702, opis B 22 y 768–855, boja B 30 y 925, „Cod.“ y 1036

**Brusni diskovi 150 mm** — `python3 _alati/sabloni/diskovi_slike.py` (šablon `sablon-disk-150-rupe.webp`: prazan ChatGPT disk, rupe i pozadina providni)
- boja proizvođača: disk se preboji po svetlini (tekstura zrna ostaje): Mirka Galaxy [118,158,163], Mirka Iridium sivi [128,128,132], 3M Cubitron II 737U ljubičasti [128,72,145]
- natpis ravan (disk ravan, odozgo), ponavlja se po disku: `mirka(naziv, granulacija, ...)` (MIRKA / naziv / broj pod 90°, brojevi uz ivicu), `m3(naziv, šifra, granulacija, ...)` (redovi kao na Trizact disku iz radnje)
- diskovi sa fotografija (Mirka Galaxy P150, 3M Trizact P3000, 3M sunđeri): `izrez_disk.py`

**CRS sprej 400 ml** — `python3 _alati/sabloni/crs_slike.py` (šablon `sablon-crs-sprej.webp`; ChatGPT limenka je bila preniska, svedena na odnos 3,2 kao na fotografijama)
- savijeno: cyl cx 626.5, r 179, b [[830,14],[1217,37]]; naziv B 38 na y 806 i ispod; „Inh./Cont: 400 ml [520] ℮ ɜ“ y 1108; MADE IN EEC y 1136
- Bumper Paint 700 ima mlečno sivi čep: `sablon-crs-sprej-sivi-cep.webp` pravi ista skripta (funkcija `sivi_cep`)

**CRS kit, široka niska limenka 1000 ml** — `python3 _alati/sabloni/crs_kit_slike.py` (šablon `sablon-crs-limenka-kit.webp`: ChatGPT limenka, pozadina skinuta sa `ukloni_pozadinu.py ... 12 0 1000`, širina 1000 kao Sprint kit)
- savijeno: cyl cx 624, r 455, b [[600,85],[1217,175]] (snimljeno odozgo, dno jako povijeno)
- naziv B 38 (širina slova 1.05) y 963 i 1003; „Inh./Cont.: 1000ML + 40g BPO-Paste“ osnovna linija 1146; MADE IN EEC B 14 y 1176
- PREMIUM: R 48, između dve linije, okrenut -28°, sredina na slici x 968, y 900 (crta se ravno pa savija sa ostalim tekstom)

**Papirna cediljka (bez loga)** — `python3 _alati/sabloni/cediljka_slike.py` (šablon `sablon-cediljka.webp`; za sve cediljke koje nemaju pravu sliku)
- kupa: sredina x 628, ivica se širi 0,64 px po px; donja ivica papira elipsa, savijenost/poluprečnik 0,37
- mikroni sa znakom µ (npr. „190µ“, ne „MICRON“): B 84, [32,32,32], y 870, max 420; savijeno cyl cx 628, r 305, b 113

**Zaštitni papir Profi Plus Linea (rolna)** — `python3 _alati/sabloni/papir_slike.py` (šablon `sablon-papir-rolna.webp`)
- nalepnica se crta cela (232 x 357, bez bar-koda 232 x 292), vrh y 70, sredina x 626; savijeno cyl cx 626, r 160, b [[60,17],[1217,50]]; senka po svetlini rolne (0,80–1,0)
- EAN-13 se crta iz broja (funkcija `ean13`, proverava kontrolnu cifru)

**Brusni papiri: raspa trake i vodobrusni listovi** — `python3 _alati/sabloni/brusni_papiri_slike.py`
- šabloni: `sablon-raspa-3m.webp` (traka x 503–750, y 14–1238), `sablon-raspa-rupe-redovi.webp` (x 489–764, y 17–1236), `sablon-list-vodobrusni.webp` (list x 151–1102, y 34–1219); pozadina i rupe providne (sve što je boje pozadine)
- pečati sa fotografije: `pecat(foto, okvir, skala)` pravi masku tamnog mastila (buldog, WARNING, MIRKA logo sa `radnja-57.jpg`)
- prebojavanje lista/trake: `prebojaj()` (ista tekstura, nova boja), kao kod diskova

**Nason** — `python3 _alati/sabloni/nason_slike.py`
- herter 0,5 L (`sablon-nason-05l-crvena.webp`, platno 640): broj B 49 sx 0.86 y 419, naziv R 37 sx 0.87 y 456.5, x 297; cyl cx 320, r 239, b [[284,53],[618,66]]
- limenka 1 L sa poklopcem (`sablon-nason-1l-poklopac.webp`): www R 30 y 481, broj B 79 y 742, naziv R 58 y 812, x 558 (ispod loga); cyl cx 627, r 418, b [[431,73],[1217,160]]
- Merenje savijenosti: na ivici trake ili dnu uzmi y na sredini i y na x = cx ± dx; b = (y_sredina − y_strana) / (1 − cos(asin(dx/r))).

**Farécla flaša** — `python3 _alati/sabloni/farecla_slike.py` (šablon `sablon-farecla-boca.webp`: ChatGPT žuta flaša, crna nalepnica sa ovalnim logom)
- savijeno: cyl cx 627.5, r 189, b [[452,20],[1149,68]] (izmereno na rebru ispod ramena i na donjem rebru); nalepnica se senči po osvetljenju flaše (`senka`) i seče po obrisu flaše
- G3 Premium / Extra Plus / Wax: G3 + naziv, obojeni pravougaonik (crven / zelen / ljubičast), traka oko flaše sa fazama 1-2-3 (aktivne žute), crna traka sa pakovanjem i šifrom
- G360: žuti tekst na crnom, tačke, znak „brzo napred“; čep crven. G3 Wax: čep crn (`cep()`)

**3M Perfect-It flaša** — `python3 _alati/sabloni/3m_slike.py` (šablon `sablon-3m-flasa.webp`: crna flaša, prazna bela etiketa, 3M logo, žuti čep)
- savijeno: cyl cx 626.5, r 190.5, b [[338,-26],[994,27]] (gornja ivica etikete na krajevima NIŽA, donja VIŠA: oko u visini sredine etikete); tekst samo na beloj etiketi
- `extra_fine_plus()` = stara etiketa (radnja-60: ljubičasta i siva traka, plavo polje sa prevodima, „Perfect-It™“ uspravno, trouglovi finoće); `nova()` = nova etiketa (radnja-61: šifra gore desno, Perfect-It™ + naziv, obojeno polje sa prevodima, znakovi zaštite, pakovanje ℮)
- čep se preboji (`cep()`): zeleni 51815, plavi 50383, beli 50417

**Fidea limenka 1 L i 5/25 L** (`veliki()`: pravougaona limenka `sablon-fidea-veliki.webp`, ravno lice, bez savijanja) — `python3 _alati/sabloni/fidea_slike.py` (šablon `sablon-fidea-1l.webp`; na ChatGPT logu ispravljeno „dal 1965“ u „dal 1945“ kao na zvaničnoj slici)
- savijeno: cyl cx 627, r 216, b [[145,0],[1217,52]] (gornji obod ravan, dno 52); natpis zakrenut 6° (raste udesno) kao na pravoj limenci
- „DILUENTE / NITRO 700“: bela slova (InterDisplay-Black) sa plavim obrisom i senkom dole levo na svetloljubičastim trakama; pečat, „universale“, „linea carrozzeria“, okvir „diluant cellulosique 700 / nitro thinner 700“

**Ranal** — `python3 _alati/sabloni/ranal_slike.py` (šabloni `sablon-ranal-professional.webp` velika tamnoplava, `sablon-ranal-herter.webp` uska sa crvenim čepom, `sablon-ranal-eco.webp` plava Eco)
- savijeno: professional cx 626 r 358, eco cx 628 r 365: b [[160,26],[1217,108]]; herter cx 627.5 r 270 b [[609,36],[1217,61]] (izmereno na trakama i dnu)
- Professional: „PROFESSIONAL“ u okviru na širokoj zlatnoj traci (654–738), naziv na užoj (750–792), odnos zlatno, prevodi beli; herter: PROFESSIONAL / HARDENER / FOR ... na zlatnoj traci 610–760
- dno limenke prebojeno (`prebojaj_dno`) kad proizvod ima drugu boju (prajmer: plavo); setovi (`set_dve`): mala limenka levo, velika desno
- kitovi: `sablon-ranal-kit-zuti.webp` (b [[430,95],[1062,180]]; ljubičasta traka se preboji `prebojaj_traku` za Alu i Glass Micro), `sablon-ranal-kit-professional.webp` (zlatna traka 765–838, b [[730,150],[1073,163]]); Eco herter `sablon-ranal-eco-herter.webp` (b [[177,20],[1217,86]])
- Uni kit `sablon-ranal-kit-uni.webp` (b [[737,137],[1151,159]]), Set Acryl Primer `sablon-ranal-set-primer.webp` (velika b [[596,35],[1174,63]], mala limenka pod poklopcem cx 637 r 146 b [[200,8],[510,12]], tekst male limenke malo izbledi zbog poklopca), Repair Box `sablon-ranal-repair-box.webp` (b [[668,53],[1160,78]]); uspravne trake levo (`traka()`) se crtaju u ravnom crtežu do `ravno(vrsta, x_na_slici)`

## Pravila
1. Pre upisa pogledati staru sliku proizvoda (originalni nemački/engleski tekst, broj artikla).
2. Natpise i gramažu proveriti na internetu (sajt proizvođača, prodavnice, tehnički listovi). Ne verovati katalogu bez provere.
3. Nove slike u `images/proizvodi/`, ažurirati `scripts/products.js` (i `img` po boji), pa `python3 _alati/slike_proizvoda.py`: original ide u `_alati/slike-proizvoda-originali/`, prave se 3 veličine (`images/proizvodi/400`, `800`, `1200`), putanja u products.js postaje `images/proizvodi/800/<ime>.webp`. Obrisati stare originale koji se više ne koriste (alat ih navede). Stara slika proizvoda za upoređivanje je u originalima.
4. Commit, push na granu i na main, osvežiti pregled.
