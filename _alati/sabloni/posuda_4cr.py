# 4CR posuda sa poklopcem: ChatGPT slika (sablon-4cr-posuda.webp) -> ispravljeni brojevi na skali + providna plastika.
# ChatGPT je pogrešio neke brojeve na stepenicama (npr. „6“ usred skale); ovde se brišu i upisuju ispravni,
# tako da svaka stepenica ide redom naniže kao na pravoj posudi (fotografija radnja-53.jpg).
# Pokretanje iz korena projekta: python3 _alati/sabloni/posuda_4cr.py
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = '_alati/sabloni/'
OUT = 'images/proizvodi/4cr-posuda-385ml.webp'
FB = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
# (x, y) sredina pogrešnog broja, stari broj, novi broj
ISPRAVKE = [
    (278, 845, '6', '3'),                                                  # 6:1
    (357, 532, '6', '5'), (365, 749, '3', '4'), (404, 807, '6', '3'),      # 5:3:1
    (368, 872, '2', '3'), (408, 930, '3', '2'),
    (812, 680, '5', '4'), (852, 785, '6', '3'), (849, 930, '3', '2'),      # 5:1
    (989, 670, '3', '4'), (956, 717, '4', '3'),                            # 4:1
]

img = np.asarray(Image.open(S + 'sablon-4cr-posuda.webp').convert('RGB')).copy()
L = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
F = ImageFont.truetype(FB, 200)


def oblik(ch):
    g = Image.new('L', (400, 400), 0); ImageDraw.Draw(g).text((50, 50), ch, font=F, fill=255)
    bb = g.getbbox()
    return bb[2] - bb[0], bb[3] - bb[1]


crtaj = []
for x, y, star, nov in ISPRAVKE:
    wx, wy = 30, 36
    win = (L[y - wy:y + wy, x - wx:x + wx] < 120).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(win)
    m = np.zeros_like(win)
    # broj = deo visine 20–40 px najbliži sredini prozora (linije stepenica i sitne pomoćne skale se preskaču)
    kand = [i for i in range(1, n) if 20 <= st[i][3] <= 40 and st[i][2] <= 30 and st[i][4] > 60]
    if kand:
        i = min(kand, key=lambda i: abs(st[i][0] + st[i][2] / 2 - wx) + abs(st[i][1] + st[i][3] / 2 - wy))
        m[lab == i] = 1
    ys, xs = np.where(m)
    if not len(ys):
        raise SystemExit('nije nađen broj kod %d,%d' % (x, y))
    bx0, bx1, by0, by1 = xs.min() + x - wx, xs.max() + x - wx, ys.min() + y - wy, ys.max() + y - wy
    boja = np.median(img[y - wy:y + wy, x - wx:x + wx][m > 0], 0)
    full = np.zeros(L.shape, np.uint8); full[y - wy:y + wy, x - wx:x + wx] = m
    full = cv2.dilate(full, np.ones((5, 5), np.uint8))
    img = cv2.inpaint(img, full * 255, 5, cv2.INPAINT_TELEA)
    bw, bh = bx1 - bx0 + 1, by1 - by0 + 1
    ws, hs = oblik(star); wn, hn = oblik(nov)
    k = (bw / bh) / (ws / hs)                      # koliko je broj stisnut (bočna strana posude)
    crtaj.append((nov, (bx0 + bx1) / 2, (by0 + by1) / 2, bh, k * bh * wn / hn, boja))

res = Image.fromarray(img)
for ch, cx, cy, h, w, boja in crtaj:
    g = Image.new('L', (400, 400), 0)
    ImageDraw.Draw(g).text((50, 50), ch, font=F, fill=255)
    g = g.crop(g.getbbox()).resize((max(1, round(w)), round(h)), Image.LANCZOS)
    res.paste(Image.new('RGB', g.size, tuple(int(c) for c in boja)), (round(cx - g.size[0] / 2), round(cy - g.size[1] / 2)), g)

# providna plastika: obris posude po redovima, unutra pozadina vidljiva kroz plastiku (30 % neprovidno)
a = np.asarray(res).astype(np.float32)
bg = np.median(np.concatenate([a[:8].reshape(-1, 3), a[-8:].reshape(-1, 3)]), 0)
d = np.abs(a - bg).max(-1)
H, W = d.shape
lx = np.full(H, -1); rx = np.full(H, -1)
for yy in range(H):
    xs = np.where(d[yy] > 10)[0]
    if len(xs): lx[yy], rx[yy] = xs.min(), xs.max()
sil = np.zeros((H, W), np.float32)
for yy in range(H):
    if lx[yy] >= 0: sil[yy, lx[yy]:rx[yy] + 1] = 1
sil = cv2.morphologyEx(sil, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
sil = cv2.GaussianBlur(sil, (0, 0), 0.8)
alpha = sil * np.clip(0.30 + d / 35, 0, 1)
out = np.dstack([a, alpha * 255]).astype(np.uint8)
Image.fromarray(out, 'RGBA').save(OUT, 'WEBP', quality=92, method=6)
print('sačuvano', OUT)
