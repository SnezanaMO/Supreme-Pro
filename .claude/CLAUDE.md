# Supreme & Pro — uputstvo za nastavak rada

Sajt prodavnice auto-boja i opreme „Supreme & Pro“ (Podgorica). Statični HTML/CSS/JS. Sajt ide na server supremeandpro.me; GitHub služi samo za pregled.

## Komunikacija sa korisnikom
- Korisniku piši ISKLJUČIVO srpski, ekavicom. Bez jekavice i bez hrvatskih reči.
- Kad pita za kod: napiši tačno koju liniju da nađe, šta na njoj piše i čime da je zameni.
- Tekst NA SAJTU je na crnogorskom (ijekavica). `_alati/cg.py` prevodi tekst stranica.

## Posle svake izmene (bez pitanja)
1. Commit, pa push na radnu granu I na `main`.
2. Osveži privatni pregled https://claude.ai/artifact/AQvj3zCFoJkKCmVdPf88qV (u novoj sesiji ga prvo pročitaj sa Artifact `action: read`, pa objavi sa tim `url`):
   - `python3 _alati/preview_build.py <fascikla>` pa Artifact publish: `file_path` = `<fascikla>/index.html`, `root` = `<fascikla>`, `files` = `scripts/products.js` i nove slike `img/<ime>`.
3. Korisniku uvek pošalji link pregleda (gleda sajt na telefonu).

## Struktura
- Stranice pravi `python3 _alati/build.py` (zaglavlje, podnožje, meta). Zajedničke delove menjaj u build.py, ne ručno u HTML-u.
- `alati/slike.py` pravi 3 WebP veličine za slike na stranicama.
- Proizvodi: `scripts/products.js`, `window.SP_PRODUCTS`, jedan JSON objekat po liniji:
  `id, brand, cat, name, desc, v:[{size, price|null, img}]`, opciono `colors:[{n, c, img?, price?, prices?}]`. Postoji i `window.SP_ALIASES`.
  Menjaj Python-om: parsiraj linije između `window.SP_PRODUCTS = [` i `\n];`, upiši nazad `'  ' + json.dumps(x, ensure_ascii=False)` sa zarezima.
- Na server NE idu: `_alati`, `alati`, `.git`, `.claude`, `.vscode`.

## Slike proizvoda (šabloni)
Postupak i položaji teksta: `_alati/sabloni/UPUTSTVO.md`.
- Za svakog proizvođača: podeli proizvode po vrsti pakovanja, za svaku vrstu napiši korisniku prompt za ChatGPT (prazan šablon: isti ugao i svetlo, samo logo) i tačno koju postojeću sliku da pošalje kao referencu.
- Kad korisnik pošalje praznu sliku: sam upiši broj, naziv, podnaslov i pakovanje (`_alati/sabloni/sablon_tekst.py`). Greške sa ChatGPT slike ispravi sam.
- Natpise i gramaže OBAVEZNO proveri na internetu i pogledaj staru sliku. Ne veruj veličini iz kataloga bez provere.
- Ne traži odobrenje: stavi na sajt, obriši stare slike koje se više ne koriste, sačuvaj novi šablon u `_alati/sabloni`.
- 4cr.com nije dostupan iz sesije; koristi pretragu (carross.eu, 4crusa.com, ach-shop.com, colorshop.cz). Broj artikla kodira pakovanje (npr. 2370.1500 = 1,5 kg).

## Stanje
- 4CR gotovo: kitovi, sprejevi, flaše 1000 ml (5400 Plastobit u 3 boje, 5300), kartuša 5625 (63 g, šablon `sablon-4cr-kartusa.webp`).
- Napomena: 4330 nije u limenci sa poklopcem kao 4185/4215, nego u limenci sa izlivnikom (oblik kao herter 1 L).
- Korisnica sama bira artikal i šalje šablon. NE pravi šablone sam i ne piši promptove dok ne kaže za koji artikal.
- Trake: korisnica dobila promptove po širini i boji (krep žuta 25/36/48, zelena 25/36, narandžasta Mirka, linije 6 mm, dupla 6/9 mm). Duck Tape ostaje.
  - Gotovo: krep žuta `traka-krep-25mm/36mm/48mm.webp` (Smirdex, Atlas, 3M, 4CR uska=25, široka=48).
  - Gotovo: krep zelena `traka-krep-zelena-25mm/36mm.webp` (Atlas).
  - Gotovo: CRS traka za linije zelena `traka-linije-zelena-6mm.webp` (artikal ostaje CRS, ne menjati).
  - Gotovo: 4CR 5185 dupla traka 9 mm `traka-dupla-9mm.webp` (crna pena, crvena folija, rolna stoji).
  - Čeka slike: Mirka narandžasta (širina nepoznata), CRS dupla 6 mm i 9 mm (nemaju sliku; korisnica nije rekla da li CRS 9 mm dobija istu sliku kao 4CR 5185).
  - `atlas-traka.png` i `4cr-5185.png` više nisu u upotrebi, ali su reference u promptovima za preostale trake: obrisati tek kad sve trake budu gotove.
- 4CR čeka šablone:
  - limenka 1 L: `4185-filler-4cr` (1L), `4215-2k-hs-filer-4-1-bijeli-4cr`, `4330-1k-prajmer-za-plastiku-4cr`
  - limenka 4 L: `4185-filler-4cr-2` (4L), `4200-hs-2k-filer-4-1-svijetlo-sivi-4cr`, `4205-2k-hs-filer-4-1-tamno-sivi-4cr` (3,5L)
- Posle 4CR: ostali proizvođači (Master, Sprint, Mirka, 3M, Ranal, CRS, Farecla, Standox...).

## Otvoreno
- Excel alat: `_alati/proizvodi.xlsx` (svi proizvodi, padajuće liste za proizvođača i kategoriju, list sa bojama i cenom po boji) + `_alati/napravi-katalog.html` (izabere xlsx, proveri redove i slike, napravi i preuzme products.js, čuva id-eve i aliase). Provera: Excel → products.js daje isti fajl.
- Ponuđena napomena na stranici proizvoda: „Slike proizvoda su ilustrativne. Izgled ambalaže se može razlikovati.“ (čeka odgovor).
- Pitanja za korisnika: slika GMC628 ili GMC618; Ultra hrom srebrni ili Master sprej za felge; pakovanja za Plastik prajmer, Mat lak, Bazni razrjeđivač.
- Pre slanja na server: obrisati neiskorišćene slike i dati spisak fajlova za upload.
- Na sajtu ne pisati „ovlašćeni/zvanični partner“ proizvođača.
