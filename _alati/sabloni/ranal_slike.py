# Ranal: prazne ChatGPT limenke sa logom (sablon-ranal-professional.webp, sablon-ranal-herter.webp, sablon-ranal-eco.webp)
# + tekst sa starih fotografija pravih limenki (natpis, odnos, prevodi). Tekst savijen po valjku.
# Pokretanje iz korena projekta: python3 _alati/sabloni/ranal_slike.py
import sys, colorsys
import numpy as np
from PIL import Image

S = '_alati/sabloni/'
OUT = 'images/proizvodi/'
sys.path.insert(0, S)
from sablon_tekst import cylinder
from farecla_slike import Sloj, SC, N

B = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
R = '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'
DB = '/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf'
DX = '/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf'
GOLD = (226, 200, 142)
DARK = (26, 28, 46)
WH = (236, 236, 242)
X = 627
# savijenost izmerena na šablonima (ivice zlatne/plave trake i dno limenke)
CYL = {
    'professional': {"cx": 626, "r": 358, "b": [[160, 26], [1217, 108]]},
    'eco': {"cx": 628, "r": 365, "b": [[160, 26], [1217, 108]]},
    'herter': {"cx": 627.5, "r": 270, "b": [[609, 36], [1217, 61]]},
    'eco-herter': {"cx": 627.5, "r": 244.5, "b": [[177, 20], [1217, 86]]},
    'kit-zuti': {"cx": 625.5, "r": 568.5, "b": [[430, 95], [1062, 180]]},
    'kit-professional': {"cx": 625.5, "r": 572.5, "b": [[730, 150], [1073, 163]]},
}
TELO = {'professional': (150, 1160), 'eco': (150, 1160), 'herter': (150, 1165), 'eco-herter': (150, 1170),
        'kit-zuti': (400, 1000), 'kit-professional': (420, 1030)}

LAK_PREVODI = ["AKRYLOWY LAKIER BEZBARWNY", "АКРИЛОВЫЙ БЕСЦВЕТНЫЙ ЛАК", "AKRYLOVÝ BEZBARVÝ LAK", "AKRYLOVÝ BEZFAREBNÝ LAK",
               "ACRYL KLARLACK", "ESMALTE ACRÍLICO INCOLOR", "AKRILNI BEZBOJNI LAK", "LACA ACRÍLICA TRANSPARENTE",
               "VERNIS ACRYLIQUE INCOLORE", "VÄRITÖN AKRYYLILAKKA", "BESPALVIS AKRILINIS LAKAS"]
PRAJMER_PREVODI = ["PODKŁAD AKRYLOWY", "АКРИЛОВЫЙ ГРУНТ", "AKRYLOVÝ PLNIČ", "AKRYLOVÝ ZÁKLADNÝ NÁTER", "ACRYLGRUNDIERUNG",
                   "АКРИЛОВИЙ ГРУНТ", "BASE ACRÍLICA", "AKRILNI FILER"]
HERTER_LAK_PREVODI = ["UTWARDZACZ DO LAKIERU AKRYLOWEGO", "ОТВЕРДИТЕЛЬ ДЛЯ АКРИЛОВОГО ЛАКА", "TUŽIDLO DO AKRYLOVÉHO LAKU",
                      "TVRDIDLO PRE AKRYLOVÝ LAK", "HÄRTER FÜR ACRYLLACK", "ENDURECEDOR PARA VERNIZ ACRÍLICO",
                      "ENDURECEDOR PARA LACA ACRÍLICA", "DURCISSEUR POUR VERNIS ACRYLIQUE", "HÄRDARE AKRYLLACK", "AKRILINIS KIETIKLIS"]
HERTER_PRAJMER_PREVODI = ["UTWARDZACZ DO PODKŁADU AKRYLOWEGO", "ОТВЕРДИТЕЛЬ ДЛЯ АКРИЛОВОГО ГРУНТА", "TUŽIDLO DO AKRYLOVÉHO PLNIČE",
                          "TVRDIDLO PRE AKRYLOVÝ NÁTER", "HÄRTER FÜR ACRYLGRUNDIERUNG", "ENDURECEDOR PARA BASES ACRÍLICAS"]


def kutija(s, t, px, cy, w_max):
    """„PROFESSIONAL“ u tankom tamnom okviru na zlatnoj traci"""
    s.text(t, DX, px, DARK, X, cy, maxw=w_max, sx=1.04)
    sl = Sloj()
    sl.text(t, DX, px, DARK, X, cy, maxw=w_max, sx=1.04)
    bb = sl.im.getbbox()
    pad = 9 * SC
    s.d.rectangle([bb[0] - pad, bb[1] - pad, bb[2] + pad, bb[3] + pad], outline=DARK, width=int(2.2 * SC))


