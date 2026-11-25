# CRS sprejevi 400 ml: prazna ChatGPT limenka (sablon-crs-sprej.webp) + tačan tekst sa fotografija iz radnje (radnja-25..29).
# Bumper Paint 700 ima mlečno sivi neprovidni čep (pravi se ovde od providnog čepa).
# Pokretanje iz korena projekta: python3 _alati/sabloni/crs_slike.py
import json, subprocess
import numpy as np
from PIL import Image, ImageFont

S = '_alati/sabloni/'
OUT = 'images/proizvodi/'
B = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
R = '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'
IR = '/usr/share/fonts/opentype/inter/Inter-Regular.otf'   # ima znak ℮
K = [18, 18, 18]
X = 627
# telo limenke: sredina 626.5, poluprečnik 179; dno limenke savijeno 37 px, natpis CAR REFINISH SYSTEM skoro ravan
CYL = {"cx": 626.5, "r": 179, "b": [[830, 14], [1217, 37]]}


def sivi_cep():
    """Providni čep sa crvenim raspršivačem -> mlečno sivi neprovidni čep (Bumper Paint 700)."""
    a = np.asarray(Image.open(S + 'sablon-crs-sprej.webp').convert('RGBA')).astype(np.float32)
    H, W = a.shape[:2]
    al = a[..., 3]
    cols = np.where(al[200] > 128)[0]
    cx = (cols.min() + cols.max()) / 2; R_ = (cols.max() - cols.min()) / 2
    xs = np.arange(W); s = np.clip((xs - cx) / R_, -1, 1); c = np.sqrt(1 - s ** 2)
    v = 168 + 40 * c ** 0.7 - 12 * s + 16 * np.exp(-((s + 0.45) / 0.09) ** 2)   # senka po valjku + svetla pruga levo
    bot = 309 + 7 * c                      # donja ivica čepa (malo niže na sredini)
    ys = np.arange(H)[:, None]
    top = np.array([np.where(al[:, x] > 128)[0].min() if (al[:, x] > 128).any() else H for x in xs])
    mask = (ys < bot[None, :]) & (al > 0) & (ys >= top[None, :])
    vv = np.broadcast_to(v[None, :], (H, W)).copy()
    vv += 9 * np.clip(1 - (ys - top[None, :]) / 26, 0, 1)        # svetliji gornji obod
    vv += np.random.default_rng(1).normal(0, 1.2, (H, W))        # mat (mlečna) površina
    rgb = np.clip(vv[..., None] * np.array([1.0, 0.995, 0.985]), 0, 255)
    out = a.copy()
    out[..., :3][mask] = rgb[mask]
    out[..., 3][mask] = np.maximum(out[..., 3][mask], 0)
    Image.fromarray(out.astype(np.uint8), 'RGBA').save(S + 'sablon-crs-sprej-sivi-cep.webp', 'WEBP', lossless=True)


def sirina(t, f, px, sx=0.92):
    return ImageFont.truetype(f, px).getlength(t) * sx


def kolicina(y, veliko=False):
    """„Inh./Cont: 400 ml ℮ [520] ɜ“ (Rapid Filler, krupno) ili „Inh./Cont: 400 ml [520] ℮ ɜ“ (ostali); y = osnovna linija."""
    p = 1.45 if veliko else 1.0
    d = [("Inh./Cont:", B, int(13 * p), 6), ("400 ml", B, int(20 * p), 5)]
    d += [("℮", IR, int(20 * p), 5), ("520", B, int(15 * p), 8)] if veliko else [("520", B, int(15 * p), 8), ("℮", IR, int(18 * p), 3)]
    w = sum(sirina(t, f, px) + g for t, f, px, g in d) + sirina("ɜ", IR, int(13 * p))
    x = X - w / 2; L = []
    for t, f, px, g in d:
        tw = sirina(t, f, px)
        if t == "520":  # broj u okviru
            x += 4
            L += [["__PRAVOUGAONIK__", '', px + 8, K, y - px * 0.36, x + tw / 2, tw + 8, 1],
                  ["__PRAVOUGAONIK__", '', px + 4, [246, 246, 246], y - px * 0.36, x + tw / 2, tw + 4, 0]]
        L.append([t, f, px, K, y, x, None, 0.92, 'l'])
        x += tw + g
    L.append(["ɜ", IR, int(13 * p), K, y - int(9 * p), x, None, 0.92, 'l'])
    return L


def sprej(red1, red2, px2=38, veliko=False, dole="MADE IN EEC"):
    L = [[red1, B, 38, K, 806, X, 312], [red2, B, px2, K, 806 + 22 + px2 * 0.62, X, 312]]
    L += kolicina(1112 if veliko else 1108, veliko)
    L.append([dole, B, 13 if dole == "MADE IN EEC" else 12, K, 1136, X])
    return L


JOBS = [
    ('sablon-crs-sprej.webp', 'crs-rapid-filler-400ml.webp', sprej("1K-RAPID FILLER", "„HIGH-BUILT & EDGE“", veliko=True)),
    ('sablon-crs-sprej.webp', 'crs-clear-coat-400ml.webp', sprej("1K CLEAR COAT", "AEROSOL")),
    ('sablon-crs-sprej-sivi-cep.webp', 'crs-bumper-700-siva.webp', sprej("BUMPER PAINT 700", "GREY")),
    ('sablon-crs-sprej-sivi-cep.webp', 'crs-bumper-700-antracit.webp', sprej("BUMPER PAINT 700", "Anthrazit", px2=46, dole="QUALITY CONTROLLED IN GERMANY")),
    ('sablon-crs-sprej-sivi-cep.webp', 'crs-bumper-700-crna.webp', sprej("BUMPER PAINT 700", "BLACK")),
]

if __name__ == '__main__':
    sivi_cep()
    for tpl, out, lines in JOBS:
        spec = {"lines": lines, "band": [800, 1100], "shade": False, "cyl": CYL}
        subprocess.run(['python3', S + 'sablon_tekst.py', S + tpl, OUT + out, json.dumps(spec, ensure_ascii=False)], check=True)
