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


# ---------- v8 pacing: collect scenes first, then split any composition longer than ~9 s at a beat near its middle
# (references: composition reset every 5-9 s, carry-over = anchor portrait + header) ----------
_scene = scene
SPECS = []
def scene(cue, head=('', '', ''), anchors=(), rows=(), extra=(), **kw):
    s = T(cue) if isinstance(cue, str) else cue
    SPECS.append((s, head, anchors, rows, extra, kw))

# ======================= v9: the user's hand-drawn pack (H-*) replaces photo anchors and generic icons =======================
CHAR = {'A-P-hitler': 'H-C01-01', 'A-P-batista': 'H-C01-02', 'A-P-bokassa': 'H-C01-03', 'A-P-babydoc': 'H-C01-04', 'A-P-marcos': 'H-C01-05',
        'A-P-noriega': 'H-C01-06', 'A-P-ceausescu': 'H-C02-01', 'A-P-pinochet': 'H-C02-02', 'A-P-mobutu': 'H-C02-03', 'A-P-suharto': 'H-C02-04',
        'A-P-abacha': 'H-C02-05', 'A-P-montesinos': 'H-C02-06', 'A-P-saddam': 'H-C03-01', 'A-P-niyazov': 'H-C03-02', 'A-P-benali': 'H-C03-03',
        'A-P-mubarak': 'H-C03-04', 'A-P-gaddafi': 'H-C03-05', 'A-P-yanukovych': 'H-C03-06', 'A-P-bashir': 'H-C04-01', 'A-P-assad': 'H-C04-02',
        'A-u_trujillo': 'H-C05-01'}
_PA = PA
def PA(a, cue=None, cap=None):
    if a in CHAR: return A(CHAR[a], cue)
    return _PA(a, cue, cap)

# ============================ Cold open ============================
scene('When a dictator falls', ('', '', ''), [],
      [[E('I-moneybag', 'where the money went', 'where did the money go?', h=260)]])
scene('there is always money', ('', '', ''), [],
      [[E('I-swissbank', 'Billions hidden', 'Swiss vaults', h=230), E('I-palace', 'cash stuffed', 'cash in palace walls', h=200),
        E('I-apartment', 'apartments in Paris', 'Paris apartments', h=230)]])
scene('The World Bank estimates', ('', '', ''), [],
      [[E('I-globe', None, 'the World Bank', h=230), E('I-percent1', 'only about 1%', 'ever returned', h=200)]])
scene('So what happened to the other', ('', '', ''), [],
      [[Tx('the other 99%?', None, size=48), E('I-throne', 'gold thrones', 'gold thrones', h=220), E('I-crown', 'diamond crowns', 'diamond crowns', h=190),
        E('I-family', 'handed back to the', 'back to the family', h=190), E('I-bank', 'sitting in a bank', 'still in a bank', h=210)]])
scene("This is where every dictator's fortune", ('', '', ''), [], [],
      [RAW(dict(k='text', t="WHERE EVERY DICTATOR'S", x=960, y=470, size=96, cls='comic')),
       RAW(dict(k='text', t='FORTUNE WENT', x=960, y=590, size=96, cls='comic')),
       RAW(dict(k='img', a='I-moneybag', x=960, y=820, h=220, center=1, still=1))])

# ============================ 1. Hitler ============================
scene('Adolf Hitler Germany 1945', ('Germany', '1945'), [PA('A-P-hitler')],
      [[E('I-book', 'came from a book', 'Mein Kampf', h=230), Nm(10, 'more than 10 million', suf='M+', cap='copies sold')],
       [E('I-family', 'handed it to newlyweds', 'a wedding present', h=190)]])
scene('The royalties made him rich', ('Munich', '1933'), [PA('A-P-hitler')],
      [[E('I-moneybag', None, 'royalties', h=200), E('I-document', 'the Munich tax office', 'Munich tax office', h=200),
        Nm(400000, 'over 400,000', suf=' RM', cap='tax owed')]])
scene('Then he became Chancellor', ('Munich', '1933'), [PA('A-P-hitler')],
      [[E('I-document', None, 'tax immunity?', h=230)]],
      [BUB('"Herr Hitler accepts your proposal."', 'Herr Hitler accepts', 680, 190, 800, 500, 420, h=130, size=40)])
scene('After the war the Allies', ('Bavaria', 'after 1945'), [],
      [[E('I-flag_bavaria', 'state of Bavaria', 'state of Bavaria', h=170), E('I-book', 'banned reprints', 'reprints', h=210), X('in Germany'),
        E('I-globe', 'foreign royalties', 'foreign royalties → charity', h=200)]])
scene('The copyright finally expired', ('Germany', 'December 31, 2015'), [],
      [[E('I-calendar', None, 'Dec 31, 2015', h=220), E('I-book', 'belonging to everyone', 'public domain', h=210), E('I-people', 'belonging to everyone', '', h=170)]])

# ============================ 2. Batista ============================
scene('Fulgencio Batista Cuba 1959', ('Cuba', '1950s'), [PA('A-P-batista')],
      [[E('I-flag_cuba', None, '', h=150), E('I-chips', 'like a casino', 'casino', h=200)],
       [E('I-cash', 'dollar for dollar', 'hotel money matched', h=180), E('I-document', 'casino licence', 'casino licence', h=180)]])
scene('At 3 a.m.', ('Havana', 'January 1, 1959'), [PA('A-P-batista')],
      [[E('I-plane', 'boarded a plane', 'to the Dominican Republic', h=150), Nm(300, 'over $300 million', pre='$', suf='M+', cap='his fortune'),
        Nm(700, 'up to $700 million', pre='$', suf='M', cap='critics: whole party')]])
scene('His host was another dictator', ('Dominican Republic', '1959'), [PA('A-u_trujillo', cap='Rafael Trujillo')],
      [[E('I-flag_dominican', None, '', h=150), E('I-question', 'plots', 'anti-Castro plots', h=200)]])
scene('Batista left within months', ('Exile', '1959 – 1973'), [],
      [[E('I-flag_portugal', 'Madeira', 'Madeira', h=140), ARW(), E('I-flag_portugal', 'Estoril', 'Estoril', h=140), ARW(), E('I-flag_spain', 'died in Spain', 'Spain, 1973', h=140)],
       [E('I-moneybag', 'Cuba never got', 'back to Cuba?', h=200), X('the money back')]])

# ============================ 3. Bokassa ============================
scene('Bokassa Central African Republic 1977', ('Central African Republic', '1977'), [PA('A-P-bokassa')],
      [[E('I-flag_car', None, '', h=150), E('I-diamond', 'He wore it', 'he wore it', h=200)]])
scene('On December 4th 1977', ('Central African Republic', 'December 4, 1977'), [PA('A-P-bokassa')],
      [[E('I-throne', 'crowned himself', 'Emperor', h=220), Nm(20, 'about $20 million', pre='$', suf='M', cap='the coronation'),
        Nm(250, 'around $250 million', pre='$', suf='M', cap='yearly GDP')],
       [E('I-crown', 'The crown alone', 'the crown: $2M', h=190), E('I-diamond', '138-carat diamond', '138 carats', h=170)]])
scene('France quietly offered', ('France', '1977 – 1981'), [],
      [[E('I-flag_france', None, 'France pays the bills', h=150), E('I-diamond', 'he gave diamonds', 'diamonds for Giscard', h=190),
        E('I-document', 'When a newspaper exposed', '"the Diamonds Affair"', h=200)],
       [Tx('Giscard loses the 1981 election', 'cost Giscard the 1981', size=44)]])
