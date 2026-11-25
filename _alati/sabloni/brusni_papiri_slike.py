# Brusni papiri iz praznih ChatGPT šablona (ravni, snimljeni odozgo; tekst ravan):
#  - 3M Cubitron II 737U raspa traka (sablon-raspa-3m.webp, cik-cak rupe), natpisi kao na fotografiji radnja-56.jpg
#  - Mirka Iridium papir za raspu (sablon-raspa-rupe-redovi.webp, prebojen u Iridium sivu), natpisi kao na Mirka diskovima
#  - Mirka WPF Pro vodobrusni list (sablon-list-vodobrusni.webp, plav): raspored sa fotografije radnja-57.jpg;
#    buldog, WARNING i MIRKA logo su ISEČENI sa te fotografije (crno mastilo -> maska)
#  - 3M 734 Wetordry Tri-M-ite vodobrusni list: isti list prebojen u bež, natpisi kao na fotografiji radnja-59.jpg (desno)
# Rupe u šablonima su providne; natpis se ne crta preko rupa.
# Pokretanje iz korena projekta: python3 _alati/sabloni/brusni_papiri_slike.py
import numpy as np
from PIL import Image, ImageDraw, ImageFont

S = '_alati/sabloni/'
OUT = 'images/proizvodi/'
F = '_alati/fotografije/'
LB = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
LR = '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'
IBK = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
IBI = '/usr/share/fonts/opentype/inter/InterDisplay-BlackItalic.otf'
FSB = '/usr/share/fonts/truetype/google-fonts/ofl/firasans/FiraSans-SemiBold.ttf'
SC = 3


def prebojaj(a, rgb):
    """Nova boja, ista tekstura (svetlina u odnosu na prosek)."""
    L = 0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]
    m = a[..., 3] > 200
    k = L / L[m].mean()
    out = a.copy()
    out[..., :3] = np.clip(np.array(rgb, np.float32)[None, None, :] * k[..., None], 0, 255)
    return out


def tekst(txt, font, px, sx=1.0, outline=0):
    """Tekst kao bela maska (RGBA, 3x), opciono sužen (sx) ili samo obris (outline = debljina)."""
    f = ImageFont.truetype(font, px * SC)
    w = int(f.getlength(txt)) + 8 * SC + 2 * outline * SC
    h = int(px * SC * 1.4)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if outline:
        d.text((outline * SC + 2, h * 0.8), txt, font=f, fill=(0, 0, 0, 0), anchor='ls', stroke_width=outline * SC, stroke_fill=(255, 255, 255, 255))
    else:
        d.text((2, h * 0.8), txt, font=f, fill=(255, 255, 255, 255), anchor='ls')
    im = im.crop(im.getbbox())
    if sx != 1.0:
        im = im.resize((max(1, int(im.size[0] * sx)), im.size[1]), Image.LANCZOS)
    return im


def pecat(foto, box, skala):
    """Isecak sa fotografije -> bela maska mastila (tamno na papiru), smanjen na skalu, 3x."""
    c = np.asarray(Image.open(foto).convert('RGB').crop(box)).astype(np.float32)
    L = 0.299 * c[..., 0] + 0.587 * c[..., 1] + 0.114 * c[..., 2]
    lp, li = np.percentile(L, 85), np.percentile(L, 1)
    m = np.clip((lp - L) / max(1, lp - li) * 1.3 - 0.12, 0, 1)
    im = Image.new('RGBA', (c.shape[1], c.shape[0]), (255, 255, 255, 0))
    im.putalpha(Image.fromarray((m * 255).astype(np.uint8)))
    w, h = int(c.shape[1] * skala * SC), int(c.shape[0] * skala * SC)
    return im.resize((w, h), Image.LANCZOS)


