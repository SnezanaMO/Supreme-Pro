# Supreme & Pro — uputstvo za nastavak rada

Sajt prodavnice auto-boja i opreme „Supreme & Pro“ (Podgorica). Statični HTML/CSS/JS. Sajt ide na server supremeandpro.me; GitHub služi samo za pregled.

## Komunikacija sa korisnikom
- Korisniku piši ISKLJUČIVO srpski, ekavicom. Bez jekavice i bez hrvatskih reči.
- Kad pita za kod: napiši tačno koju liniju da nađe, šta na njoj piše i čime da je zameni.
- Kad NE pita za kod: ne piši joj kod ni „nađi/zameni“ (pomisli da ona treba da menja). Samo kratko reci šta je urađeno.
- Tekst NA SAJTU je na crnogorskom (ijekavica). `_alati/cg.py` prevodi tekst stranica.
- Kad nešto treba da podešava ili proverava (konzole, server, hosting): KORAK PO KORAK, jedan korak pa čekaj njen odgovor, ne 10 koraka unapred.
- NIKAD ne pristupaj drugim uređajima ni serverima sa njenog računara; za server samo napiši komande koje ona sama pokreće.
- Odgovori kratko: šta je urađeno + link pregleda. Bez objašnjavanja koraka rada.

## Posle svake izmene (bez pitanja)
1. Commit, pa push na radnu granu I na `main`.
2. Osveži privatni pregled https://claude.ai/artifact/AQvj3zCFoJkKCmVdPf88qV (u novoj sesiji ga prvo pročitaj sa Artifact `action: read`, pa objavi sa tim `url`):
   - `python3 _alati/preview_build.py <fascikla>` pa Artifact publish: `file_path` = `<fascikla>/index.html`, `root` = `<fascikla>`, `files` = `scripts/products.js` i nove slike `img/<ime>`.
3. Korisniku uvek pošalji link pregleda (gleda sajt na telefonu).
- Ako stari pregled javlja „not found“ (sesija sa drugim alatima): drugi pregled je https://claude.ai/artifact/DZtvSNdndqRfepJvZXc9TW (slug `65c57654-0a01-4300-bab5-0caf84afe539`), objavljen sa `publish_files` (sve iz fascikle, `as` = putanja u fascikli). Taj alat traži `index.html` sa `<!DOCTYPE html>`: pokrenuti preview_build tako da za index NE skida zaglavlje (blok `if p == 'index.html':`).

## Sajt ukratko
- Strane: `index.html` (naslovna: pretraga, kategorije kao pločice 4 x 2, traka proizvođača, brojke 200+ proizvoda / 15+ proizvođača / 20+ godina / 2000+ kupaca), `proizvodi.html` (katalog: kategorija, proizvođač, pretraga, sortiranje, „prikaži još“), `proizvod.html?id=...` (izbor pakovanja i boje, količina, „Pošalji upit“), `boja-po-uzorku.html` (forma, telefon obavezan), `o-nama.html`, `kontakt.html` (forma: obavezni samo ime i telefon, napomena da ostave e-mail).
- Izgled: svetla tema, font Manrope (Google Fonts), podnožje u jednom redu, proizvođači kao tanka traka. Prave fotografije radnje: spolja (Kontakt), pult (O nama), police (naslovna), svaka u 3 veličine.
- Forme NE šalju poruke (nema servera za slanje): posle provere pokažu „Slanje poruka preko sajta trenutno nije dostupno“ + telefon +382 67 725 776 i info@supremeandpro.me (`main.js`, `form[data-form="upit"]`). Polja imaju zaštitu od nedozvoljenih znakova (`data-guard`), telefon samo cifre i + na početku. Zaglavlje ima CSP zaštitu (u build.py).
- Deljenje linka (Viber, WhatsApp, Facebook): og:image sa logom, og:url na supremeandpro.me.
- Proizvodi (25.11.): 240 kartica, 26 proizvođača (najviše Master 39, 4CR 35, Sprint 22, Mirka 20), 44 kartice još bez slike. Boje mogu imati posebnu cenu; trake, 4185/4190 i Bumper Paint 700 su jedna kartica sa izborom.

