"""Per-frame box of one colour (e.g. a gold tiara) to measure a flying/growing prop.
usage: python3 color_track.py clip.mp4 t0 t1 hue_lo hue_hi [x0,y0,x1,y1] [sat_min]   (OpenCV hue 0-180)"""
import cv2, sys, numpy as np
p, t0, t1, h0, h1 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
roi = [int(v) for v in sys.argv[6].split(',')] if len(sys.argv) > 6 else None
smin = int(sys.argv[7]) if len(sys.argv) > 7 else 120
cap = cv2.VideoCapture(p); fps = cap.get(5) or 30; i = int(round(t0 * fps)); cap.set(1, i); prev = None
while i <= int(round(t1 * fps)):
    ok, f = cap.read()
    if not ok: break
    if roi: f = f[roi[1]:roi[3], roi[0]:roi[2]]
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV); m = (hsv[..., 0] >= h0) & (hsv[..., 0] <= h1) & (hsv[..., 1] >= smin) & (hsv[..., 2] > 120)
    ys, xs = np.nonzero(m); ox, oy = (roi[0], roi[1]) if roi else (0, 0)
    if len(xs) > 20:
        x0, x1, y0, y1 = xs.min() + ox, xs.max() + ox, ys.min() + oy, ys.max() + oy
        c = ((x0 + x1) / 2, (y0 + y1) / 2); w = x1 - x0
        d = '' if prev is None else f'  dx {c[0]-prev[0]:+.0f} dy {c[1]-prev[1]:+.0f} scale x{w/prev[2]:.2f}'
        print(f'f{i} {i/fps:.3f}s box ({x0},{y0},{x1},{y1}) w {w} centre ({c[0]:.0f},{c[1]:.0f}){d}'); prev = (c[0], c[1], max(w, 1))
    else:
        print(f'f{i} {i/fps:.3f}s none'); prev = None
    i += 1