scene('Giscard said he sold', ('France', '1981'), [],
      [[E('I-diamond', None, 'sold', h=180), ARW(), E('I-cash', 'gave the money', '→ Red Cross', h=170)],
       [E('I-crown', 'Bokassa lost his empire', 'lost his empire', h=180), E('I-document', 'The man he paid off', 'lost his job', h=180)]])

# ============================ 4. Baby Doc Duvalier ============================
scene('Baby Doc Duvalier Haiti 1986', ('Haiti', '1986'), [PA('A-P-babydoc')],
      [[E('I-flag_haiti', None, '', h=150), E('I-plane', 'fled Haiti', 'fled, 1986', h=140)],
       [Nm(5.7, '$5.7 million', pre='$', suf='M', dec=1, cap='in Swiss banks'), E('I-frozen', 'stayed frozen', 'frozen 24 years', h=200)]])
scene('On January 12th 2010', ('Switzerland', 'January 12, 2010'), [],
      [[E('I-swissbank', None, 'Swiss Supreme Court', h=220), E('I-hourglass', 'run out of time', 'time ran out', h=210), ARW(),
        E('I-family', 'back to the Duvalier family', '→ Duvalier family', h=190)]])
scene('Hours later', ('Haiti', 'January 12, 2010'), [],
      [[E('I-earthquake', None, 'magnitude 7.0', h=240), Tx('hundreds of thousands killed', 'hundreds of thousands', size=44)]])
scene('The Swiss government issued', ('Switzerland', '2010 – 2011'), [PA('A-P-babydoc')],
      [[E('I-frozen', None, 'emergency freeze', h=200), E('I-document', 'passed a new law', '"Lex Duvalier"', h=210)],
       [E('I-flag_haiti', 'return it to the countries', 'money back home', h=140)]])

# ============================ 5. Marcos ============================
scene('Ferdinand Marcos Philippines 1986', ('Philippines', '1986'), [PA('A-P-marcos')],
      [[P('A-u_marcos_lbj_imelda', 'When Ferdinand and Imelda', cap='Ferdinand & Imelda Marcos', w=480), E('I-palace', 'left behind a palace', 'the palace', h=180)],
       [Nm(10, '$5 to $10 billion', pre='$5–', suf='B', cap='taken')]])
scene('The Philippines set up', ('Philippines', '1986 – 2014'), [PA('A-P-marcos')],
      [[E('I-flag_philippines', None, 'PCGG', h=150), E('I-swissbank', "Switzerland's Supreme Court", 'Swiss deposits returned', h=210)],
       [Nm(658, '$658 million', pre='$', suf='M', cap='home by 2004'), Nm(29, '$29 million', pre='+$', suf='M', cap='in 2014')]])
scene('By 2015 the commission', ('Philippines', '2015'), [PA('A-P-marcos')],
      [[Nm(170, '170 billion pesos', pre='₱', suf='B', cap='recovered by 2015'), Nm(10, 'Ten billion', pre='₱', suf='B', cap='to martial-law victims')],
       [E('I-hourglass', 'it took three decades', 'three decades', h=200)]])
scene('Then in 2022', ('Philippines', '2022'), [],
      [[P('A-P-marcos', None, cap='Marcos Sr.', w=330), ARW(), Tx('President Ferdinand Marcos Jr.', 'Ferdinand Marcos Jr', size=46)]])

# ============================ 6. Noriega ============================
scene('Manuel Noriega Panama 1989', ('Panama', '1989'), [PA('A-P-noriega')],
      [[E('I-flag_panama', None, '', h=150), E('I-flag_usa', "the CIA's payroll", 'CIA payroll', h=150), E('I-cash', "cartel's", 'Medellín cartel', h=170)]])
scene('After the United States invaded', ('Panama', '1989'), [PA('A-P-noriega')],
      [[E('I-soldier', None, 'US invasion', h=230), E('I-bars', 'Florida prison', '20 years, Florida', h=230)]])
scene('Then France wanted him', ('France', 'late 1980s'), [],
      [[E('I-flag_france', None, '', h=150), E('I-bank', 'French bank accounts', 'French accounts', h=210), ARW(),
        E('I-apartment', 'three luxury apartments', '3 Left Bank apartments', h=230)]])
scene('In 2010 a Paris court', ('France', '2010'), [],
      [[E('I-gavel', None, '7 more years', h=200), Nm(2.3, '€2.3 million', pre='€', suf='M', dec=1, cap='seized'), Nm(1, '€1 million', pre='€', suf='M', cap='to Panama')]])
scene("Noriega's defence", ('France', '2010'), [PA('A-P-noriega')],
      [[E('I-family', 'family businesses', 'family businesses', h=190), E('I-flag_usa', 'payments from the CIA', 'CIA payments', h=150)]],
      [BUB('"…some of it came from the CIA."', 'payments from the CIA', 680, 190, 800, 500, 420, h=130, size=40)])

# ============================ 7. Ceaușescu ============================
scene('Nicolae Ceaușescu Romania 1989', ('Romania', '1989'), [PA('A-P-ceausescu')],
      [[E('I-flag_romania', None, '', h=150), P('A-u_ceausescu_signing_carter', None, cap='Nicolae & Elena Ceaușescu', w=480)]])
scene('At their trial on Christmas Day', ('Romania', 'December 25, 1989'), [PA('A-P-ceausescu')],
      [[E('I-gavel', None, 'the trial', h=200), Nm(1, 'about $1 billion', pre='$', suf='B', cap='hidden abroad?'), E('I-hourglass', 'under an hour', 'under an hour', h=190)],
       [Tx('executed the same afternoon', 'shot the same afternoon', size=42)]])
scene('Then came the search', ('Romania', '1990s'), [],
      [[E('I-question', None, 'where is the $1B?', h=220), E('I-bank', 'embassy in Vienna', 'Vienna embassy', h=200)],
       [Tx('brother Marin found dead', 'found hanged', size=42)]])
scene('In 2008 a Romanian parliamentary', ('Romania', '2008'), [PA('A-P-ceausescu')],
      [[E('I-document', None, 'parliamentary committee', h=210), E('I-bank', 'no foreign accounts', 'foreign accounts', h=190), X('no foreign accounts')],
       [E('I-bigbuilding', 'largest buildings on Earth', 'Bucharest palace', h=170)]])

# ============================ 8. Pinochet ============================
scene('Augusto Pinochet Chile 1990', ('Chile', '1990'), [PA('A-P-pinochet')],
      [[E('I-flag_chile', None, '', h=150), Tx('"brutal but clean"', 'brutal but clean', size=46)]])
scene('Then in 2004 a US Senate', ('Washington', '2004'), [],
      [[E('I-flag_usa', None, 'US Senate', h=140), E('I-bank', 'Riggs Bank', 'Riggs Bank', h=210), Nm(125, 'around 125 secret accounts', cap='secret accounts')],
       [E('I-document', 'false names', 'false names', h=180), Nm(16, 'Riggs was fined', pre='$', suf='M', cap='Riggs fined')]])
scene('Chilean investigators', ('Chile', '2006'), [PA('A-P-pinochet')],
      [[Nm(21, 'about $21 million', pre='$', suf='M', cap='built up'), Nm(3, 'around $3 million', pre='$', suf='M', cap='explained by salary')],
       [Tx('died 2006, never convicted', 'He died in 2006', size=42)]])
