# Fidea Nitro razređivač 1 L: prazna ChatGPT limenka (sablon-fidea-1l.webp: bela limenka, crveni čep, crveno-plavi talas
# i FIDEA logo; na logu ispravljeno „dal 1965“ -> „dal 1945“ kao na zvaničnoj slici, u gitu: images/proizvodi/fidea-razredjivac-veliki.png) + natpis kao na staroj slici:
# pečat, „universale“, „DILUENTE NITRO 700“ (bela slova sa plavim obrisom i senkom na svetloljubičastim trakama),
# „linea carrozzeria“ i okvir „diluant cellulosique 700 / nitro thinner 700“.
# Pokretanje iz korena projekta: python3 _alati/sabloni/fidea_slike.py
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

S = '_alati/sabloni/'
OUT = 'images/proizvodi/'
sys.path.insert(0, S)
from sablon_tekst import cylinder
from farecla_slike import Sloj, SC, N

B = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
R = '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'
BLK = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
NAVY = (32, 46, 122)
LAV = (198, 202, 236)
# limenka: sredina 627, poluprečnik 216; gornji obod ravan (y 145), dno savijeno 52 px (y 1217)
CYL = {"cx": 627, "r": 216, "b": [[145, 0], [1217, 52]]}


def rec3d(s, t, px, cx, cy, sx=0.8):
    """bela slova sa plavim obrisom i plavom senkom dole levo (kao „DILUENTE NITRO 700“)"""
    f = ImageFont.truetype(BLK, int(px * SC))
    W = int(f.getlength(t)) + 80 * SC
    H = int(px * SC * 1.6)
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    o = 40 * SC, int(px * SC * 0.8)
    for k in range(1, 8):                                          # senka (izvlačenje) dole levo
        d.text((o[0] - k * SC, o[1] + k * SC), t, font=f, fill=NAVY + (255,), anchor='lm', stroke_width=int(3 * SC), stroke_fill=NAVY + (255,))
    d.text(o, t, font=f, fill=(255, 255, 255, 255), anchor='lm', stroke_width=int(3 * SC), stroke_fill=NAVY + (255,))
    im = im.crop(im.getbbox())
    im = im.resize((int(im.size[0] * sx), im.size[1]), Image.LANCZOS)
    s.im.alpha_composite(im, (int(cx * SC - im.size[0] / 2), int(cy * SC - im.size[1] / 2)))


def pecat(s, cx, cy, r):
    """crveni pečat (vosak) gore levo"""
    for i in range(16):
        a = i / 16 * 2 * np.pi
        s.circle(cx + np.cos(a) * r * 0.86, cy + np.sin(a) * r * 0.86, r * 0.24, fill=(214, 40, 52))
    s.circle(cx, cy, r * 0.9, fill=(214, 40, 52))
    s.circle(cx, cy, r * 0.62, outline=(170, 22, 34), width=2)
    s.circle(cx + r * 0.95, cy - r * 0.55, r * 0.14, fill=(214, 40, 52))


def nitro700():
    s = Sloj()
    t = Sloj()                                                     # natpis koji se posle zakrene (raste udesno)
    t.poly([(300, 388), (960, 388), (960, 462), (300, 462)], LAV)
    t.poly([(300, 478), (960, 478), (960, 552), (300, 552)], LAV)
    t.text("universale", B, 64, NAVY, 650, 338, sx=0.95)
    rec3d(t, "DILUENTE", 96, 628, 425)
    rec3d(t, "NITRO 700", 96, 632, 516)
    t.text("linea carrozzeria", R, 22, (50, 52, 70), 452, 584, left=True)
    s.im.alpha_composite(t.im.rotate(6, center=(627 * SC, 450 * SC), resample=Image.BICUBIC))
    pecat(s, 468, 322, 34)
    k = Sloj()                                                     # okvir sa prevodom dole desno
    k.d.rectangle([692 * SC, 1076 * SC, 842 * SC, 1126 * SC], outline=NAVY, width=int(2 * SC))
    k.rect(692, 1121, 842, 1127, NAVY)
    k.text("diluant cellulosique 700", B, 13, NAVY, 700, 1090, left=True, sx=0.92)
    k.text("nitro thinner 700", B, 13, NAVY, 700, 1108, left=True, sx=0.92)
    s.im.alpha_composite(k.im.rotate(6, center=(768 * SC, 1103 * SC), resample=Image.BICUBIC))
    return s