def prevodi(s, redovi, y0, korak, px, boja=WH, maxw=430):
    for i, t in enumerate(redovi):
        s.text(t, R, px, boja, X, y0 + i * korak, maxw=maxw, sx=0.9)


def professional_lak(odnos):
    s = Sloj()
    # zlatne trake na šablonu (sredina): široka 654–738, tamna linija 740–748, uža 750–792
    kutija(s, "PROFESSIONAL", 40, 696, 470)
    s.text("ACRYL CLEAR COAT", DX, 34, DARK, X, 771, maxw=560, sx=1.02)
    s.text(odnos, DX, 40, GOLD, X, 834)
    prevodi(s, LAK_PREVODI, 872, 21, 16.5)
    return s


def professional_prajmer():
    s = Sloj()
    kutija(s, "PROFESSIONAL", 40, 696, 470)
    s.text("ACRYL PRIMER", DX, 36, DARK, X, 771, maxw=520, sx=1.04)
    s.text("3:1 HS", DX, 40, GOLD, X, 834)
    prevodi(s, PRAJMER_PREVODI, 874, 24, 18)
    return s


def herter(naslov3, odnos, redovi):
    s = Sloj()
    kutija(s, "PROFESSIONAL", 30, 637, 360)
    s.text("HARDENER", DX, 44, DARK, X, 690, maxw=390, sx=1.02)
    s.text(naslov3, DX, 22, DARK, X, 735, maxw=380)
    s.text(odnos, DX, 38, GOLD, X, 806)
    prevodi(s, redovi, 846, 22, 15.5, maxw=380)
    return s


def eco_lak():
    s = Sloj()
    s.text("ECO", DX, 118, (246, 246, 248), 340, 545, left=True)
    s.text("ACRYL", DX, 52, (246, 246, 248), 344, 637, left=True)
    s.text("CLEAR COAT", DX, 52, (246, 246, 248), 344, 697, left=True, maxw=540)
    s.rect(330, 740, 930, 786, (238, 128, 52))
    s.text("AKRYLOWY LAKIER BEZBARWNY", B, 22, (24, 24, 30), 344, 763, left=True, maxw=470)
    s.text("2:1", DX, 30, (24, 24, 30), 905, 763)
    for i, t in enumerate(["Бесцветный акриловый лак", "Akrylový bezbarvý lak", "Akrylový bezfarebný lak", "Acryl Klarlack",
                           "Лак акриловий безбарвний", "Esmalte acrílico incolor", "Akrilni bezbojni lak",
                           "Laca acrílica transparente", "Vernis acrylique incolore", "Bespalvis akrilinis lakas"]):
        sl = Sloj()
        sl.text(t, R, 19, (236, 236, 240), 10, 100, left=True)
        g = sl.im.crop(sl.im.getbbox())
        s.im.alpha_composite(g, (int(915 * SC - g.size[0]), int((818 + i * 25) * SC - g.size[1] / 2)))
    # uspravni natpis CLEAR COAT svetloplavo uz levu ivicu
    u = Sloj()
    u.text("CLEAR COAT", DX, 62, (70, 175, 230), X, X)
    g = u.im.crop(u.im.getbbox()).rotate(90, expand=True)
    s.im.alpha_composite(g, (int(300 * SC - g.size[0] / 2), int(820 * SC - g.size[1] / 2)))
    return s


def prebojaj_dno(base, od_y, nova_nijansa):
    """donji prelaz boje (ljubičasti / narandžasti) -> druga nijansa, svetlina i zasićenost ostaju"""
    a = np.asarray(base).astype(np.float32) / 255
    out = a.copy()
    H = a.shape[0]
    for y in range(od_y, H):
        row = a[y]
        for x in np.where(row[:, 3] > 0)[0]:
            r, g, b = row[x, :3]
            h, l, s_ = colorsys.rgb_to_hls(r, g, b)
            if s_ > 0.25 and l > 0.08 and l < 0.92:
                out[y, x, :3] = colorsys.hls_to_rgb(nova_nijansa, l, s_)
    return Image.fromarray((out * 255).astype(np.uint8), 'RGBA')


def senka(base, y0, y1):
    a = np.asarray(base).astype(np.float32)
    L = (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2])[y0:y1].mean(0)
    tel = L > 0
    return np.clip(L / max(1, np.percentile(L[tel], 97)), 0.55, 1.0) * 0.25 + 0.78


def napravi(vrsta, sloj, base=None):
    base = base or Image.open(S + f'sablon-ranal-{vrsta}.webp').convert('RGBA')
    la = np.asarray(cylinder(sloj.gotov(), CYL[vrsta])).astype(np.float32)
    la[..., :3] *= senka(base, 300, 560)[None, :, None]
    a = np.asarray(base).astype(np.float32)
    ys = np.arange(N)[:, None]
    t0, t1 = TELO[vrsta]
    la[..., 3] *= (a[..., 3] / 255.0) * ((ys > t0) & (ys < t1))
    out = base.copy()
    out.alpha_composite(Image.fromarray(np.clip(la, 0, 255).astype(np.uint8), 'RGBA'))
    return out