scene("In 2018 Chile's Supreme Court", ('Chile', '2018 – 2025'), [PA('A-P-pinochet')],
      [[E('I-gavel', None, '2018', h=190), Nm(1.6, '$1.6 million', pre='$', suf='M', dec=1, cap='seized')],
       [E('I-family', 'his heirs were ordered', 'heirs, July 2025', h=180), Nm(16, 'pay back $16 million', pre='$', suf='M', cap='to pay back')]])

# ============================ 9. Mobutu ============================
scene('Mobutu Sese Seko Zaire 1997', ('Zaire', '1965 – 1997'), [PA('A-P-mobutu')],
      [[E('I-flag_zaire', None, '', h=150), Nm(32, '32 years', cap='years in power'), Nm(5, '$4 to $5 billion', pre='$4–', suf='B', cap='taken')]])
scene('including a villa', ('Zaire', '1997'), [PA('A-P-mobutu')],
      [[E('I-villa', None, 'Cap Martin, Riviera', h=200), E('I-apartment', 'Avenue Foch', 'Avenue Foch, Paris', h=220)],
       [Tx('died in Morocco, 1997', 'died of cancer', size=42)]])
scene('Switzerland froze about 10 million', ('Switzerland', '2001'), [],
      [[E('I-frozen', None, 'CHF 10M frozen', h=200), E('I-villa', 'Lake Geneva villa', 'Lake Geneva villa', h=190), Nm(3.1, '3.1 million francs', pre='CHF ', suf='M', dec=1, cap='auctioned for')]])
scene('The Congolese state spent', ('Switzerland', '2009'), [],
      [[E('I-hourglass', None, '12 years, no claim', h=210), ARW(), Nm(7.7, '7.7 million francs', pre='CHF ', suf='M', dec=1, cap='released'), ARW(),
        E('I-family', "to Mobutu's heirs", "Mobutu's heirs", h=190)]])

# ============================ 10. Suharto ============================
scene('Suharto Indonesia 1998', ('Indonesia', '1998'), [PA('A-P-suharto')],
      [[E('I-flag_indonesia', None, '', h=150), Nm(35, '$15 to $35 billion', pre='$15–', suf='B', cap='Transparency Intl., 2004')],
       [Tx('"most corrupt leader in modern history"', 'most corrupt leader', size=40)]])
scene('His family controlled', ('Indonesia', '1999'), [PA('A-P-suharto')],
      [[E('I-family', None, 'family businesses', h=190), E('I-document', 'Time magazine reported', 'TIME, 1999', h=190), Nm(15, 'still had $15 billion', pre='$', suf='B', cap='still held')]])
scene('Suharto sued', ('Indonesia', '2007 – 2015'), [PA('A-P-suharto')],
      [[E('H-P05-09', None, 'sued for $27B', h=220), E('H-P05-08', 'Supreme Court ordered Time', 'TIME to pay', h=230), Nm(106, '$106 million', pre='$', suf='M', cap='2007'), X('reversed itself')],
       [E('H-P03-11', 'court reversed itself', 'reversed, 2009', h=210), E('H-P01-12', 'Supersemar', 'his charity', h=220), Nm(325, 'about $325 million', pre='$', suf='M', cap='repays, 2015')]])
scene('Suharto never went to prison', ('Indonesia', '2008'), [PA('A-P-suharto')],
      [[E('I-bars', None, 'prison', h=220), X('too ill'), Tx('died 2008', 'he died in 2008', size=44)]])

# ============================ 11. Abacha ============================
scene('Sani Abacha Nigeria 1998', ('Nigeria', '1993 – 1998'), [PA('A-P-abacha')],
      [[E('I-flag_nigeria', None, '', h=150), Nm(5, '$2 to $5 billion', pre='$2–', suf='B', cap='taken'), E('I-bank', 'central bank', 'carried out of the central bank', h=200)]])
scene('What followed is the longest', ('Nigeria', '1998 – 2022'), [],
      [[Nm(750, '$750 million', pre='$', suf='M', cap='family, 1998'), ARW(), Nm(700, 'about $700 million', pre='$', suf='M', cap='Switzerland, 2005'), ARW(),
        Nm(227, '$227 million', pre='$', suf='M', cap='Liechtenstein'), ARW(), Nm(322, '$322 million', pre='$', suf='M', cap='Switzerland'), ARW(),
        Nm(311, '$311 million', pre='$', suf='M', cap='Jersey & US')]])
scene('Over 24 years', ('Nigeria', '2022'), [PA('A-P-abacha')],
      [[Nm(3.6, 'about $3.6 billion', pre='$', suf='B', dec=1, cap='recovered in 24 years'), E('I-question', 'how much is missing', 'still missing?', h=210)]])

# ============================ 12. Montesinos ============================
scene('Vladimiro Montesinos Peru 2000', ('Peru', '2000'), [PA('A-P-montesinos')],
      [[E('I-flag_peru', None, '', h=150), P('A-montesinos_01', 'spy chief', cap='Montesinos & Fujimori', w=460)],
       [E('I-camera', 'videotaped himself', 'he filmed his bribes', h=170)]])
scene('In September 2000', ('Peru', 'September 2000'), [],
      [[E('I-tv', None, 'on TV', h=230), E('I-vhs', 'one of those tapes', 'the tape', h=150), E('I-cash', 'stack of cash', 'a bribe', h=170)]])
scene('Fujimori flew to Japan', ('Peru', '2000'), [PA('A-P-montesinos')],
      [[E('I-flag_japan', None, 'Fujimori → Japan', h=150), E('I-fax', 'resigned by fax', 'resigned by fax', h=220)]])
scene('Investigators found Montesinos', ('Peru', '2002 – 2023'), [],
      [[Nm(200, 'more than $200 million', pre='$', suf='M+', cap='moved abroad')],
       [Nm(77.5, '$77.5 million', pre='$', suf='M', dec=1, cap='Swiss, 2002'), ARW(), Nm(25, '$25 million', pre='$', suf='M', cap='2020'), ARW(),
        Nm(8.5, '$8.5 million', pre='$', suf='M', dec=1, cap='2023')]])

# ============================ 13. Saddam ============================
scene('Saddam Hussein Iraq 2003', ('Iraq', '2003'), [PA('A-P-saddam')],
      [[E('I-flag_iraq', None, '', h=150)]])
scene('On March 18th 2003', ('Baghdad', 'March 18, 2003'), [PA('A-P-saddam')],
      [[E('I-bank', 'central bank', "Iraq's central bank", h=210), E('I-document', 'handwritten note', 'a note from his father', h=190)]])
scene('He left with about', ('Baghdad', 'March 18, 2003'), [],
      [[Nm(920, 'about $920 million', pre='$', suf='M', cap='in $100 bills'), Nm(100, 'up to €100 million', pre='€', suf='M', cap='+ euros')],
       [E('I-truck', 'three tractor-trailers', '3 tractor-trailers', h=170)]])
scene('Weeks later US troops', ('Baghdad', '2003'), [],
      [[E('I-palace', None, 'palace: $650M', h=180), E('I-truck', 'armored car', '$100M + €90M', h=150)],
       [Nm(132, 'about $132 million', pre='$', suf='M', cap='never found'), E('I-question', 'never found', '', h=200)]])

# ============================ 14. Niyazov ============================
scene('Saparmurat Niyazov Turkmenistan 2006', ('Turkmenistan', '2006'), [PA('A-P-niyazov')],
      [[E('I-flag_turkmenistan', None, '', h=150), E('I-calendar', 'renamed the months', 'months renamed', h=200), E('I-statue', 'golden statue', 'turns to face the sun', h=240)]])