## Istorija rada (šta je urađeno)
- 20.11.: ceo redizajn (svetla tema, nov raspored svih strana, Manrope), sav tekst i nazivi proizvoda na crnogorskom, nova strana O nama, radno vreme po danima.
- 21.11.: podnožje, traka proizvođača, pločice kategorija, katalog odmah vidljiv, telefon (lupa i meni, filteri, uže polje količine), zaštita polja u formama, prave fotografije radnje u 3 veličine, slika za deljenje linka.
- 22.11.: 54 nova proizvoda i novi proizvođači, izbor boje i cena po boji; nove slike: Sprint herteri (0,5/1/2,5 L), Master limenke, Sprint Acryfiller, 4CR kitovi/sprejevi/flaše/herteri/kartuša/kesa/flašica, sve trake; šabloni i uputstvo u `_alati`; katalog pamti filtere i mesto u listi.
- 23.11.: Excel za klijenta (cene); trake kao jedna kartica sa dimenzijama; kartice (pakovanja u jednom redu, ista dugmad); Standox limenke i herteri; tekst na svim slikama savijen po valjku (4CR, Standox, Sprint); sprejevi sa fotografija iz radnje (novi i ispravljeni artikli).
- 25.11.: Master sa tačnim tekstom sa etiketa (Acrimatt, Diplast, Dimetal, Converter 80, Body, MP 400, Remover, DichemSpray 900/910/920, Tack Rag); 4CR 5400 ceo tekst; diskovi i sunđeri sa fotografija; brusni diskovi iz šablona; CRS sprejevi; nova kartica 4CR posuda 385 ml; CRS Uni Soft-Plus na ChatGPT limenci.

## Struktura
- Stranice pravi `python3 _alati/build.py` (zaglavlje, podnožje, meta). Zajedničke delove menjaj u build.py, ne ručno u HTML-u.
- `alati/slike.py` pravi 3 WebP veličine za slike na stranicama.
- Proizvodi: `scripts/products.js`, `window.SP_PRODUCTS`, jedan JSON objekat po liniji:
  `id, brand, cat, name, desc, v:[{size, price|null, img}]`, opciono `colors:[{n, c, img?, price?, prices?}]`. Postoji i `window.SP_ALIASES`.
  Menjaj Python-om: parsiraj linije između `window.SP_PRODUCTS = [` i `\n];`, upiši nazad `'  ' + json.dumps(x, ensure_ascii=False)` sa zarezima.
- Na server NE idu: `_alati`, `alati`, `.git`, `.claude`, `.vscode`.
- Katalog pamti stanje u adresi (`kategorija`, `proizvodjac`, `q`, `sort`, `prikazano`) i u sessionStorage (`sp-katalog` = poslednja lista, `sp-otvoren` = otvoreni proizvod, `sp-nazad`). „Nazad na katalog“ i dugme nazad vraćaju listu i skroluju do otvorenog proizvoda.
- Kad se menjaju skripte: povećati `JS_V` u `_alati/build.py` i pokrenuti build (da telefon ne koristi staru verziju).
- Korisnica ne voli izmene koda bez pitanja: za kod prvo objasni i pitaj.

## Slike proizvoda (šabloni)
Postupak i položaji teksta: `_alati/sabloni/UPUTSTVO.md`.

Kako radimo jednu sliku (redom):
1. Korisnica kaže artikal. Pogledam staru sliku i fotografije iz radnje, proverim natpis i pakovanje na internetu.
2. Dam joj prompt za ChatGPT (ista ambalaža, isti ugao i svetlo, SAMO logo, „Plain solid light gray background, no shadow, no gradient, no floor“) i tačno koju sliku sa sajta da priloži.
3. Ona pošalje praznu ambalažu: `ukloni_pozadinu.py` (ili isecanje po ivicama ako pozadina nije jednobojna), šablon sačuvam u `_alati/sabloni/sablon-...webp`.
4. Izmerim valjak (sredina, poluprečnik, savijenost gore i dole) i upišem tekst skriptom proizvođača (`4cr_slike.py`, `master_slike.py`, `crs_slike.py`, `crs_kit_slike.py`, `standox_slike.py`, `sprint_slike.py`...), uvek savijen po ambalaži. Pogledam rezultat pre objave.
5. Nova slika u `images/proizvodi/`, `products.js`, obrišem staru sliku, `JS_V` + build, Excel, beleške (ovde i u UPUTSTVO.md), commit/push, pregled, link.
- Za svakog proizvođača: podeli proizvode po vrsti pakovanja, za svaku vrstu napiši korisniku prompt za ChatGPT (prazan šablon: isti ugao i svetlo, samo logo) i tačno koju postojeću sliku da pošalje kao referencu.
- Kad korisnik pošalje praznu sliku: sam upiši broj, naziv, podnaslov i pakovanje (`_alati/sabloni/sablon_tekst.py`). Greške sa ChatGPT slike ispravi sam.
- Natpise i gramaže OBAVEZNO proveri na internetu i pogledaj staru sliku. Ne veruj veličini iz kataloga bez provere.
- Ne traži odobrenje: stavi na sajt, obriši stare slike koje se više ne koriste, sačuvaj novi šablon u `_alati/sabloni`.
- 4cr.com nije dostupan iz sesije; koristi pretragu (carross.eu, 4crusa.com, ach-shop.com, colorshop.cz). Broj artikla kodira pakovanje (npr. 2370.1500 = 1,5 kg).

