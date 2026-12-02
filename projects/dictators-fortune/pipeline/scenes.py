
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
