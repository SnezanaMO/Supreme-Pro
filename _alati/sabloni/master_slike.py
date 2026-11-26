# Pravi Master slike proizvoda: tačan tekst sa fotografija iz radnje na ChatGPT limenkama.
# Pokretanje iz korena projekta: python3 _alati/sabloni/master_slike.py
import json, subprocess

B = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
BI = '/usr/share/fonts/truetype/liberation/LiberationSans-BoldItalic.ttf'
R = '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'
S = '_alati/sabloni/'
OUT = 'images/proizvodi/'
K = [22, 24, 22]          # crni tekst kao na pravim Master etiketama
L = '__LINIJA__'

# pravougaona limenka 1 L: prednja strana je ravna (tekst ravan); zelena zona y 835–1062, sredina x 637
X = 637
ACRIMATT = [
    ["COD. 36.315/1LT", B, 17, K, 838, 880],
    ["ACRIMATT 2K/HS", B, 56, K, 874, X, 540],
    ["2K HS MAT CLEAR COAT ANTI-SCRATCH", B, 24, K, 912, X, 520],
    ['TO MIX 4:1 WITH UNIHARD "600"', B, 15, K, 933, X],
    [L, '', 3, K, 946, X, 590],
    ["FINITION ACRYLIQUE TRANSPARENT MATTE HS ANTI-RAYURES", B, 21, K, 963, X, 580],
    ['A MELANGER 4:1 AVEC UNIHARD "600"', B, 15, K, 983, X],
    [L, '', 3, K, 996, X, 590],
    ["FINITURA ACRILICA TRASPARENTE OPACA 2K HS ANTIGRAFFIO", B, 21, K, 1013, X, 580],
    ['DA CATALIZZARE 4:1 CON UNIHARD "600"', B, 15, K, 1033, X],
]
DIPLAST = [
    ["COD. 36.190/1LT", B, 17, K, 845, 880],
    ["DIPLAST", B, 96, K, 922, 615, 400],
    ["NEW", BI, 34, K, 940, 852],
    ["PLASTIC PRIMER", B, 40, K, 992, X, 420],
]

# visoka okrugla limenka 1 L (bivši Diacril): tekst savijen po valjku; sredina x 627
XV = 627
CYL_V = {"cx": 626.5, "r": 219.5, "b": [[830, 28], [1225, 49]]}
def dimetal(cod, it, en, fr):
    # DIMETAL (fotografija radnja-38: COD. 62.302/1LT, crni tekst); spori/brzi: šifre sa dichemitaly.com (62.300 / 62.301)
    return [
        ["COD. " + cod + "/1LT", B, 15, K, 838, 740],
        ["DIMETAL", B, 70, K, 884, XV, 360],
        ["DILUENTE PER METALLIZZATI " + it, B, 21, K, 934, XV, 390],
        [L, '', 3, K, 950, XV, 400],
        ["THINNER FOR METALLIC PAINT " + en, B, 21, K, 967, XV, 390],
        [L, '', 3, K, 983, XV, 400],
        ["DILUANT POUR METALLISES " + fr, B, 21, K, 1000, XV, 390],
        ["LT. 1", B, 18, K, 1026, 700],
    ]
DIMETAL = dimetal("62.302", "NORMALE", "STANDARD", "STANDARD")
DIMETAL_SPORI = dimetal("62.300", "LENTO", "SLOW", "LENT")
DIMETAL_BRZI = dimetal("62.301", "RAPIDO", "FAST", "RAPIDE")

# DIASIL VOC 690 antisilikon (stara fotografija `git show HEAD~1:images/proizvodi/master-diasil-voc-690.png`: beli tekst na zelenom; COD 62.400 sa dichemitaly.com)
WV = [244, 246, 244]
DIASIL = [
    ["COD. 62.400/1LT", B, 15, WV, 838, 740],
    ["DIASIL VOC 690", B, 58, WV, 882, XV, 380],
    ["2004/42/IIB(e)(850)690", B, 12, WV, 912, XV],
    ["DILUENTE ANTISILICONE", B, 22, WV, 934, XV, 390],
    [L, '', 3, WV, 950, XV, 400],
    ["ANTI-SILICONE DEGREASER", B, 22, WV, 967, XV, 390],
    [L, '', 3, WV, 983, XV, 400],
    ["DILUANT DEGRAISSANT", B, 22, WV, 1000, XV, 390],
    ["LT. 1", B, 18, WV, 1026, 700],
]

