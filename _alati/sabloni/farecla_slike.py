# Farécla flaše (G3 Premium, G3 Extra Plus, G3 Wax, G360): prazna ChatGPT flaša sa logom (sablon-farecla-boca.webp)
# + nalepnica i tekst kao na pravim flašama (stare slike i zvanični podaci, šifre provereni na internetu).
# Pokretanje iz korena projekta: python3 _alati/sabloni/farecla_slike.py
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

S = '_alati/sabloni/'
OUT = 'images/proizvodi/'
sys.path.insert(0, S)
from sablon_tekst import cylinder

B = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
R = '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'
BLK = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
SC = 3                      # crta se 3x veće pa smanjuje
N = 1254
X = 627                     # sredina flaše i nalepnice
# telo flaše: sredina 627.5, poluprečnik ~189; savijenost izmerena na rebru ispod ramena (y 452: 20 px)
# i na donjem rebru (y 1149: 68 px)
CYL = {"cx": 627.5, "r": 189, "b": [[452, 20], [1149, 68]]}
YEL = (250, 205, 0)
WHITE = (250, 250, 250)


class Sloj:
    def __init__(self):
        self.im = Image.new('RGBA', (N * SC, N * SC), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.im)

    def rect(self, x0, y0, x1, y1, fill, r=0):
        self.d.rounded_rectangle([x0 * SC, y0 * SC, x1 * SC, y1 * SC], r * SC, fill=fill)

    def grad(self, x0, y0, x1, y1, c_mid, c_edge):
        """vodoravna traka: u sredini svetlija boja, ka krajevima tamnija"""
        w, h = int((x1 - x0) * SC), int((y1 - y0) * SC)
        t = np.abs(np.linspace(-1, 1, w))[None, :, None]
        col = np.array(c_mid)[None, None, :] * (1 - t) + np.array(c_edge)[None, None, :] * t
        arr = np.broadcast_to(col, (h, w, 3)).astype(np.uint8)
        self.im.alpha_composite(Image.fromarray(np.dstack([arr, np.full((h, w), 255, np.uint8)]), 'RGBA'), (int(x0 * SC), int(y0 * SC)))

    def text(self, t, font, px, color, cx, cy, maxw=None, sx=1.0, left=False):
        f = ImageFont.truetype(font, int(px * SC))
        tmp = Image.new('RGBA', (int(f.getlength(t)) + 40 * SC, int(px * SC * 2)), (0, 0, 0, 0))
        ImageDraw.Draw(tmp).text((10 * SC, px * SC), t, font=f, fill=tuple(color) + (255,), anchor='lm')
        tmp = tmp.crop(tmp.getbbox())
        w = tmp.size[0] * sx
        if maxw and w > maxw * SC:
            sx *= maxw * SC / w
        tmp = tmp.resize((max(1, int(tmp.size[0] * sx)), tmp.size[1]), Image.LANCZOS)
        x = cx * SC if left else cx * SC - tmp.size[0] / 2
        self.im.alpha_composite(tmp, (int(x), int(cy * SC - tmp.size[1] / 2)))

    def circle(self, cx, cy, r, fill=None, outline=None, width=0):
        self.d.ellipse([(cx - r) * SC, (cy - r) * SC, (cx + r) * SC, (cy + r) * SC], fill=fill, outline=outline, width=int(width * SC))

    def poly(self, pts, fill):
        self.d.polygon([(x * SC, y * SC) for x, y in pts], fill=fill)

    def gotov(self):
        return self.im.resize((N, N), Image.LANCZOS)


