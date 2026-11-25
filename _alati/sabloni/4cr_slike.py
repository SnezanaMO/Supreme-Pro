# Pravi sve 4CR slike proizvoda iz praznih šablona (tekst savijen po obliku ambalaže).
# Pokretanje iz korena projekta: python3 _alati/sabloni/4cr_slike.py
# Kesa 1155 (4cr-kesa-1155.webp) je ravna i pravi se posebno, bez savijanja.
import json, subprocess

B = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
R = '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'
S = '_alati/sabloni/'
OUT = 'images/proizvodi/'
O = [246, 72, 5]; K = [24, 24, 24]; W = [240, 240, 240]; W2 = [244, 244, 244]; G1 = [222, 222, 222]; G2 = [180, 180, 180]; G3 = [200, 200, 200]

# savijenost izmerena na šablonima: granica boja na etiketi i donja ivica ambalaže
CYL = {
    'kit':     {"cx": 626.5, "r": 484.5, "b": [[690, 19], [997, 52]]},
    'sprej':   {"cx": 626.0, "r": 188.0, "b": [[869, 50], [1217, 59]]},
    'flasa':   {"cx": 626.5, "r": 192.5, "b": [[793, 61], [1228, 82]]},
    'kartusa': {"cx": 626.5, "r": 201.5, "b": [[747, 7], [1224, 7]]},
    'lim1l':   {"cx": 626.0, "r": 320.0, "b": [[744, 38], [1184, 63]]},
    'lim250':  {"cx": 626.5, "r": 332.5, "b": [[887, 75], [1218, 82]]},
    'flasica': {"cx": 658.5, "r": 238.5, "b": [[909, 75], [1211, 98]]},
    'flasa05': {"cx": 628.0, "r": 223.0, "b": [[848, 62], [1150, 80]]},
    'niska':   {"cx": 624.0, "r": 418.0, "b": [[810, 114], [1166, 169]]},
}

def kit(num, name, eng, kg):
    return ('sablon-4cr-kit.webp', 'kit', [700, 960], [
        [num, B, 78, O, 748, 627], [name, B, 50, W2, 820, 627, 620], [eng, R, 30, G3, 866, 627, 620], [kg, B, 36, W2, 920, 627]])

def sprej(num, name, sub, eng, ml):
    lines = [[num, B, 96, K, 792, 627, 270]]
    if isinstance(name, tuple):  # naziv u dva reda
        lines += [[name[0], B, 38, W, 900, 627, 270], [name[1], B, 38, W, 941, 627, 270], [sub, R, 23, G1, 980, 627], [eng, R, 20, G2, 1014, 627, 250]]
    elif sub:
        lines += [[name, B, 37, W, 910, 627, 270], [sub, R, 25, G1, 950, 627], [eng, R, 20, G2, 990, 627, 250]]
    else:
        lines += [[name, B, 37, W, 910, 627, 270], [eng, R, 20, G2, 950, 627, 250]]
    lines += [[ml, B, 40, W, 1098, 627]]
    return ('sablon-4cr-sprej.webp', 'sprej', [880, 1120], lines)

def flasa(num, name, sub, eng):
    return ('sablon-4cr-flasa.webp', 'flasa', [810, 1150], [
        [num, B, 124, K, 682, 627, 300], [name, B, 40, W, 852, 627, 320], [sub, R, 28, G1, 894, 627, 320],
        [eng, R, 21, G2, 936, 627, 300], ["1000 ml", B, 46, W, 1108, 627]])

IR4 = '/usr/share/fonts/opentype/inter/Inter-Regular.otf'  # ima znak ℮
def zapremina(y):  # „℮ 1000 ml“: ℮ tanko, broj podebljan, zajedno centrirano; y = osnovna linija
    from PIL import ImageFont
    IB4 = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
    w1 = ImageFont.truetype(IR4, 44).getlength("\u212e") * 0.92
    w2 = ImageFont.truetype(IB4, 46).getlength("1000 ml") * 0.92
    x0 = 627 - (w1 + 12 + w2) / 2
    return [["\u212e", IR4, 44, W, y, x0, None, 0.92, 'l'], ["1000 ml", IB4, 46, W, y, x0 + w1 + 12, None, 0.92, 'l']]

def flasa5400(de, en, fr, nl, it, hu, art):
    """Pun tekst sa etikete 5400 (fotografija iz radnje 25.11.)."""
    L = [["5400", B, 124, K, 682, 627, 300],
         ["Steinschlagschutz", B, 38, W, 846, 627, 330],
         ["überlackierbar - " + de, B, 27, W, 882, 627, 330],
         ["Stone Chip Protection paintable " + en, R, 19, [228, 228, 228], 916, 627, 330],
         ["Anti Gravillons " + fr, R, 19, [228, 228, 228], 940, 627, 330],
         ["Carosseriebescherming " + nl, R, 19, [228, 228, 228], 964, 627, 330],
         ["Protezione Anti Pietra " + it, R, 19, [228, 228, 228], 988, 627, 330],
         ["Kőfelverődésvédő " + hu, R, 19, [228, 228, 228], 1012, 627, 330]]
    if art:
        L.append(["Art.-Nr. " + art, R, 18, [228, 228, 228], 1056, 627])
    L += [["Inh./Cont.:", R, 18, [228, 228, 228], 1078, 627],
          ] + zapremina(1131)
    return ('sablon-4cr-flasa.webp', 'flasa', [810, 1150], L)

def lim1l(num, name, sub, eng):
    L = [[num, B, 126, K, 645, 627, 460], [name, B, 50, W, 812, 627, 460]]
    L += [[sub, R, 34, G1, 860, 627, 460], [eng, R, 26, G2, 904, 627, 460]] if sub else [[eng, R, 34, [210, 210, 210], 860, 627, 460]]
    L += [["1 Liter", B, 54, W, 1078, 627]]
    return ('sablon-4cr-limenka-1l-srebrna.webp', 'lim1l', [760, 1130], L)

