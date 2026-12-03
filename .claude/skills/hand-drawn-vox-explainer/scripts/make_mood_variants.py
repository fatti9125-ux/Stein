"""Make angry / sick versions of a character drawing the way the reference clips draw them.

In the Evil Popes clips a mood change is a separate drawing swapped in on one frame:
  angry  - the skin (face, neck, ears, bare hands) is filled flat coral red  #F65A5A
  sick   - the skin is filled flat pale sage green                          #B4DCB4 (to #CCDCA4)
The line art, hair, clothes and eyes keep their colours. Nothing fades or wipes.
When the pack has no angry/sick pose, this script makes one by recolouring only the
skin pixels (light shading is kept so the face doesn't go flat-dead), so the swap looks the same.

usage: python3 make_mood_variants.py <in.webp|png> [out_dir] [--no-hands] [--tol=13] [--lib=editor/library.json]
(always look at the result: lower --tol if hair or clothes turned colour, raise it if the face is patchy)
writes <name>@angry.webp and <name>@sick.webp next to the input (or in out_dir).
Skin = warm hue (OpenCV H 0-25 or 170-180), moderate saturation, bright. With --no-hands only
the top 45 % of the drawing is recoloured (face and neck).
"""
import sys, os, cv2, numpy as np
from PIL import Image

MOODS = {'angry': (0xF6, 0x5A, 0x5A), 'sick': (0xB4, 0xDC, 0xB4)}

def skin_mask(rgba, hands=True, tol=13.0):
    """Skin = pixels close (in Lab) to this drawing's own face colour, sampled in the head zone.
    Calibrating per drawing keeps tan suits, wood and gold out even when their hue is near skin."""
    rgb = np.ascontiguousarray(rgba[..., :3]); a = rgba[..., 3]
    hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV).astype(int); v = hsv[..., 2]
    lab = cv2.cvtColor(rgb, cv2.COLOR_RGB2LAB).astype(float)
    ys = np.nonzero(a > 200)[0]; top, bot = ys.min(), ys.max(); H = bot - top
    broad = (((hsv[..., 0] <= 25) | (hsv[..., 0] >= 170)) & (hsv[..., 1] >= 35) & (hsv[..., 1] <= 190) & (v >= 140) & (a > 200))
    head = np.zeros_like(broad); head[top:int(top + 0.22 * H)] = True
    seed = broad & head
    if seed.sum() < 50: return np.zeros_like(broad), v
    ref = np.median(lab[seed], axis=0)
    spread = np.median(np.sqrt(((lab[seed] - ref) ** 2).sum(-1)))
    tol = min(24.0, max(tol, 2.4 * spread))                     # heavily shaded (often darker) skin needs a wider range
    d = np.sqrt(((lab - ref) ** 2).sum(-1))
    m = ((d < tol) | ((d < tol * 1.25) & head)) & (a > 200) & (v >= 90)    # shadows on the face are allowed a wider range
    hs, ss = hsv[..., 0][seed], hsv[..., 1][seed]                           # and stay inside the face's own hue/saturation
    m &= (hsv[..., 0] >= np.percentile(hs, 3) - 3) & (hsv[..., 0] <= np.percentile(hs, 97) + 3) & (hsv[..., 1] <= np.percentile(ss, 97) + 15) & (hsv[..., 1] >= np.percentile(ss, 3) - 8)
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, labl, st, _ = cv2.connectedComponentsWithStats(m, 8)
    keep = np.zeros_like(m); area_min = 0.0015 * (a > 200).sum()
    for i in range(1, n):
        x, y, w, hh, ar = st[i]
        if ar < area_min: continue
        if not hands and y > top + 0.45 * H: continue
        keep[labl == i] = 1
    keep = cv2.dilate(keep, np.ones((3, 3), np.uint8)) & (v >= 85).astype(np.uint8)   # cover the AA edge, never the outline
    return keep.astype(bool), v

def recolour(path, out_dir=None, hands=True, tol=13.0):
    im = Image.open(path).convert('RGBA'); rgba = np.array(im)
    m, v = skin_mask(rgba, hands, tol)
    if m.sum() == 0:
        print('no skin found in', path); return []
    ref = np.median(v[m])
    outs = []
    base, _ = os.path.splitext(os.path.basename(path)); out_dir = out_dir or os.path.dirname(path)
    for mood, col in MOODS.items():
        o = rgba.copy().astype(float)
        shade = np.clip(v[m] / ref, 0.72, 1.06)[:, None]          # keep the drawing's own light shading
        o[m, :3] = np.clip(np.array(col)[None, :] * shade, 0, 255)
        p = os.path.join(out_dir, f'{base}@{mood}.webp')
        Image.fromarray(o.astype(np.uint8)).save(p, quality=92); outs.append(p)
    print(path, 'skin px', int(m.sum()), '->', outs)
    return outs

if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    tol = next((float(a.split('=')[1]) for a in sys.argv if a.startswith('--tol=')), 13.0)
    lib = next((a.split('=', 1)[1] for a in sys.argv if a.startswith('--lib=')), None)
    outs = recolour(args[0], args[1] if len(args) > 1 else None, hands='--no-hands' not in sys.argv, tol=tol)
    if lib and outs:                                   # register '<id>@angry' / '<id>@sick' in the editor library
        import json
        L = json.load(open(lib)); base = os.path.splitext(os.path.basename(args[0]))[0]
        for o in outs:
            key = os.path.splitext(os.path.basename(o))[0]
            L[key] = dict(L.get(base, {}), d=f"{L.get(base, {}).get('d', base)} ({key.split('@')[1]})")
        json.dump(L, open(lib, 'w'), indent=1); print('library +', len(outs))