## Stanje
- 4CR gotovo: kitovi, sprejevi, flaše 1000 ml (5400 Plastobit u 3 boje, 5300), kartuša 5625 (63 g, šablon `sablon-4cr-kartusa.webp`).
  - 5400 (crna/siva/bijela): ceo tekst sa fotografije `radnja-49.jpg` (Steinschlagschutz, überlackierbar - boja, 5 jezika, Inh./Cont., „℮ 1000 ml“); Art.-Nr. 6.5400.1002 samo na crnoj (za sivu i belu broj nije nađen). Funkcija `flasa5400` u `4cr_slike.py`.
- 4CR herteri i 0610: svaka slika ima SVOJ broj (korisnica traži broj na svakoj slici, nikad „univerzalnu“ sliku bez broja):
  - 1 L: `4cr-herter-0407-1-1l.webp` (extra kurz), `-0407-2-1l` (kurz), `-0407-3-1l` (standard); 250 ml: `4cr-herter-0407-2-250ml.webp`, `-0407-3-250ml`; `4cr-0610-1l.webp` (Silikonentferner).
  - Šabloni: `sablon-4cr-limenka-1l-srebrna.webp`, `sablon-4cr-limenka-250ml-srebrna.webp`.
- 4CR 1155 zaštitna folija (`4cr-kesa-1155.webp`) i 5122 Glass Primer 30 ml (`4cr-flasica-5122.webp`): gotovo.
- 4CR 0410 (`4cr-flasa-0410.webp`) i 0451-1 (`4cr-limenka-0451-1.webp`, pakovanje 0,5L upisano): gotovo.
- Slike poslate DOK radim stižu samo kao prikaz u poruci, bez fajla: tada odmah reci korisnici da ih pošalje ponovo.
- PRAVILO KORISNICE ZA SVE SLIKE: slova (naziv, prevodi, broj, pakovanje) UVEK prate oblik ambalaže, nikad ravan tekst. Na limenkama, flašama, sprejevima i kartušama savijati po valjku (`"cyl"` u sablon_tekst.py, vidi UPUTSTVO.md). Ravna površina (npr. kesa 1155) ostaje ravna.
- ChatGPT NE pravi providnu pozadinu. U promptovima traži „Plain solid light gray background, no shadow, no gradient, no floor“; pozadinu uklanjam ja (flood fill od ivica po jednobojnoj boji, pa blago omekšati alfa ivicu).
- Napomena: 4330 nije u limenci sa poklopcem kao 4185/4215, nego u limenci sa izlivnikom (oblik kao herter 1 L).
- Korisnica sama bira artikal i šalje šablon. NE pravi šablone sam i ne piši promptove dok ne kaže za koji artikal.
- Trake: SVE GOTOVE (Duck Tape ostaje sa starom slikom, po dogovoru).
  - Ista traka istog proizvođača = JEDNA kartica sa dimenzijama (pakovanja „25 mm“, „36 mm“, „48 mm“): `traka-zuta-80-c-smirdex` (25/48), `traka-80-c-atlas` (25/48), `traka-zelena-atlas` (25/36), `zastitna-traka-50m-3m` (24/36/48), `dupla-traka-crs` (6/9). Stari id-evi su aliasi.
  - krep žuta `traka-krep-25mm/36mm/48mm.webp` (Smirdex, Atlas, 3M, 4CR uska=25, široka=48)
  - krep zelena `traka-krep-zelena-25mm/36mm.webp` (Atlas)
  - krep narandžasta `traka-krep-narandzasta.webp` (Mirka)
  - CRS traka za linije zelena `traka-linije-zelena-6mm.webp` (artikal ostaje CRS, ne menjati)
  - dupla traka `traka-dupla-9mm.webp` na 4CR 5185 i obe CRS duple (6 i 9 mm), po želji korisnice
- 4185/4190: JEDNA kartica `4185-filler-4cr` sa bojama Siva (4185) i Crna (4190) i pakovanjima 1L i 4L (izbor i na kartici i na stranici). Stari id `4185-filler-4cr-2` je alias. Crna ima iste cene kao siva (korisnica nije dala posebne). Korisnica NE želi izmene koda za ovo; ne dodavati posebne kartice po pakovanju.
- 4CR čeka šablone:
  - limenka 1 L: `4185-filler-4cr` (1L, siva i crna), `4215-2k-hs-filer-4-1-bijeli-4cr`, `4330-1k-prajmer-za-plastiku-4cr`
  - limenka 4 L: `4185-filler-4cr` (4L, siva i crna), `4200-hs-2k-filer-4-1-svijetlo-sivi-4cr`, `4205-2k-hs-filer-4-1-tamno-sivi-4cr` (3,5L)
