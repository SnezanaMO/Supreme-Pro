#!/usr/bin/env python3
"""
Supreme & Pro — tri veličine glavnih fotografija sajta (telefon, tablet, računar)
==================================================================================

Za svaku glavnu fotografiju sajta (naslovna, O nama, Kontakt...) pravi tri verzije
u WebP formatu (mnogo lakši od PNG/JPG) u folderu images/opt/:

  telefon  - do 640 px širine
  tablet   - do 1024 px širine
  računar  - do 1600 px širine
  (fotografija se nikad ne povećava preko svoje prave veličine)

Na stranama sajta svaka takva fotografija je u <picture> elementu, pa pregledač
na telefonu učita verziju za telefon, na tabletu za tablet, a na računaru za računar.
Original ostaje kao rezerva za stare pregledače.

Slike proizvoda (images/proizvodi/) ovaj alat NE dira.

Kada ga pokrenuti:
  kad zamenite neku glavnu fotografiju sajta novom.

Kako ga pokrenuti (iz glavnog foldera sajta):
  python alati/slike.py

Potrebno: Python 3 i biblioteka Pillow  (instalacija: pip install pillow)
"""
import html
import os
import re
import sys

try:
    from PIL import Image
except ImportError:
    sys.exit("Nedostaje biblioteka Pillow. Instalirajte je komandom:  pip install pillow")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = "images/opt"
PAGES = ["index.html", "proizvodi.html", "proizvod.html", "boja-po-uzorku.html", "o-nama.html", "kontakt.html"]
SKIP = {"images/Supreme&Pro-logo.png", "images/Supreme&pro.png", "images/og-image.png"}  # logo i slika za deljenje linka
TIERS = (640, 1024, 1600)  # telefon, tablet, računar
QUALITY = 80


def site_photos():
    """Glavne fotografije sa strana sajta (bez slika proizvoda, loga i već umanjenih verzija)."""
    refs = set()
    for page in PAGES:
        path = os.path.join(ROOT, page)
        if os.path.exists(path):
            text = open(path, encoding="utf-8").read()
            refs.update(html.unescape(m) for m in re.findall(r'src="(images/[^"]+)"', text))
    return sorted(
        r for r in refs
        if r not in SKIP and not r.startswith("images/proizvodi/") and not r.startswith(OUT_DIR + "/")
    )


def widths_for(real_width):
    """Širine za telefon, tablet i računar."""
    desk = min(TIERS[2], real_width)
    tab = min(TIERS[1], int(desk * 0.75))
    mob = min(TIERS[0], int(desk * 0.5))
    return mob, tab, desk


def out_base(path):
    stem = re.sub(r"[^a-z0-9]+", "-", os.path.splitext(os.path.basename(path))[0].lower()).strip("-")
    return f"{OUT_DIR}/{stem}"


def main():
    os.makedirs(os.path.join(ROOT, OUT_DIR), exist_ok=True)
    made = 0
    for path in site_photos():
        src = os.path.join(ROOT, path)
        if not os.path.exists(src):
            print("Ne postoji:", path)
            continue
        with Image.open(src) as im:
            im.load()
            source = im.convert("RGB")
            widths = widths_for(source.size[0])
            for w in widths:
                dst = os.path.join(ROOT, f"{out_base(path)}-{w}.webp")
                if os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(src):
                    continue
                h = max(1, round(source.size[1] * w / source.size[0]))
                source.resize((w, h), Image.LANCZOS).save(dst, "WEBP", quality=QUALITY, method=6)
                made += 1
        print(f"{path}: telefon {widths[0]} px, tablet {widths[1]} px, računar {widths[2]} px")
    print(f"Napravljeno novih verzija: {made}")


if __name__ == "__main__":
    main()
