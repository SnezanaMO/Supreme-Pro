# Nason: stare zvanične slike (uvećane i centrirane) + herter 0,5 L sa ispravljenim natpisom.
# sablon-nason-05l-crvena.webp = limenka N-5100/N-5000 bez broja i naziva (pozadina etikete obnovljena glatko).
# Natpis kao na N-5000 (zvanična slika): broj B 49, sx 0.86, y 419; naziv R 37, sx 0.87, y 456.5; x 297.
# Nazivi sa axalta.com/nason_gb: N-5000 HARDENER, N-5100 HARDENER SLOW, N-5200 HARDENER FAST.
# Pokretanje iz korena projekta: python3 _alati/sabloni/nason_slike.py
import sys
from PIL import Image
S = '_alati/sabloni/'
sys.path.insert(0, S)
from sablon_tekst import text_layer, cylinder  # noqa: E402

LB = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
LR = '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'
CYL = {"cx": 320, "r": 239, "b": [[284, 53], [618, 66]]}   # izmereno: donja ivica crne trake i dno limenke


def herter(broj, naziv, izlaz):
    base = Image.open(S + 'sablon-nason-05l-crvena.webp').convert('RGBA')
    lines = [[broj, LB, 49, [52, 36, 34], 419, 296.5, None, 0.86], [naziv, LR, 37, [58, 40, 38], 456.5, 297, None, 0.87]]
    lay = cylinder(text_layer(base.size, [tuple(l) for l in lines]), CYL)
    base.alpha_composite(lay)
    base.save('images/proizvodi/' + izlaz, 'WEBP', quality=94, method=6)
    print('sačuvano', izlaz)


# limenka 1 L sa poklopcem (narandžasta, N-3501): sablon-nason-1l-poklopac.webp; tekst centriran ispod loga „nason“ (x 558),
# raspored kao na staroj zvaničnoj slici (www ispod crvene linije, broj i naziv na sredini etikete);
# savijeno po izmerenoj limenci: crvena linija (y 431, b 73) i dno (y 1217, b 160), r 418.
CYL_1L = {"cx": 627, "r": 418, "b": [[431, 73], [1217, 160]]}
X1 = 558


def filer(broj, naziv, izlaz):
    base = Image.open(S + 'sablon-nason-1l-poklopac.webp').convert('RGBA')
    lines = [["www.nasonfinishes.com", LR, 30, [42, 32, 28], 481, X1, 312],
             [broj, LB, 79, [30, 21, 21], 742, X1, 300, 0.95],
             [naziv, LR, 58, [36, 26, 24], 812, X1, 310, 0.9]]
    lay = cylinder(text_layer(base.size, [tuple(l) for l in lines]), CYL_1L)
    base.alpha_composite(lay)
    base.save('images/proizvodi/' + izlaz, 'WEBP', quality=94, method=6)
    print('sačuvano', izlaz)


if __name__ == '__main__':
    herter("N-5200", "Hardener Fast", 'nason-n5200-05l.webp')
    filer("N-3501", "Filler Black", 'nason-n3501-1l.webp')
