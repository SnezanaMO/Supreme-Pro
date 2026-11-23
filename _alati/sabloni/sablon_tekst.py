# Upisuje broj, naziv i pakovanje na prazan 4CR šablon.
import sys, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont

BOLD = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
REG = '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'


def font(path, px):
    return ImageFont.truetype(path, px)


def text_layer(size, lines, sx=0.92, scale=3):
    """lines: (tekst, font, visina_px, boja_rgb, centar_y). Crta 3x veće pa smanjuje (glatke ivice)."""
    W, H = size
    big = Image.new('RGBA', (W * scale, H * scale), (0, 0, 0, 0))
    for line in lines:
        txt, fpath, px, color, cy, cx = line[:6]
        maxw = line[6] if len(line) > 6 else None  # najveća širina u px; duži tekst se smanji
        sxl = line[7] if len(line) > 7 else sx  # širenje/sužavanje slova za ovaj red (podrazumevano 0.92)
        if not txt:
            continue
        f = font(fpath, px * scale)
        tmp = Image.new('RGBA', (W * scale, px * scale * 2), (0, 0, 0, 0))
        d = ImageDraw.Draw(tmp)
        bb = d.textbbox((0, 0), txt, font=f, anchor='ls')
        tw, th = bb[2] - bb[0], bb[3] - bb[1]
        d.text((0, px * scale * 1.5), txt, font=f, fill=tuple(color) + (255,), anchor='ls')
        tmp = tmp.crop(tmp.getbbox())
        tmp = tmp.resize((max(1, int(tmp.size[0] * sxl)), tmp.size[1]), Image.LANCZOS)  # malo uže, kao 4CR slova
        if maxw and tmp.size[0] > maxw * scale:
            k = maxw * scale / tmp.size[0]
            tmp = tmp.resize((int(tmp.size[0] * k), max(1, int(tmp.size[1] * k))), Image.LANCZOS)
        x = int(cx * scale - tmp.size[0] / 2)
        y = int(cy * scale - tmp.size[1] / 2)
        big.alpha_composite(tmp, (x, y))
    return big.resize((W, H), Image.LANCZOS)


def main():
    template, out, spec = sys.argv[1], sys.argv[2], json.loads(sys.argv[3])
    base = Image.open(template).convert('RGBA')
    layer = text_layer(base.size, [tuple(l) for l in spec['lines']])
    # tekst prati senčenje limenke: na tamnijim delovima malo tamniji
    a = np.asarray(layer).astype(float)
    if spec.get('shade', True):
        b = np.asarray(base).astype(float)
        lum = (0.299 * b[..., 0] + 0.587 * b[..., 1] + 0.114 * b[..., 2])
        col = lum[spec['band'][0]:spec['band'][1]].mean(axis=0)
        col = (col - col.min()) / max(1, (col.max() - col.min()))
        factor = 0.90 + 0.10 * col
        a[..., :3] *= factor[None, :, None]
    res = base.copy()
    res.alpha_composite(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGBA'))
    res.save(out, 'WEBP', quality=92, method=6)
    print('sačuvano', out)


if __name__ == '__main__':
    main()