def set_dve(velika, mala, izlaz):
    """kao fotografija seta: mala limenka (herter) levo napred, velika desno"""
    c = Image.new('RGBA', (N, N), (0, 0, 0, 0))
    v = velika.crop(velika.getbbox()); m = mala.crop(mala.getbbox())
    v = v.resize((int(v.size[0] * 1060 / v.size[1]), 1060), Image.LANCZOS)
    m = m.resize((int(m.size[0] * 700 / m.size[1]), 700), Image.LANCZOS)
    c.alpha_composite(v, (N - v.size[0] - 70, 1200 - v.size[1]))
    c.alpha_composite(m, (90, 1230 - m.size[1]))
    c.save(OUT + izlaz, 'WEBP', quality=92, method=6)
    print('sačuvano', OUT + izlaz)


def sacuvaj(im, izlaz):
    im.save(OUT + izlaz, 'WEBP', quality=92, method=6)
    print('sačuvano', OUT + izlaz)


KIT_PREVODI = ["Полиэфирная шпатлевка | Polyesterový tmel | Polyesterspachtel | Поліефірна шпаклівка",
               "Massa poliéster | Poliesterinis glaistas | Poliesterski kit | Masilla de poliéster | Mastic polyester"]


def kit_zuti(naziv):
    """Profi / Alu / Glass Micro: žuta limenka, uspravno FILLER na žutom, naziv i prevodi na crnom"""
    s = Sloj()
    s.rect(200, 588, 340, 965, (250, 214, 22))
    u = Sloj()
    u.text("FILLER", DX, 104, (20, 20, 22), X, X)
    g = u.im.crop(u.im.getbbox()).rotate(90, expand=True)
    s.im.alpha_composite(g, (int(272 * SC - g.size[0] / 2), int(790 * SC - g.size[1] / 2)))
    s.text(naziv, DX, 56, (246, 246, 248), 362, 686, left=True)
    s.text("POLYESTER FILLER", DX, 29, (246, 246, 248), 364, 735, left=True)
    s.text("SZPACHLÓWKA POLIESTROWA", DX, 29, (246, 246, 248), 364, 771, left=True, maxw=680)
    for i, t in enumerate(KIT_PREVODI):
        s.text(t, R, 15, (232, 232, 236), 364, 802 + i * 18, left=True, maxw=720)
    return s


def kit_professional():
    s = Sloj()
    # zlatna traka na šablonu: sredina 763–839
    kutija(s, "PROFESSIONAL", 34, 801, 460)
    s.text("POLYESTER FILLER", DX, 28, GOLD, X, 860, maxw=520)
    s.text("3 in 1", DX, 60, GOLD, 575, 920)
    for i, t in enumerate(["FINISHING", "FILLING", "REINFORCING"]):
        s.text(t, DX, 16, GOLD, 680, 902 + i * 19, left=True)
    for i, t in enumerate(["Полиэфирная шпатлевка | Szpachla poliestrowa | Polyesterový tmel | Polyesterikitti | Поліефірна шпаклівка",
                           "Massa poliéster | Poliesterinis glaistas | Poliesterski kit | Masilla de poliéster | Mastic polyester"]):
        s.text(t, R, 14, WH, X, 968 + i * 18, maxw=720)
    return s


def desno(s, redovi, x_desno, y0, korak, px):
    for i, t in enumerate(redovi):
        sl = Sloj()
        sl.text(t, R, px, (236, 236, 240), 10, 100, left=True)
        g = sl.im.crop(sl.im.getbbox())
        s.im.alpha_composite(g, (int(x_desno * SC - g.size[0]), int((y0 + i * korak) * SC - g.size[1] / 2)))


def eco_herter():
    s = Sloj()
    u = Sloj()
    u.text("HARDENER", DX, 56, (70, 175, 230), X, X)
    g = u.im.crop(u.im.getbbox()).rotate(90, expand=True)
    s.im.alpha_composite(g, (int(418 * SC - g.size[0] / 2), int(790 * SC - g.size[1] / 2)))
    Wt = (246, 246, 248)
    s.text("FOR", DX, 24, Wt, 462, 448, left=True)
    s.text("ECO", DX, 86, Wt, 460, 515, left=True)
    s.text("ACRYL CLEAR COAT", DX, 27, Wt, 462, 580, left=True, maxw=380)
    s.text("UTWARDZACZ", DX, 33, Wt, 462, 632, left=True)
    s.text("DO AKRYLOWEGO LAKIERU", DX, 18, Wt, 462, 667, left=True)
    s.text("BEZBARWNEGO", DX, 18, Wt, 462, 690, left=True)
    s.rect(455, 712, 860, 746, (205, 212, 222))
    s.text("2:1", DX, 26, (24, 24, 30), 828, 729)
    desno(s, ["Отвердитель для акрилового лака", "Tužidlo do akrylového laku", "Tvrdidlo pre akrylový lak", "Härter für Acryllack",
              "Endurecedor para verniz acrílico", "Endurecedor para laca acrílica", "Durcisseur pour vernis acrylique",
              "Akrilinis kietiklis"], 848, 784, 27, 18)
    return s


