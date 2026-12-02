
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
