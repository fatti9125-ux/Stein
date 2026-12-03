"""Frame-by-frame event scan of reference clips (every frame at native fps).

For each clip: diff every frame against the previous one (at 320x180), merge consecutive
changed frames into events, and classify each event by comparing its first and last frame
inside the changed box:
  tint   - same drawing (edges/luminance match) but colour changed: a face going red/green
  swap   - the drawing changed (pose swap, cut-in, cut-out)
and record how many frames it took (1 = hard cut, >1 = animated).
usage: python3 frame_events.py <clips_dir> <out.json>
"""
import cv2, numpy as np, json, sys, glob, os

def load(p, W=320, H=180):
    cap = cv2.VideoCapture(p); fr = []
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    while True:
        ok, f = cap.read()
        if not ok: break
        fr.append(cv2.resize(f, (W, H), interpolation=cv2.INTER_AREA))
    return fps, fr

def event_info(a, b, box):
    x0, y0, x1, y1 = box
    A = a[y0:y1, x0:x1].astype(np.int16); B = b[y0:y1, x0:x1].astype(np.int16)
    ga = cv2.cvtColor(a[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY); gb = cv2.cvtColor(b[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY)
    ea = cv2.Canny(ga, 60, 140) > 0; eb = cv2.Canny(gb, 60, 140) > 0
    edge_change = float((ea ^ eb).mean())
    d = np.abs(A - B).sum(2); ch = d > 40
    mean_shift = (B[ch].mean(0) - A[ch].mean(0)).tolist() if ch.any() else [0, 0, 0]   # BGR
    return edge_change, float(ch.mean()), mean_shift

def scan(path):
    fps, fr = load(path)
    diffs = []
    for i in range(1, len(fr)):
        d = np.abs(fr[i].astype(np.int16) - fr[i - 1].astype(np.int16)).sum(2) > 30
        diffs.append(d)
    ev, cur = [], None
    for i, d in enumerate(diffs, start=1):
        n = int(d.sum())
        if n > 12:
            ys, xs = np.nonzero(d)
            bb = [xs.min(), ys.min(), xs.max() + 1, ys.max() + 1]
            if cur and i - cur['end'] <= 2:
                cur['end'] = i; cur['box'] = [min(cur['box'][0], bb[0]), min(cur['box'][1], bb[1]), max(cur['box'][2], bb[2]), max(cur['box'][3], bb[3])]
                cur['px'].append(n)
            else:
                if cur: ev.append(cur)
                cur = dict(start=i, end=i, box=bb, px=[n])
    if cur: ev.append(cur)
    out = []
    for e in ev:
        a, b = fr[e['start'] - 1], fr[min(e['end'], len(fr) - 1)]
        edge, area, shift = event_info(a, b, e['box'])
        nfr = e['end'] - e['start'] + 1
        kind = 'tint' if (edge < 0.02 and area > 0.05) else 'swap'
        out.append(dict(t=round(e['start'] / fps, 3), frames=nfr, dur=round(nfr / fps, 3),
                        box=[int(v * 4) for v in e['box']], edge=round(edge, 4), area=round(area, 3),
                        bgr_shift=[round(v) for v in shift], kind=kind, px=e['px']))
    return dict(fps=fps, frames=len(fr), events=out)

if __name__ == '__main__':
    res = {}
    for p in sorted(glob.glob(os.path.join(sys.argv[1], '*.mp4'))):
        res[os.path.basename(p)[:3]] = scan(p)
    json.dump(res, open(sys.argv[2], 'w'))
    print(len(res), 'clips', sum(len(v['events']) for v in res.values()), 'events')
