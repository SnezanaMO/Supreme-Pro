# Zaštitni papir PROFI PLUS LINEA (Linea Color, Bijeljina): prazna ChatGPT rolna (sablon-papir-rolna.webp) + nalepnica
# kao na fotografijama iz radnje (radnja-55, 58, 59: 45x50, 45x150, 85x50). Nalepnica se crta cela (veća nego na šablonu,
# kao prava), sa pravim EAN-13 bar-kodom gde je broj poznat, pa se savija po rolni i senči kao rolna.
# Pokretanje iz korena projekta: python3 _alati/sabloni/papir_slike.py
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

S = '_alati/sabloni/'
OUT = 'images/proizvodi/'
sys.path.insert(0, S)
from sablon_tekst import cylinder  # noqa: E402

B = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
R = '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'
CX, TOP = 626, 70                      # sredina rolne, vrh nalepnice (odmah ispod gornjeg oboda)
CYL = {"cx": 626, "r": 160, "b": [[60, 17], [1217, 50]]}
W, H = 232, 357                        # nalepnica (ravno), odnos kao na pravoj (1 : 1,54)
SC = 4                                 # crta se 4x veće pa smanjuje

# EAN-13
L_ = ["0001101", "0011001", "0010011", "0111101", "0100011", "0110001", "0101111", "0111011", "0110111", "0001011"]
G_ = ["0100111", "0110011", "0011011", "0100001", "0011101", "0111001", "0000101", "0010001", "0001001", "0010111"]
R_ = ["1110010", "1100110", "1101100", "1000010", "1011100", "1001110", "1010000", "1000100", "1001000", "1110100"]
PAR = ["LLLLLL", "LLGLGG", "LLGGLG", "LLGGGL", "LGLLGG", "LGGLLG", "LGGGLL", "LGLGLG", "LGLGGL", "LGGLGL"]


def ean13(code):
    d = [int(c) for c in code]
    assert len(d) == 13 and (10 - (sum(d[0:12:2]) + 3 * sum(d[1:12:2])) % 10) % 10 == d[12], code
    s = "101" + "".join((L_ if p == "L" else G_)[x] for p, x in zip(PAR[d[0]], d[1:7])) + "01010" + "".join(R_[x] for x in d[7:]) + "101"
    return s  # 95 modula


def font_za_sirinu(path, txt, w):
    px = 10
    while ImageFont.truetype(path, px + 1).getlength(txt) <= w:
        px += 1
    return ImageFont.truetype(path, px)


def nalepnica(dim, ean):
    h = H if ean else 292
    im = Image.new('RGBA', (W * SC, h * SC), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, W * SC - 1, h * SC - 1), 7 * SC, fill=(250, 250, 247, 255))

    def centar(txt, f, cy, boja):
        d.text((W * SC / 2, cy * SC), txt, font=f, fill=boja, anchor='mm')

    centar("ZAŠTITNI PAPIR", font_za_sirinu(B, "ZAŠTITNI PAPIR", 150 * SC), 28, (58, 58, 58))
    centar("MG KRAFT 40g", font_za_sirinu(R, "MG KRAFT 40g", 100 * SC), 57, (112, 112, 112))
    fp = font_za_sirinu(R, "PROFI PLUS", 152 * SC)
    centar("PROFI PLUS", fp, 111, (52, 52, 52))
    centar("LINEA", fp, 145, (52, 52, 52))
    centar(dim, font_za_sirinu(R, "45 cm x 150 m", 86 * SC), 181, (70, 70, 70))
    # sitna slova, levo poravnata
    redovi = [("Naziv proizvoda:", True), (f"Zaštitni papir PROFI PLUS LINEA {dim}", False), ("Proizvodi i pakuje:", True),
              ("Linea Color doo Knez Ivo od Semberije 204a", False), ("76300 Bijeljina / Bosna i Hercegovina", False)]
    fs = font_za_sirinu(R, "Zaštitni papir PROFI PLUS LINEA 45 cm x 150 m", 206 * SC)
    for (txt, pod), cy in zip(redovi, [202, 217, 232, 247, 262]):
        d.text((8 * SC, cy * SC), txt, font=fs, fill=(45, 45, 45), anchor='lm')
        if pod:
            w_ = fs.getlength(txt)
            d.line((8 * SC, (cy + 4) * SC, 8 * SC + w_, (cy + 4) * SC), fill=(45, 45, 45), width=max(1, SC // 2))
    if ean:
        mod = ean13(ean)
        x0, mw = 33 * SC, 160 * SC / 95
        y0, y1, yg = 282 * SC, 333 * SC, 339 * SC
        guard = set(range(0, 3)) | set(range(45, 50)) | set(range(92, 95))
        for i, m in enumerate(mod):
            if m == "1":
                d.rectangle((x0 + i * mw, y0, x0 + (i + 1) * mw - 1, yg if i in guard else y1), fill=(25, 25, 25))
        fd = ImageFont.truetype(R, 10 * SC)
        d.text((x0 - 8 * SC, 343 * SC), ean[0], font=fd, fill=(40, 40, 40), anchor='mm')
        for grupa, a, b in ((ean[1:7], 3, 45), (ean[7:], 50, 92)):
            sir = (b - a) * mw
            for k, c in enumerate(grupa):
                d.text((x0 + a * mw + sir * (k + 0.5) / 6, 343 * SC), c, font=fd, fill=(40, 40, 40), anchor='mm')
    return im.resize((W, h), Image.LANCZOS)


def senka(base):
    """Senčenje rolne po x (svetlina tela rolne, normalizovano), za nalepnicu."""
    a = np.asarray(base.convert('RGB')).astype(float)
    lum = a[450:1100].mean(axis=(0, 2))
    al = np.asarray(base.getchannel('A'))[700] > 128
    m = lum[al].max()
    f = np.where(al, lum / m, 1.0)
    return 0.80 + 0.20 * f


def rolna(dim, ean, izlaz):
    base = Image.open(S + 'sablon-papir-rolna.webp').convert('RGBA')
    flat = Image.new('RGBA', base.size, (0, 0, 0, 0))
    lab = nalepnica(dim, ean)
    flat.alpha_composite(lab, (CX - W // 2, TOP))
    warped = np.asarray(cylinder(flat, CYL)).astype(float)
    warped[..., :3] *= senka(base)[None, :, None]
    res = base.copy()
    res.alpha_composite(Image.fromarray(np.clip(warped, 0, 255).astype(np.uint8), 'RGBA'))
    res.save(OUT + izlaz, 'WEBP', quality=92, method=6)
    print('sačuvano', OUT + izlaz)


# EAN poznat samo sa fotografija (45x50, 45x150, 85x50); za ostale dimenzije nalepnica bez bar-koda
JOBS = [
    ("85 cm x 150 m", None, 'papir-profi-plus-85x150.webp'),
    ("85 cm x 50 m", "3877002312137", 'papir-profi-plus-85x50.webp'),
    ("60 cm x 150 m", None, 'papir-profi-plus-60x150.webp'),
    ("60 cm x 50 m", None, 'papir-profi-plus-60x50.webp'),
    ("45 cm x 150 m", "3877002312175", 'papir-profi-plus-45x150.webp'),
    ("45 cm x 50 m", "3877002312151", 'papir-profi-plus-45x50.webp'),
]

if __name__ == '__main__':
    for dim, ean, out in JOBS:
        rolna(dim, ean, out)