scene('His money system', ('Turkmenistan', '2006'), [PA('A-P-niyazov')],
      [[Nm(75, 'three-quarters', pre='≈', suf='%', cap='spending off-budget'), E('I-bank', 'Deutsche Bank', 'Deutsche Bank, Frankfurt', h=210)]])
scene('Investigators estimated about $3 billion', ('Turkmenistan', 'December 2006'), [],
      [[Nm(3, 'about $3 billion', pre='$', suf='B', cap='held abroad'), Nm(2, 'around $2 billion', pre='$', suf='B', cap='in one fund')],
       [E('I-question', 'When Niyazov died', 'what happened to it?', h=210)]])

# ============================ 15. Ben Ali ============================
scene('Zine El Abidine Ben Ali Tunisia 2011', ('Tunisia', '2011'), [PA('A-P-benali')],
      [[E('I-flag_tunisia', None, '', h=150)]])
scene('On January 14th 2011', ('Tunisia', 'January 14, 2011'), [PA('A-P-benali')],
      [[E('I-plane', 'fled to Saudi Arabia', '→ Saudi Arabia', h=140), Nm(23, '23 years', cap='years in power')],
       [E('I-protest', 'Arab Spring', 'the Arab Spring', h=210)]])
scene('The World Bank estimated that his family', ('Tunisia', '2011'), [],
      [[Nm(13, 'around $13 billion', pre='$', suf='B', cap='family took'), E('I-frozen', 'Switzerland froze', 'CHF 60M frozen', h=190)],
       [P('A-benali2_00', 'his wife Leila', cap='Leila Trabelsi', w=380), Nm(28.8, '$28.8 million', pre='$', suf='M', dec=1, cap='from Lebanon')]])
scene('Private jets', ('Tunisia', '2011 – 2019'), [],
      [[E('I-plane', None, 'jets', h=130), E('I-yacht', 'yachts', 'yachts', h=150), E('I-villa', 'house in Canada', 'house in Canada', h=180)],
       [E('I-percent1', 'about 1% of stolen money', 'returned', h=170)]])
scene('Ben Ali died in Saudi', ('Saudi Arabia', '2019'), [PA('A-P-benali')],
      [[E('I-flag_saudi', None, 'died in exile, 2019', h=150), Tx('never extradited', 'without being extradited', size=44)]])

# ============================ 16. Mubarak ============================
scene('Hosni Mubarak Egypt 2011', ('Egypt', '2011'), [PA('A-P-mubarak')],
      [[E('I-flag_egypt', None, '', h=150), E('I-frozen', 'Switzerland froze', 'CHF 700M frozen', h=200), Nm(140, '140 accounts', cap='accounts')]])
scene('Egypt was expected', ('Switzerland', '2017'), [],
      [[E('I-hourglass', 'dragged on for six years', '6 years', h=200), E('I-document', 'In December 2017', '"no material result"', h=200)],
       [Nm(32, 'Only 32 million francs', pre='CHF ', suf='M', cap='ever returned')]])
scene("Mubarak's lawyer said", ('Egypt', '2017'), [PA('A-P-mubarak')],
      [[E('I-franc', None, '', h=170)]],
      [BUB('"Not a single franc in Swiss banks."', 'never had a single franc', 680, 190, 800, 500, 420, h=130, size=40)])

# ============================ 17. Gaddafi ============================
scene('Muammar Gaddafi Libya 2011', ('Libya', '2011'), [PA('A-P-gaddafi')],
      [[E('I-oil', 'oil money', 'oil money', h=210), E('I-bank', 'Libyan Investment Authority', 'Libyan Investment Authority', h=200)],
       [Nm(68, 'more than $68 billion', pre='$', suf='B+', cap='the fund')]])
scene('When he was overthrown', ('Belgium', '2011'), [PA('A-P-gaddafi')],
      [[E('I-frozen', 'the UN froze its assets', 'UN freeze', h=190), E('I-flag_belgium', 'sat in Belgium', 'Euroclear, Belgium', h=150), Nm(16, 'Around €16 billion', pre='€', suf='B', cap='in Belgium')]])
scene('But Belgian journalists', ('Belgium', '2013 – 2017'), [],
      [[Nm(10, 'about €10 billion', pre='€', suf='B', cap='interest flowed out'), E('I-question', 'Nobody could say', 'where did it go?', h=210)],
       [Tx('rival governments both claim it', 'rival governments', size=42)]])

# ============================ 18. Yanukovych ============================
scene('Viktor Yanukovych Ukraine 2014', ('Ukraine', 'February 2014'), [PA('A-P-yanukovych')],
      [[E('I-flag_ukraine', None, '', h=150), E('I-villa', 'his estate at Mezhyhirya', 'Mezhyhirya', h=200)]])
scene('found a private zoo', ('Mezhyhirya', '2014'), [],
      [[E('I-lion', None, 'a private zoo', h=200), E('I-galleon', 'galleon', 'galleon restaurant', h=220), E('I-goldbread', 'loaf of bread made of gold', 'a gold loaf', h=150)]])
scene('Estimates of what his regime', ('Ukraine', '2017'), [PA('A-P-yanukovych')],
      [[Nm(40, 'as high as $40 billion', pre='up to $', suf='B', cap='taken'), Nm(1.5, '$1.5 billion', pre='$', suf='B', dec=1, cap='confiscated, 2017')]])
scene('And the gold loaf', ('Ukraine', 'later'), [],
      [[E('I-goldbread', None, 'the gold loaf', h=170), E('I-question', 'went missing', 'missing', h=210)]])

# ============================ 19. al-Bashir ============================
scene('Omar al-Bashir Sudan 2019', ('Sudan', 'April 2019'), [PA('A-P-bashir')],
      [[E('I-flag_sudan', None, '', h=150), E('I-suitcase', 'suitcases full of cash', 'suitcases of cash', h=200)],
       [Nm(6.9, '€6.9 million', pre='€', suf='M', dec=1, cap='euros'), Nm(351000, '$351,000', pre='$', cap='dollars')]])
scene('In court Bashir admitted', ('Sudan', '2019'), [PA('A-P-bashir')],
      [[E('I-flag_saudi', None, 'Saudi royals', h=150), Nm(90, '$90 million', pre='$', suf='M', cap='in cash'), E('I-plane', 'private jet', 'by private jet', h=130)]])
scene('In December 2019', ('Sudan', 'December 2019'), [],
      [[E('I-gavel', None, 'convicted', h=200), Nm(2, 'two years', cap='years')],
       [Tx('nobody over 70 goes to prison', 'nobody over 70', size=42), E('I-bars', 'community reform centre', '→ reform centre', h=200)]])

# ============================ 20. Assad ============================
scene('Bashar al-Assad Syria 2024', ('Syria', '2018'), [PA('A-P-assad')],
      [[E('I-flag_syria', None, '', h=150), Tx('short of foreign currency', 'short of foreign currency', size=44)]])
scene('between March 2018', ('Syria', '2018 – 2019'), [PA('A-P-assad')],
      [[E('I-plane', '21 flights', '21 flights to Moscow', h=140), E('I-cash', 'two tonnes', '~2 tonnes of cash', h=180), Nm(250, 'about $250 million', pre='$', suf='M', cap='in total')]])
