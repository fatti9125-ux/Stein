"""Per-frame bounding box of non-background pixels inside a region (tracks a character's
size/position to tell a hard swap from a scale/slide animation).
usage: python3 bbox_track.py clip.mp4 t0 t1 x0,y0,x1,y1"""
import cv2, sys, numpy as np
p, t0, t1 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]); x0, y0, x1, y1 = [int(v) for v in sys.argv[4].split(',')]
cap = cv2.VideoCapture(p); fps = cap.get(cv2.CAP_PROP_FPS) or 30
cap.set(cv2.CAP_PROP_POS_FRAMES, int(round(t0 * fps))); i = int(round(t0 * fps)); prev = None
while i <= int(round(t1 * fps)):
    ok, f = cap.read()
    if not ok: break
    r = f[y0:y1, x0:x1].astype(int); bg = np.array([248, 234, 196])        # BGR of the #C4EAF8-ish stage
    m = np.abs(r - bg).sum(2) > 60
    ys, xs = np.nonzero(m)
    bb = (xs.min() + x0, ys.min() + y0, xs.max() + x0, ys.max() + y0) if len(xs) else None
    face = r[m].mean(0).round().astype(int).tolist() if len(xs) else None
    d = '' if prev is None else f'  changed {float((np.abs(f[y0:y1, x0:x1].astype(int) - prev).sum(2) > 30).mean()):.3f}'
    print(f'f{i} {i / fps:.3f}s bbox {bb} w {bb[2] - bb[0] if bb else 0} h {bb[3] - bb[1] if bb else 0}{d}')
    prev = f[y0:y1, x0:x1].astype(int); i += 1
