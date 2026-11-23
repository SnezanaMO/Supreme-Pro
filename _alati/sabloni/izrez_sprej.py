# Iseca sprej sa fotografije po obliku valjka: ivice po redovima (traži se prelaz pozadina→limenka oko zadatih vrednosti).
import sys, json, numpy as np
from PIL import Image, ImageFilter, ImageDraw
src, out, spec = sys.argv[1], sys.argv[2], json.loads(sys.argv[3])
im = Image.open(src).convert('RGB'); A = np.asarray(im.filter(ImageFilter.GaussianBlur(1.2))).astype(float)
H, W = A.shape[:2]
top, bt, bot, bb = spec['top'], spec['bt'], spec['bot'], spec['bb']
XL = np.full(H, np.nan); XR = np.full(H, np.nan)
for (ya, yb, xl, xr) in spec['seg']:
    ys = np.arange(ya, yb + 1)
    fl = []; fr = []
    for y in ys:
        row = A[y]
        bgL = np.median(row[max(0, xl - 90):max(1, xl - 55)], axis=0)
        bgR = np.median(row[min(W - 1, xr + 55):min(W, xr + 90)], axis=0)
        w = spec.get('win', 30)
        seg = row[xl - w:xl + w]; d = np.abs(seg - bgL).max(1)
        idx = np.where(d > spec.get('t', 30))[0]
        fl.append(xl - w + idx[0] if len(idx) else np.nan)
        seg = row[xr - w:xr + w]; d = np.abs(seg - bgR).max(1)
        idx = np.where(d > spec.get('t', 30))[0]
        fr.append(xr - w + idx[-1] if len(idx) else np.nan)
    fl = np.array(fl, float); fr = np.array(fr, float)
    for arr, nom, dst in ((fl, xl, XL), (fr, xr, XR)):
        ok = ~np.isnan(arr)
        if ok.sum() > 20:
            p = np.polyfit(ys[ok], arr[ok], 1)
            res = arr[ok] - np.polyval(p, ys[ok]); keep = np.abs(res) < 6
            if keep.sum() > 10: p = np.polyfit(ys[ok][keep], arr[ok][keep], 1)
            dst[ya:yb + 1] = np.polyval(p, ys)
        else:
            dst[ya:yb + 1] = nom
# rupe između segmenata popuni najbližim
for arr in (XL, XR):
    idx = np.where(~np.isnan(arr))[0]
    arr[:] = np.interp(np.arange(H), idx, arr[idx])
mask = np.zeros((H, W), np.uint8)
xs = np.arange(W)
for y in range(max(0, top - 2), min(H, bot + 2)):
    l, r = XL[y], XR[y]; cx = (l + r) / 2; hw = (r - l) / 2
    u = np.clip((xs - cx) / hw, -1, 1)
    k = 1 - np.sqrt(1 - u ** 2)
    inside = (xs >= l) & (xs <= r) & (y >= top + bt * k) & (y <= bot - bb * k)
    mask[y, inside] = 255
a = Image.fromarray(mask).filter(ImageFilter.GaussianBlur(1.0))
rgba = im.convert('RGBA'); rgba.putalpha(a)
if spec.get('overlay'):
    ov = im.copy(); d = ImageDraw.Draw(ov)
    edge = np.asarray(Image.fromarray(mask).filter(ImageFilter.FIND_EDGES)) > 0
    o = np.asarray(ov).copy(); o[edge] = [255, 0, 255]
    Image.fromarray(o).crop((int(XL.min()) - 60, top - 60, int(XR.max()) + 60, bot + 60)).save(spec['overlay'])
ys, xs2 = np.where(mask > 0)
can = rgba.crop((xs2.min(), ys.min(), xs2.max() + 1, ys.max() + 1))
w, h = can.size; Hc = 1150; Wc = round(w * Hc / h)
can = can.resize((Wc, Hc), Image.LANCZOS)
res = Image.new('RGBA', (1254, 1254), (0, 0, 0, 0)); res.alpha_composite(can, (627 - Wc // 2, 1218 - Hc))
res.save(out, 'WEBP', quality=92, method=6)
print(out, 'limenka', w, h)
