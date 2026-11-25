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
        if txt == '__PRAVOUGAONIK__':  # [__PRAVOUGAONIK__, '', visina, boja, y, x, širina, (zaobljenje)]
            w_, h_ = int(line[6] * scale), int(px * scale)
            rr = int((line[7] if len(line) > 7 else 0) * scale)
            box = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
            ImageDraw.Draw(box).rounded_rectangle((0, 0, w_ - 1, h_ - 1), rr, fill=tuple(color) + (255,))
            big.alpha_composite(box, (int(cx * scale - w_ / 2), int(cy * scale - h_ / 2)))
            continue
        if txt == '__ZASTAVA__':  # [__ZASTAVA__, 'it'|'fr'|'uk', visina, _, y, x_levo, širina]
            w_, h_ = int(line[6] * scale), int(px * scale)
            fl = Image.new('RGBA', (w_, h_), (0, 0, 0, 0)); dd = ImageDraw.Draw(fl)
            if fpath in ('it', 'fr'):
                cols = [(0, 146, 70), (255, 255, 255), (206, 43, 55)] if fpath == 'it' else [(0, 85, 164), (255, 255, 255), (239, 65, 53)]
                for i, c_ in enumerate(cols):
                    dd.rectangle((i * w_ // 3, 0, (i + 1) * w_ // 3, h_), fill=c_ + (255,))
            else:  # uk, pojednostavljeno
                dd.rectangle((0, 0, w_, h_), fill=(1, 33, 105, 255))
                t1 = max(1, h_ // 5)
                dd.line((0, 0, w_, h_), fill=(255, 255, 255, 255), width=t1); dd.line((0, h_, w_, 0), fill=(255, 255, 255, 255), width=t1)
                dd.line((0, 0, w_, h_), fill=(200, 16, 46, 255), width=max(1, t1 // 2)); dd.line((0, h_, w_, 0), fill=(200, 16, 46, 255), width=max(1, t1 // 2))
                dd.rectangle((w_ // 2 - t1, 0, w_ // 2 + t1, h_), fill=(255, 255, 255, 255)); dd.rectangle((0, h_ // 2 - t1, w_, h_ // 2 + t1), fill=(255, 255, 255, 255))
                dd.rectangle((w_ // 2 - t1 // 2, 0, w_ // 2 + t1 // 2, h_), fill=(200, 16, 46, 255)); dd.rectangle((0, h_ // 2 - t1 // 2, w_, h_ // 2 + t1 // 2), fill=(200, 16, 46, 255))
            big.alpha_composite(fl, (int(cx * scale), int(cy * scale - h_ / 2)))
            continue
        if len(line) > 8 and line[8] == 'l':  # poravnato levo, y = osnovna linija slova (više delova u istom redu)
            f = font(fpath, px * scale)
            tmp = Image.new('RGBA', (W * scale, px * scale * 2), (0, 0, 0, 0))
            ImageDraw.Draw(tmp).text((0, px * scale * 1.5), txt, font=f, fill=tuple(color) + (255,), anchor='ls')
            bx = tmp.getbbox()
            tmp = tmp.crop((0, 0, bx[2], tmp.size[1]))
            tmp = tmp.resize((max(1, int(tmp.size[0] * sxl)), tmp.size[1]), Image.LANCZOS)
            big.alpha_composite(tmp, (int(cx * scale), int(cy * scale - px * scale * 1.5)))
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