class Sloj:
    def __init__(self, size):
        self.big = Image.new('RGBA', (size[0] * SC, size[1] * SC), (0, 0, 0, 0))

    def stavi(self, im, x, y, ugao=0, alfa=1.0):
        r = im.rotate(ugao, expand=True, resample=Image.BICUBIC) if ugao else im
        if alfa != 1.0:
            a = np.asarray(r).copy(); a[..., 3] = (a[..., 3] * alfa).astype(np.uint8); r = Image.fromarray(a, 'RGBA')
        self.big.alpha_composite(r, (int(x * SC - r.size[0] / 2), int(y * SC - r.size[1] / 2)))

    def linija(self, x0, y0, x1, y1, deb=2, alfa=1.0):
        ImageDraw.Draw(self.big).line((x0 * SC, y0 * SC, x1 * SC, y1 * SC), fill=(255, 255, 255, int(255 * alfa)), width=int(deb * SC))

    def krug(self, x, y, r, deb=2, alfa=1.0):
        ImageDraw.Draw(self.big).ellipse(((x - r) * SC, (y - r) * SC, (x + r) * SC, (y + r) * SC), outline=(255, 255, 255, int(255 * alfa)), width=int(deb * SC))

    def okvir(self, x0, y0, x1, y1, rr, deb=2, alfa=1.0):
        ImageDraw.Draw(self.big).rounded_rectangle((x0 * SC, y0 * SC, x1 * SC, y1 * SC), rr * SC, outline=(255, 255, 255, int(255 * alfa)), width=int(deb * SC))

    def maska(self):
        return np.asarray(self.big.resize((self.big.size[0] // SC, self.big.size[1] // SC), Image.LANCZOS)).astype(np.float32)[..., 3] / 255


def sacuvaj(a, sloj, ink, jacina, izlaz):
    m = sloj.maska()[..., None] * jacina * (a[..., 3:4] / 255)
    a[..., :3] = a[..., :3] * (1 - m) + np.array(ink, np.float32) * m
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGBA').save(OUT + izlaz, 'WEBP', quality=92, method=6)
    print('sačuvano', OUT + izlaz)


def raspa_3m(grit, izlaz):
    """Traka x 503–750, y 14–1238; 6 polja razdvojenih linijama; u polju: veliki „150+“ (uspravno, čita se odozdo),
    uspravna linija, „3M“ (obris) i „737U“, sitni krugovi u uglovima — kao na pravoj traci (radnja-56.jpg)."""
    a = np.asarray(Image.open(S + 'sablon-raspa-3m.webp').convert('RGBA')).astype(np.float32)
    sl = Sloj((1254, 1254))
    x0, w, y0, h, n = 503, 247, 14, 1224, 6
    b = h / n
    G = tekst(grit, LB, 103, sx=0.65)
    M3 = tekst("3M", IBK, 58, sx=0.78, outline=2)
    K = tekst("737U", LR, 34, sx=0.85)
    for k in range(n):
        cy = y0 + b * k + b / 2
        if k:
            sl.linija(x0 + 6, y0 + b * k, x0 + w - 6, y0 + b * k, 2, 0.7)
        sl.stavi(G, x0 + 0.31 * w, cy, 90, 1.0)
        sl.linija(x0 + 0.56 * w, cy - 0.40 * b, x0 + 0.56 * w, cy + 0.40 * b, 2, 0.7)
        sl.stavi(M3, x0 + 0.77 * w, cy - 0.20 * b, 90, 0.8)
        sl.stavi(K, x0 + 0.73 * w, cy + 0.26 * b, 90, 0.8)
        for xx in (0.10, 0.92):
            for yy in (-0.36, 0.36):
                sl.krug(x0 + xx * w, cy + yy * b, 9, 2, 0.6)
    sacuvaj(a, sl, [70, 74, 70], 0.78, izlaz)


def raspa_mirka(naziv, grit, boja, izlaz):
    """Traka x 489–764, y 17–1236; prebojena; grupe MIRKA / naziv / granulacija uspravno, naizmenično (kao Mirka diskovi)."""
    a = prebojaj(np.asarray(Image.open(S + 'sablon-raspa-rupe-redovi.webp').convert('RGBA')).astype(np.float32), boja)
    sl = Sloj((1254, 1254))
    x0, w, y0, h = 489, 275, 17, 1219
    redovi = [tekst("MIRKA", IBI, 50), tekst(naziv, LB, 36), tekst(grit, LB, 56)]
    gap = 6 * SC
    W = max(r.size[0] for r in redovi); H = sum(r.size[1] for r in redovi) + gap * 2
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); y = 0
    for r in redovi:
        g.alpha_composite(r, ((W - r.size[0]) // 2, y)); y += r.size[1] + gap
    N = tekst(grit, LB, 44)
    b = h / 4
    for k in range(4):
        cy = y0 + b * k + b / 2
        sl.stavi(g, x0 + w / 2, cy, 90 if k % 2 == 0 else -90)
        sl.stavi(N, x0 + w / 2, y0 + b * k + 6, 0, 0.9) if k else None
    sacuvaj(a, sl, [22, 22, 24], 0.88, izlaz)


# vodobrusni list: x 151–1102, y 34–1219 (230 x 280 mm); položaji sa fotografije radnja-57 (list x 50–1310, y 190–1750)
LX0, LW, LY0, LH = 151, 951, 34, 1185
def lista(px, py):
    return LX0 + (px - 50) / 1260 * LW, LY0 + (py - 190) / 1560 * LH


def mirka_wpf(grit, izlaz):
    a = np.asarray(Image.open(S + 'sablon-list-vodobrusni.webp').convert('RGBA')).astype(np.float32)
    sl = Sloj((1254, 1254))
    k = LW / 1260
    foto = F + 'radnja-57.jpg'
    E = {'dog': pecat(foto, (500, 780, 660, 915), k), 'warn': pecat(foto, (722, 958, 945, 1062), k),
         'mirka': pecat(foto, (1005, 965, 1190, 1030), k),
         'p': tekst(grit, FSB, 38), 'wpf': tekst("WPF Pro", FSB, 38)}
    raspored = [
        ('p', 330, 330), ('dog', 575, 340), ('wpf', 815, 338), ('p', 1050, 322),
        ('wpf', 320, 490), ('p', 565, 528), ('warn', 820, 505), ('mirka', 1075, 465),
        ('warn', 320, 665), ('mirka', 575, 670), ('p', 825, 692), ('dog', 1095, 655),
        ('p', 330, 865), ('dog', 578, 840), ('wpf', 825, 838), ('p', 1085, 855),
        ('wpf', 320, 1015), ('p', 577, 1037), ('warn', 836, 1010), ('mirka', 1095, 995),
        ('warn', 318, 1195), ('mirka', 577, 1188), ('p', 832, 1218), ('dog', 1112, 1195),
        ('p', 310, 1410), ('dog', 578, 1370), ('wpf', 838, 1370), ('p', 1080, 1420),
        ('wpf', 310, 1570), ('p', 583, 1580), ('warn', 845, 1555), ('mirka', 1112, 1560),
    ]
    for t, px, py in raspored:
        x, y = lista(px, py)
        sl.stavi(E[t], x, y)
    sacuvaj(a, sl, [12, 28, 60], 0.88, izlaz)


def m3_734(grit, boja, izlaz):
    """3M 734 Wetordry Tri-M-ite (radnja-59.jpg): zaobljen okvir sa „3M“ u ovalu i „Wetordry / Tri-M-ite“,
    ispod „3M 734“ i granulacija; okviri u smaknutim redovima (kao cigle)."""
    a = prebojaj(np.asarray(Image.open(S + 'sablon-list-vodobrusni.webp').convert('RGBA')).astype(np.float32), boja)
    sl = Sloj((1254, 1254))
    m3 = tekst("3M", IBK, 30, outline=2)
    wd, tm = tekst("Wetordry", LR, 40), tekst("Tri-M-ite", LR, 40)
    k734, gr = tekst("3M  734", LR, 30), tekst(grit, LR, 30)

    def blok(cx, cy):
        bw, bh = 270, 128
        sl.okvir(cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2, 26, 2.5, 0.9)
        sl.okvir(cx - 46, cy - bh / 2 + 8, cx + 46, cy - bh / 2 + 44, 18, 2, 0.9)
        sl.stavi(m3, cx, cy - bh / 2 + 26, 0, 0.9)
        sl.stavi(wd, cx, cy + 6)
        sl.stavi(tm, cx, cy + 44)
        sl.stavi(k734, cx - 70, cy + bh / 2 + 34)
        sl.stavi(gr, cx + 95, cy + bh / 2 + 34)
    for r, fy in enumerate([0.12, 0.37, 0.62, 0.87]):
        cy = LY0 + LH * fy - 20
        xs = [0.27, 0.77] if r % 2 == 0 else [0.02, 0.52, 1.02]
        for fx in xs:
            blok(LX0 + LW * fx, cy)
    sacuvaj(a, sl, [58, 52, 42], 0.8, izlaz)


JOBS = [
    lambda: raspa_3m("150+", '3m-cubitron-737u-raspa-150.webp'),
    lambda: raspa_mirka("IRIDIUM", "80", [128, 128, 132], 'mirka-iridium-raspa-p80.webp'),
    lambda: mirka_wpf("P500", 'mirka-wpf-pro-p500.webp'),
    lambda: m3_734("P500", [168, 148, 112], '3m-734-wetordry-p500.webp'),
]

if __name__ == '__main__':
    for j in JOBS:
        j()
