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

Originali se čuvaju u _alati/slike-proizvoda-originali/ (ne idu na server).

U products.js slika se upisuje kao images/proizvodi/800/<ime>.webp (main.js i build.py od nje prave
ostale dve). Pločice u build.py (kategorije na naslovnoj i u meniju) koriste images/proizvodi/400/<ime>.webp.

Kada ga pokrenuti: posle svake nove ili promenjene slike proizvoda.
  Nova slika se može snimiti direktno u images/proizvodi/<ime>.webp i tako upisati u products.js:
  alat je premesti u originale, napravi tri veličine i ispravi putanju u products.js.

Kako (iz glavnog foldera sajta):  python3 _alati/slike_proizvoda.py
"""
import os
import re
import shutil
import sys

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
DIR = 'images/proizvodi'
ORIG = '_alati/slike-proizvoda-originali'
SIZES = (400, 800, 1200)
QUALITY = 80
PRODUCTS = 'scripts/products.js'
BUILD = '_alati/build.py'
EXT = ('.webp', '.png', '.jpg', '.jpeg')


def slug(name):
    """ime fajla bez nastavka -> bezbedno ime za adresu (mala slova, bez razmaka i posebnih znakova)"""
    s = re.sub(r'[^a-z0-9._-]+', '-', os.path.splitext(name)[0].lower())
    return re.sub(r'-{2,}', '-', s).strip('-.')


os.makedirs(ORIG, exist_ok=True)
for w in SIZES:
    os.makedirs(f'{DIR}/{w}', exist_ok=True)

# 1) nove/promenjene slike snimljene direktno u images/proizvodi/ -> originali
promenjene = set()
for f in sorted(os.listdir(DIR)):
    src = f'{DIR}/{f}'
    if os.path.isfile(src) and f.lower().endswith(EXT):
        s = slug(f)
        for g in os.listdir(ORIG):                       # stari original istog imena (drugi nastavak) se uklanja
            if slug(g) == s and g != f:
                os.remove(f'{ORIG}/{g}')
        shutil.move(src, f'{ORIG}/{f}')
        promenjene.add(s)
        print('original:', f)

originali = {}
for g in os.listdir(ORIG):
    s = slug(g)
    if s in originali:
        sys.exit(f'Dva originala sa istim imenom: {originali[s]} i {g}')
    originali[s] = g


# 2) putanje u products.js -> images/proizvodi/800/<ime>.webp, u build.py -> 400
def popravi(tekst, velicina):
    def r(m):
        put = m.group(1)
        if not os.path.basename(put):
            return m.group(0)
        if re.match(rf'{DIR}/({"|".join(map(str, SIZES))})/', put):
            return m.group(0)
        s = slug(os.path.basename(put))
        if s not in originali:
            print('NEMA ORIGINALA:', put)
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

koriste = set(re.findall(rf'{DIR}/(?:{"|".join(map(str, SIZES))})/([^"/]+)\.webp', prod2 + bld2))

# 3) tri veličine (samo nove, promenjene ili kad original noviji)
napravljeno = 0
for s in sorted(koriste):
    if s not in originali:
        print('NEMA ORIGINALA ZA:', s)
        continue
    org = f'{ORIG}/{originali[s]}'
    izlazi = [f'{DIR}/{w}/{s}.webp' for w in SIZES]
    if s not in promenjene and all(os.path.exists(i) and os.path.getmtime(i) >= os.path.getmtime(org) for i in izlazi):
        continue
    im = Image.open(org)
    im = im.convert('RGBA') if (im.mode in ('RGBA', 'LA', 'P') or 'transparency' in im.info) else im.convert('RGB')
    for w, izlaz in zip(SIZES, izlazi):
        k = min(1.0, w / max(im.size))
        m = im.resize((max(1, round(im.size[0] * k)), max(1, round(im.size[1] * k))), Image.LANCZOS) if k < 1 else im
        m.save(izlaz, 'WEBP', quality=QUALITY, alpha_quality=90, method=6)
    napravljeno += 1

# 4) veličine koje više niko ne koristi
obrisano = 0
for w in SIZES:
    for f in os.listdir(f'{DIR}/{w}'):
        if f[:-5] not in koriste:
            os.remove(f'{DIR}/{w}/{f}')
            obrisano += 1

nekoriscene = sorted(g for s, g in originali.items() if s not in koriste)
print(f'slika u upotrebi: {len(koriste)} | napravljeno novih: {napravljeno} | obrisano starih veličina: {obrisano}')
if nekoriscene:
    print('originali koje nijedna kartica ne koristi:', ', '.join(nekoriscene))
