# Pravi sve Standox slike proizvoda iz praznih šablona (tekst savijen po valjku limenke).
# Pokretanje iz korena projekta: python3 _alati/sabloni/standox_slike.py
import json, subprocess

B = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
R = '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'
N = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
G = [118, 170, 30]; BL = [40, 72, 155]; OR = [214, 100, 30]; PK = [200, 20, 70]; YG = [160, 172, 18]
Y = [120, 125, 130]; K = [28, 28, 28]
S = '_alati/sabloni/'
OUT = 'images/proizvodi/'

# limenka 1 L: sredina loga x 633; savijenost izmerena na zvaničnom šablonu (red „Wuppertal“ 23 px, dno 89 px)
X = 633
CYL_1L = {"cx": 627.5, "r": 325.5, "b": [[316, 23], [1217, 89]]}
def num(t): return [t, N, 93, K, 1021, X, 340, 1.05]

# herter 0,5 L: sredina loga x 625
XH = 625
CYL_H = {"cx": 629, "r": 302, "b": [[227, 4], [1216, 84]]}
def herter(big): return [["HÄRTER", B, 46, YG, 472, XH, 400], ["HARDENER", R, 32, Y, 514, XH], ["DURCISSEUR", R, 32, Y, 550, XH], [big, B, 62, [40, 40, 40], 1015, 610, 395]]

JOBS = [
    ('sablon-standox-1l-zelena.webp', 'standox-k9510-1l.webp', CYL_1L, [
        ["STANDOCRYL", B, 50, G, 575, X, 430], ["VOC-EASY-KLARLACK", B, 40, G, 622, X, 430],
        ["VOC EASY CLEAR", R, 34, Y, 664, X, 400], ["VERNIS VOC EASY", R, 34, Y, 702, X, 400], num("K9510")]),
    ('sablon-standox-1l-zelena.webp', 'standox-k9590-1l.webp', CYL_1L, [
        ["STANDOCRYL", B, 50, G, 572, X, 430], ["VOC-PERFORMANCE-PRO", B, 40, G, 617, X, 430], ["KLARLACK", B, 40, G, 660, X],
        ["CLEAR", R, 34, Y, 700, X], ["VERNIS", R, 34, Y, 736, X], num("K9590")]),
    ('sablon-standox-1l-plava.webp', 'standox-6500-1l.webp', CYL_1L, [
        ["STANDOFLEX", B, 50, BL, 572, X, 460], ["PLASTIK-REINIGER ANTISTATISCH", B, 36, BL, 617, X, 480],
        ["PLASTIC CLEANER ANTISTATIC", R, 32, Y, 658, X, 470], ["NETTOYANT PLASTIQUE ANTI-STATIQUE", R, 32, Y, 695, X, 470], num("6500")]),
    ('sablon-standox-1l-narandzasta.webp', 'standox-6600-1l.webp', CYL_1L, [
        ["SILIKON-ENTFERNER", B, 46, OR, 580, X, 460], ["SILICONE REMOVER", R, 34, Y, 628, X], ["NETTOYANT ANTI-SILICONE", R, 34, Y, 666, X, 460], num("6600")]),
    ('sablon-standox-1l-roze.webp', 'standox-k9600-1l.webp', CYL_1L, [
        ["STANDOCRYL", B, 50, PK, 572, X, 430], ["VOC-XTREME-PLUS", B, 40, PK, 617, X, 430], ["KLARLACK", B, 40, PK, 660, X],
        ["CLEAR", R, 34, Y, 700, X], ["VERNIS", R, 34, Y, 736, X], num("K9600")]),
    ('sablon-standox-1l-roze-crveni-cep.webp', 'standox-4580-1l.webp', CYL_1L, [
        ["XTREME HÄRTER", B, 48, PK, 580, X, 460], ["HARDENER", R, 34, Y, 628, X], ["DURCISSEUR", R, 34, Y, 666, X], num("4580")]),
    ('sablon-standox-herter-zuta.webp', 'standox-herter-10-20.webp', CYL_H, herter("VOC 10-20")),
    ('sablon-standox-herter-zuta.webp', 'standox-herter-20-30.webp', CYL_H, herter("VOC EASY 20-30")),
    ('sablon-standox-herter-zuta.webp', 'standox-herter-30-40.webp', CYL_H, herter("VOC EASY 30-40")),
]

if __name__ == '__main__':
    for tpl, out, cyl, lines in JOBS:
        spec = {"lines": lines, "band": [700, 1150], "shade": False, "cyl": cyl}
        subprocess.run(['python3', S + 'sablon_tekst.py', S + tpl, OUT + out, json.dumps(spec, ensure_ascii=False)], check=True)