scene('The cash was deposited', ('Moscow', '2018 – 2019'), [],
      [[E('I-flag_russia', None, 'Russian banks', h=150), E('I-skyscraper', 'luxury apartments', '20+ Moscow apartments', h=240)]])
scene('Then in December 2024', ('Syria', 'December 2024'), [PA('A-P-assad')],
      [[E('I-plane', 'Assad fled', '→ Moscow', h=150), E('I-flag_russia', 'to Moscow', '', h=150)]])

# ============================ Ending ============================
scene('Ending Look at the pattern', ('', '', ''), [],
      [[E('I-swissbank', 'Swiss banks', 'Swiss banks', h=210), E('I-apartment', 'Paris apartments', 'Paris apartments', h=220),
        E('I-skyscraper', 'Moscow towers', 'Moscow towers', h=230), E('I-bank', 'clearing houses', 'clearing houses', h=200)]])
scene('What disappears is the time', ('', '', ''), [],
      [[E('I-hourglass', None, 'time runs out', h=210), E('I-gavel', 'Courts reverse', 'courts reverse', h=190), E('I-question', 'fight over who owns', 'who owns the claim?', h=200)]])
scene('Nigeria spent 24 years', ('', '', ''), [],
      [[E('I-flag_nigeria', None, '24 years', h=140), E('I-flag_philippines', 'The Philippines spent', "elected the son", h=140), E('I-flag_zaire', 'Congo waited', 'money to the heirs', h=140)]])
scene('So if you ever want', ('', '', ''), [],
      [[E('I-cash', "Don't keep the cash", "don't keep cash at home", h=170), E('I-camera', "Don't film yourself", "don't film yourself", h=170),
        E('I-hourglass', 'be patient', 'be patient', h=200)]])
scene('In the end the lawyers', ('', '', ''), [],
      [[E('I-gavel', None, 'the lawyers give up…', h=200), E('I-bank', 'before the banks do', '…before the banks do', h=210)]])
scene('Which of these fortunes', ('', '', ''), [],
      [[E('I-question', None, 'which fortune is found next?', h=230)]])

def _t(sp, s):
    c = sp.get('cue')
    if c is None: return s
    return c if isinstance(c, (int, float)) else TA(c, s)

# ---------- v8 beat pass: icons/numbers land on the words that name them, so a new beat arrives every ~1.3-1.5 s ----------
KW = {}
def kw(words, icon, lab=''):
    for w in words.split(): KW[w] = (icon, lab)
kw('swiss switzerland', 'I-flag_swiss', 'Switzerland'); kw('bank banks', 'I-bank'); kw('vault vaults', 'I-vault'); kw('cash', 'I-cash')
kw('gold', 'I-gold'); kw('plane flew flights flight jet', 'I-plane'); kw('prison', 'I-bars'); kw('court courts convicted trial sentence', 'I-gavel')
kw('law ruling', 'I-document'); kw('froze frozen freeze', 'I-frozen'); kw('apartments apartment', 'I-apartment'); kw('villa', 'I-villa')
kw('family heirs son wife relatives', 'I-family'); kw('paris france french', 'I-flag_france', 'France'); kw('moscow russian russia', 'I-flag_russia', 'Russia')
kw('saudi', 'I-flag_saudi', 'Saudi Arabia'); kw('interest', 'I-moneybag', 'interest'); kw('fortune money royalties', 'I-moneybag')
kw('diamonds diamond', 'I-diamond'); kw('crown', 'I-crown'); kw('tax', 'I-document', 'tax'); kw('decades', 'I-hourglass')
kw('investigators investigation', 'I-document', 'investigation'); kw('television', 'I-tv'); kw('tape tapes', 'I-vhs'); kw('protesters rebels', 'I-protest')
kw('troops soldiers invasion invaded', 'I-soldier'); kw('oil', 'I-oil'); kw('casino', 'I-chips'); kw('palace', 'I-palace'); kw('cia', 'I-flag_usa', 'CIA')
kw('belgium belgian', 'I-flag_belgium', 'Belgium'); kw('lebanon', 'I-flag_lebanon', 'Lebanon'); kw('yachts yacht', 'I-yacht'); kw('lawyers lawyer', 'I-gavel')
kw('newspaper journalists', 'I-document'); kw('euros', 'I-euro'); kw('francs', 'I-franc')
import re as _re
def _money(i):
    w = TOK[i]['w']; nx = TOK[i + 1]['n'] if i + 1 < len(TOK) else ''
    m = _re.match(r'^([$€])?([\d][\d,.]*)$', w.strip('.,'))
    if not m: return None
    v = m.group(2).rstrip('.,')
    if nx in ('million', 'billion'): return f"{m.group(1) or ''}{v}{'M' if nx == 'million' else 'B'}"
    if m.group(1): return f"{m.group(1)}{v}"
    if _re.match(r'^(19|20)\d\d$', v): return v
    return None
added = 0
for i, (s, head, anchors, rows, extra, kwx) in enumerate(SPECS):
    e = SPECS[i + 1][0] if i + 1 < len(SPECS) else DUR
    rows = [list(r) for r in rows] or [[]]
    beats = [s] + [_t(sp, s) for r in rows for sp in r if sp['kind'] in ('e', 'n', 'p', 't')] + [_t(x, s) for x in extra if x.get('cue')]
    have = {sp.get('a') for r in rows for sp in r} | {sp.get('to') for r in rows for sp in r}
    new = []
    for j, t in enumerate(TOK):
        tt = round(t['s'] - LEAD, 2)
        if tt < s + 0.6 or tt > e - 1.0: continue
        if min(abs(tt - b) for b in beats) < 1.3: continue
        mv = _money(j)
        if mv and (mv in ' '.join(head) or (j + 1 < len(TOK) and TOK[j + 1]['n'] in ('bills', 'notes', 'carat'))): mv = None
        if mv and _re.match(r'^(19|20)\d\d$', mv) and any(mv in str(sp.get('t', '')) + str(sp.get('lab', '')) + str(sp.get('cap', '')) for r in rows for sp in r): mv = None
        if mv and not _re.match(r'^(19|20)\d\d$', mv):
            txt = ' '.join(str(sp.get('t', '')) + ' ' + str(sp.get('lab', '')) + ' ' + str(sp.get('cap', '')) + ' ' +
                           (f"{sp.get('pre', '')}{sp['to']:g}{sp.get('suf', '')}" if sp.get('kind') == 'n' else '') for r in rows + [new] for sp in r)
            if mv in txt.replace(',', ''): mv = None
        if mv:
            sp = Tx(mv, tt, size=48); sp['size'] = 56
        elif t['n'] in KW and KW[t['n']][0] not in have:
            ic, lab = KW[t['n']]; sp = E(ic, tt, lab, h=170 if 'flag' in ic else 200); have.add(ic)
        else: continue
        new.append(sp); beats.append(tt); added += 1
    if new: rows.append(new)
    SPECS[i] = (s, head, anchors, rows, extra, kwx)
print('beat pass added', added, 'beats')

# ---------- v9 substitution: chapter-aware swap of generic I-* icons for the user's hand-drawn props ----------
def _fwt(ph):
    p = [w for w in norm(ph) if w]
    for i in range(len(N) - len(p) + 1):
        if N[i:i + len(p)] == p: return TOK[i]['s'] - LEAD
    raise SystemExit('fwt ' + ph)
