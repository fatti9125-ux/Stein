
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
