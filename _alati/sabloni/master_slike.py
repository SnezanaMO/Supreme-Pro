# Pravi Master slike proizvoda: tačan tekst sa fotografija iz radnje na ChatGPT limenkama.
# Pokretanje iz korena projekta: python3 _alati/sabloni/master_slike.py
import json, subprocess

B = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
BI = '/usr/share/fonts/truetype/liberation/LiberationSans-BoldItalic.ttf'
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
DIMETAL = [
    ["COD. 82.302/1LT", B, 15, K, 838, 740],
    ["DIMETAL", B, 70, K, 884, XV, 360],
    ["DILUENTE PER METALLIZZATI NORMALE", B, 21, K, 934, XV, 390],
    [L, '', 3, K, 950, XV, 400],
    ["THINNER FOR METALLIC PAINT STANDARD", B, 21, K, 967, XV, 390],
    [L, '', 3, K, 983, XV, 400],
    ["DILUANT POUR METALLISES STANDARD", B, 21, K, 1000, XV, 390],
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

JOBS = [
    ('sablon-master-body-sivi-cep.webp', 'master-body-grey-1kg.webp', CYL_B, body("COD. 34.300N/1KG", "BODY GREY", "ANTIROMBO GRIGIO", "ANTIGRAVILLON GRIS")),
    ('sablon-master-body-crni-cep.webp', 'master-body-black-1kg.webp', CYL_B, body("COD. 34.100N/1KG", "BODY BLACK", "ANTIROMBO NERO", "ANTIGRAVILLON NOIR")),
    ('sablon-master-kofa-4l.webp', 'master-converter-80-4l.webp', CYL_K, CONVERTER),
    ('sablon-master-1l-pravougaona-crveni-cep.webp', 'master-acrimatt-2k-hs-1l.webp', None, ACRIMATT),
    ('sablon-master-1l-pravougaona-beli-cep.webp', 'master-diplast-1l.webp', None, DIPLAST),
    ('sablon-master-1l-visoka-plavi-cep.webp', 'master-dimetal-1l.webp', CYL_V, DIMETAL),
]

if __name__ == '__main__':
    for tpl, out, cyl, lines in JOBS:
        spec = {"lines": lines, "band": [800, 1100], "shade": False}
        if cyl:
            spec["cyl"] = cyl
        subprocess.run(['python3', S + 'sablon_tekst.py', S + tpl, OUT + out, json.dumps(spec, ensure_ascii=False)], check=True)