_CHS = [_fwt(p) - 1.5 for p in ['Adolf Hitler Germany 1945', 'Fulgencio Batista Cuba 1959', 'Bokassa Central African Republic 1977', 'Baby Doc Duvalier Haiti 1986',
        'Ferdinand Marcos Philippines 1986', 'Manuel Noriega Panama 1989', 'Nicolae Ceaușescu Romania 1989', 'Augusto Pinochet Chile 1990',
        'Mobutu Sese Seko Zaire 1997', 'Suharto Indonesia 1998', 'Sani Abacha Nigeria 1998', 'Vladimiro Montesinos Peru 2000', 'Saddam Hussein Iraq 2003',
        'Saparmurat Niyazov Turkmenistan 2006', 'Zine El Abidine Ben Ali Tunisia 2011', 'Hosni Mubarak Egypt 2011', 'Muammar Gaddafi Libya 2011',
        'Viktor Yanukovych Ukraine 2014', 'Omar al-Bashir Sudan 2019', 'Bashar al-Assad Syria 2024', 'Ending Look at the pattern']]
def chap(t): return sum(1 for c in _CHS if c <= t)
# exact label -> prop (None = keep the generic icon)
LABSUB = {'cash in palace walls': 'P01-02', 'Swiss vaults': 'P01-01', 'the World Bank': 'P03-09', 'ever returned': 'S00', 'gold thrones': 'P02-07',
  'diamond crowns': 'P02-08', 'back to the family': 'P05-05', 'still in a bank': 'P03-01',
  'Mein Kampf': 'P01-07', 'a wedding present': 'P01-08', 'royalties': 'P01-09', 'Munich tax office': 'P01-10', 'tax immunity?': 'P03-12',
  'reprints': 'P01-06', 'foreign royalties → charity': 'P01-12', 'Dec 31, 2015': 'P06-12', 'public domain': 'P01-11',
  'casino': 'P02-02', 'hotel money matched': 'P02-01', 'casino licence': 'P02-03', 'to the Dominican Republic': 'P02-04', 'back to Cuba?': 'P02-05',
  'he wore it': 'P02-08', 'Emperor': 'P02-07', 'the crown: $2M': 'P02-08', '138 carats': 'P02-09', 'diamonds for Giscard': 'P02-10',
  '"the Diamonds Affair"': 'P02-11', 'sold': 'P02-09', '→ Red Cross': 'P01-12', 'lost his empire': 'P02-08', 'lost his job': 'P02-12',
  'fled, 1986': 'P02-04', 'frozen 24 years': 'P03-02', 'Swiss Supreme Court': 'P03-11', 'time ran out': 'P05-06', '→ Duvalier family': 'P05-05',
  'magnitude 7.0': 'P03-05', 'emergency freeze': 'P03-02', '"Lex Duvalier"': 'P03-12',
  'the palace': 'P03-10', 'Swiss deposits returned': 'P03-07', 'three decades': 'P05-06',
  'Medellín cartel': 'P01-03', '20 years, Florida': 'P04-04', 'French accounts': 'P04-10', '3 Left Bank apartments': 'P04-01', '7 more years': 'P03-03',
  'family businesses': 'P05-07', 'the trial': 'P04-07', 'Vienna embassy': None, 'investigation': 'P04-03', 'parliamentary committee': 'P03-12',
  'foreign accounts': 'P04-09', 'Bucharest palace': 'P04-08', 'Riggs Bank': 'P04-10', 'false names': 'P04-05', '2018': 'P03-03', 'heirs, July 2025': 'P05-05',
  'Cap Martin, Riviera': 'P05-01', 'Avenue Foch, Paris': 'P05-02', 'CHF 10M frozen': 'P03-02', 'Lake Geneva villa': 'P05-03', '12 years, no claim': 'P05-06',
  "Mobutu's heirs": 'P05-05', 'TIME, 1999': 'P05-08', 'sued for $27B': 'P05-09', 'prison': 'P04-04', 'carried out of the central bank': 'P05-10',
  'he filmed his bribes': 'P06-02', 'on TV': 'P06-03', 'the tape': 'P06-01', 'a bribe': 'P01-03', 'resigned by fax': 'P06-04',
  "Iraq's central bank": None, 'a note from his father': 'P06-05', '3 tractor-trailers': 'P06-07', 'palace: $650M': 'P06-09', '$100M + €90M': 'P06-10',
  'months renamed': 'P06-12', 'turns to face the sun': 'P06-11', 'Deutsche Bank, Frankfurt': None,
  '→ Saudi Arabia': 'P07-02', 'CHF 60M frozen': 'P07-06', 'jets': 'P07-02', 'yachts': 'P07-03', 'house in Canada': 'P07-04', 'returned': 'S00',
  'CHF 700M frozen': 'P03-02', '"no material result"': 'P07-06', 'oil money': 'P07-09', 'Libyan Investment Authority': None, 'UN freeze': 'P03-02',
  'Euroclear, Belgium': 'P07-10', 'Mezhyhirya': 'P08-01', 'a private zoo': 'P08-02', 'galleon restaurant': 'P08-03', 'a gold loaf': 'P08-04',
  'the gold loaf': 'P08-04', 'suitcases of cash': 'P08-05', 'by private jet': 'P07-02', 'convicted': 'P03-03', '→ reform centre': 'P08-07',
  '21 flights to Moscow': 'P08-09', '~2 tonnes of cash': 'P08-08', '20+ Moscow apartments': 'P08-10', '→ Moscow': 'P08-09',
  'Swiss banks': 'P03-01', 'Paris apartments': 'P05-02', 'Moscow towers': 'P08-10', 'clearing houses': 'P07-10', 'time runs out': 'P05-06',
  'courts reverse': 'P03-03', 'who owns the claim?': 'P03-11', "don't keep cash at home": 'P01-02', "don't film yourself": 'P06-02',
  'the lawyers give up…': 'P07-07', '…before the banks do': 'P03-01'}
# unlabeled / beat-pass icons: chapter first, then global
CHSUB = {(2, 'I-moneybag'): 'P02-05', (2, 'I-cash'): 'P02-06', (4, 'I-bank'): 'P03-01', (4, 'I-moneybag'): 'P03-07', (4, 'I-gavel'): 'P03-03',
  (6, 'I-frozen'): 'P07-05', (7, 'I-bank'): 'P04-09', (7, 'I-moneybag'): 'P04-12', (8, 'I-bank'): 'P04-10', (8, 'I-gavel'): 'P03-03',
  (11, 'I-moneybag'): 'P05-11', (13, 'I-question'): 'P06-08', (15, 'I-bank'): 'P07-05', (16, 'I-franc'): 'P03-09', (16, 'I-frozen'): 'P07-12',
  (17, 'I-frozen'): 'P07-12', (18, 'I-gavel'): 'P03-03', (18, 'I-document'): 'P08-12', (19, 'I-moneybag'): 'P08-06', (20, 'I-moneybag'): 'P08-11',
  (21, 'I-moneybag'): 'P01-01', (5, 'I-bank'): 'P03-01', (9, 'I-bank'): 'P03-01', (16, 'I-bank'): 'P03-01'}