def faze(s, aktivne, plus, boja_trake):
    """traka oko flaše sa oznakama faza 1 / 2 / 3 (aktivne žute, ostale sive), ispod crna traka za pakovanje"""
    s.grad(420, 900, 835, 1012, boja_trake[0], boja_trake[1])
    s.rect(420, 1012, 835, 1100, (14, 14, 14))
    s.rect(420, 1010, 835, 1013, (60, 60, 60))
    nazivi = [("Stage 1:", "CUT"), ("Stage 2:", "FINISH"), ("Stage 3:", "PROTECT")]
    for i, cx in enumerate((562, 630, 698)):
        on = (i + 1) in aktivne
        s.rect(cx - 28, 921, cx + 28, 991, (18, 16, 16), r=7)
        s.d.rounded_rectangle([(cx - 28) * SC, 921 * SC, (cx + 28) * SC, 991 * SC], 7 * SC,
                              outline=(95, 85, 70) if on else (70, 70, 70), width=2 * SC)
        s.text(str(i + 1), BLK, 38, YEL if on else (88, 88, 88), cx, 945)
        s.text(nazivi[i][0], R, 9, (225, 225, 225) if on else (110, 110, 110), cx, 970)
        s.text(nazivi[i][1], B, 10, (250, 215, 60) if on else (110, 110, 110), cx, 982)
    if plus:
        s.circle(596, 956, 9, fill=YEL)
        s.text("+", B, 17, (20, 20, 20), 596, 955)


def pakovanje(s, kol, sifra, y=1052, boja=WHITE):
    f1, f2 = ImageFont.truetype(R, 22), ImageFont.truetype(B, 22)
    w = f1.getlength(kol + " ") + f2.getlength(sifra)
    x0 = X - w / 2
    s.text(kol, R, 22, boja, x0, y, left=True)
    s.text(sifra, B, 22, boja, x0 + f1.getlength(kol + " "), y, left=True)


def g3_premium(kol, sifra):
    s = Sloj()
    s.text("G3", BLK, 64, WHITE, X, 702, sx=0.95)
    s.text("PREMIUM", B, 36, WHITE, X, 754, maxw=222)
    s.rect(511, 784, 743, 872, (196, 32, 36), r=4)
    s.text("ABRASIVE", R, 24, (255, 222, 222), X, 803, sx=0.95)
    s.text("COMPOUND", B, 25, WHITE, X, 830, sx=0.95)
    s.text("For cutting, finishing or both", R, 13, WHITE, X, 856, maxw=220)
    faze(s, (1, 2), True, ((150, 22, 26), (60, 8, 10)))
    pakovanje(s, kol, sifra)
    return s


def g3_extra_plus(kol, sifra):
    s = Sloj()
    s.text("G3", BLK, 62, WHITE, X, 696, sx=0.95)
    s.text("EXTRA", B, 34, WHITE, X, 745, maxw=222)
    s.text("PLUS", B, 34, WHITE, X, 784, maxw=222)
    s.rect(511, 810, 743, 874, (28, 84, 52), r=4)
    s.text("ABRASIVE", B, 22, WHITE, X, 829, sx=0.95)
    s.text("COMPOUND", B, 22, WHITE, X, 855, sx=0.95)
    faze(s, (1,), False, ((34, 92, 56), (12, 40, 24)))
    pakovanje(s, kol, sifra)
    return s


def g3_wax(kol, sifra):
    s = Sloj()
    s.text("G3", BLK, 64, WHITE, X, 702, sx=0.95)
    s.text("WAX", B, 40, WHITE, X, 756, maxw=222)
    s.rect(511, 786, 743, 872, (112, 46, 150), r=4)
    s.text("PREMIUM LIQUID", R, 22, (240, 225, 250), X, 805, maxw=210)
    s.text("PROTECTION", B, 24, WHITE, X, 831, maxw=210)
    s.text("For fully cured paint", R, 13, WHITE, X, 856, maxw=210)
    faze(s, (3,), False, ((104, 42, 142), (44, 16, 64)))
    pakovanje(s, kol, sifra)
    return s


