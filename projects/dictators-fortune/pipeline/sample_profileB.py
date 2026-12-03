import json, re, sys
sys.path.insert(0, '/home/user/Stein/.claude/skills/hand-drawn-vox-explainer/examples')
from popes_style_helpers import *
TOK = json.load(open('../dict/vo/script_words.json'))
def norm(s): return [re.sub(r"[^a-z0-9%$.]", '', w.lower().replace('’', "'").replace("'", '')) for w in s.split()]
N = [norm(t['w'])[0] if norm(t['w']) else '' for t in TOK]
MISS = []
def T(ph, near=0, end=False):
    p = [w for w in norm(ph) if w]
    for i in range(len(N) - len(p) + 1):
        if N[i:i + len(p)] == p and TOK[i]['s'] >= near - 0.5:
            return round(max(0, (TOK[i + len(p) - 1]['e'] if end else TOK[i]['s']) - 0.15), 2)
    MISS.append(ph); return near
SC = []
def scene(s, items, ch=None, h=None):
    SC.append(dict(id=f's{len(SC)}', s=s, e=None, h=h or {}, ch=ch, tr='cut', items=items))
def X(slot, t): return red_x(slot, t)

# ---------------- cold open: the investigator narrates ----------------
INV = 'H-C04-06'
t0 = 0.0
S = Slots()
s1, s2, s3 = S.take(), S.take(), S.take()
scene(0, [anchor(INV, 0, first=True),
          rise('H-C01-05', T('a dictator falls'), 1150, 520), rise('H-C02-03', T('dictator falls') + 0.25, 1420, 520), rise('H-C03-01', T('falls'), 1690, 520),
          fade_text('where did the money go?', T('where the money went'), (1300, 330), size=58)], ch=dict(t="Every dictator's fortune", icon='H-P05-12', small=1))
S = Slots()
a, b, c, d = S.take(), S.take(), S.take(), S.take()
scene(T('And there is always money'), [anchor(INV, T('And there is always money')),
      fade_text('Billions', T('Billions hidden'), (830, 300), size=64, red=True),
      icon('H-P01-01', T('Swiss vaults'), (1180, 330), h=260, lab='Swiss vaults', ptr=40),
      icon('H-P01-02', T('cash stuffed'), (1620, 330), h=250, lab='palace walls', ptr=40),
      icon('H-P04-01', T('apartments in Paris'), (1000, 650), h=280, lab='Paris', ptr=40),
      fade_text('cocaine profits', T('cocaine profits'), (1500, 780), size=56, red=True)])
scene(T('The World Bank estimates'), [anchor(INV, T('The World Bank estimates')),
      icon('H-P03-09', T('The World Bank'), (900, 330), h=230, lab='World Bank', ptr=40),
      fade_text('only ~1%', T('only about 1%'), (1350, 420), size=96),
      fade_text('returned', T('ever returned'), (1350, 540), size=54),
      icon('I-flag_haiti', T('the countries it was taken'), (1150, 760), h=130), icon('I-flag_philippines', T('countries it was taken') + 0.2, (1400, 760), h=130),
      icon('I-flag_nigeria', T('it was taken') + 0.2, (1650, 760), h=130),
      icon('H-P01-03', T('stolen money'), (1700, 380), h=180)])
scene(T('So what happened to the other'), [anchor(INV, T('So what happened to the other')),
      fade_text('the other 99%?', T('99%'), (1300, 250), size=72, red=True),
      icon('H-P02-07', T('gold thrones'), (900, 420), h=260), icon('H-P02-08', T('diamond crowns'), (1250, 440), h=220),
      icon('H-P05-05', T('handed back to'), (1650, 420), h=240, lab="family", ptr=36),
            icon('H-P03-01', T('still sitting in a bank'), (1000, 760), h=240),
      fade_text('+ interest', T('earning interest'), (1400, 820), size=60)])
tt = T("This is where every dictator's fortune")
scene(tt, [dict(k='text', t="WHERE EVERY DICTATOR'S", x=960, y=480, size=92, cls='comic', at=tt, **{'in': 'fade'}),
           dict(k='text', t='FORTUNE WENT', x=960, y=600, size=92, cls='comic', at=tt + 0.4, **{'in': 'fade'}),
           icon('H-P05-12', T('fortune went'), (960, 650), h=220, grow=True)])

# ---------------- chapter 1: Hitler ----------------
HB, H = 'H-BUST-C01-01', 'H-C01-01'
CH1 = dict(t='Adolf Hitler', icon=HB, small=1)
tc = T('Adolf Hitler Germany 1945') - 0.3
scene(tc, [dict(k='img', a=HB, x=960, y=560, h=560, center=1, still=1, at=tc, **{'in': 'right'}),
           dict(k='text', t='Adolf Hitler', x=960, y=930, size=60, cls='comic', at=tc, **{'in': 'right'})])
