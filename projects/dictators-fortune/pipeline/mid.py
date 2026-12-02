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
