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
CYL = {"cx": 320, "r": 245, "b": [[380, 14], [470, 16]]}


def herter(broj, naziv, izlaz):
    base = Image.open(S + 'sablon-nason-05l-crvena.webp').convert('RGBA')
    lines = [[broj, LB, 49, [52, 36, 34], 419, 296.5, None, 0.86], [naziv, LR, 37, [58, 40, 38], 456.5, 297, None, 0.87]]
    lay = cylinder(text_layer(base.size, [tuple(l) for l in lines]), CYL)
    base.alpha_composite(lay)
    base.save('images/proizvodi/' + izlaz, 'WEBP', quality=94, method=6)
    print('sačuvano', izlaz)


if __name__ == '__main__':
    herter("N-5200", "Hardener Fast", 'nason-n5200-05l.webp')