- Sprint kitovi gotovi: `sprint-kit-s99.webp` (1,35 kg, sa stare fotografije), `-sc9` (SPS Creamy Putty Yellow, 2 kg), `-p50` (2,5 kg). SC9 preimenovan po etiketi u „SC9 SPS kremasti kit žuti“.
- CRS (Car Refinish System): „Plastični kit“ preimenovan po etiketi u „Uni Soft-Plus 2K poliesterski kit“ (1000 ml + 40 g BPO). Slika GOTOVA na ChatGPT limenci (25.11.): `crs-uni-soft-plus-1000ml.webp`, `crs_kit_slike.py` (tekst sa stare slike, i PREMIUM u kosom okviru). To je jedini CRS artikal u ovoj limenci; novi CRS kitovi idu u `JOBS` te skripte.
  - Cediljke GOTOVO (25.11.): korisnica poslala praznu belu cediljku BEZ loga i rekla: ta slika na SVE cediljke osim gde imamo baš tu konkretnu, i dodati mikrone. Šablon `sablon-cediljka.webp` (rupica na jezičku providna), skripta `cediljka_slike.py` (mikroni po kupi). CRS 190µ → `cediljka-190u.webp` („190µ“, znak µ, NE reč MICRON — želja korisnice). Mirka 125µ ostaje sa svojom pravom slikom `mirka-cediljka.png`. Nova cediljka bez prave slike: dodati red u `JOBS`.
  - CRS još bez slike (25.11.): 1K špric kit sprej, antisilikonska krpa, mikrofiber krpa, obe posude sa poklopcem, zaštitni papir. (Bumper Paint 700 je gotov, vidi CRS sprejevi.)
- Sprejevi sa fotografija iz radnje (korisnica, 23.11.): uneti na sajt. Novi: CRS 1K Rapid Filler High-Built & Edge, CRS 1K Clear Coat, Ranal Wheel Rim Paint srebrni, HB Body Texture Bumper Paint crni (novi brend `hb-body`). Izmenjeni: CRS Bumper Paint 700 (400 ml; siva, antracit, crna), Master DichemSpray crni, Master DichemSpray za felge srebrni 920, Kenda i Ultra 400 ml. „1K Špric kit sprej“ CRS ostaje kakav je (korisnica ne zna da li je isto što i Rapid Filler). Čeka se ceo spisak artikala od radnje.
- Fotografije iz radnje sačuvane u `_alati/fotografije/radnja-25..35.jpg` (ne idu na server). Slike sprejeva su ISEČENE sa tih fotografija (prave fotografije, bez ChatGPT-a): `_alati/sabloni/izrez_sprej.py` + mere u `izrez_sprej_mere.json` (ivice valjka po redovima, elipsa vrha i dna), pa blaga ispravka bele boje i osvetljenja. Gotovo: CRS Rapid Filler, Bumper Paint 700 siva/antracit (crna bez slike, prikazuje sivu), CRS 1K Clear Coat, Master DichemSpray crni i felge 920, Ranal Wheel Rim, HB Body. Kenda i Ultra imaju stare slike (fotografije 34/35 su iskošene, nisu korišćene).
- Internet: iz sesije se NE mogu preuzimati slike (proxy blokira sve sajtove osim pretrage). Na internetu nema zvaničnih slika za CRS, Ranal, Ultra, Kenda (samo slične tuđe).
- Master (fotografije iz radnje 25.11., `_alati/fotografije/radnja-36..40.jpg`; MP 400, Body Black i Master Remover stigli samo kao prikaz): korisnica traži TAČAN tekst sa fotografije na ChatGPT limenkama.
  - Gotovo: Acrimatt 2K/HS (= „Mat lak 4:1“, 1 L, crveni čep), Diplast New (= „Plastik prajmer“, 1 L, beli čep), Dimetal (= „Bazni razrjeđivač normal“, 1 L).
  - Dimetal spori/brzi i Diasil antisilikon GOTOVO (26.11., korisnica: „postoji šablon za tu ambalažu“): visoka limenka `sablon-master-1l-visoka-plavi-cep.webp`, `dimetal()` i `DIASIL` u `master_slike.py`. Šifre sa dichemitaly.com: Dimetal LENTO 62.300, RAPIDO 62.301, NORMALE 62.302 (fotografija radnja-38 kaže 62.302; stara slika je imala pogrešno 82.302 — ispravljeno). Kartice preimenovane u „Dimetal razrjeđivač za metalik boje spori/brzi“. Antisilikon = DIASIL VOC 690 (tekst sa stare fotografije, beli; COD 62.400), kartica „Diasil VOC 690 antisilikon“, pakovanje 1L. Slike `master-dimetal-{spori,normal,brzi}-1l.webp`, `master-diasil-voc-690-1l.webp`; stare obrisane.
  - Converter No. 80 gotov (`master-converter-80-4l.webp`, šablon `sablon-master-kofa-4l.webp`: pozadina nije bila jednobojna, isečeno po elipsama oboda/dna + drška kao povezani delovi).
  - Body Grey/Black gotovo (`master-body-grey-1kg.webp`, `-black-1kg`; šablon `sablon-master-body-{sivi,crni}-cep.webp`, crni čep prebojen). MP 400 (`master-mp400-30ml.webp`, sa belom nalepnicom DICHEM) i Master Remover 750 ml (`master-remover-750ml.webp`, tekst levo poravnat, zastavice) gotovi. Sve Master slike: `python3 _alati/sabloni/master_slike.py`.
  - DichemSpray GOTOVO na ChatGPT šablonu (`sablon-master-dichemspray-crni-cep.webp`, srebrni čep prebojen za 920): `master-dichemspray-bumper-900.webp`, `-black-matt-910`, `-silver-920` (tekst kurzivom kao na fotografijama `radnja-45/48/47.jpg`). Stara isečena slika 920 obrisana. „DichemSpray crni“ (`dichemspray-master`, stara isečena slika, natpis na etiketi nečitak) nije diran.
  - Prazne Master limenke (25.11. uveče, korisnica: „nađi na internetu šta piše na svakoj ambalaži“): fotografije pravih limenki se ne mogu otvoriti iz sesije, pa je tekst sa sajta proizvođača dichemitaly.com (Master Service = Dichem s.r.l., Quarto, Napoli) u rasporedu prave Acrimatt etikete (COD gore desno, naziv, engleski pa italijanski red). Skripta `master_slike.py` (`unihard()`, `acrilux()`, `sigil_metal()`):
    - Herter 500 (9 kartica: spori/normal/brzi × 0,5/1/2,5 L) = UNIHARD 500 („Universal hardener for medium/high solid“ / „Catalizzatore universale per medio/alto solido“), SLOW - LENTO 39.795, STANDARD 39.796, FAST - RAPIDO 39.797. Kartice preimenovane u „Unihard 500 herter spori 0.5l“ itd.
    - Herter 600 HS normal/brzi 0,5 L = UNIHARD 600 („... ultra/high solid“), STANDARD 39.786, FAST - RAPIDO 39.787 → „Unihard 600 HS herter normal/brzi“. (Acrimatt etiketa kaže „TO MIX 4:1 WITH UNIHARD "600"“.)
    - MS 500 lak = ACRILUX 500 PLUS („2K Medium Solid clear acrylic topcoat 2:1“, „Vernice trasparente acrilica bicomponente anti-scratch“), COD 36.319 → „Acrilux 500 Plus MS lak“.
    - Diht masa K+D = SIGIL METAL (poliuretanska, 310 ml; Black 34.451, Grey 34.450, White 34.452) → „Sigil Metal diht masa K+D“, slika po boji. Raspored kao stara fotografija prave kartuše Sigil Glass (`git show 9c48c02^:images/proizvodi/master-sigil-glass.png`).
    - Šabloni: `sablon-master-0.5l.webp` (znak za reciklažu uklonjen, cv2 inpaint), `sablon-master-2.5l.webp`, `sablon-master-1l-pravougaona-plavi-cep.webp`, `sablon-master-kartusa-310ml.webp`. Stare prazne slike obrisane.
    - Plastobit (`plastobit-master`, bela/siva/crna, 1 L): Dichem/Master NEMA proizvod Plastobit (ima BODY antirombo 1 kg u crnoj/beloj/sivoj, Underbit UBC bitumen 1 L, Underbit Brush 5 kg). Plastobit je naziv 4CR proizvoda (5400). PITANO korisnicu šta je ovaj artikal; slika nije rađena.
  - Tack Rag (= „Medena krpa“, `medena-krpa-master`) GOTOVO: `master-tack-rag.webp` na ChatGPT kesi (položeno, kosa crvena pruga; prava kesa je uspravna sa vodoravnom prugom, `radnja-46.jpg`). Znak SPECIAL sa autom nije crtan. Korisnica (25.11.): kesa ostaje ovako za sada, drugo rešenje smisliti kasnije.