def senka(base):
    a = np.asarray(base).astype(np.float32)
    L = (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2])[250:450].mean(0)
    return np.clip(L / np.percentile(L[430:830], 95), 0.72, 1.0)


def napravi(sloj, izlaz):
    base = Image.open(S + 'sablon-fidea-1l.webp').convert('RGBA')
    la = np.asarray(cylinder(sloj.gotov(), CYL)).astype(np.float32)
    la[..., :3] *= senka(base)[None, :, None]
    a = np.asarray(base).astype(np.float32)
    ys = np.arange(N)[:, None]
    la[..., 3] *= (a[..., 3] / 255.0) * ((ys > 152) & (ys < 1180))     # samo na telu limenke
    out = base.copy()
    out.alpha_composite(Image.fromarray(np.clip(la, 0, 255).astype(np.uint8), 'RGBA'))
    out.save(OUT + izlaz, 'WEBP', quality=92, method=6)
    print('sačuvano', OUT + izlaz)


def veliki():
    """pravougaona limenka 5 L / 25 L (ravno lice, bez savijanja), raspored kao zvanična slika fidea-razredjivac-veliki.png"""
    s = Sloj()
    t = Sloj()
    t.poly([(150, 196), (1100, 196), (1100, 300), (150, 300)], LAV)
    t.poly([(150, 314), (1100, 314), (1100, 418), (150, 418)], LAV)
    t.text("universale", B, 92, NAVY, 718, 146, sx=0.95)
    rec3d(t, "DILUENTE", 132, 627, 250)
    rec3d(t, "NITRO 700", 132, 632, 368)
    t.text("linea carrozzeria", R, 30, (50, 52, 70), 300, 452, left=True)
    s.im.alpha_composite(t.im.rotate(6, center=(627 * SC, 300 * SC), resample=Image.BICUBIC))
    pecat(s, 452, 132, 50)
    k = Sloj()
    k.d.rectangle([780 * SC, 1050 * SC, 1000 * SC, 1122 * SC], outline=NAVY, width=int(3 * SC))
    k.rect(780, 1115, 1000, 1123, NAVY)
    k.text("diluant cellulosique 700", B, 19, NAVY, 792, 1070, left=True, sx=0.92)
    k.text("nitro thinner 700", B, 19, NAVY, 792, 1097, left=True, sx=0.92)
    s.im.alpha_composite(k.im.rotate(6, center=(890 * SC, 1086 * SC), resample=Image.BICUBIC))
    return s


def napravi_ravno(sloj, izlaz):
    base = Image.open(S + 'sablon-fidea-veliki.webp').convert('RGBA')
    la = np.asarray(sloj.gotov()).astype(np.float32)
    a = np.asarray(base).astype(np.float32)
    ys = np.arange(N)[:, None]
    la[..., 3] *= (a[..., 3] / 255.0) * ((ys > 66) & (ys < 1180))
    out = base.copy()
    out.alpha_composite(Image.fromarray(np.clip(la, 0, 255).astype(np.uint8), 'RGBA'))
    out.save(OUT + izlaz, 'WEBP', quality=92, method=6)
    print('sačuvano', OUT + izlaz)


if __name__ == '__main__':
    napravi(nitro700(), 'fidea-nitro-700-1l.webp')
    napravi_ravno(veliki(), 'fidea-nitro-700-5l.webp')
