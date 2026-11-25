# Brusni diskovi 150 mm: prazan ChatGPT disk (sablon-disk-150-rupe.webp) -> boja proizvođača + natpis (proizvođač, naziv, granulacija).
# Natpis je ravan (disk je ravan, snimljen odozgo), ponavlja se po disku kao na pravim diskovima; rupe ostaju providne.
# Pokretanje iz korena projekta: python3 _alati/sabloni/diskovi_slike.py
import numpy as np
from PIL import Image, ImageDraw, ImageFont

S = '_alati/sabloni/'
OUT = 'images/proizvodi/'
LB = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
LR = '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'
IBI = '/usr/share/fonts/opentype/inter/InterDisplay-BlackItalic.otf'
IBK = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
C = 627          # sredina diska
SC = 3           # crta se 3x veće pa smanjuje (glatke ivice)


def boja_diska(base, rgb):
    """Prebojava sivo-zeleni prazan disk u boju proizvođača, zadržava teksturu zrna."""
    a = np.asarray(base).astype(np.float32)
    L = 0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]
    m = a[..., 3] > 200
    k = L / L[m].mean()
    out = a.copy()
    out[..., :3] = np.clip(np.array(rgb, np.float32)[None, None, :] * k[..., None], 0, 255)
    return out


def grupa(redovi):
    """redovi: [(tekst, font, px, boja, razmak_slova)] jedan ispod drugog, centrirano. Vraća RGBA sliku (3x)."""
    slike = []
    for txt, fnt, px, col, sp in redovi:
        if isinstance(txt, list):  # više delova u istom redu različitih boja/fontova: [(tekst, font, px, boja)]
            delovi = [(t, ImageFont.truetype(ff, pp * SC), cc) for t, ff, pp, cc in txt]
            w = sum(int(ff.getlength(t)) for t, ff, _ in delovi) + 14 * SC * (len(delovi) - 1)
            h = int(max(pp for _, _, pp, _ in txt) * SC * 1.25)
            im = Image.new('RGBA', (w + 4, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 0
            for t, ff, cc in delovi:
                d.text((x, h * 0.82), t, font=ff, fill=tuple(cc) + (255,), anchor='ls'); x += int(ff.getlength(t)) + 14 * SC
        else:
            f = ImageFont.truetype(fnt, px * SC)
            w = int(sum(f.getlength(ch) for ch in txt) + sp * SC * (len(txt) - 1))
            h = int(px * SC * 1.25)
            im = Image.new('RGBA', (w + 4, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 0
            for ch in txt:
                d.text((x, h * 0.82), ch, font=f, fill=tuple(col) + (255,), anchor='ls'); x += f.getlength(ch) + sp * SC
        slike.append(im.crop(im.getbbox()))
    W = max(s.size[0] for s in slike); gap = 10 * SC
    H = sum(s.size[1] for s in slike) + gap * (len(slike) - 1)
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); y = 0
    for s in slike:
        g.alpha_composite(s, ((W - s.size[0]) // 2, y)); y += s.size[1] + gap
    return g


def stampa(elementi):
    """elementi: [(grupa_slika, x, y, ugao)] -> sloj natpisa 1254x1254"""
    big = Image.new('RGBA', (1254 * SC, 1254 * SC), (0, 0, 0, 0))
    for g, x, y, ug in elementi:
        r = g.rotate(ug, expand=True, resample=Image.BICUBIC)
        big.alpha_composite(r, (int(x * SC - r.size[0] / 2), int(y * SC - r.size[1] / 2)))
    return big.resize((1254, 1254), Image.LANCZOS)


def napravi(boja, elementi, izlaz, providnost=0.88):
    base = Image.open(S + 'sablon-disk-150-rupe.webp').convert('RGBA')
    disk = boja_diska(base, boja)
    p = np.asarray(stampa(elementi)).astype(np.float32)
    pa = p[..., 3:4] / 255 * providnost
    disk[..., :3] = disk[..., :3] * (1 - pa) + p[..., :3] * pa
    Image.fromarray(np.clip(disk, 0, 255).astype(np.uint8), 'RGBA').save(OUT + izlaz, 'WEBP', quality=92, method=6)
    print('sačuvano', OUT + izlaz)


def mirka(naziv, grit, boja, ink, izlaz):
    """Mirka: MIRKA / naziv / granulacija u grupama pod 90°, granulacije uz ivicu (kao na Galaxy P150 iz radnje)."""
    G = grupa([("MIRKA", IBI, 74, ink, 2), (naziv, LB, 54, ink, 7), (grit, LB, 84, ink, 2)])
    N = grupa([(grit, LB, 86, ink, 2)])
    F = grupa([("Made in Finland", LR, 26, ink, 0)])
    el = [(G, 395, 395, 90), (G, 860, 395, -90), (G, 395, 860, 90), (G, 860, 860, -90),
          (N, 627, 135, 0), (N, 627, 1120, 180), (N, 135, 627, 90), (N, 1120, 627, -90),
          (F, 627, 290, 0), (F, 627, 965, 180)]
    napravi(boja, el, izlaz)


def m3(naziv, sifra, grit, boja, ink, izlaz):
    """3M: redovi „3M naziv“ / šifra / granulacija, pomereni red po red (kao Trizact iz radnje), granulacija i uspravno."""
    G = grupa([([("3M", IBK, 62, [205, 25, 45]), (naziv, LB, 50, ink)], None, 0, None, 0), (sifra, LB, 30, ink, 1), (grit, LB, 66, ink, 0)])
    V = grupa([(grit, LB, 60, ink, 0)])
    el = []
    for r, y in enumerate([210, 500, 790, 1080]):
        for x in ([400, 900] if r % 2 == 0 else [150, 650, 1150]):
            el.append((G, x, y, 0))
        for x in ([150, 650, 1150] if r % 2 == 0 else [400, 900]):
            el.append((V, x, y, 90))
    napravi(boja, el, izlaz)


JOBS = [
    lambda: mirka("GALAXY", "800", [118, 158, 163], [28, 48, 50], 'mirka-galaxy-disk-p800.webp'),
    lambda: mirka("IRIDIUM", "80", [128, 128, 132], [22, 22, 24], 'mirka-iridium-disk-p80.webp'),
    lambda: m3("Cubitron™ II", "737U", "80+", [128, 72, 145], [20, 14, 24], '3m-cubitron-737u-disk-p80.webp'),
]

if __name__ == '__main__':
    for j in JOBS:
        j()
