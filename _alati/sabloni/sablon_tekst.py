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
        if txt == '__LINIJA__':  # tanka vodoravna linija: [__LINIJA__, '', debljina, boja, y, x, dužina]
            ln = Image.new('RGBA', (int(line[6] * scale), max(1, int(px * scale))), tuple(color) + (255,))
            big.alpha_composite(ln, (int(cx * scale - ln.size[0] / 2), int(cy * scale - ln.size[1] / 2)))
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


def cylinder(layer, cyl):
    """Savija ravan tekst po valjku limenke: red je povijen (krajevi viši od sredine), slova ka ivicama uža.
    cyl = {"cx": sredina limenke, "r": poluprečnik (pola širine tela), "b": [[y1, b1], [y2, b2]]}
    b = koliko je red na samoj ivici limenke viši nego na sredini; između y1 i y2 raste ravnomerno."""
    A = np.asarray(layer).astype(float)
    H, W = A.shape[:2]
    pre = A.copy()
    pre[..., :3] *= A[..., 3:4] / 255.0  # premultiplied alfa, bez tamnih ivica
    cx, R = float(cyl['cx']), float(cyl['r'])
    (y1, b1), (y2, b2) = cyl['b']
    ys, xs = np.mgrid[0:H, 0:W].astype(float)
    s = np.clip((xs - cx) / R, -0.999, 0.999)
    th = np.arcsin(s)
    u = cx + R * th                     # ravna x koordinata
    bb = b1 + (ys - y1) * (b2 - b1) / (y2 - y1)
    v = ys + bb * (1 - np.cos(th))      # ravna y koordinata
    x0 = np.floor(u).astype(int); y0 = np.floor(v).astype(int)
    fx = (u - x0)[..., None]; fy = (v - y0)[..., None]
    def px(yy, xx):
        ok = (xx >= 0) & (xx < W) & (yy >= 0) & (yy < H)
        out = np.zeros(xx.shape + (4,))
        out[ok] = pre[yy[ok], xx[ok]]
        return out
    res = (px(y0, x0) * (1 - fx) * (1 - fy) + px(y0, x0 + 1) * fx * (1 - fy) +
           px(y0 + 1, x0) * (1 - fx) * fy + px(y0 + 1, x0 + 1) * fx * fy)
    res[np.abs(xs - cx) >= R] = 0
    alpha = res[..., 3:4]
    res[..., :3] = np.where(alpha > 0, res[..., :3] * 255.0 / np.maximum(alpha, 1e-6), 0)
    return Image.fromarray(np.clip(res, 0, 255).astype(np.uint8), 'RGBA')


def main():
    template, out, spec = sys.argv[1], sys.argv[2], json.loads(sys.argv[3])
    base = Image.open(template).convert('RGBA')
    layer = text_layer(base.size, [tuple(l) for l in spec['lines']])
    if spec.get('cyl'):
        layer = cylinder(layer, spec['cyl'])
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
