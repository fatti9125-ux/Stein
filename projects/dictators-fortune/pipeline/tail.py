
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
    if sc['s'] < idx_starts[0]: sc['ch'] = dict(t="Every dictator's fortune", icon='I-moneybag', fs=64)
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
