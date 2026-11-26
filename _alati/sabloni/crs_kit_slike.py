# CRS kit u širokoj niskoj limenci: prazna ChatGPT limenka (sablon-crs-limenka-kit.webp) + tekst sa stare slike crs-uni-soft-plus.png (obrisana, tekst je ovde).
# Natpis PREMIUM je u kosom okviru (dve linije) desno, kao na pravoj limenci; crta se ravno, okreće, pa savija po valjku sa ostalim tekstom.
# Pokretanje iz korena projekta: python3 _alati/sabloni/crs_kit_slike.py
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

S = '_alati/sabloni/'
OUT = 'images/proizvodi/'
sys.path.insert(0, S)
from sablon_tekst import text_layer, cylinder  # noqa: E402

B = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
R = '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'
K = [20, 20, 20]
X = 624
# telo limenke: sredina 624, poluprečnik ~455 u delu sa tekstom; gornja ivica etikete savijena ~85 px, dno ~175 px (snimljeno odozgo)
CYL = {"cx": 624, "r": 455, "b": [[600, 85], [1217, 175]]}


def sirina(t, f, px, sx):
    return ImageFont.truetype(f, px).getlength(t) * sx


def kolicina(y, kol="1000ML", dodatak="40g BPO-Paste"):
    """„Inh./Cont.: 1000ML + 40g BPO-Paste“; y = osnovna linija. Inh./Cont. je sitno i poravnato po vrhu velikih slova."""
    d = [("Inh./Cont.:", R, 17, 1.0, 9), (kol, B, 56, 0.95, 9), ("+", R, 22, 1.0, 6), (dodatak, R, 25, 1.0, 0)]
    w = sum(sirina(t, f, px, sx) + g for t, f, px, sx, g in d)
    x = X - w / 2
    L = []
    for t, f, px, sx, g in d:
        yy = y - (56 - 17) * 0.729 if t.startswith("Inh") else y
        L.append([t, f, px, K, yy, x, None, sx, 'l'])
        x += sirina(t, f, px, sx) + g
    return L


def premium(size, cx, cy, ugao=-28, px=48):
    """Ravan sloj sa natpisom PREMIUM između dve linije, okrenut za ugao (stepeni, minus = spušta se udesno)."""
    sc = 3
    f = ImageFont.truetype(R, px * sc)
    tw = f.getlength("PREMIUM") * 0.9
    cap = px * 0.729 * sc
    W, H = int(tw + cap * 3), int(cap * 3)
    t = Image.new('RGBA', (int(f.getlength("PREMIUM")) + 10, H), (0, 0, 0, 0))
    ImageDraw.Draw(t).text((0, H / 2 + cap / 2), "PREMIUM", font=f, fill=(34, 34, 34, 255), anchor='ls')
    t = t.resize((int(t.size[0] * 0.9), H), Image.LANCZOS)
    box = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    box.alpha_composite(t, (int(cap * 0.6), 0))
    d = ImageDraw.Draw(box)
    lw = int(2.6 * sc)
    for yy in (H / 2 - cap * 0.95, H / 2 + cap * 0.95):   # linija iznad i ispod reči
        d.line((0, yy, W, yy), fill=(40, 40, 40, 255), width=lw)
    box = box.rotate(ugao, resample=Image.BICUBIC, expand=True)
    box = box.resize((box.size[0] // sc, box.size[1] // sc), Image.LANCZOS)
    lay = Image.new('RGBA', size, (0, 0, 0, 0))
    lay.alpha_composite(box, (int(cx - box.size[0] / 2), int(cy - box.size[1] / 2)))
    return lay


def ravno_u_valjak(x, y):
    """Tačka na slici -> ista tačka na ravnom sloju (pre savijanja)."""
    (y1, b1), (y2, b2) = CYL["b"]
    th = np.arcsin(np.clip((x - CYL["cx"]) / CYL["r"], -0.999, 0.999))
    b = b1 + (y - y1) * (b2 - b1) / (y2 - y1)
    return CYL["cx"] + CYL["r"] * th, y + b * (1 - np.cos(th))


def kit(naziv1, naziv2, izlaz, kol="1000ML", dodatak="40g BPO-Paste"):
    base = Image.open(S + 'sablon-crs-limenka-kit.webp').convert('RGBA')
    L = [[naziv1, B, 38, K, 963, X, 640, 1.05], [naziv2, B, 38, K, 1003, X, 640, 1.05]]
    L += kolicina(1146, kol, dodatak)
    L.append(["MADE IN EEC", B, 14, K, 1176, X, None, 1.0])
    lay = text_layer(base.size, [tuple(l) for l in L])
    px_, py_ = ravno_u_valjak(968, 900)   # sredina natpisa PREMIUM na slici
    lay.alpha_composite(premium(base.size, px_, py_))
    lay = cylinder(lay, CYL)
    res = base.copy()
    res.alpha_composite(lay)
    res.save(OUT + izlaz, 'WEBP', quality=92, method=6)
    print('sačuvano', OUT + izlaz)


JOBS = [
    ("UNI SOFT-PLUS", "2K POLYESTER SPACHTEL", 'crs-uni-soft-plus-1000ml.webp'),
]

if __name__ == '__main__':
    for n1, n2, out in JOBS:
        kit(n1, n2, out)