GSUB = {'I-moneybag': 'P05-12', 'I-cash': 'P01-03', 'I-cashbundle': 'P01-03', 'I-gold': 'P01-04', 'I-vault': 'P01-01', 'I-swissbank': 'P03-01',
  'I-frozen': 'P03-02', 'I-gavel': 'P03-03', 'I-document': 'P03-04', 'I-suitcase': 'P08-05', 'I-diamond': 'P02-09', 'I-crown': 'P02-08',
  'I-throne': 'P02-07', 'I-tv': 'P06-03', 'I-vhs': 'P06-01', 'I-fax': 'P06-04', 'I-statue': 'P06-11', 'I-goldbread': 'P08-04', 'I-yacht': 'P07-03',
  'I-galleon': 'P08-03', 'I-lion': 'P08-02', 'I-chips': 'P02-02', 'I-calendar': 'P06-12', 'I-oil': 'P07-09', 'I-bars': 'P04-04', 'I-truck': 'P06-07',
  'I-earthquake': 'P03-05', 'I-percent1': 'S00', 'I-franc': 'P03-09', 'I-euro': 'P03-09', 'I-plane': 'P07-02', 'I-palace': 'P03-10',
  'I-villa': 'P05-03', 'I-apartment': 'P04-01', 'I-skyscraper': 'P08-10', 'I-bigbuilding': 'P04-08', 'I-camera': 'P06-02'}
WIDE = 1.9
nsub = nkeep = 0
for i, (s, head, anchors, rows, extra, kwx) in enumerate(SPECS):
    c = chap(s)
    for r in rows:
        for sp in r:
            if sp['kind'] != 'e' or not sp['a'].startswith('I-') or sp['a'].startswith('I-flag'): continue
            lab = sp.get('lab') or ''
            if lab in LABSUB: n = LABSUB[lab]
            else: n = CHSUB.get((c, sp['a'])) or GSUB.get(sp['a'])
            if not n: nkeep += 1; continue
            n = 'H-' + n; Ln = LIB[n]
            h = sp['h'] * 1.15                                   # detailed props read best a little larger than flat icons
            if Ln['w'] / Ln['h'] > WIDE: h = min(h, 560 * Ln['h'] / Ln['w'])     # wide planes/trucks/charts: cap width
            sp['a'] = n; sp['h'] = round(h); nsub += 1
print('hand-drawn props swapped in:', nsub, 'kept generic:', nkeep)
# chapter-opening scenes: the archive portrait joins the cluster next to the drawn character (ref clip 01: portrait -> symbols)
seen = set()
for i, (s, head, anchors, rows, extra, kwx) in enumerate(SPECS):
    for a in anchors:
        k = next((p for p, h_ in CHAR.items() if h_ == a['a'] and p.startswith('A-P-')), None)
        if k and k not in seen and rows:
            seen.add(k); rows[0].insert(0, P(k, None, w=300))
# second characters stand at the right when they are named (ref clip 05 #36-44)
SECOND = [('H-C04-03', 'Imelda Marcos fled'), ('H-C05-02', 'French President'), ('H-C04-04', 'Nicolae and Elena'), ('H-C04-06', 'Investigators looked for years'),
          ('H-C05-03', 'Fujimori flew to Japan'), ('H-C04-05', 'son Qusay'), ('H-C05-04', 'his wife Leila'), ('H-C05-05', 'steel tycoon Ahmed Ezz'),
          ('H-C05-06', 'Ferdinand Marcos Jr')]
for a, ph in SECOND:
    t = _fwt(ph)
    i = max(j for j, sp in enumerate(SPECS) if sp[0] <= t + 0.05)
    s, head, anchors, rows, extra, kwx = SPECS[i]
    SPECS[i] = (s, head, list(anchors) + [B(a, ph)], rows, extra, kwx)
def _split(s, e, rows, extra, depth=0):
    tagged = []; pend = []
    for ri, r in enumerate(rows):
        for sp in r:
            if sp['kind'] == 'arrow': pend.append((ri, sp)); continue
            if sp['kind'] in ('x', 'o'):
                tt = tagged[-1][2] if tagged else s
                tagged.append((ri, sp, tt)); continue
            tt = _t(sp, s)
            for p in pend: tagged.append((p[0], p[1], tt))
            pend = []; tagged.append((ri, sp, tt))
    els = [x for x in tagged if x[1]['kind'] in ('e', 'n', 'p', 't')]
    cands = sorted({x[2] for x in els if s + 3.5 < x[2] < e - 3.5})
    cands = [c for c in cands if sum(1 for x in els if x[2] < c) >= 2 and sum(1 for x in els if x[2] >= c) >= 2]
    if e - s <= 10 or not cands or depth > 2: return [(s, e, rows, extra)]
    mid = (s + e) / 2; ts = min(cands, key=lambda c: abs(c - mid))
    def part(cond):
        rr = [[sp for (ri, sp, tt) in tagged if ri == k and cond(tt)] for k in range(len(rows))]
        return [r for r in rr if r]
    ex1 = [x for x in extra if (x.get('cue') is None or _t(x, s) < ts)]
    ex2 = [x for x in extra if not (x.get('cue') is None or _t(x, s) < ts)]
    ex2 += [x for x in extra if x['kind'] == 'raw' and x['d'].get('a') and x.get('cue') is None and False]
    return _split(s, ts, part(lambda tt: tt < ts), ex1, depth + 1) + _split(ts, e, part(lambda tt: tt >= ts), ex2, depth + 1)
splits = 0
for i, (s, head, anchors, rows, extra, kw) in enumerate(SPECS):
    e = SPECS[i + 1][0] if i + 1 < len(SPECS) else DUR
    parts = _split(s, e, rows, extra)
    splits += len(parts) - 1
    for k, (ps, pe, prs, pex) in enumerate(parts):
        anc = []
        for a in anchors:
            if a.get('side') == 'R' and a.get('cue'):
                ta = _t(a, s)
                if ta >= pe - 0.3: continue
                anc.append(a if ps <= ta else dict(a, cue=None))
            else: anc.append(a if k == 0 else dict(a, cue=None))
        _scene(ps, head, anc, prs, pex, **kw)
print('auto-split added', splits, 'compositions')
# ---------- finalise ----------
S.sort(key=lambda s: s['s'])
for i in range(len(S) - 1): S[i]['e'] = S[i + 1]['s']
S[-1]['e'] = DUR
for sc in S:
    for it in sc['items']:
        it['at'] = round(min(max(it['at'], sc['s']), sc['e'] - 0.3), 2)
        if it.get('out') is not None and it['out'] <= it['at']: it['out'] = round(it['at'] + 0.5, 2)
    vis = [it for it in sc['items'] if it['k'] != 'sfx' and it.get('a') != 'G06-01']
    if vis and min(it['at'] for it in vis) - sc['s'] > 0.3:        # never open on an empty frame
        f = min(it['at'] for it in vis)
        for it in vis:
            if abs(it['at'] - f) < 0.05: it['at'] = sc['s']


# ======================= chapter index (portrait roster, ref clips 08/12/13) + chapter framing =======================
import random
random.seed(7)
NAMES = ['Adolf Hitler', 'Fulgencio Batista', 'Jean-Bédel Bokassa', 'Baby Doc Duvalier', 'Ferdinand Marcos', 'Manuel Noriega', 'Nicolae Ceaușescu',
         'Augusto Pinochet', 'Mobutu Sese Seko', 'Suharto', 'Sani Abacha', 'Vladimiro Montesinos', 'Saddam Hussein', 'Saparmurat Niyazov',
         'Zine El Abidine Ben Ali', 'Hosni Mubarak', 'Muammar Gaddafi', 'Viktor Yanukovych', 'Omar al-Bashir', 'Bashar al-Assad']
KEYS = ['hitler', 'batista', 'bokassa', 'babydoc', 'marcos', 'noriega', 'ceausescu', 'pinochet', 'mobutu', 'suharto', 'abacha', 'montesinos', 'saddam',
        'niyazov', 'benali', 'mubarak', 'gaddafi', 'yanukovych', 'bashir', 'assad']