def eco_prajmer():
    s = Sloj()
    Wt = (246, 246, 248)
    s.text("ECO", DX, 118, Wt, 340, 545, left=True)
    s.text("ACRYL PRIMER", DX, 52, Wt, 344, 637, left=True, maxw=560)
    s.text("PODKŁAD AKRYLOWY", DX, 30, Wt, 344, 690, left=True)
    s.rect(330, 712, 930, 742, (226, 46, 50))
    s.text("5:1", DX, 26, Wt, 900, 727)
    desno(s, ["Акриловый грунт | Akrylový plnič", "Akrylový základný náter", "Acrylgrundierung | Akril Grunti",
              "Акриловий грунт | Base acrílica", "Akrilni filer | Imprimación acrílica", "Primaire acrylique | Akrilo gruntas"],
          915, 784, 27, 20)
    u = Sloj()
    u.text("ACRYL PRIMER", DX, 58, (70, 175, 230), X, X)
    g = u.im.crop(u.im.getbbox()).rotate(90, expand=True)
    s.im.alpha_composite(g, (int(300 * SC - g.size[0] / 2), int(800 * SC - g.size[1] / 2)))
    return s


def prebojaj_traku(base, rgb):
    """ljubičasta traka žute limenke kita -> boja drugog kita (Alu siva, Glass Micro tirkizna)"""
    a = np.asarray(base).astype(np.float32)
    m = (a[..., 0] > 60) & (a[..., 2] > 110) & (a[..., 1] < 90) & (a[..., 2] > a[..., 1] + 50) & (a[..., 3] > 0)
    L = 0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]
    k = L / np.median(L[m])
    a[..., :3][m] = np.clip(np.array(rgb, np.float32)[None, :] * k[m][:, None], 0, 255)
    return Image.fromarray(a.astype(np.uint8), 'RGBA')


if __name__ == '__main__':
    sacuvaj(napravi('professional', professional_lak("2:1 HS")), 'ranal-professional-clear-coat-hs.webp')
    sacuvaj(napravi('herter', herter("FOR ACRYL CLEAR COAT", "2:1 VHS", HERTER_LAK_PREVODI)), 'ranal-professional-herter-vhs.webp')
    sacuvaj(napravi('eco', eco_lak()), 'ranal-eco-clear-coat.webp')
    # Professional Acryl Primer 3:1 HS sa herterom: obe limenke sa plavim dnom
    pv = prebojaj_dno(Image.open(S + 'sablon-ranal-professional.webp').convert('RGBA'), 820, 0.62)
    ph = prebojaj_dno(Image.open(S + 'sablon-ranal-herter.webp').convert('RGBA'), 780, 0.62)
    set_dve(napravi('professional', professional_prajmer(), pv),
            napravi('herter', herter("FOR ACRYL PRIMER", "3:1 HS", HERTER_PRAJMER_PREVODI), ph),
            'ranal-professional-acryl-primer-set.webp')
    # Eco Acryl Primer 5:1 sa herterom: kao na staroj fotografiji (Eco prajmer + Professional herter 3:1 HS)
    set_dve(napravi('eco', eco_prajmer()),
            napravi('herter', herter("FOR ACRYL PRIMER", "3:1 HS", HERTER_PRAJMER_PREVODI), ph),
            'ranal-eco-acryl-primer-set.webp')
    sacuvaj(napravi('eco-herter', eco_herter()), 'ranal-eco-herter.webp')
    kz = Image.open(S + 'sablon-ranal-kit-zuti.webp').convert('RGBA')
    sacuvaj(napravi('kit-zuti', kit_zuti("PROFI"), kz), 'ranal-kit-profi.webp')
    sacuvaj(napravi('kit-zuti', kit_zuti("ALU"), prebojaj_traku(kz, (84, 90, 104))), 'ranal-kit-alu.webp')
    sacuvaj(napravi('kit-zuti', kit_zuti("GLASS MICRO"), prebojaj_traku(kz, (74, 178, 166))), 'ranal-kit-glass-micro.webp')
    sacuvaj(napravi('kit-professional', kit_professional()), 'ranal-kit-professional-3u1.webp')
