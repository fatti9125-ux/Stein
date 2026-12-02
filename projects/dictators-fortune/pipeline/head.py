"""Buffet explainer, v3: staged like the reference clips (01–05).
- One big waist-up ANCHOR character bottom-left (cropped by the frame), staying through the beat; a second
  character can enter bottom-right. They face each other (engine auto-flips by tagged facing).
- A small stacked header top-centre: subject / date / context.
- Content builds left-to-right next to the anchor like a sentence (element, arrow, element), each with a small
  hand-lettered label above. Auto-layout spaces the row evenly in the free area, so nothing overlaps.
- Things simply appear on their word (quick settle, no big pops); hard cuts between beats; occasional zoom punch.
- Numbers are plain hand-lettered text that counts up; archive photos / plates are feathered vignettes.
Timing: cue phrases are looked up in the forced-aligned script; visuals land LEAD seconds before the word."""
import json, re
TOK = json.load(open('vo/script_words.json'))
LIB = json.load(open('editor/library.json'))
DUR = 1145.6
LEAD = 0.15
N = [t['n'] for t in TOK]
cur = 0
MISS = []

def norm(s): return [re.sub(r"[^a-z0-9]", "", w.lower().replace('’', "'")) for w in re.findall(r"[\w$€¢'’.,%\-]+", s)]

def T(phrase, back=40):
    """scene start: next occurrence of phrase after the previous scene start"""
    global cur
    p = [w for w in norm(phrase) if w]
    for i in range(max(0, cur - back), len(N) - len(p) + 1):
        if N[i:i + len(p)] == p:
            cur = i
            return round(max(0, TOK[i]['s'] - LEAD), 2)
    MISS.append(('scene', phrase, None)); return round(TOK[min(cur + 5, len(TOK) - 1)]['s'], 2)

def TA(phrase, near, end=False):
    p = [w for w in norm(phrase) if w]
    for i in range(len(N) - len(p) + 1):
        if N[i:i + len(p)] == p and TOK[i]['s'] >= near - 1.0:
            return round(max(0, (TOK[i + len(p) - 1]['e'] if end else TOK[i]['s']) - LEAD), 2)
    MISS.append(('cue', phrase, near)); return round(near, 2)

RED = '#D0362C'
AH, AY = 1000, 1370          # anchor: full-body height and feet line (feet below frame -> waist-up crop)

# ---------- element specs (cue = script phrase; resolved per scene) ----------
def A(a, cue=None, lab=None, x=300, **k):  return dict(kind='anchor', a=a, cue=cue, lab=lab, x=x, **k)
def B(a, cue=None, lab=None, x=1640, **k): return dict(kind='anchor', a=a, cue=cue, lab=lab, x=x, side='R', **k)
def E(a, cue=None, lab=None, h=240, **k):  return dict(kind='e', a=a, cue=cue, lab=lab, h=h, **k)
def Nm(to, cue=None, pre='', suf='', dec=0, cap='', size=110, frm=None, color=None, **k):
    return dict(kind='n', to=to, cue=cue, pre=pre, suf=suf, dec=dec, cap=cap, size=size, frm=frm, color=color, **k)
FALLBACK = {}
def P(a, cue=None, cap=None, w=560, gray=False, **k):
    if a not in LIB: a, gray = FALLBACK[a], False      # archive photo not downloaded yet -> matching plate
    elif a.startswith('A-'): gray = True              # real photos = grayscale feathered archive vignettes (ref clips 01/04)
    return dict(kind='p', a=a, cue=cue, cap=cap, w=w, gray=gray, **k)
def Tx(t, cue=None, size=46, cls='hand', color=None, w=None, **k): return dict(kind='t', t=t, cue=cue, size=size, cls=cls, color=color, w=w, **k)
def X(cue): return dict(kind='x', cue=cue)            # red X over the previous element
def O(cue): return dict(kind='o', cue=cue)            # red ink circle round the previous element
def ARW(): return dict(kind='arrow')                  # arrow between neighbours (appears with the next one)
def SFX(name, cue, vol=0.5): return dict(kind='sfx', a=name, cue=cue, vol=vol)
def BUB(t, cue, x, y, w, tx, ty, h=110, size=36, out=None): return dict(kind='bub', t=t, cue=cue, x=x, y=y, w=w, tx=tx, ty=ty, h=h, size=size, out=out)
def THK(t, cue, x, y, w, tx, ty, h=150, size=34, a=None): return dict(kind='think', t=t, cue=cue, x=x, y=y, w=w, tx=tx, ty=ty, h=h, size=size, a=a)
def RAW(d, cue=None): return dict(kind='raw', d=d, cue=cue)
def PA(a, cue=None, cap=None): return dict(kind='anchor', a=a, cue=cue, photo=True, cap=cap, x=300)

