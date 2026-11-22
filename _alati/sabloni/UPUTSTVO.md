# Šabloni za slike proizvoda

Prazan šablon (pravi ga ChatGPT: isti ugao i svetlo, samo logo proizvođača) + upis teksta alatom `sablon_tekst.py`.

    python3 sablon_tekst.py SABLON IZLAZ '{"lines":[[tekst, font, px, [r,g,b], centar_y, centar_x, (max_sirina)], ...], "band":[y0, y1]}'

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

## Pravila
1. Pre upisa pogledati staru sliku proizvoda (originalni nemački/engleski tekst, broj artikla).
2. Natpise i gramažu proveriti na internetu (sajt proizvođača, prodavnice, tehnički listovi). Ne verovati katalogu bez provere.
3. Nove slike u `images/proizvodi/`, ažurirati `scripts/products.js` (i `img` po boji), obrisati stare slike koje se više ne koriste.
4. Commit, push na granu i na main, osvežiti pregled.
