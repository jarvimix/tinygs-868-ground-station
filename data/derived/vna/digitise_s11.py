"""Digitise the S11 trace from a photo of the R&S FSH8 screen (IMG_3045).

Input : IMG_3045 converted to upright PNG, 4284 x 5712 px
        (sips -s format jpeg IMG_3045.HEIC, then EXIF-rotate)
Usage : python digitise_s11.py IMG_3045.png outdir     (needs numpy, pillow)
"""
import sys, csv
import numpy as np
from PIL import Image
src, out = sys.argv[1], sys.argv[2]
k = 2941/1900; ox, oy = 371, 2370                      # crop scale and offset
img = np.asarray(Image.open(src).convert('RGB')).astype(float)
F = [618,668,718,768,818,868,918,968,1018,1068,1118]
XT = [50,241,433,620,804,984,1161,1333,1505,1677,1848]  # hand-read, crop px
YL = {-5:138,-10:237,-15:335,-20:433,-25:531,-30:631,-35:727,-40:827,-45:922}
YR = {-5:144,-10:233,-15:327,-20:415,-25:512,-30:603,-35:693,-40:788,-45:881}
def homography(P, Q):
    A = []
    for (x, y), (u, v) in zip(P, Q):
        A += [[x,y,1,0,0,0,-u*x,-u*y,-u], [0,0,0,x,y,1,-v*x,-v*y,-v]]
    return np.linalg.svd(np.array(A))[2][-1].reshape(3, 3)
def ap(H, p):
    p = np.c_[np.atleast_2d(p), np.ones(len(np.atleast_2d(p)))] @ H.T
    return p[:, :2]/p[:, 2:]
nrm = lambda f, d: ((np.asarray(f)-868)/250, (np.asarray(d)+25)/25)
P, Q = [], []
for i, f in enumerate(F[1:], 1):
    for d in YL:
        t = (XT[i]-243)/(1848-243); y = YL[d]+t*(YR[d]-YL[d])
        P.append(nrm(f, d)); Q.append((XT[i]+3*(y-40)/900, y))
P, Q = np.array(P), np.array(Q)
white = img.min(axis=2)
def refine(q, w=7):
    """centre of the white grid lines next to a predicted crossing"""
    x, y = q[0]*k+ox, q[1]*k+oy; xi, yi = int(round(x)), int(round(y)); n = int(w*k)
    col = white[yi-n:yi+n+1, xi+n:xi+4*n].mean(axis=1); row = white[yi+n:yi+4*n, xi-n:xi+n+1].mean(axis=0)
    c = lambda a: (np.clip(a-np.median(a)-15, 0, None)*np.arange(-n, n+1)).sum()/max(np.clip(a-np.median(a)-15, 0, None).sum(), 1e-9)
    if np.ptp(col) < 40 or np.ptp(row) < 40: return None
    return ((xi+c(row)-ox)/k, (yi+c(col)-oy)/k)
for _ in range(3):
    H = homography(P, Q); pr = ap(H, P); R = [refine(q) for q in pr]
    ok = [i for i, r in enumerate(R) if r and np.hypot(*(np.array(r)-pr[i])) < 6]
    H = homography(P[ok], np.array([R[i] for i in ok])); Q = ap(H, P)
res = np.array([R[i] for i in ok])-ap(H, P[ok])
print('grid points used', len(ok), 'residual rms px', res.std(axis=0).round(2))
fs = np.arange(619, 1093, 1.0); ds = np.arange(-40, -0.3, .05); trace = []
for f in fs:
    u, v = nrm(np.full(len(ds), f), ds); q = ap(H, np.c_[u, v])
    xi = (q[:,0]*k+ox).round().astype(int); yi = (q[:,1]*k+oy).round().astype(int)
    c = np.mean([img[yi, xi+j] for j in (-1, 0, 1)], axis=0); yel = np.minimum(c[:,0], c[:,1])-c[:,2]
    yel[(c[:,0] < 90)] = 0
    trace.append((f, yel))
raw = []; prev = -2.0
for f, yel in trace:
    win = np.abs(ds-prev) < (3.0 if 840 < f < 960 else 1.5)
    y = np.where(win, np.clip(yel-25, 0, None), 0)
    if y.max() < 5 or abs(f-868) < 3: raw.append(np.nan); continue
    pk = ds[y.argmax()]; m = np.abs(ds-pk) < .6; val = (ds*y*m).sum()/(y*m).sum()
    raw.append(val); prev = val
raw = np.array(raw); good = ~np.isnan(raw)
s = np.interp(fs, fs[good], raw[good])
print('points found', good.sum(), 'of', len(fs))
with open(out+'/2026-11-25_gp868_S11_digitised.csv', 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(['f_MHz', 'S11_dB', 'interpolated'])
    for a, b, g in zip(fs, s, good): w.writerow([int(a), f'{b:.2f}', int(not g)])
at = lambda f: np.interp(f, fs, s)
for f in (843, 868.286, 869.5, 893): print(f, round(float(at(f)), 2))
i = s.argmin(); print('min', fs[i], s[i].round(2))
b = fs[s <= -10]; print('-10 dB band', b.min(), b.max())