def width_of(sp):
    k = sp['kind']
    if k == 'e': L = LIB[sp['a']]; return sp['h'] * L['w'] / L['h']
    if k == 'n': return max(len(f"{sp['pre']}{sp['to']:,}{sp['suf']}"), len(sp['cap']) * 0.55) * sp['size'] * 0.42 + 20
    if k == 'p': return sp['w']
    if k == 't': return sp['w'] or len(sp['t']) * sp['size'] * 0.42
    return 0
def height_of(sp):
    k = sp['kind']
    if k == 'e': return sp['h']
    if k == 'n': return sp['size'] * 1.3
    if k == 'p': L = LIB[sp['a']]; return sp['w'] * L['h'] / L['w']
    if k == 't': return sp['size']
    return 0

S = []
def scene(cue, head=('', '', ''), anchors=(), rows=(), extra=(), z=None, out_prev=False):
    s = T(cue) if isinstance(cue, str) else cue
    at = lambda c: s if c is None else (c if isinstance(c, (int, float)) else TA(c, s))
    items = []
    right = any(a.get('side') == 'R' for a in anchors)
    x0, x1 = (700, 1300) if right else (700, 1870)
    for a in anchors:
        if a.get('photo'):                 # archive portrait as the chapter anchor (feathered grayscale vignette, left)
            d = dict(k='photo', a=a['a'], x=330, y=640, w=600, gray=True, at=at(a['cue']), cs=34)
            if a.get('cap'): d['cap'] = a['cap']
            items.append(d); continue
        L = LIB[a['a']]; ah = min(a.get('h', AH), 640 * L['h'] / L['w'])      # wide sprites (props in hand) get scaled down
        ax = a['x'] if ah * L['w'] / L['h'] < 600 else (330 if a['x'] < 960 else 1590)
        d = dict(k='img', a=a['a'], x=ax, y=a.get('y', round(AY - AH + ah)), h=round(ah), at=at(a['cue']))
        for kk in ('noPop', 'out', 'face', 'lab'):
            if a.get(kk) is not None: d[kk] = a[kk] if kk != 'out' else at(a[kk])
        if a.get('lab'): d['ls'] = 38
        if a.get('side') == 'R' and not a.get('noPop'): d['in'] = 'right'
        items.append(d)
    # ---------- v6 layout (deep analysis of clips 01-05, deep/*.jpg): every element joins ONE tight cluster beside the anchor.
    # A new element takes the first free spot reading top-left -> right, then the next row down, touching its neighbours
    # (gap 14 px; feathered photos may be overlapped at their edges). Earlier elements hold still. When the newcomer does not
    # fit, the whole group shrinks and re-packs over 0.27 s (make-room, ref clip 01 #34-36, clip 05 #24). Labels sit directly
    # above their picture; numbers are small hand-lettered labels (ref "Out of 108 / destroyed tanks"), never giant type.
    rows = [r for r in rows if r]
    flat = [sp for r in rows for sp in r]
    gx0 = 70 if not any(a.get('side') != 'R' for a in anchors) else 640
    for a in anchors:
        if a.get('photo'): gx0 = 660; continue
        if a.get('side') != 'R':
            L = LIB[a['a']]; ah = min(a.get('h', AH), 640 * L['h'] / L['w']); aw = ah * L['w'] / L['h']
            ax_ = a['x'] if aw < 600 else 330
            gx0 = max(560, min(760, ax_ + aw / 2 - 30))
    gx1, gy0, gy1, G = 1890, 140, 1066, 14
    obst = []
    hl = [x for x in (head[0], head[1] if len(head) > 1 else '', head[2] if len(head) > 2 else '') if x]
    obst.append([0, 0, 1920, 98])            # v7: bold chapter title row + corner icon (ref clips 01-07)
    if hl: obst.append([960 - max(len(x) for x in hl) * 9 - 24, 98, 960 + max(len(x) for x in hl) * 9 + 24, 104 + 33 * len(hl)])
    for a in anchors:
        if a.get('side') == 'R':
            L = LIB[a['a']]; ah = min(a.get('h', AH), 640 * L['h'] / L['w']); aw = ah * L['w'] / L['h']
            obst.append([a['x'] - aw / 2 + 30, AY - AH + 30, a['x'] + aw / 2, 1080])
    for sp in extra:
        if sp['kind'] in ('bub', 'think'):
            obst.append([sp['x'] - 10, sp['y'] - 10, sp['x'] + sp['w'] + 10, sp['y'] + sp['h'] + 10])
            obst.append([min(sp['x'], sp['tx']) - 10, sp['y'], sp['x'] + 260, max(sp['y'] + sp['h'], sp['ty']) + 10])   # keep the tail clear too
        if sp['kind'] == 'raw' and sp['d'].get('a') == 'G06-01': obst.append([1600, 995, 1800, 1080])
    def numtxt(sp):
        if sp['frm'] is not None and sp['frm'] == sp['to']: return f"{sp['pre']}{sp['to']}{sp['suf']}"
        return f"{sp['pre']}{sp['to']:,.{sp['dec']}f}{sp['suf']}"
    els = []; marks = []; arrows = []; pending = False
    for sp in flat:
        k = sp['kind']
        if k == 'arrow': pending = True; continue
        if k in ('x', 'o'):
            if els: marks.append((len(els) - 1, k, at(sp['cue'])))
            continue
        if k == 'sfx': items.append(dict(k='sfx', a=sp['a'], at=at(sp['cue']), vol=sp['vol'])); continue
        e = dict(sp=sp, t=at(sp['cue']), out=at(sp['out']) if sp.get('out') else None, ext=0)
        if k == 'e':
            L = LIB[sp['a']]; ar = L['w'] / L['h']; ih = min(470, max(230, sp['h'] * 1.65))
            nl = len(sp['lab'].split('|')) if sp.get('lab') else 0; lab = nl * 41 + (6 if nl else 0)
            e.update(w=max(ih * ar, max([len(x) for x in (sp.get('lab') or '').split('|')]) * 19), h=ih + lab, oy=lab / 2, ih=ih)
        elif k == 'n':
            sz = 58; cs = 38; txt = numtxt(sp)
            top = (cs + sz * 0.95) if sp['cap'] else sz * 0.8
            e.update(w=max(len(txt) * sz * 0.5, len(sp['cap']) * cs * 0.47) + 20, sz=sz, cs=cs)
            e.update(h=top + sz * 0.22); e['oy'] = top - e['h'] / 2
        elif k == 'p':
            L = LIB[sp['a']]; pw = sp['w'] * 1.3; ph = pw * L['h'] / L['w']; cap = 48 if sp.get('cap') else 0
            e.update(w=pw, h=ph + cap, oy=cap / 2, pw=pw, cap=cap)
        else:
            sz = min(sp['size'], 48)
            e.update(w=len(sp['t']) * sz * 0.5 + 16, h=sz * 1.25, sz=sz); e['oy'] = sz * 0.95 - e['h'] / 2
        if pending and els: arrows.append(len(els))
        pending = False
        els.append(e)
    # a one-to-one row of numbers/words under a row of pictures = small labels sitting ABOVE those pictures (space reserved)
    if len(rows) == 2:
        r1 = [i for i, e in enumerate(els) if e['sp'] in rows[0]]; r2 = [i for i, e in enumerate(els) if e['sp'] in rows[1]]
        if len(r1) == len(r2) and all(els[i]['sp']['kind'] in ('n', 't') for i in r2) and all(els[i]['sp']['kind'] in ('e', 'p') for i in r1):
            for a_, b_ in zip(r1, r2):
                els[b_]['att'] = a_; pa = els[a_]; ex = els[b_]['h'] + 2
                pa['ext'] = ex; pa['h'] += ex; pa['oy'] += ex / 2; pa['w'] = max(pa['w'], els[b_]['w'])
    def ov(a, b): return max(0, min(a[2], b[2]) - max(a[0], b[0])) > 0.5 and max(0, min(a[3], b[3]) - max(a[1], b[1])) > 0.5
    def body(i, r, s):
        e = els[i]
        if e['sp']['kind'] != 'p': return r
        ins = min(36 * s, (r[2] - r[0]) * 0.07)
        return [r[0] + ins, r[1], r[2] - ins, r[3] - ins]
    def try_pack(idx, s):
        out = {}; rects = []
        for i in idx:
            e = els[i]; w, h = e['w'] * s, e['h'] * s; pad = 95 * s if i in arrows else 0
            xs = sorted({gx0} | {r[2] + G for r in obst + rects}); ys = sorted({gy0} | {r[3] + G for r in obst + rects})
            best = None
            for y in ys:
                if y + h > gy1 or y < gy0: continue
                for x in xs:
                    x_ = x + pad
                    if x_ < gx0 or x_ + w > gx1: continue
                    r = body(i, [x_, y, x_ + w, y + h], s)
                    if any(ov(r, q) for q in obst + rects): continue
                    sc = y + 0.35 * (x_ - gx0)
                    if best is None or sc < best[0]: best = (sc, [x_, y, x_ + w, y + h])
            if best is None: return None
            r = best[1]; out[i] = ((r[0] + r[2]) / 2, (r[1] + r[3]) / 2, s); rects.append(body(i, r, s))
        return out
    smax = [min(1.75, 560 / max([e['h'] for e in els] or [1]))]
    def pack(idx, prev=None):
        att = [i for i in idx if 'att' in els[i] and els[i]['att'] in idx]
        main = [i for i in idx if i not in att]
        s = smax[0]
        while True:
            out = try_pack(main, s)
            if out is not None or s < 0.36: break
            s *= 0.9
        if out is None: out = {i: (1200, 600, s) for i in main}
        smax[0] = s
        for i in att:
            px, py, pf = out[els[i]['att']]; pe = els[els[i]['att']]
            out[i] = (px, py - pe['h'] * pf / 2 + els[i]['h'] * pf / 2, pf)
        return out
    times = sorted(set(e['t'] for e in els) | set(e['out'] for e in els if e['out'] is not None))
    lay = []; last = None
    for t in times:
        idx = [i for i, e in enumerate(els) if e['t'] <= t and (e['out'] is None or e['out'] > t)]
        if idx: last = pack(idx, last); lay.append((t, last))
    def anchor(i, cx, cy, f): return (cx, cy + els[i]['oy'] * f)
    mvs = {}
    for i, e in enumerate(els):
        L0 = next(L for t, L in lay if t >= e['t'] and i in L); cx, cy, f0 = L0[i]
        ax, ay = anchor(i, cx, cy, f0); sp = e['sp']; k = sp['kind']
        if k == 'e':
            d = dict(k='img', a=sp['a'], x=round(ax), y=round(ay), h=round(e['ih'] * f0), center=1, still=1, at=e['t'])
            for kk in ('lab', 'rot', 'noPop'):
                if sp.get(kk) is not None: d[kk] = sp[kk]
            if sp.get('lab'): d['ls'] = round(38 * f0)
        elif k == 'n':
            sz = round(e['sz'] * f0); d = dict(k='counter', plain=True, to=sp['to'], pre=sp['pre'], suf=sp['suf'], dec=sp['dec'], cap=sp['cap'], size=sz, cs=round(e['cs'] * f0), x=round(ax), y=round(ay), at=e['t'], rot=0)
            if sp['frm'] is not None: d['from'] = sp['frm']
            if sp['frm'] is not None and sp['frm'] == sp['to']: d['nosep'] = True
        elif k == 'p':
            d = dict(k='photo', a=sp['a'], x=round(ax), y=round(ay), w=round(e['pw'] * f0), at=e['t'], cs=round(38 * f0))
            if sp.get('cap'): d['cap'] = sp['cap']
            if sp.get('gray'): d['gray'] = True
        else:
            d = dict(k='text', t=sp['t'], x=round(ax), y=round(ay), size=round(e['sz'] * f0), cls='hand', at=e['t'])
        if e['out'] is not None: d['out'] = e['out']
        mv = []
        for t, L in lay:
            if t <= e['t'] or i not in L: continue
            cx, cy, f = L[i]; nx, ny = anchor(i, cx, cy, f)
            mv.append(f"{t},{round(nx - ax)},{round(ny - ay)},{round(f / f0, 3)}")
        if mv: d['mv'] = ';'.join(mv)
        mvs[i] = (ax, ay, f0); (items.insert(len([x for x in items if x['k'] == 'img' and x.get('h', 0) >= 700]), d) if k == 'p' else items.append(d))
    # attached red X / circle: follow their element through every re-pack
    for i, kind, t0 in marks:
        e = els[i]
        Ls = [(t, L) for t, L in lay if i in L]
        cur = [L for t, L in Ls if t <= t0]; L0 = cur[-1] if cur else Ls[0][1]
        cx, cy, f = L0[i]; w, h = e['w'] * f, e['h'] * f; icy = cy + e['oy'] * f
        if kind == 'x': d = dict(k='xmark', x=round(cx), y=round(icy), s=round(max(30, min(w, h - 2 * e['oy'] * f) * 0.32)), at=t0)
        else: d = dict(k='loop', x=round(cx), y=round(icy), rx=round(w * 0.62), ry=round(h * 0.62), color=RED, sw=7, at=t0)
        mv = []
        for t, L in Ls:
            if t <= t0: continue
            nx, ny, nf = L[i]; mv.append(f"{t},{round(nx - cx)},{round(ny + e['oy'] * nf - icy)},{round(nf / f, 3)}")
        if mv: d['mv'] = ';'.join(mv)
        items.append(d)
    # arrows between neighbours: redrawn (without re-animating) after every re-pack
    for j in arrows:
        i = j - 1; first = True
        for n_, (t, L) in enumerate(lay):
            if j not in L or i not in L: continue
            ax_, ay_, fa = L[i]; bx, by, fb = L[j]
            nxt = next((tt for tt, LL in lay[n_ + 1:]), None)
            pa = (ax_, ay_ + els[i]['oy'] * fa); pb = (bx, by + els[j]['oy'] * fb)
            def edge(c, o, w, hh):
                dx, dy = o[0] - c[0], o[1] - c[1]
                if dx == 0 and dy == 0: return c
                t_ = min(abs(w / 2 / dx) if dx else 9e9, abs(hh / 2 / dy) if dy else 9e9)
                return (c[0] + dx * min(t_, 0.95), c[1] + dy * min(t_, 0.95))
            s0 = edge(pa, pb, els[i]['w'] * fa * 0.95, (els[i]['h'] - 2 * els[i]['oy']) * fa * 0.95)
            s1 = edge(pb, pa, els[j]['w'] * fb * 0.95, (els[j]['h'] - 2 * els[j]['oy']) * fb * 0.95)
            if ((s1[0] - s0[0]) ** 2 + (s1[1] - s0[1]) ** 2) ** 0.5 < 50: continue
            d = dict(k='arrow', x=round(s0[0]), y=round(s0[1]), x2=round(s1[0]), y2=round(s1[1]), bend=-15, at=t)
            if not first: d['noPop'] = True
            if nxt is not None: d['out'] = nxt
            items.append(d); first = False
    for sp in extra:
        k = sp['kind']
        if k == 'raw': d = dict(sp['d']); d['at'] = d.get('at', at(sp['cue'])); items.append(d)
        elif k == 'bub':
            d = dict(k='bubble', t=sp['t'], x=sp['x'], y=sp['y'], w=sp['w'], h=sp['h'], tx=sp['tx'], ty=sp['ty'], size=max(38, sp['size']), at=at(sp['cue']))
            if sp['out']: d['out'] = at(sp['out'])
            items.append(d)
        elif k == 'think':
            d = dict(k='think', t=sp['t'], x=sp['x'], y=sp['y'], w=sp['w'], h=sp['h'], tx=sp['tx'], ty=sp['ty'], size=sp['size'], at=at(sp['cue']))
            if sp['a']: d['a'] = sp['a']; d['t'] = ''
            items.append(d)
        elif k == 'sfx': items.append(dict(k='sfx', a=sp['a'], at=at(sp['cue']), vol=sp['vol']))
    h = dict(a=head[0], b=head[1] if len(head) > 1 else '', c=head[2] if len(head) > 2 else '')
    sc = dict(id=f's{len(S)+1:03d}', s=s, e=0, h=h, items=items, tr='cut')
    if z: sc['z'] = ';'.join(f"{at(c)},{zs},{zx},{zy}" for c, zs, zx, zy in z)
    S.append(sc)