- Fotografije 25.11. (`radnja-50..54.jpg`): diskovi i sunđeri ISEČENI sa fotografija (bez ChatGPT-a), `python3 _alati/sabloni/izrez_disk.py FOTO IZLAZ [rupe] [hue=OD-DO]` (elipsa -> krug, pozadina providna, bela po papiru): Mirka Galaxy P150 (`mirka-galaxy-disk-p150.webp`, rupe providne, hue=70-110) na `galaxy-kruzni-papir-mirka`; 3M 50487 zeleni (hue=35-85) i 50388 plavi (hue=95-125) sunđer; 3M Trizact 443SA P3000 na `trizact-brusni-disk-3m`. 4CR posuda sa poklopcem (`radnja-53.jpg`): rešeno, vidi niže „4CR posuda sa poklopcem“.
- Brusni diskovi iz praznog ChatGPT šablona (`diskovi_slike.py`): Mirka Galaxy P800 (`galaxy-kruzni-papir-mirka-2`), Mirka Iridium P80, 3M Cubitron II 737U 80+ (`kubitron-kruzni-papir-3m`). Kartice imaju raspon granulacija; pitano da li da bude kao kod traka (jedna kartica, izbor granulacije, slika sa brojem za svaku) — čeka odgovor.
- CRS sprejevi GOTOVI na ChatGPT šablonu (`crs_slike.py`, tekst sa fotografija radnja-25..29): Rapid Filler, 1K Clear Coat (providan čep, crveni raspršivač), Bumper Paint 700 siva/antracit/crna (mlečno sivi čep). Crna nema fotografiju: upisano „BLACK“ (pretpostavka, kao „GREY“). Stare isečene slike obrisane. 1K Špric kit sprej (crna, siva) NEMA sliku: nema fotografije, tekst etikete nepoznat. Na internetu nema ničeg o CRS sprejevima (ni crni Bumper Paint 700 ni špric kit), korisnica nema fotografije.
- 4CR posuda sa poklopcem: slika `4cr-posuda-385ml.webp` gotova (`posuda_4cr.py`: ChatGPT slika, ispravljeni pogrešni brojevi na skali, providna plastika). Korisnica (25.11.): NOVA kartica `posuda-sa-poklopcem-385-ml-4cr` („Posuda sa poklopcem 385 ml“, 4CR, dodatna oprema, 1kom, cena prazna). Obe CRS posude ostaju kakve jesu.
- Zaštitni papir Profi Plus GOTOVO (25.11.): 6 kartica `profi-plus-papir-ostalo` … `-6` (85×150, 85×50, 60×150, 60×50, 45×150, 45×50) → `papir-profi-plus-<dim>.webp`, skripta `papir_slike.py` (šablon `sablon-papir-rolna.webp`). Nalepnica se crta CELA (veća od one na šablonu, kao prava), savija po rolni i senči. Tekst sa fotografija `radnja-55` (45×50), `radnja-58` (45×150), `radnja-59` (85×50): ZAŠTITNI PAPIR / MG KRAFT 40g / PROFI PLUS / LINEA / dimenzija; sitno Naziv proizvoda / Proizvodi i pakuje: Linea Color doo Knez Ivo od Semberije 204a, 76300 Bijeljina / Bosna i Hercegovina. EAN-13 (pravi bar-kod): 45×50 3877002312151, 45×150 3877002312175, 85×50 3877002312137; za 85×150, 60×150, 60×50 broj nepoznat → nalepnica bez bar-koda (ako pošalje fotografiju, dodati u `JOBS`). Sve rolne iste veličine na slici (razlika je samo na nalepnici).
- Brusni papiri GOTOVO (25.11. uveče), skripta `brusni_papiri_slike.py` (ravno, odozgo; rupe providne, natpis ne ide preko rupa):
  - 3M `kubitron-raspa-papir-3m` → `3m-cubitron-737u-raspa-150.webp` (šablon `sablon-raspa-3m.webp`, cik-cak rupe; kao fotografija `radnja-56.jpg`: 6 polja, „150+“ uspravno, „3M“ obris, „737U“, sitni krugovi).
  - Mirka `iridium-papir-za-raspu-mirka` → `mirka-iridium-raspa-p80.webp` (šablon `sablon-raspa-rupe-redovi.webp`, prebojen u Iridium sivu; natpis kao Mirka diskovi — prave fotografije nema).
  - Mirka `vodobrusni-papir-mirka` → „WPF Pro vodobrusni papir“, `mirka-wpf-pro-p500.webp` (šablon `sablon-list-vodobrusni.webp`, plav; raspored, buldog, WARNING i MIRKA logo ISEČENI sa `radnja-57.jpg`).
  - 3M `vodo-brusni-papir-3m` → „Wetordry 734 vodobrusni papir“, `3m-734-wetordry-p500.webp` (isti list prebojen u bež; okvir sa 3M u ovalu, Wetordry / Tri-M-ite, „3M 734“ i granulacija, kao `radnja-59.jpg` desno). Na cenama u radnji: 3M vodobrusni P500, P600, P1000, P1200 (šifre 571, 574, 575...).
