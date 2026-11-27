#!/usr/bin/env python3
"""Roh-Bilder (assets-roh/) -> geschärfte WebP in neu/assets/img/<name>-<breite>.webp. Cache: nur Geändertes neu.
Wärmebilder: <name>t_al.png bevorzugt (ausgerichtet). Schärfe vorher/nachher (Laplace-Varianz, 1280 px) wird ausgegeben."""
import os, json, glob
from PIL import Image, ImageFilter
import numpy as np
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROH, OUT = os.path.join(H, 'assets-roh'), os.path.join(H, 'neu', 'assets', 'img')
CACHE = os.path.join(ROH, '.cache3.json')
os.makedirs(OUT, exist_ok=True)
cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
W = (1280, 1920, 2560, 3584)
def lap(im):
    g = np.asarray(im.convert('L').resize((1280, int(1280 * im.height / im.width))), dtype=np.float32)
    k = g[1:-1, 1:-1] * -4 + g[:-2, 1:-1] + g[2:, 1:-1] + g[1:-1, :-2] + g[1:-1, 2:]
    return float(k.var())
quellen = {}
for p in sorted(glob.glob(os.path.join(ROH, '*.png')) + glob.glob(os.path.join(ROH, '*.jpg'))):
    n = os.path.splitext(os.path.basename(p))[0]
    if n.endswith('t') and os.path.exists(os.path.join(ROH, n + '_al.png')):
        continue
    quellen[n.replace('_al', '')] = p
for n, p in quellen.items():
    key = f'{p}|{os.path.getmtime(p)}'
    if cache.get(n) == key and os.path.exists(os.path.join(OUT, f'{n}-1280.webp')):
        continue
    im = Image.open(p).convert('RGB')
    waerme = n.endswith('t') and n[:-1] in {q for q in quellen}
    sh = im.filter(ImageFilter.UnsharpMask(radius=1.6, percent=40 if waerme else 70, threshold=2))
    for f in glob.glob(os.path.join(OUT, f'{n}-*.webp')):
        os.remove(f)
    for w in W:
        if w > im.width:
            continue
        sh.resize((w, round(w * im.height / im.width)), Image.LANCZOS).save(os.path.join(OUT, f'{n}-{w}.webp'), 'WEBP', quality=82, method=6)
    print(f'{n}: {im.width}x{im.height}  Schärfe {lap(im):.0f} -> {lap(sh):.0f}')
    cache[n] = key
json.dump(cache, open(CACHE, 'w'))