def lim250(num, sub, eng):
    return ('sablon-4cr-limenka-250ml-srebrna.webp', 'lim250', [905, 1100], [
        [num, B, 94, K, 802, 627, 420], ["Universal Härter", B, 44, W, 948, 627, 460], [sub, R, 30, G1, 991, 627, 460],
        [eng, R, 23, G2, 1027, 627, 460], ["250 ml", B, 48, W, 1126, 627]])

JOBS = {
    '4cr-kit-2030.webp': kit("2030", "Kunststoffspachtel", "Bodyfiller for plastic parts", "1 kg"),
    '4cr-kit-2100.webp': kit("2100", "Glasspachtel", "Fiberglass putty", "1,8 kg"),
    '4cr-kit-2310.webp': kit("2310", "V-Multispachtel", "V-Multifunctional filler", "2 kg"),
    '4cr-kit-2355.webp': kit("2355", "Multi Soft Spachtel blau", "Multifunctional soft putty blue", "1,6 kg"),
    '4cr-kit-2370.webp': kit("2370", "Multi Spachtel orange", "Multifunctional putty orange", "1,5 kg"),
    '4cr-sprej-5400-crna.webp': sprej("5400", ("Steinschlagschutz", "Spray"), "überlackierbar · schwarz", "Stone chip protection · black", "500 ml"),
    '4cr-sprej-5400-siva.webp': sprej("5400", ("Steinschlagschutz", "Spray"), "überlackierbar · grau", "Stone chip protection · grey", "500 ml"),
    '4cr-sprej-7404.webp': sprej("7404", "Dickschichtfüller", "dunkelgrau", "High build filler · dark grey", "500 ml"),
    '4cr-sprej-7405.webp': sprej("7405", "Primer Spray", "grau", "Primer spray · grey", "400 ml"),
    '4cr-sprej-7445.webp': sprej("7445", "Bumper Paint Spray", "schwarz", "Bumper paint spray · black", "400 ml"),
    '4cr-sprej-7460.webp': sprej("7460", "2K-HS-Löser Spray", None, "2K-HS fade-out thinner spray", "400 ml"),
    '4cr-flasa-5300.webp': flasa("5300", "Hohlraumkonservierung", "braun", "Cavity Protection brown"),
    '4cr-flasa-5400-bijela.webp': flasa5400("weiß", "white", "blanc", "wit", "bianco", "fehér", None),
    '4cr-flasa-5400-crna.webp': flasa5400("schwarz", "black", "noir", "zwart", "nero", "fekete", "6.5400.1002"),
    '4cr-flasa-5400-siva.webp': flasa5400("grau", "grey", "gris", "grijs", "grigio", "szürke", None),
    '4cr-kartusa-5625.webp': ('sablon-4cr-kartusa.webp', 'kartusa', [750, 1140], [
        ["5625", B, 116, K, 670, 627, 280], ["2K-PU-Kunststoffkleber", B, 38, W, 814, 627, 320], ["1,5 Min.", R, 28, G1, 858, 627],
        ["2K-PU Plastic Glue · 1,5 min.", R, 21, G2, 898, 627, 300], ["63 g", B, 46, W, 1086, 627]]),
    '4cr-herter-0407-1-1l.webp': lim1l("0407-1", "Universal Härter", "extra kurz", "Universal hardener · extra fast"),
    '4cr-herter-0407-2-1l.webp': lim1l("0407-2", "Universal Härter", "kurz", "Universal hardener · fast"),
    '4cr-herter-0407-3-1l.webp': lim1l("0407-3", "Universal Härter", "standard", "Universal hardener · standard"),
    '4cr-0610-1l.webp': lim1l("0610", "Silikonentferner", None, "Silicone Remover"),
    '4cr-herter-0407-2-250ml.webp': lim250("0407-2", "kurz", "Universal hardener · fast"),
    '4cr-herter-0407-3-250ml.webp': lim250("0407-3", "standard", "Universal hardener · standard"),
    '4cr-flasica-5122.webp': ('sablon-4cr-flasica-30ml.webp', 'flasica', [920, 1180], [
        ["5122", B, 78, O, 968, 655, 330], ["Glass Primer", B, 44, W2, 1040, 655, 380], ["30 ml", B, 42, W2, 1135, 655]]),
    '4cr-flasa-0410.webp': ('sablon-4cr-flasa-500ml-srebrna.webp', 'flasa05', [870, 1120], [
        ["0410", B, 64, K, 806, 627, 200], ["2K-Härter", B, 44, W, 905, 627, 380], ["für Washprimer", R, 30, G1, 948, 627, 380],
        ["2K-Hardener for Wash primer", R, 22, G2, 984, 627, 360], ["0,5 Liter", B, 44, W, 1095, 627]]),
    '4cr-limenka-0451-1.webp': ('sablon-4cr-limenka-500ml-niska.webp', 'niska', [830, 1090], [
        ["0451-1", B, 90, K, 748, 625, 420], ["2K-EP-Härter", B, 54, W, 870, 625, 560], ["extra kurz", R, 36, G1, 918, 625],
        ["2K-EP-Hardener · extra fast", R, 27, G2, 962, 625, 520], ["500 ml", B, 54, W, 1060, 625]]),
}

if __name__ == '__main__':
    for out, (tpl, shape, band, lines) in JOBS.items():
        spec = {"lines": lines, "band": band, "cyl": CYL[shape]}
        subprocess.run(['python3', S + 'sablon_tekst.py', S + tpl, OUT + out, json.dumps(spec, ensure_ascii=False)], check=True)
