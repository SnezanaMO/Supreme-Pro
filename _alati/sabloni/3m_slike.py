# 3M Perfect-It polir paste: prazna ChatGPT flaša (crna, bela etiketa, samo 3M logo; sablon-3m-flasa.webp)
# + etiketa kao na fotografijama iz radnje (radnja-60: Extra Fine PLUS 80349, radnja-61: Fast Cut Plus Extreme 51815).
# Šifre i pakovanja provereni na internetu. Čep se preboji po pasti (žuti je na šablonu).
# Pokretanje iz korena projekta: python3 _alati/sabloni/3m_slike.py
import sys
import numpy as np
from PIL import Image, ImageFont

S = '_alati/sabloni/'
OUT = 'images/proizvodi/'
sys.path.insert(0, S)
from sablon_tekst import cylinder
from farecla_slike import Sloj, SC

B = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
R = '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'
BI = '/usr/share/fonts/truetype/liberation/LiberationSans-BoldItalic.ttf'
IR = '/usr/share/fonts/opentype/inter/Inter-Regular.otf'     # znak ℮
X = 627
# telo: sredina 626.5, poluprečnik 190.5. Etiketa: gornja ivica (y 338) na krajevima NIŽA od sredine (-26),
# donja (y 994) na krajevima VIŠA (+27): oko je u visini sredine etikete (izmereno na šablonu)
CYL = {"cx": 626.5, "r": 190.5, "b": [[338, -26], [994, 27]]}
TXT = (38, 38, 40)
WHITE = (250, 250, 250)
L0, L1 = 405, 848          # širina etikete u ravnom crtežu (posle savijanja vidi se ~ 437–816)


def trouglovi(s, y, aktivna, x0=470, mali=False):
    """traka sa oznakama finoće: + zeleni / žuti / plavi trougao −, aktivna pasta u crvenom okviru"""
    k = 0.7 if mali else 1.0
    s.text("+", B, 22 * k, TXT, x0, y - 6 * k)
    stavke = [((60, 150, 60), ["51052", "50417"], 46), ((240, 220, 40), ["80349"], 34), ((40, 120, 200), ["50383"], 30)]
    x = x0 + 14 * k
    for boja, kod, w in stavke:
        w *= k
        h = w * 0.62
        s.poly([(x, y), (x + w, y), (x + w / 2, y - h)], boja)
        for i, t in enumerate(kod):
            s.text(t, B, 11 * k, TXT, x + w / 2, y + 9 * k + i * 11 * k)
        if aktivna in kod:
            s.d.rectangle([(x - 3 * k) * SC, (y - h - 4 * k) * SC, (x + w + 3 * k) * SC, (y + 16 * k) * SC], outline=(200, 30, 40), width=int(2 * SC))
        x += w + 6 * k
    s.text("–", B, 22 * k, TXT, x + 6 * k, y - 4 * k)


def extra_fine_plus():
    """raspored stare etikete sa fotografije radnja-60"""
    s = Sloj()
    s.text("80349", B, 30, TXT, 790, 397)
    s.text("Extra Fine PLUS", R, 60, TXT, X, 470, maxw=345, sx=0.86)
    s.grad(L0, 516, L1, 540, (128, 40, 120), (78, 22, 74))            # ljubičasta traka
    s.grad(L0, 540, L1, 552, (205, 205, 210), (150, 150, 155))         # siva traka
    s.grad(L0, 552, L1, 846, (34, 96, 150), (10, 34, 70))              # plavo polje
    s.grad(L0, 846, L1, 884, (40, 40, 48), (8, 8, 10))                 # tamna traka
    p = Sloj()  # „Perfect-It™“ uspravno uz levu ivicu plavog polja
    p.text("Perfect-It™", BI, 20, (150, 190, 230), X, X)
    uspr = p.im.crop(p.im.getbbox()).rotate(90, expand=True)
    s.im.alpha_composite(uspr, (int(468 * SC - uspr.size[0] / 2), int(700 * SC - uspr.size[1] / 2)))
    xl = 500
    for y, t in [(595, "Extra Fine universālā"), (622, "pasta pulēšanai"), (680, "Ekstra Fine PLUS Pasta"),
                 (738, "EXTRA FINOM"), (765, "PLUSZ POLÍRPASZTA")]:
        s.text(t, R, 21, WHITE, xl, y, left=True, sx=0.92)
    trouglovi(s, 935, "80349")
    s.text("1 L", B, 26, TXT, 775, 950)
    return s