# kofa 4 L (Converter No. 80): beli tekst kao na etiketi, savijen po valjku; sredina x 630
W = [246, 246, 246]
XK = 630
CYL_K = {"cx": 629.7, "r": 354, "b": [[151, 39], [1217, 50]]}
CONVERTER = [
    ["COD. 15.080/4LT", B, 16, W, 902, 870],
    ["CONVERTER NO. 80", B, 52, W, 937, XK, 560],
    [L, '', 3, W, 968, XK, 560],
    ["PASTA OPACANTE", B, 23, W, 984, XK],
    [L, '', 3, W, 1000, XK, 560],
    ["MATTING AGENT", B, 23, W, 1016, XK],
    [L, '', 3, W, 1032, XK, 560],
    ["AGENT DE MATITE'", B, 23, W, 1048, XK],
    ["4L", B, 62, W, 1098, 905],
]

# Body (antirombo) 1 kg: visoka limenka, beli tekst na tamnocrvenom, savijen; sredina x 627
XB = 627
CYL_B = {"cx": 627.1, "r": 214, "b": [[160, 12], [1217, 32]]}
def body(code, name, it, fr):
    return [
        [code, B, 13, W, 884, 760],
        [name, B, 36, W, 912, XB, 300],
        [L, '', 3, W, 935, XB, 330],
        [it, B, 28, W, 955, XB, 330],
        [L, '', 3, W, 976, XB, 330],
        [fr, B, 28, W, 996, XB, 340],
        ["2004/42/IIB (e) (840) 370", B, 13, W, 1017, XB],
        ["KG. 1", B, 26, W, 1038, XB],
    ]

from PIL import ImageFont
IR = '/usr/share/fonts/opentype/inter/Inter-Regular.otf'
IB = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
IBI = '/usr/share/fonts/opentype/inter/Inter-BoldItalic.otf'
def sirina(txt, fnt, px, sx=0.92):
    return ImageFont.truetype(fnt, px).getlength(txt) * sx
def sx_za(txt, fnt, px, w):  # suženje slova da red bude tačno širine w
    return min(0.92, w / ImageFont.truetype(fnt, px).getlength(txt))

# MP 400 (bočica 30 ml): beli tekst na zelenom + bela nalepnica DICHEM, savijeno; sredina x 626
XM = 626
CYL_M = {"cx": 626.4, "r": 247.4, "b": [[700, 29], [1217, 67]]}
GD = [0, 140, 70]; RD = [210, 30, 40]
MP400 = [
    ["MP 400", B, 56, W, 928, XM, 380],
    ["Primer for Glass, Metal and Plastic", B, 24, W, 972, XM, 430],
    ["__PRAVOUGAONIK__", '', 74, [246, 246, 246], 1042, XM, 420, 6],
    ["DICHEM", B, 34, GD, 1028, 515, 180],
    ["www.dichemitaly.com", B, 15, RD, 1021, 718, 190],
    ["dichem@dichem.it", B, 15, GD, 1040, 718, 190],
    ["Via Masullo II Trav. Privata - 80010 Quarto (Napoli)", R, 12, [30, 30, 30], 1066, XM, 400],
]

# Master Remover 750 ml: tekst poravnat levo kao na etiketi, savijen; levo x 373
XR = 373; NV = [32, 55, 125]; TK = [35, 35, 45]; WR = 583
CYL_R = {"cx": 626.8, "r": 396.7, "b": [[228, 18], [1217, 77]]}
d1 = "Semi-fluid ready-to-use liquid, indicated for the removal of grease, sludge and"
d2 = "carbonized dirt deposits from metal surfaces."
s1 = sx_za(d1, IR, 18, WR)
def zastava_red(code, y, bold, reg):
    xb = XR + 26
    wb = sirina(bold, IB, 16, s1)
    return [["__ZASTAVA__", code, 12, [0, 0, 0], y - 5, XR, 18],
            [bold, IB, 16, TK, y, xb, None, s1, 'l'],
            [reg, IR, 16, TK, y, xb + wb + 5, None, s1, 'l']]
