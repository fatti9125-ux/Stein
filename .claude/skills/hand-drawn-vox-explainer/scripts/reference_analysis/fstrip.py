"""Every frame of a clip between t0 and t1 as a labelled grid (frame-by-frame viewing).
usage: python3 fstrip.py clip.mp4 t0 t1 out.jpg [cols] [x0,y0,x1,y1 crop] [width]"""
import cv2, sys, numpy as np
p, t0, t1, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
cols = int(sys.argv[5]) if len(sys.argv) > 5 else 6
crop = [int(v) for v in sys.argv[6].split(',')] if len(sys.argv) > 6 and sys.argv[6] != '-' else None
W = int(sys.argv[7]) if len(sys.argv) > 7 else 320
cap = cv2.VideoCapture(p); fps = cap.get(cv2.CAP_PROP_FPS) or 30
f0, f1 = int(round(t0 * fps)), int(round(t1 * fps)); cap.set(cv2.CAP_PROP_POS_FRAMES, f0)
tiles = []
for i in range(f0, f1 + 1):
    ok, f = cap.read()
    if not ok: break
    if crop: f = f[crop[1]:crop[3], crop[0]:crop[2]]
    h = int(f.shape[0] * W / f.shape[1]); f = cv2.resize(f, (W, h), interpolation=cv2.INTER_AREA)
    cv2.rectangle(f, (0, 0), (118, 20), (255, 255, 255), -1)
    cv2.putText(f, f'f{i} {i / fps:.2f}s', (3, 15), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 0, 0), 1)
    tiles.append(f)
while len(tiles) % cols: tiles.append(np.full_like(tiles[0], 255))
rows = [np.hstack(tiles[r:r + cols]) for r in range(0, len(tiles), cols)]
cv2.imwrite(out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 85])
