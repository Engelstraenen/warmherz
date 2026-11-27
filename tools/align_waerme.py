#!/usr/bin/env python3
"""Richtet ein Wärmebild deckungsgleich auf das Originalfoto aus (ECC, affin, auf Kantenbildern).
Start: python3 tools/align_waerme.py assets-roh/b1.png assets-roh/b1t.png  -> assets-roh/b1t_al.png
Gibt Versatz/Skalierung und Kanten-Korrelation vorher/nachher aus."""
import sys, cv2, numpy as np
a, b = sys.argv[1], sys.argv[2]
A, B = cv2.imread(a), cv2.imread(b)
B = cv2.resize(B, (A.shape[1], A.shape[0]), interpolation=cv2.INTER_CUBIC)
def kante(im, s=0.25):
    g = cv2.cvtColor(cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY).astype(np.float32)
    g = cv2.GaussianBlur(g, (0, 0), 2)
    gx, gy = cv2.Sobel(g, cv2.CV_32F, 1, 0), cv2.Sobel(g, cv2.CV_32F, 0, 1)
    m = cv2.magnitude(gx, gy); return (m - m.mean()) / (m.std() + 1e-6)
ea, eb = kante(A), kante(B)
corr = lambda x, y: float((x * y).mean())
c0 = corr(ea, eb)
W = np.eye(2, 3, dtype=np.float32)
try:
    c, W = cv2.findTransformECC(ea, eb, W, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-6), None, 5)
except cv2.error as e:
    print('ECC fehlgeschlagen', e); c = None
W2 = W.copy(); W2[:, 2] /= 0.25
al = cv2.warpAffine(B, W2, (A.shape[1], A.shape[0]), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
c1 = corr(ea, kante(al))
sx, sy = np.hypot(*W[:, 0]), np.hypot(*W[:, 1])
print(f'{b}: Kanten-Korr. vorher {c0:.3f} nachher {c1:.3f} | Versatz {W2[0,2]:.0f},{W2[1,2]:.0f} px | Skala {sx:.3f},{sy:.3f}')
out = b.replace('.png', '_al.png')
cv2.imwrite(out, al if c1 >= c0 else B)
print('->', out, '(ausgerichtet)' if c1 >= c0 else '(unverändert, Ausrichtung schlechter)')