def nova(kod, naziv, boja, redovi, kol, aktivna):
    """raspored nove etikete sa fotografije radnja-61 (Fast Cut Plus Extreme)"""
    s = Sloj()
    s.text(kod, B, 38, TXT, 772, 398)
    s.text("Perfect-It™", BI, 22, TXT, 470, 447, left=True)
    s.text(naziv, R, 34, TXT, 470, 481, left=True, sx=0.92)
    y1 = 508 + 26 + 29 * len(redovi)
    s.grad(L0, 508, L1, y1, boja[0], boja[1])
    for i, t in enumerate(redovi):
        s.text(t, R, 17, WHITE, 470, 536 + i * 29, left=True, sx=0.92)
    yi = y1 + 50
    # znakovi zaštite (maska, antifoni, naočare, odelo, rukavice): crni krugovi
    for i, cx in enumerate((510, 562, 614, 666, 718)):
        s.circle(cx, yi, 22, fill=(20, 20, 22))
        s.circle(cx, yi, 19, outline=WHITE, width=1.6)
        w = (255, 255, 255)
        if i == 0:
            s.d.rounded_rectangle([(cx - 10) * SC, (yi + 2) * SC, (cx + 10) * SC, (yi + 12) * SC], 4 * SC, fill=w)
            s.circle(cx, yi - 7, 7, fill=w)
        elif i == 1:
            s.circle(cx, yi - 3, 8, fill=w); s.rect(cx - 15, yi - 7, cx - 9, yi + 7, w, 2); s.rect(cx + 9, yi - 7, cx + 15, yi + 7, w, 2)
        elif i == 2:
            s.circle(cx, yi - 7, 7, fill=w); s.rect(cx - 13, yi - 2, cx + 13, yi + 6, w, 3)
        elif i == 3:
            s.circle(cx, yi - 14, 4, fill=w); s.rect(cx - 6, yi - 9, cx + 6, yi + 7, w, 2); s.rect(cx - 6, yi + 6, cx - 2, yi + 16, w); s.rect(cx + 2, yi + 6, cx + 6, yi + 16, w)
        else:
            s.rect(cx - 7, yi - 6, cx + 7, yi + 13, w, 3)
            for j in range(4):
                s.rect(cx - 7 + j * 3.7, yi - 14, cx - 4.5 + j * 3.7, yi - 4, w, 1)
    trouglovi(s, 962, aktivna, x0=455, mali=True)
    f1, f2 = ImageFont.truetype(B, 36), ImageFont.truetype(IR, 36)
    w = f1.getlength(kol) * 0.95 + 4 + f2.getlength("℮")
    x0 = 812 - w
    s.text(kol, B, 36, TXT, x0, 945, left=True, sx=0.95)
    s.text("℮", IR, 36, TXT, x0 + f1.getlength(kol) * 0.95 + 4, 945, left=True)
    return s


def cep(base, boja):
    """žuti čep -> boja paste; senke i odsjaji ostaju"""
    if boja is None:
        return base
    a = np.asarray(base).astype(np.float32)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    ys = np.arange(a.shape[0])[:, None]
    mask = (ys < 320) & (a[..., 3] > 0) & (r > 90) & (g > 70) & (b < 0.6 * g) & (r > b + 40)
    L = 0.299 * r + 0.587 * g + 0.114 * b
    k = L / np.median(L[mask])
    rgb = np.clip(np.array(boja, np.float32)[None, None, :] * k[..., None], 0, 255)
    a[..., :3][mask] = rgb[mask]
    return Image.fromarray(a.astype(np.uint8), 'RGBA')


def senka(base):
    a = np.asarray(base).astype(np.float32)
    L = (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2])[600:900].mean(0)
    f = np.clip(L / np.percentile(L[480:780], 95), 0.6, 1.0)
    return f


def napravi(sloj, izlaz, boja_cepa):
    base = cep(Image.open(S + 'sablon-3m-flasa.webp').convert('RGBA'), boja_cepa)
    layer = cylinder(sloj.gotov(), CYL)
    la = np.asarray(layer).astype(np.float32)
    la[..., :3] *= senka(base)[None, :, None]
    # samo na beloj etiketi (ništa na crnoj plastici ni van flaše)
    a = np.asarray(base).astype(np.float32)
    bela = ((0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]) > 120) & (a[..., 3] > 200)
    ys = np.arange(a.shape[0])[:, None]
    bela &= (ys > 300) & (ys < 1030)
    la[..., 3] *= bela
    out = base.copy()
    out.alpha_composite(Image.fromarray(np.clip(la, 0, 255).astype(np.uint8), 'RGBA'))
    out.save(OUT + izlaz, 'WEBP', quality=92, method=6)
    print('sačuvano', OUT + izlaz)


JOBS = [
    (extra_fine_plus, '3m-extra-fine-plus-80349.webp', None),
    (lambda: nova("51815", "Fast Cut Plus Extreme", ((118, 52, 170), (70, 26, 112)),
                  ["Fast Cut Plus Extreme brusná pasta", "Fast Cut Plus Extrém polírpaszta",
                   "Pastă abrazivă - Fast Cut Plus Extreme", "Fast Cut Plus Extreme środek polerski"],
                  "1kg/865ml", "51815"), '3m-fast-cut-plus-extreme-51815.webp', (110, 200, 45)),
    (lambda: nova("50383", "Ultrafina SE Polish", ((30, 100, 185), (12, 48, 110)),
                  ["Ultrafina SE Polish"], "1 L", "50383"), '3m-ultrafina-se-50383.webp', (35, 85, 200)),
    (lambda: nova("50417", "Fast Cut Plus Compound", ((60, 140, 70), (24, 70, 32)),
                  ["Fast Cut Plus Compound"], "1 kg", "50417"), '3m-fast-cut-plus-50417.webp', (238, 238, 234)),
]

if __name__ == '__main__':
    for f, izlaz, c in JOBS:
        napravi(f(), izlaz, c)
