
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