to = T("Hitler's money didn't come from")
tb = T('It came from a book')
scene(to, [painting('A-P-hitler', to, inset_at=tb), dict(k='img', a=H, x=560, y=780, h=460, at=to + 0.3, out=tb, **{'in': 'rise'}),
           icon('H-P01-01', T('a vault', to), (1250, 450), h=280), X((1250, 590), T('It came from a', to)),
           anchor(H, tb, first=True), icon('H-P01-07', T('book', tb), (850, 560), h=240, grow=True)], ch=CH1, h={'a': 'Germany'})
t2 = T('By 1945 Mein Kampf')
scene(t2, [anchor(H, t2), icon('H-P01-07', t2, (850, 560), h=240), fade_text('Mein Kampf', T('Mein Kampf') + 0.2, (850, 330), size=52),
           fade_text('10 million+', T('10 million copies'), (1300, 260), size=70)] +
          count_grid('H-P01-07', 10, T('10 million copies'), T('partly because the Nazi'), x0=1100, y0=330, cols=5, size=90, gap=24) +
          [icon('H-P01-08', T('newlyweds'), (1450, 700), h=270, lab='wedding present', ptr=40)], ch=CH1, h={'a': '1945'})
t3 = T('The royalties made him rich')
scene(t3, [anchor(H, t3), icon('H-P01-09', t3, (900, 450), h=240, lab='royalties', ptr=40),
           icon('H-P05-12', T('made him rich'), (880, 760), h=200), fade_text('tax?', T('paying tax'), (1300, 420), size=70, red=True),
           icon('H-P01-10', T('the Munich tax office'), (1600, 420), h=260, lab='Munich tax office', ptr=40),
           fade_text('owed 400,000 RM', T('400,000 Reichsmarks'), (1400, 860), size=64, red=True)], ch=CH1, h={'a': '1933'})
t4 = T('Then he became Chancellor')
scene(t4, [anchor(H, t4), fade_text('Chancellor', t4 + 0.3, (1150, 340), size=60),
           rise('H-C04-06', T('the head of the tax office'), 1640, 600, lab='head of the tax office', ptr=50),
           fade_text('asks permission', T('asking permission'), (1150, 900), size=50),
           icon('H-P03-12', T('tax immunity'), (1150, 520), h=250, lab='tax immunity?', ptr=40),
           dict(k='bubble', t='"Herr Hitler accepts your proposal."', x=560, y=150, w=780, h=120, tx=470, ty=380, size=38, at=T('Herr Hitler accepts'))], ch=CH1, h={'a': '1933'})
t5 = T('After the war the Allies')
scene(t5, [anchor(H, t5, tint='red'), icon('I-flag_usa', T('the Allies'), (950, 720), h=110), icon('I-flag_uk', T('the Allies') + 0.25, (1130, 720), h=110), icon('I-flag_france', T('the Allies') + 0.5, (1310, 720), h=110), icon('I-flag_bavaria', T('state of Bavaria'), (900, 330), h=170, lab='Bavaria', ptr=36),
           icon('H-P01-06', T('banned reprints'), (1300, 330), h=240), X((1300, 450), T('banned reprints') + 0.4),
           icon('H-P01-12', T('foreign royalties'), (1650, 360), h=260, lab='charity', ptr=36)], ch=CH1, h={'a': 'after 1945'})
t6 = T('The copyright finally expired')
scene(t6, [anchor(H, t6), icon('H-P01-11', t6 + 0.2, (950, 420), h=280),
           fade_text('expired', T('expired'), (1350, 330), size=66, red=True), fade_text('Dec 31, 2015', T('December 31st'), (1700, 460), size=48),
           fade_text('the richest thing he owned', T('The richest thing'), (1150, 180), size=46),
           icon('I-people', T('belonging to everyone'), (1350, 640), h=230), fade_text('public domain', T('belonging to everyone') + 0.3, (1350, 880), size=56)],
      ch=CH1, h={'a': 'December 31, 2015'})

# ---------------- chapter 2: Batista ----------------
BB, BT = 'H-BUST-C01-02', 'H-C01-02'
CH2 = dict(t='Fulgencio Batista', icon=BB, small=1)
tc = T('Fulgencio Batista Cuba 1959') - 0.3
scene(tc - 1.0, [dict(k='img', a=HB, x=960, y=560, h=560, center=1, still=1, noPop=1, at=tc - 1.0, mv=f'{tc},-1300,0,1'),
                 dict(k='text', t='Adolf Hitler', x=960, y=930, size=60, cls='comic', at=tc - 1.0, mv=f'{tc},-1300,0,1'),
                 dict(k='img', a=BB, x=960, y=560, h=560, center=1, still=1, at=tc, **{'in': 'right'}),
                 dict(k='text', t='Fulgencio Batista', x=960, y=930, size=60, cls='comic', at=tc, **{'in': 'right'})])