REMOVER = [
    ["MASTER REMOVER", IR, 64, NV, 763, XR, None, sx_za("MASTER REMOVER", IR, 64, 577), 'l'],
    [d1, IR, 18, TK, 811, XR, None, s1, 'l'],
    [d2, IR, 18, TK, 835, XR, None, s1, 'l'],
] + zastava_red('it', 906, "Intruzioni per l'uso:", "Consultare scheda tecnica") \
  + zastava_red('uk', 935, "Instructions for use:", "See technical data sheet") \
  + zastava_red('fr', 961, "Mode d'emploi:", "Voir fiche technique") + [
    ["PROFESSIONAL USE ONLY", IBI, 16, TK, 991, XR, None, s1, 'l'],
    ["750ml", IB, 76, [20, 20, 22], 1083, XR, None, 0.92, 'l'],
    ["\u212e", IR, 76, [20, 20, 22], 1083, XR + sirina("750ml", IB, 76) + 22, None, 0.92, 'l'],
]

# DichemSpray 400 ml: kurzivni natpis u srebrnom pravougaoniku (x 450–805, y 822–1037), savijen po valjku
# font sličan rukopisu sa limenke: Yellowtail (fontovi/); srebrni čep: prebojaj_cep_srebrni.py
YT = S + 'fontovi/Yellowtail-Regular.woff'
XD = 627; KD = [24, 24, 24]
CYL_D = {"cx": 626.5, "r": 197.5, "b": [[825, 15], [1037, 24]]}
def dichem(*redovi):  # (tekst, y, px)
    return [[t, YT, px, KD, y, XD, 325, 1.0] for t, y, px in redovi]
BUMPER_900 = dichem(("Bumper Paint", 900, 66), ("900", 980, 72))
BLACK_MATT_910 = dichem(("Black Matt", 900, 66), ("910", 980, 72))
SILVER_920 = dichem(("Silver", 874, 62), ("for wheels", 932, 62), ("920", 998, 68))

# Antistatic Tack Rag (kesa, ravna): tekst kao na pravoj kesi (fotografija radnja-46.jpg)
# levo ispod loga ANTISTATIC / TACK RAG; desno od crvene pruge sivo-bele „pilule“ do šava kese (x 1162)
PR = [0, 0, 0]
def crvena_desno(y):  # desna ivica crvene pruge (izmereno na šablonu)
    pts = [(800, 973), (850, 957), (900, 938), (950, 917), (1000, 892), (1050, 858)]
    for (ya, xa), (yb, xb) in zip(pts, pts[1:]):
        if y <= yb: return xa + (xb - xa) * (y - ya) / (yb - ya)
    return pts[-1][1]
def pilula(txt, y, h=42, desno=1162):
    levo = crvena_desno(y - h / 2) + 30
    sred = (levo + desno) / 2
    return [["__PRAVOUGAONIK__", '', h, [226, 226, 228], y, sred, desno - levo, h / 2],
            ["__PRAVOUGAONIK__", '', h, [226, 226, 228], y, (sred + desno) / 2, desno - sred, 0],
            [txt, B, 22, [28, 28, 30], y, sred + 4, desno - levo - 26, 0.8]]
TACK_RAG = [
    ["ANTISTATIC", BI, 52, [238, 238, 238], 832, 236, None, 0.78, 'l'],
    ["TACK RAG", BI, 106, [242, 242, 242], 934, 214, None, 0.78, 'l'],
] + pilula("CAR PAINT", 848) + pilula("AUTOMOBILE", 902) + pilula("GENERAL CLEANING", 956) + pilula("DUSTING", 1010)