def g360(kol, sifra):
    s = Sloj()
    s.text("G360", BLK, 60, YEL, X, 702, sx=0.95)
    s.text("SUPER FAST", B, 28, YEL, X, 750, maxw=220)
    s.text("COMPOUND.", B, 28, YEL, X, 782, maxw=220)
    for i, t in enumerate(["No P3000 discs required", "Super fast cutting action", "Transparent in use", "Easy glide technology"]):
        y = 816 + i * 19
        s.circle(530, y, 2.2, fill=WHITE)
        s.text(t, R, 13, WHITE, 538, y, left=True)
    # znak „brzo napred“ u žutom krugu
    s.circle(X, 948, 38, outline=YEL, width=3)
    s.circle(X, 948, 30, outline=YEL, width=2)
    s.circle(X, 948, 23, fill=YEL)
    s.poly([(612, 936), (626, 948), (612, 960)], (20, 20, 20))
    s.poly([(627, 936), (641, 948), (627, 960)], (20, 20, 20))
    s.rect(512, 1012, 742, 1013, (110, 95, 20))
    pakovanje(s, kol, sifra, y=1048, boja=YEL)
    return s


def cep(base, boja):
    """žuti čep -> crveni (G360) ili crni (G3 Wax), odsjaji ostaju"""
    a = np.asarray(base).astype(np.float32)
    al = a[..., 3]
    H = a.shape[0]
    mask = np.zeros(al.shape, bool)
    for y in range(H):
        xs = np.where(al[y] > 128)[0]
        if len(xs) and (xs.max() - xs.min()) / 2 < 80 and y < 330:   # samo uski deo na vrhu (čep)
            mask[y, xs.min():xs.max() + 1] = True
    L = 0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]
    k = L / np.median(L[mask])
    if boja == 'crna':
        rgb = np.clip(np.stack([26 * k, 26 * k, 28 * k], -1) + np.clip(L - 215, 0, None)[..., None] * 2.2, 0, 255)
    else:
        rgb = np.clip(np.array(boja, np.float32)[None, None, :] * k[..., None], 0, 255)
    a[..., :3][mask] = rgb[mask]
    return Image.fromarray(a.astype(np.uint8), 'RGBA')


def senka(base):
    """osvetljenje flaše po kolonama (žuti deo ispod ramena), da nalepnica prati valjak"""
    a = np.asarray(base).astype(np.float32)
    L = (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2])[470:500].mean(0)
    xs = np.arange(N)
    tel = (xs > 440) & (xs < 815)
    lo, hi = np.percentile(L[tel], 5), np.percentile(L[tel], 95)
    f = np.clip((L - lo) / max(1, hi - lo), 0, 1)
    f = 0.72 + 0.28 * f
    f[~tel] = 0.72
    return f


def napravi(sloj, izlaz, boja_cepa=None):
    base = Image.open(S + 'sablon-farecla-boca.webp').convert('RGBA')
    if boja_cepa:
        base = cep(base, boja_cepa)
    layer = cylinder(sloj.gotov(), CYL)
    la = np.asarray(layer).astype(np.float32)
    la[..., :3] *= senka(base)[None, :, None]
    la[..., 3] *= (np.asarray(base)[..., 3] / 255.0)             # ništa van flaše
    out = base.copy()
    out.alpha_composite(Image.fromarray(np.clip(la, 0, 255).astype(np.uint8), 'RGBA'))
    out.save(OUT + izlaz, 'WEBP', quality=92, method=6)
    print('sačuvano', OUT + izlaz)


JOBS = [
    (lambda: g3_premium("1kg", "G3P101"), 'farecla-g3-premium-1kg.webp', None),
    (lambda: g3_premium("500g", "G3P506"), 'farecla-g3-premium-500g.webp', None),
    (lambda: g3_extra_plus("1 kg", "G3E124"), 'farecla-g3-extra-plus-1kg.webp', None),
    (lambda: g3_wax("1 ltr", "G3W106"), 'farecla-g3-wax-1l.webp', 'crna'),
    (lambda: g360("1kg", "SFC101"), 'farecla-g360-1kg.webp', (205, 28, 34)),
    (lambda: g360("500g", "SFC501"), 'farecla-g360-500g.webp', (205, 28, 34)),
]

if __name__ == '__main__':
    for f, izlaz, c in JOBS:
        napravi(f(), izlaz, c)
