# Pravi srebrni (hromirani) čep od crnog čepa DichemSpray šablona: zadržava odsjaje, menja samo boju.
# python3 prebojaj_cep_srebrni.py ULAZ IZLAZ
import sys, numpy as np
from PIL import Image
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert('RGBA'); a = np.asarray(im).astype(float)
H, W = a.shape[:2]
L = 0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]
al = a[..., 3]
cols = np.where(al.max(0) > 128)[0]
cx = (cols.min() + cols.max()) / 2; R = (cols.max() - cols.min()) / 2
xs = np.arange(W)
s = np.clip((xs - cx) / R, -1, 1)
# donja ivica čepa: prvi red srebrnog prstena (dva svetla reda zaredom) ispod y 290, pa glatka kriva (elipsa)
meas = []
for x in cols:
    seg = L[290:380, x]
    ok = np.where((seg[:-1] > 110) & (seg[1:] > 110))[0]
    if len(ok): meas.append((x, 290 + ok[0]))
mx = np.array([m[0] for m in meas]); my = np.array([m[1] for m in meas], float)
e = 1 - np.sqrt(1 - np.clip((mx - cx) / R, -1, 1) ** 2)
keep = np.ones(len(mx), bool)
for _ in range(5):
    A = np.stack([np.ones(keep.sum()), e[keep]], 1)
    (y0, k), *_ = np.linalg.lstsq(A, my[keep], rcond=None)
    res = my - (y0 + k * e); keep = np.abs(res) < 3 * max(1, np.median(np.abs(res[keep])))
bot = y0 + k * (1 - np.sqrt(1 - s ** 2))
mask = np.zeros((H, W), bool)
for x in cols:
    ys = np.where(al[:, x] > 128)[0]
    mask[ys.min():int(round(bot[x])), x] = True
print('dno čepa na sredini %.1f, na ivici %.1f' % (y0, y0 + k))
prof = 70 + 75 * np.cos(np.arcsin(s)) ** 0.6 - 22 * np.clip(s, 0, 1)   # svetlije na sredini, malo tamnije desno
new = prof[None, :] + 0.85 * L
new = np.clip(new, 0, 255)
tint = np.array([0.97, 0.99, 1.03])
rgb = np.clip(new[..., None] * tint, 0, 255)
b = a.copy()
b[mask, :3] = rgb[mask]
Image.fromarray(b.astype(np.uint8), 'RGBA').save(out, 'WEBP', lossless=True)
print('čep piksela', mask.sum())