to = T('Batista ran Cuba like a')
tb = T('like a casino')
scene(to, [painting('A-P-batista', to, inset_at=tb), dict(k='img', a=BT, x=560, y=780, h=460, at=to + 0.3, out=tb, **{'in': 'rise'}),
           anchor(BT, tb, first=True), icon('H-P02-02', tb, (900, 470), h=260),
           fade_text('it was one', T('it was one'), (1300, 330), size=60, red=True),
           icon('H-P02-01', T('match dollar for dollar'), (1250, 700), h=280, lab='$1 for every $1', ptr=40),
           fade_text('> $1 million', T('over a million dollars'), (1250, 920), size=50),
           icon('H-P02-03', T('casino licence'), (1650, 520), h=230, lab='casino licence', ptr=40)], ch=CH2, h={'a': 'Cuba, 1950s'})
t2 = T('At 3', 110)
scene(t2, [anchor(BT, t2, tint='green'), fade_text('3 a.m.', t2 + 0.1, (880, 280), size=64), fade_text('Castro closing in', T('closing in') , (1450, 450), size=46)] +
          count_grid('I-soldier', 6, T("Castro's rebels"), T('closing in'), x0=1150, y0=230, cols=6, size=90, gap=20) +
          [icon('H-P02-04', T('boarded a plane'), (1000, 560), h=170, grow=True),
           icon('I-flag_dominican', T('Dominican Republic'), (1500, 560), h=150),
           curved_arrow(1180, 600, 1400, 600, T('Dominican Republic')),
           fade_text('$300 million+', T('over $300 million'), (1100, 830), size=62),
           fade_text('critics:', T('Critics claimed'), (1550, 760), size=40), fade_text('up to $700M', T('up to $700'), (1550, 830), size=56, red=True)], ch=CH2, h={'a': 'January 1, 1959'})
t3 = T('in cash and fine art')
scene(t3, [anchor(BT, t3), icon('H-P02-05', t3 + 0.1, (950, 480), h=260, lab='cash and fine art', ptr=40),
           fade_text('another dictator', T('another dictator'), (1250, 260), size=52),
           rise('H-C05-01', T('Rafael Trujillo'), 1640, 600, lab='Rafael Trujillo', ptr=50),
           fade_text('anti-Castro plots', T('anti-Castro plots'), (1150, 820), size=56, red=True)], ch=CH2, h={'a': 'Dominican Republic'})
t4 = T('Batista left within months')
scene(t4, [anchor(BT, t4), icon('I-flag_portugal', T('Portuguese island'), (850, 350), h=140, lab='Madeira', ptr=30),
           curved_arrow(960, 350, 1150, 350, T('then Estoril')), icon('I-flag_portugal', T('then Estoril'), (1260, 350), h=140, lab='Estoril', ptr=30),
           curved_arrow(1370, 350, 1560, 350, T('died in Spain')), icon('I-flag_spain', T('died in Spain'), (1680, 350), h=140, lab='Spain, 1973', ptr=30),
           icon('H-P02-05', T('Cuba never got'), (1100, 720), h=240), X((1100, 830), T('the money back') + 0.2),
           fade_text('never came back', T('the money back'), (1550, 760), size=58, red=True)], ch=CH2, h={'a': '1959 – 1973'})
t5 = T('Batista spent years running')
scene(t5, [anchor(BT, t5, tint='green'), fade_text('one dictator…', T('from one dictator'), (1100, 400), size=60),
           fade_text('…to the next', T('rescuing from the next'), (1300, 560), size=60, red=True)], ch=CH2, h={'a': '1959 – 1973'})
tc = T('Jean-Bédel Bokassa Central')
CB = 'H-BUST-C01-03'
scene(tc - 1.0, [dict(k='img', a=BB, x=960, y=560, h=560, center=1, still=1, noPop=1, at=tc - 1.0, mv=f'{tc},-1300,0,1'),
                 dict(k='text', t='Fulgencio Batista', x=960, y=930, size=60, cls='comic', at=tc - 1.0, mv=f'{tc},-1300,0,1'),
                 dict(k='img', a=CB, x=960, y=560, h=560, center=1, still=1, at=tc, **{'in': 'right'}),
                 dict(k='text', t='Jean-Bédel Bokassa', x=960, y=930, size=60, cls='comic', at=tc, **{'in': 'right'})])
END = round(tc + 1.6, 2)
SC.sort(key=lambda s: s['s'])
for i, s in enumerate(SC):
    s['e'] = SC[i + 1]['s'] if i + 1 < len(SC) else END
    if not s['ch']: del s['ch']
    for it in s['items']:
        it['at'] = round(min(max(it['at'], s['s']), s['e'] - 0.3), 2)
json.dump(dict(version=1, title='Profile B sample', duration=END, scenes=SC), open('editor/storyboard.json', 'w'))
ats = sorted(it['at'] for s in SC for it in s['items'])
gaps = [b - a for a, b in zip(ats, ats[1:]) if b - a > 0.05]
import statistics
print('MISS', MISS, '| scenes', len(SC), 'items', len(ats), 'END', END, '| median gap %.2f max %.2f' % (statistics.median(gaps), max(gaps)))
