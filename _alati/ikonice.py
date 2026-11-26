# Ikonice sajta od logoa koji je poslala korisnica (_alati/logo-za-ikonice.png), bez ikakve izmene logoa:
# logo se samo smesti na beli kvadrat. Pravi u korenu sajta: favicon.ico, apple-touch-icon.png, icon-192.png, icon-512.png
import os
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
logo = Image.open(os.path.join(ROOT, '_alati/logo-za-ikonice.png')).convert('RGBA')
bela = Image.new('RGBA', logo.size, (255, 255, 255, 255)); bela.alpha_composite(logo)
logo = bela.convert('RGB').crop((121, 190, 1166, 834))          # samo logo, bez praznog belog okvira


def ikonica(n, margina=0.04):
    big = 1024
    kv = Image.new('RGB', (big, big), (255, 255, 255))
    k = big * (1 - 2 * margina) / max(logo.size)
    s = logo.resize((round(logo.size[0] * k), round(logo.size[1] * k)), Image.LANCZOS)
    kv.paste(s, ((big - s.size[0]) // 2, (big - s.size[1]) // 2))
    return kv.resize((n, n), Image.LANCZOS)


ikonica(256).save(os.path.join(ROOT, 'favicon.ico'), sizes=[(16, 16), (32, 32), (48, 48)])
ikonica(180).save(os.path.join(ROOT, 'apple-touch-icon.png'))
ikonica(192).save(os.path.join(ROOT, 'icon-192.png'))
ikonica(512).save(os.path.join(ROOT, 'icon-512.png'))
print('ikonice napravljene')