# Unihard 500 / 600 (herteri) i Acrilux 500 Plus (= „MS 500 lak“), pravougaone limenke 0,5 / 1 / 2,5 L, prednja strana ravna.
# Fotografija pravih limenki nema; tekst je sa sajta proizvođača dichemitaly.com (IT i EN opis, šifre),
# raspored kao na pravoj Master etiketi Acrimatt (COD gore desno, naziv, engleski pa italijanski red, linije između).
# Šifre: Unihard 500 lento 39.795 / standard 39.796 / rapido 39.797; Unihard 600 standard 39.786 / rapido 39.787; Acrilux 500 Plus 36.319.
BRZINA = {"spori": ("SLOW - LENTO", "39.795", "39.785"), "normal": ("STANDARD", "39.796", "39.786"), "brzi": ("FAST - RAPIDO", "39.797", "39.787")}
OPIS = {"500": ("UNIVERSAL HARDENER FOR MEDIUM/HIGH SOLID", "CATALIZZATORE UNIVERSALE PER MEDIO/ALTO SOLIDO"),
        "600": ("UNIVERSAL HARDENER FOR ULTRA/HIGH SOLID", "CATALIZZATORE UNIVERSALE PER ULTRA/ALTO SOLIDO")}

def unihard(br, brzina, lit):
    """br '500'/'600', brzina 'spori'/'normal'/'brzi', lit '0,5' / '1' / '2,5'."""
    sp, c500, c600 = BRZINA[brzina]
    cod = f"COD. {c500 if br == '500' else c600}/{lit}LT"
    en, it = OPIS[br]
    return redovi(lit, cod, f"UNIHARD {br}", sp, en, it)

def acrilux():
    return redovi("1", "COD. 36.319/1LT", "ACRILUX 500 PLUS", "ANTI-SCRATCH",
                  "2K MEDIUM SOLID CLEAR ACRYLIC TOPCOAT 2:1", "VERNICE TRASPARENTE ACRILICA BICOMPONENTE")

def redovi(lit, cod, naziv, drugi, en, it):
    if lit == "1":      # kao Acrimatt: zelena zona y 835–1062, sredina x 637
        x = 637
        return [[cod, B, 17, K, 838, 880], [naziv, B, 56, K, 876, x, 540], [drugi, B, 34, K, 924, x, 540],
                [L, '', 3, K, 952, x, 590], [en, B, 21, K, 972, x, 580], [L, '', 3, K, 993, x, 590], [it, B, 21, K, 1013, x, 580]]
    if lit == "0,5":    # zelena zona ispod luka (levo od y ~805) do MADE IN ITALY (y ~1045); znak za reciklažu uklonjen sa šablona
        x = 628
        return [[cod, B, 17, K, 790, 930], [naziv, B, 64, K, 852, x, 560], [drugi, B, 38, K, 908, x, 560],
                [L, '', 3, K, 940, x, 640], [en, B, 22, K, 962, x, 620], [L, '', 3, K, 984, x, 640], [it, B, 22, K, 1006, x, 620]]
    # 2,5 L: niska široka limenka, malo mesta između luka (y ~830 levo) i MADE IN ITALY (y 942)
    x = 630
    return [[cod, B, 17, K, 720, 990], [f"{naziv}  {drugi}", B, 46, K, 862, x, 640],
            [en, B, 19, K, 899, x, 640], [it, B, 19, K, 925, x, 640]]

# Sigil Metal (= „Diht masa K+D“), kartuša 310 ml: beli tekst na tamnozelenom, savijen po valjku; raspored kao na staroj
# fotografiji prave Master kartuše Sigil Glass (git 9c48c02^: images/proizvodi/master-sigil-glass.png): naziv ispod loga,
# opis na engleskom, „Cod. ...“ iznad MADE IN ITALY. Opis i šifre sa dichemitaly.com (Black 34.451, Grey 34.450, White 34.452).
XS = 626
CYL_S = {"cx": 626, "r": 98, "b": [[600, 15], [1216, 36]]}
def sigil_metal(boja, cod):
    return [["SIGIL METAL", B, 34, W, 702, XS, 176],
            ["High Performance", B, 22, W, 768, XS, 172], ["Polyurethane", B, 22, W, 797, XS, 172],
            ["Sealant", B, 22, W, 826, XS, 172], ["Overpaintable", B, 22, W, 855, XS, 172],
            [boja, B, 30, W, 925, XS, 172], [f"Cod. {cod}", B, 17, W, 1036, XS]]

