#!/usr/bin/env python3
"""
Supreme & Pro — slike proizvoda u tri veličine (telefon, tablet, računar)
=========================================================================

Svaka slika proizvoda postoji u tri WebP verzije:
  images/proizvodi/400/   telefon   (najduža strana do 400 px)
  images/proizvodi/800/   tablet    (do 800 px)
  images/proizvodi/1200/  računar   (do 1200 px)
Slika se nikad ne povećava preko svoje prave veličine.
Pregledač sam bira verziju (srcset): na karticama kataloga skoro uvek 400, na strani proizvoda veću.

Za mejl porudžbine postoji i mala kvadratna JPG sličica (beli fon, 112 x 112 px; u mejlu se prikazuje 56 px):
  images/proizvodi/mejl/<ime>.jpg
JPG, a ne WebP, jer Outlook ne prikazuje WebP. Alat je pravi sam od verzije 1200.
images/proizvodi/mejl/bez-slike.jpg (siva ikonica limenke) ide uz artikal bez slike, da kolone u mejlu
budu poravnate; napravljena jednom, alat je ne dira.

Originali se NE čuvaju (želja korisnice 4.12.: u folderu samo slike koje sajt koristi i šabloni).
Najveća verzija je images/proizvodi/1200/<ime>.webp: ako treba ponovo raditi sliku, polazi se od nje.

U products.js slika se upisuje kao images/proizvodi/800/<ime>.webp (main.js i build.py od nje prave
ostale dve). Pločice u build.py (kategorije na naslovnoj i u meniju) koriste images/proizvodi/400/<ime>.webp.

Kada ga pokrenuti: posle svake nove ili promenjene slike proizvoda.
  Nova slika se snimi direktno u images/proizvodi/<ime>.webp (ili .png/.jpg) i tako upiše u products.js:
  alat napravi tri veličine, ispravi putanju u products.js i obriše tu ulaznu sliku.

Kako (iz glavnog foldera sajta):  python3 _alati/slike_proizvoda.py
"""
import os
import re

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
DIR = 'images/proizvodi'
SIZES = (400, 800, 1200)
QUALITY = 80
PRODUCTS = 'scripts/products.js'
BUILD = '_alati/build.py'
EXT = ('.webp', '.png', '.jpg', '.jpeg')
VEL = "|".join(map(str, SIZES))


def slug(name):
    """ime fajla bez nastavka -> bezbedno ime za adresu (mala slova, bez razmaka i posebnih znakova)"""
    s = re.sub(r'[^a-z0-9._-]+', '-', os.path.splitext(name)[0].lower())
    return re.sub(r'-{2,}', '-', s).strip('-.')


MEJL = 112          # sličica za mejl porudžbine (kvadrat, px)
MEJL_DIR = f'{DIR}/mejl'
MEJL_ZADRZI = {'bez-slike.jpg'}   # sličica za artikal bez slike (porudzbina.js)

for w in SIZES:
    os.makedirs(f'{DIR}/{w}', exist_ok=True)
os.makedirs(MEJL_DIR, exist_ok=True)

# 1) nove/promenjene slike snimljene direktno u images/proizvodi/
nove = {}
for f in sorted(os.listdir(DIR)):
    if os.path.isfile(f'{DIR}/{f}') and f.lower().endswith(EXT):
        s = slug(f)
        if s in nove:
            raise SystemExit(f'Dve nove slike sa istim imenom: {nove[s]} i {f}')
        nove[s] = f


# 2) putanje u products.js -> images/proizvodi/800/<ime>.webp, u build.py -> 400
def popravi(tekst, velicina):
    def r(m):
        put = m.group(1)
        if not os.path.basename(put) or re.match(rf'{DIR}/({VEL})/', put):
            return m.group(0)
        s = slug(os.path.basename(put))
        if s not in nove:
            print('NEMA SLIKE:', put)
            return m.group(0)
        return m.group(0).replace(put, f'{DIR}/{velicina}/{s}.webp')
    return re.sub(rf'"({DIR}/[^"]+)"', r, tekst)


prod = open(PRODUCTS, encoding='utf-8').read()
prod2 = popravi(prod, 800)
if prod2 != prod:
    open(PRODUCTS, 'w', encoding='utf-8').write(prod2)
    print('products.js: putanje ispravljene')
bld = open(BUILD, encoding='utf-8').read()
bld2 = popravi(bld, 400)
if bld2 != bld:
    open(BUILD, 'w', encoding='utf-8').write(bld2)
    print('build.py: putanje ispravljene')

koriste = set(re.findall(rf'{DIR}/(?:{VEL})/([^"/]+)\.webp', prod2 + bld2))

# 3) tri veličine od nove slike, pa se ulazna slika briše
napravljeno = 0
for s, f in sorted(nove.items()):
    if s not in koriste:
        print('nova slika koju nijedna kartica ne koristi (ostavljena):', f)
        continue
    im = Image.open(f'{DIR}/{f}')
    im.load()
    im = im.convert('RGBA') if (im.mode in ('RGBA', 'LA', 'P') or 'transparency' in im.info) else im.convert('RGB')
    for w in SIZES:
        k = min(1.0, w / max(im.size))
        m = im.resize((max(1, round(im.size[0] * k)), max(1, round(im.size[1] * k))), Image.LANCZOS) if k < 1 else im
        m.save(f'{DIR}/{w}/{s}.webp', 'WEBP', quality=QUALITY, alpha_quality=90, method=6)
    os.remove(f'{DIR}/{f}')
    napravljeno += 1
    print('napravljeno:', s)

# 4) provera: svaka slika koju sajt koristi postoji u sve tri veličine
for s in sorted(koriste):
    for w in SIZES:
        if not os.path.exists(f'{DIR}/{w}/{s}.webp'):
            print('NEDOSTAJE:', f'{DIR}/{w}/{s}.webp')

# 4b) mala JPG sličica za mejl porudžbine (nova ili kad je slika menjana posle nje)
mejl_novih = 0
for s in sorted(koriste):
    izvor = f'{DIR}/1200/{s}.webp'
    cilj = f'{MEJL_DIR}/{s}.jpg'
    if not os.path.exists(izvor):
        continue
    if os.path.exists(cilj) and os.path.getmtime(cilj) >= os.path.getmtime(izvor):
        continue
    im = Image.open(izvor).convert('RGBA')
    unutra = MEJL - 8
    k = min(unutra / im.size[0], unutra / im.size[1])
    im = im.resize((max(1, round(im.size[0] * k)), max(1, round(im.size[1] * k))), Image.LANCZOS)
    fon = Image.new('RGB', (MEJL, MEJL), (255, 255, 255))
    fon.paste(im, ((MEJL - im.size[0]) // 2, (MEJL - im.size[1]) // 2), im)
    fon.save(cilj, 'JPEG', quality=85, optimize=True)
    mejl_novih += 1
if mejl_novih:
    print('sličica za mejl napravljeno:', mejl_novih)

# 5) veličine koje više niko ne koristi
obrisano = 0
for w in SIZES:
    for f in os.listdir(f'{DIR}/{w}'):
        if f[:-5] not in koriste:
            os.remove(f'{DIR}/{w}/{f}')
            obrisano += 1
for f in os.listdir(MEJL_DIR):
    if f[:-4] not in koriste and f not in MEJL_ZADRZI:
        os.remove(f'{MEJL_DIR}/{f}')
        obrisano += 1

print(f'slika u upotrebi: {len(koriste)} | napravljeno novih: {napravljeno} | obrisano starih veličina: {obrisano}')