FLAG = ['I-flag_bavaria', 'I-flag_cuba', 'I-flag_car', 'I-flag_haiti', 'I-flag_philippines', 'I-flag_panama', 'I-flag_romania', 'I-flag_chile', 'I-flag_zaire',
        'I-flag_indonesia', 'I-flag_nigeria', 'I-flag_peru', 'I-flag_iraq', 'I-flag_turkmenistan', 'I-flag_tunisia', 'I-flag_egypt', 'I-flag_libya',
        'I-flag_ukraine', 'I-flag_sudan', 'I-flag_syria']
SHORT = ['Hitler', 'Batista', 'Bokassa', 'Baby Doc', 'Marcos', 'Noriega', 'Ceaușescu', 'Pinochet', 'Mobutu', 'Suharto', 'Abacha', 'Montesinos', 'Saddam',
         'Niyazov', 'Ben Ali', 'Mubarak', 'Gaddafi', 'Yanukovych', 'al-Bashir', 'Assad']
TILES = [dict(bg=f'A-P-{k}', t=s, gray=True) for k, s in zip(KEYS, SHORT)]
CH_START = ['Adolf Hitler Germany 1945', 'Fulgencio Batista Cuba 1959', 'Bokassa Central African Republic 1977', 'Baby Doc Duvalier Haiti 1986',
            'Ferdinand Marcos Philippines 1986', 'Manuel Noriega Panama 1989', 'Nicolae Ceaușescu Romania 1989', 'Augusto Pinochet Chile 1990',
            'Mobutu Sese Seko Zaire 1997', 'Suharto Indonesia 1998', 'Sani Abacha Nigeria 1998', 'Vladimiro Montesinos Peru 2000', 'Saddam Hussein Iraq 2003',
            'Saparmurat Niyazov Turkmenistan 2006', 'Zine El Abidine Ben Ali Tunisia 2011', 'Hosni Mubarak Egypt 2011', 'Muammar Gaddafi Libya 2011',
            'Viktor Yanukovych Ukraine 2014', 'Omar al-Bashir Sudan 2019', 'Bashar al-Assad Syria 2024']
def first_word_time(ph):
    p = [w for w in norm(ph) if w]
    for i in range(len(N) - len(p) + 1):
        if N[i:i + len(p)] == p: return TOK[i]['s']
    raise SystemExit(ph)
for k, ph in enumerate(CH_START):
    t = round(max(0, first_word_time(ph) - LEAD), 2)
    sc = min(S, key=lambda s: abs(s['s'] - t))
    i0 = max(0.0, sc['s'] - 0.9); i1 = round(i0 + 2.1, 2)
    for s in S:
        if s is not sc and s['s'] < i0 < s['e']: s['e'] = i0
    sc['s'] = i1
    for it in sc['items']: it['at'] = round(max(it['at'], i1), 2)
    S.append(dict(id=f'idx{k+1}', s=round(i0, 2), e=i1, h=dict(a='', b='', c=''), items=[], tr='cut',
                  index=dict(tiles=TILES, sel=k, cols=10, tw=176, th=250, gx=12, gy=80, fs=26)))
S.sort(key=lambda s: s['s'])
for i in range(len(S) - 1): S[i]['e'] = S[i + 1]['s']
S[-1]['e'] = DUR
idx_starts = sorted(x['s'] for x in S if x.get('index'))
END_T = round(first_word_time('Ending Look at the pattern') - LEAD, 2)
for sc in S:
    if sc.get('index'): continue
    if sc['s'] < idx_starts[0]: sc['ch'] = dict(t="Every dictator's fortune", icon='H-P05-12', fs=64)
    elif sc['s'] >= END_T - 0.2: sc['ch'] = dict(t='The pattern', icon='I-hourglass', fs=72)
    else:
        k = sum(1 for x in idx_starts if x <= sc['s']) - 1
        sc['ch'] = dict(t=NAMES[k], icon=FLAG[k], fs=72 if len(NAMES[k]) < 22 else 62)
# date cards (ref clip 01 #74, clip 05 #71): big centred date alone ~1.2 s, then the scene builds
DATES = [('At 3 a.m.', 'January 1, 1959'), ('On December 4th 1977', 'December 4, 1977'), ('On January 12th 2010', 'January 12, 2010'),
         ('Then in 2022', 'In 2022'), ('At their trial on Christmas Day', 'Christmas Day, 1989'), ('Then in 2004 a US Senate', 'In 2004'),
         ('In September 2000', 'September 2000'), ('On March 18th 2003', 'March 18, 2003'), ('On January 14th 2011', 'January 14, 2011'),
         ('In December 2019', 'December 2019'), ('Then in December 2024', 'December 2024'), ('The copyright finally expired', 'December 31, 2015')]
for ph, txt in DATES:
    t = round(max(0, first_word_time(ph) - LEAD), 2)
    sc = min((x for x in S if not x.get('index')), key=lambda x: abs(x['s'] - t))
    d = 1.2 if sc['e'] - sc['s'] > 4 else 0.8
    for it in sc['items']:
        if it['k'] == 'sfx': continue
        if it['at'] < sc['s'] + d:
            it['at'] = round(sc['s'] + d, 2)
            if it.get('out') is not None and it['out'] <= it['at']: it['out'] = round(it['at'] + 0.4, 2)
    sc['items'].append(dict(k='text', t=txt, x=960, y=580, size=104, cls='comic', at=sc['s'], out=round(sc['s'] + d, 2)))
# stills longer than 3 s: a red ink circle lands on the latest settled picture (reference accent)
loops = 0
for sc in S:
    if sc.get('index'): continue
    for _ in range(4):
        ts = sorted(set([sc['s']] + [it['at'] for it in sc['items'] if it['k'] != 'sfx'] + [sc['e']]))
        gaps = [(b - a, a, b) for a, b in zip(ts, ts[1:]) if b - a > 3.2]
        if not gaps: break
        g, a, b = max(gaps); t = round(a + g / 2, 2)
        def last_mv(it): return max([float(m.split(',')[0]) for m in str(it.get('mv', '')).split(';') if m] or [0])
        cand = [it for it in sc['items'] if it['k'] == 'img' and it.get('center') and it['at'] <= t and (it.get('out') is None or it['out'] > t) and last_mv(it) <= t]
        if not cand or any(it['k'] == 'loop' and abs(it['at'] - t) < 3 for it in sc['items']): break
        it = max(cand, key=lambda q: q['at'])
        ms = [m.split(',') for m in str(it.get('mv', '')).split(';') if m]
        dx, dy, sc_ = (float(ms[-1][1]), float(ms[-1][2]), float(ms[-1][3])) if ms else (0, 0, 1)
        r_ = it['h'] * sc_ * 0.5
        sc['items'].append(dict(k='loop', x=round(it['x'] + dx), y=round(it['y'] + dy), rx=round(r_ * 1.15), ry=round(r_), color=RED, sw=7, at=t)); loops += 1
print('MISSING', len(MISS)); [print('  ', m) for m in MISS]
board = dict(version=1, title="Where Every Dictator's Fortune Went", duration=DUR, scenes=S)
json.dump(board, open('editor/storyboard.json', 'w'))
lens = [round(s['e'] - s['s'], 1) for s in S]
print(len(S), 'scenes', sum(len(s['items']) for s in S), 'items; loops', loops, '; scene length', min(lens), '-', max(lens))
