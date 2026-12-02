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

