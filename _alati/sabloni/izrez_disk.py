# Iseca okrugao proizvod (brusni disk, sunđer za poliranje) sa fotografije na beloj podlozi.
# Elipsa (disk snimljen malo ukoso) se ispravlja u krug, pozadina postaje providna, bela boja se ispravlja po papiru.
# python3 izrez_disk.py FOTOGRAFIJA IZLAZ [rupe] [hue=OD-DO]
#   rupe      = rupe u disku postaju providne (Mirka Galaxy)
#   hue=OD-DO = predmet se traži po boji (OpenCV nijansa 0–180, npr. plava 95-125), bez senki na papiru;
#               bez toga: sve što se razlikuje od papira (sivi Trizact)
import sys, numpy as np, cv2
from PIL import Image, ImageFilter

src, out = sys.argv[1], sys.argv[2]
opc = sys.argv[3:]
rupe = 'rupe' in opc
hue = [tuple(map(int, o[4:].split('-'))) for o in opc if o.startswith('hue=')]
D, N = 1150, 1254          # prečnik diska i veličina slike

img = np.asarray(Image.open(src).convert('RGB')).astype(np.float32)
H, W = img.shape[:2]
b = 25
border = np.concatenate([img[:b].reshape(-1, 3), img[-b:].reshape(-1, 3), img[:, :b].reshape(-1, 3), img[:, -b:].reshape(-1, 3)])
papir = np.median(border, 0)
# papir nije svuda iste svetline: procena papira = jako zamućena slika gde je papir, inače srednja boja ivice
hsv = cv2.cvtColor(img.astype(np.uint8), cv2.COLOR_RGB2HSV).astype(np.float32)
sat, val = hsv[..., 1] / 255, hsv[..., 2] / 255
dist = np.abs(img - papir).max(-1)
if hue:
    h0, h1 = hue[0]
    m = ((hsv[..., 0] >= h0) & (hsv[..., 0] <= h1) & (sat > 0.12)).astype(np.uint8)
else:
    m = ((sat > 0.13) | (dist > 38)).astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(m)
k = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])
obj = (lab == k).astype(np.uint8)
cnts, _ = cv2.findContours(obj, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
hull = cv2.convexHull(max(cnts, key=cv2.contourArea))
(cx, cy), (ew, eh), ang = cv2.fitEllipse(hull)
print('elipsa: sredina %.0f,%.0f ose %.0f x %.0f ugao %.1f' % (cx, cy, ew, eh, ang))
puno = np.zeros_like(obj); cv2.drawContours(puno, [hull], -1, 1, -1)

# afina: elipsa -> krug prečnika D u sredini slike
t = np.deg2rad(ang)
R = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])
A = R @ np.diag([D / ew, D / eh]) @ R.T
M = np.hstack([A, (np.array([N / 2, N / 2]) - A @ np.array([cx, cy]))[:, None]]).astype(np.float32)

# bela boja: papir oko diska postaje neutralno beo
oko = cv2.dilate(puno, np.ones((61, 61), np.uint8)) - cv2.dilate(puno, np.ones((21, 21), np.uint8))
p = np.median(img[oko > 0], 0)
g = np.clip(242 / p, 0.9, 1.3)
print('papir', p.astype(int), 'pojačanje', np.round(g, 3))
fix = np.clip(img * g, 0, 255)

rgb = cv2.warpAffine(fix, M, (N, N), flags=cv2.INTER_LANCZOS4, borderValue=(255, 255, 255))
# providnost: stvarna ivica predmeta (zatvorena maska) unutar malo većeg kruga
alpha = cv2.warpAffine((puno * 255).astype(np.float32), M, (N, N), flags=cv2.INTER_LINEAR)
if rupe:  # rupe u disku: papir se vidi kroz njih
    hole = ((sat < 0.10) & (val > 0.70) & (puno > 0)).astype(np.uint8)
    hole = cv2.morphologyEx(hole, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    hole = cv2.dilate(hole, np.ones((3, 3), np.uint8))
    hw = cv2.warpAffine(hole.astype(np.float32) * 255, M, (N, N), flags=cv2.INTER_LINEAR)
    alpha = alpha * (1 - hw / 255)
yy, xx = np.mgrid[0:N, 0:N]
krug = np.clip((D / 2 + 1.5) - np.hypot(xx - N / 2, yy - N / 2), 0, 1)
alpha = np.clip(alpha / 255, 0, 1) * krug
a8 = Image.fromarray((alpha * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
res = np.dstack([rgb, np.asarray(a8)]).astype(np.uint8)
Image.fromarray(res, 'RGBA').save(out, 'WEBP', quality=92, method=6)
print('sačuvano', out)