- Nason GOTOVO (25.11. uveče): nazivi provereni na axalta.com/nason_gb: N-4000 CLEAR, N-4100 HS PLUS CLEAR, N-3501 Filler Black, N-5000 HARDENER, N-5100 HARDENER SLOW, N-5200 HARDENER FAST. Stare slike N-4100, N-4000, N-5000 su dobre (korisnica) — samo uvećane i centrirane (slaba senka oko dna uklonjena, platno 640, limenka 0,949 visine, dno 0,971): `nason-n4100-1l.webp`, `nason-n4000-1l.webp`, `nason-n5000-05l.webp`. Pravilo korisnice: kad kartica i slika imaju različite nazive, na sliku ide ono što piše na KARTICI (natpis proveriti na internetu). N-5200 Herter brzi → `nason-n5200-05l.webp` („N-5200 / Hardener Fast“, šablon `sablon-nason-05l-crvena.webp`). N-3501 → `nason-n3501-1l.webp` (ChatGPT šablon `sablon-nason-1l-poklopac.webp`, raspored kao stara zvanična slika). Sve u `nason_slike.py`.
- Farécla GOTOVO (26.11.): ChatGPT flaša sa logom (`sablon-farecla-boca.webp`), nalepnice i tekst `farecla_slike.py`, šifre sa interneta: G3 Premium 1kg G3P101 (`g3-1-2-premium-farecla`), 500g G3P506 (`2-premium-farecla`, kartica „+2 Premium“ = G3 Premium 500 g), G3 Extra Plus 1 kg G3E124, G3 Wax 1 ltr G3W106 (crni čep), G360 1kg SFC101 i 500g SFC501 (crveni čep). Stare slike obrisane; pločica „Polir paste“ na naslovnoj koristi novu Extra Plus sliku.
- 3M polir paste GOTOVO (26.11.): ChatGPT flaša `sablon-3m-flasa.webp`, skripta `3m_slike.py`, fotografije `radnja-60.jpg` (Extra Fine PLUS 80349) i `radnja-61.jpg` (Fast Cut Plus Extreme 51815). Nova kartica `extra-fine-plus-polir-pasta-3m` (80349, 1 L, žuti čep; korisnica: „dodaj“). `extreme-polir-pasta-3m` = 51815 1kg/865ml (zeleni), `ultra-fina-polir-pasta-3m` = Ultrafina SE 50383 1 L (plavi), `gruba-polir-pasta-3m` = Fast Cut Plus 50417 1 kg (beli čep, boja čepa na internetu nije potvrđena; Ultrafina i Fast Cut Plus bez fotografije prave etikete: samo naziv, šifra, pakovanje).
- POUKA (korisnica primetila 25.11.): savijenost `b` se UVEK meri na limenci (ivica trake/etikete i dno: koliko su krajevi viši od sredine, b = razlika / (1 − cos(asin(dx/r)))), nikad se ne pogađa mala vrednost — inače slova izgledaju ravno.
- Posle 4CR: ostali proizvođači (Master, Sprint, Mirka, 3M, Ranal, CRS, Farecla, Standox...).
- Standox (u toku). Limenke 1 L su GOTOVE i prave se BEZ ChatGPT-a: zeleni šablon + `promeni_boju.py` (vidi UPUTSTVO.md):
  - K9510, K9590 (zelena), 6500 (plava), 6600 (narandžasta), K9600 (roze), 4580 (roze, crveni čep) → `standox-<broj>-1l.webp`
  - Herteri gotovi: `standox-herter-10-20.webp` (VOC 10-20), `-20-30` (VOC EASY 20-30), `-30-40` (VOC EASY 30-40), natpisi kao na starim slikama.
  - Ostalo: Performance herter (nema sliku ni broj; za K9590 je „VOC Performance Härter 15-30“, pitati), U7560 / U7580 / K9140 (široka limenka, zeleni; korisnica šalje ChatGPT šablon, kratki prompt „Same can as in the image...“ sa slikom standox-u7560.png).
  - Pravilo korisnice: šta je na slici, to je u prodavnici → artikal mora da odgovara slici. „7580 Aditiv“ treba da postane U7580 VOC Nonstop prajmer filer (postoji 1 L); za U7560 pitati boju (bela/siva) i pakovanje (nađeno samo 3,5 L).
  - Pitanja: pakovanje Easy Herter 30-40.