UNIHARD_JOBS = [('sablon-master-0.5l.webp', '0,5', '05l'), ('sablon-master-1l-pravougaona-plavi-cep.webp', '1', '1l'), ('sablon-master-2.5l.webp', '2,5', '25l')]

JOBS = [
    ('sablon-master-tack-rag-kesa.webp', 'master-tack-rag.webp', None, TACK_RAG),
    ('sablon-master-dichemspray-crni-cep.webp', 'master-dichemspray-bumper-900.webp', CYL_D, BUMPER_900),
    ('sablon-master-dichemspray-crni-cep.webp', 'master-dichemspray-black-matt-910.webp', CYL_D, BLACK_MATT_910),
    ('sablon-master-dichemspray-srebrni-cep.webp', 'master-dichemspray-silver-920.webp', CYL_D, SILVER_920),
    ('sablon-master-bocica-mp400.webp', 'master-mp400-30ml.webp', CYL_M, MP400),
    ('sablon-master-remover-750ml.webp', 'master-remover-750ml.webp', CYL_R, REMOVER),
    ('sablon-master-body-sivi-cep.webp', 'master-body-grey-1kg.webp', CYL_B, body("COD. 34.300N/1KG", "BODY GREY", "ANTIROMBO GRIGIO", "ANTIGRAVILLON GRIS")),
    ('sablon-master-body-crni-cep.webp', 'master-body-black-1kg.webp', CYL_B, body("COD. 34.100N/1KG", "BODY BLACK", "ANTIROMBO NERO", "ANTIGRAVILLON NOIR")),
    ('sablon-master-kofa-4l.webp', 'master-converter-80-4l.webp', CYL_K, CONVERTER),
    ('sablon-master-1l-pravougaona-crveni-cep.webp', 'master-acrimatt-2k-hs-1l.webp', None, ACRIMATT),
    ('sablon-master-1l-pravougaona-beli-cep.webp', 'master-diplast-1l.webp', None, DIPLAST),
    ('sablon-master-1l-visoka-plavi-cep.webp', 'master-dimetal-normal-1l.webp', CYL_V, DIMETAL),
    ('sablon-master-1l-visoka-plavi-cep.webp', 'master-dimetal-spori-1l.webp', CYL_V, DIMETAL_SPORI),
    ('sablon-master-1l-visoka-plavi-cep.webp', 'master-dimetal-brzi-1l.webp', CYL_V, DIMETAL_BRZI),
    ('sablon-master-1l-visoka-plavi-cep.webp', 'master-diasil-voc-690-1l.webp', CYL_V, DIASIL),
]
for tpl, lit, oznaka in UNIHARD_JOBS:
    for brzina in ("spori", "normal", "brzi"):
        JOBS.append((tpl, f'master-unihard-500-{brzina}-{oznaka}.webp', None, unihard("500", brzina, lit)))
JOBS += [
    ('sablon-master-0.5l.webp', 'master-unihard-600-normal-05l.webp', None, unihard("600", "normal", "0,5")),
    ('sablon-master-0.5l.webp', 'master-unihard-600-brzi-05l.webp', None, unihard("600", "brzi", "0,5")),
    ('sablon-master-1l-pravougaona-plavi-cep.webp', 'master-acrilux-500-plus-1l.webp', None, acrilux()),
    ('sablon-master-kartusa-310ml.webp', 'master-sigil-metal-crna.webp', CYL_S, sigil_metal("BLACK", "34.451")),
    ('sablon-master-kartusa-310ml.webp', 'master-sigil-metal-siva.webp', CYL_S, sigil_metal("GREY", "34.450")),
    ('sablon-master-kartusa-310ml.webp', 'master-sigil-metal-bela.webp', CYL_S, sigil_metal("WHITE", "34.452")),
]

if __name__ == '__main__':
    for tpl, out, cyl, lines in JOBS:
        spec = {"lines": lines, "band": [800, 1100], "shade": False}
        if cyl:
            spec["cyl"] = cyl
        subprocess.run(['python3', S + 'sablon_tekst.py', S + tpl, OUT + out, json.dumps(spec, ensure_ascii=False)], check=True)
