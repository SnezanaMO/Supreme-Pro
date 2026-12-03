#!/usr/bin/env python3
"""Fotografija pulta (O nama): ChatGPT je na oba pulta napisao „SUPREME & PROQ“.
Natpis se briše (glatka površina pulta po okolini) i umesto njega ide pravi logo firme.
Ulaz: _alati/fotografije/radnja-pult-chatgpt-proq.webp, izlaz: images/radnja-pult.webp
Posle: python3 alati/slike.py (tri veličine u images/opt)."""
import os
import numpy as np
from PIL import Image, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
im = np.array(Image.open('_alati/fotografije/radnja-pult-chatgpt-proq.webp').convert('RGB')).astype(float)
logo = Image.open('images/Supreme&Pro-logo.png').convert('RGBA')

# (okvir natpisa za brisanje, širina loga, sredina loga x, y, nagib u stepenima)
# sredina x = tačno sredina prednje strane pulta (levi pult x 108–351, desni 453–647, bez bočne strane);
# nagib kao ivice pulta na toj visini (gornja zelena ivica i donja ivica, perspektiva)
# oba loga iste veličine (korisnica); sredina po visini na istom delu pulta (31% od gornje ivice)
PULTOVI = [
    ((150, 300, 335, 340), 128, 229.5, 320.5, 1.6),
    ((481, 291, 626, 326), 128, 550.0, 308.5, 2.1),
]

for (x0, y0, x1, y1), w, cx, cy, ugao in PULTOVI:
    # 1) obriši natpis: površina pulta = glatka funkcija (polinom 2. stepena) od okoline
    M = 12
    X0, Y0, X1, Y1 = x0 - M, y0 - M, x1 + M, y1 + M
    box = im[Y0:Y1, X0:X1]
    yy, xx = np.mgrid[Y0:Y1, X0:X1]
    tekst = np.zeros(box.shape[:2], bool)
    tekst[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0] = True
    A = np.stack([np.ones_like(xx), xx, yy, xx * xx, xx * yy, yy * yy], -1).reshape(-1, 6).astype(float)
    A = (A - A.mean(0) * [0, 1, 1, 1, 1, 1]) / np.maximum(A.std(0), 1)
    A[:, 0] = 1
    okolina = ~tekst.reshape(-1)
    glatko = np.empty_like(box)
    for k in range(3):
        coef, *_ = np.linalg.lstsq(A[okolina], box.reshape(-1, 3)[okolina, k], rcond=None)
        glatko[..., k] = (A @ coef).reshape(box.shape[:2])
    sum_ = np.random.default_rng(1).normal(0, 1.2, box.shape[:2])[..., None]   # sitno zrno kao na fotografiji
    # meki prelaz na ivicama okvira
    m = Image.fromarray((tekst * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5))
    m = np.array(m, float)[..., None] / 255
    m = np.maximum(m, tekst[..., None] * 1.0)
    box[:] = box * (1 - m) + (glatko + sum_) * m

    # 2) pravi logo: nagnut kao pult, utisnut u površinu (množenje, senka pulta ostaje)
    big = logo.rotate(ugao, resample=Image.BICUBIC, expand=True)
    s = w / logo.width
    small = big.resize((round(big.width * s), round(big.height * s)), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.35))
    L = np.array(small, float) / 255
    px, py = round(cx - small.width / 2), round(cy - small.height / 2)
    reg = im[py:py + small.height, px:px + small.width]
    a = L[..., 3:4]
    reg[:] = reg * (1 - a + a * L[..., :3])

Image.fromarray(np.clip(im, 0, 255).round().astype(np.uint8)).save('images/radnja-pult.webp', 'WEBP', quality=90, method=6)
print('napisano images/radnja-pult.webp')
