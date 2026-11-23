# Menja boju zelenog talasa na Standox šablonu (zadržava senke i odsjaje).
# python3 promeni_boju.py ULAZ IZLAZ "tamna" "srednja" "svetla"   (boje kao r,g,b)
import sys, colorsys, numpy as np
from PIL import Image
src, out = sys.argv[1], sys.argv[2]
tgt = [tuple(int(v) for v in s.split(',')) for s in sys.argv[3:6]]
GREEN = [(103, 175, 3), (155, 205, 53), (204, 230, 149)]  # tamna, srednja, svetla na zelenom šablonu
def hsv(c): return colorsys.rgb_to_hsv(*[v / 255 for v in c])
g = [hsv(c) for c in GREEN]; t = [hsv(c) for c in tgt]
im = Image.open(src).convert('RGBA'); a = np.asarray(im).astype(float)
rgb = a[..., :3] / 255
mx = rgb.max(-1); mn = rgb.min(-1); V = mx; Sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
r, gg, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
d = np.maximum(mx - mn, 1e-6)
H = np.where(mx == r, ((gg - b) / d) % 6, np.where(mx == gg, (b - r) / d + 2, (r - gg) / d + 4)) / 6
green = (H > 50 / 360) & (H < 125 / 360) & (a[..., 3] > 0)
w = np.clip((Sat - 0.08) / 0.25, 0, 1) * green
# zasićenost: 0 -> 0, svetla -> svetla, srednja -> srednja, tamna -> tamna
Sx = [0, g[2][1], g[1][1], g[0][1], 1]; Sy = [0, t[2][1], t[1][1], t[0][1], 1]
Vx = [0, g[0][2], g[1][2], g[2][2], 1]; Vy = [0, t[0][2], t[1][2], t[2][2], 1]
S2 = np.interp(Sat, Sx, Sy); V2 = V + w * (np.interp(V, Vx, Vy) - V)
S2 = Sat + w * (S2 - Sat)
Ht = t[1][0]
H2 = np.where(green, Ht, H)
# HSV -> RGB
i = np.floor(H2 * 6).astype(int) % 6; f = H2 * 6 - np.floor(H2 * 6)
p = V2 * (1 - S2); q = V2 * (1 - f * S2); tt = V2 * (1 - (1 - f) * S2)
R = np.choose(i, [V2, q, p, p, tt, V2]); G = np.choose(i, [tt, V2, V2, q, p, p]); Bb = np.choose(i, [p, p, tt, V2, V2, q])
new = np.stack([R, G, Bb], -1) * 255
o = a.copy(); o[..., :3] = np.where(green[..., None], new, a[..., :3])
Image.fromarray(np.clip(o, 0, 255).astype(np.uint8), 'RGBA').save(out, 'WEBP', lossless=True)
print('promenjeno piksela', int(green.sum()))
