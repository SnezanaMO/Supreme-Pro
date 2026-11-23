# Uklanja jednobojnu pozadinu (flood fill od ivica) i vraća limenku na kvadrat 1254, visina 1190, dno y 1218.
import sys, numpy as np
from PIL import Image, ImageFilter
src, out, tol = sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 12
ratio = float(sys.argv[4]) if len(sys.argv) > 4 else 0  # 0 = zadrži odnos
maxw = int(sys.argv[5]) if len(sys.argv) > 5 else 1200  # najveća širina limenke
im = Image.open(src).convert('RGBA'); a = np.asarray(im).astype(int)
H, W = a.shape[:2]
edge = np.concatenate([a[0, :, :3], a[-1, :, :3], a[:, 0, :3], a[:, -1, :3]])
bgc = np.median(edge, axis=0)
d = np.abs(a[..., :3] - bgc).max(-1)
m = d <= tol
seed = np.zeros_like(m); seed[0] = m[0]; seed[-1] = m[-1]; seed[:, 0] = m[:, 0]; seed[:, -1] = m[:, -1]
cur = seed
while True:
    n = cur.copy()
    n[1:] |= cur[:-1]; n[:-1] |= cur[1:]; n[:, 1:] |= cur[:, :-1]; n[:, :-1] |= cur[:, 1:]
    n &= m
    if (n == cur).all(): break
    cur = n
alpha = Image.fromarray(np.where(cur, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.7))
b = a.astype(np.uint8).copy(); b[..., 3] = np.minimum(np.asarray(alpha), a[..., 3].astype(np.uint8))
img = Image.fromarray(b, 'RGBA')
ys, xs = np.where(b[..., 3] > 128)
can = img.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
w, h = can.size
r = ratio if ratio else h / w
Hc = 1190; Wc = round(Hc / r)
if Wc > maxw: Wc = maxw; Hc = round(Wc * r)
can = can.resize((Wc, Hc), Image.LANCZOS)
res = Image.new('RGBA', (1254, 1254), (0, 0, 0, 0)); res.alpha_composite(can, (627 - Wc // 2, 1218 - Hc))
res.save(out, 'WEBP', lossless=True)
print('pozadina', bgc.astype(int), 'uklonjeno %.3f' % cur.mean(), 'limenka', w, h, 'odnos %.2f' % (h / w), '->', Wc, Hc)