## SEO (26.11.)
- Ključne reči korisnice: boje i lakovi, auto boje, boje za auta, boje i lakovi Kico, oprema za farbanje auta (u naslovima, opisima, keywords i u podacima o radnji kao `alternateName`).
- build.py pravi posebnu stranu za svaki proizvod `proizvod-<id>.html` (naziv, opis, slika, cena, specifikacija već upisani u HTML + JSON-LD Product i BreadcrumbList); product.js je posle zameni (id iz `data-id` na `#product-root`). Kartice vode na te strane (`productUrl` u main.js). Stari linkovi `proizvod.html?id=` i aliasi i dalje rade; `proizvod.html` ima noindex.
- build.py pravi i `sitemap.xml`, `robots.txt`, kanonske adrese, JSON-LD radnje (AutoPartsStore: adresa, telefon, radno vreme) na naslovnoj, O nama i Kontakt.
- Ikonice (`favicon.ico`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png`): `python3 _alati/ikonice.py` od logoa koji je korisnica poslala (`_alati/logo-za-ikonice.png`), logo se NE menja. Korisnica se naljutila kad sam sam napravio ikonicu od slova logoa: logo i ikonice nikad ne menjati bez pitanja.
- Adrese BEZ .html (želja korisnice): svi linkovi su `proizvodi`, `kontakt`, `proizvod-<id>`, naslovna `./` (build.py `clean_links`, JS `SP.page()` u main.js sa `EXT = ""`). Server: `.htaccess` (pravi build.py; MORA na server, skriven fajl) otvara `x.html` za `/x` i stare `/x.html` trajno preusmerava na `/x`. Radi na Apache/LiteSpeed (cPanel); ako server ne čita .htaccess, linkovi daju „nije pronađeno“.
- preview_build.py za pregled vraća `.html` u linkove i `EXT = ".html"`, a kartice vode na `proizvod.html?id=` (u pregledu nema posebnih strana).
- Lokalna proba adresa bez .html: `node` + Playwright `ctx.route` koji služi fajlove sa diska (vidi test u scratchpad-u: http.server je zabranjen).

## Otvoreno
- Excel za klijenta: `python3 _alati/napravi_excel.py` pravi `_alati/proizvodi.xlsx` (red = proizvod + pakovanje, „Ima sliku?“ samo kao oznaka Ima/Nema, BEZ sličica, „Cijena (€)“ koju klijent menja direktno, napomena, šifra). Bez dodatnih kolona i listova (korisnik ne želi „nova cijena“ i slično). Kad se vrati: uneti izmenjene cene u products.js po šifri + pakovanju.
- Ponuđena napomena na stranici proizvoda: „Slike proizvoda su ilustrativne. Izgled ambalaže se može razlikovati.“ (čeka odgovor).
- Pitanja za korisnika: slika GMC628 ili GMC618.
- Pre slanja na server: obrisati neiskorišćene slike i dati spisak fajlova za upload.
- Forme na sajtu ne šalju poruke (samo obaveštenje sa telefonom i e-mailom); ako korisnica želi pravo slanje, prvo objasniti opcije i pitati.
- SERVER (26.11., korisnica): sajt je na NJENOM web serveru na Hetzneru, nginx (NIJE Apache/cPanel) → `.htaccess` se NE čita; za adrese bez .html treba u nginx podešavanje `try_files $uri $uri.html $uri/ =404;` i preusmerenje starih `/x.html` na `/x`. PHP verovatno nema. Ima SVOJ mail server.
  - Slanje formi (do sad koristila EmailJS, želi bez posrednika): predlog = mali Python program na serveru (smtplib, bez dodatnih paketa, systemd servis na 127.0.0.1), nginx prosleđuje formu, šalje preko njenog mail servera (SMTP sa prijavom; lozinku upisuje ona na serveru). Zaštita: skriveno polje, vreme popunjavanja, ograničenje po adresi. Paziti na CSP (`connect-src 'self'`). Hetzner Cloud blokira izlazne portove 25 i 465 (587 radi). Ide korak po korak. Urađeno: web server ima Python 3.10.12 (verovatno Ubuntu 22.04, korisnica radi kao root). Mail server je njihov, sa posebnim sandučićima za supremeandpro.me (pošiljalac i primalac na istom mail serveru). Korisnica posebno pita za bezbednost (objašnjeno: samo 127.0.0.1, primalac fiksan u programu, provera polja, poseban korisnik bez prava + systemd zaštite, lozinka u fajlu 600, posebno sanduče sajt@, TLS sa proverom sertifikata, nginx limit_req, ništa se ne čuva, bez spoljnih paketa). Sledeće: provera veze web server → mail server na 587 (STARTTLS). PAUZIRANO (26.11., korisnica: „neću sad ništa da menjam“). Želi da isti program služi VIŠE njenih sajtova, svaki šalje sa svog domena: jedan program + fajl podešavanja po sajtu (sanduče pošiljaoca, lozinka, primalac); nginx svakog sajta šalje svoju fiksnu oznaku sajta (proxy_set_header), ne veruje se Host-u od posetioca. Alternativa: mail server prima sa IP adrese web servera bez lozinke, samo za njene domene. Potvrđeno (korisnica): svaki domen ima SPF/DKIM i regularna sandučad; za sajt postoji POSEBNO sanduče po domenu, samo sa njega forma šalje na jedno regularno sanduče ISTOG domena. Predloženo: na mail serveru ograničiti to sanduče da šalje samo na svoj domen.
- WEB SERVER korisnice (26.11., pristup samo SSH/PuTTY kao itsadmin → root, nema pristup Hetzner konzoli): rezervne kopije pravi root crontab `0 3 * * 0 /home/itsadmin/backup_sites.sh` (nedeljom 3h): svaki folder iz `/var/www` kao `.tar.gz` + `/etc/nginx/sites-available` u `/home/itsadmin/backup/<datum>/`, briše starije od 120 dana. Slabosti: kopije su na ISTOM serveru, nema nginx.conf/letsencrypt/crontab/skripte, nema provere ni obaveštenja, `find` bez `-mindepth 1`. Ostali zadaci: samo sistemski (certbot, apt, logrotate...). Sledeće: provera da li kopije stvarno nastaju i mesta na disku.
- U `images/proizvodi` ima starih slika koje nijedna kartica ne koristi (npr. `20251115_*-removebg-preview.png`, `ChatGPT Image Nov 22...png`, `4cr-2100.png`...): obrisati pre slanja na server.
- Na sajtu ne pisati „ovlašćeni/zvanični partner“ proizvođača.
