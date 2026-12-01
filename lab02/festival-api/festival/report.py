"""Report di vendita per l'ufficio commerciale."""
from collections import Counter, defaultdict


def riepilogo_vendite(ordini_elaborati):
    """Totali per settore e giornata a partire da ordini già elaborati.

    Ogni elemento contiene: settore, giornata, quantita, totale.
    """
    biglietti = Counter()
    incasso = defaultdict(float)
    for o in ordini_elaborati:
        chiave = (o['settore'], o['giornata'])
        biglietti[chiave] += o['quantita']
        incasso[chiave] += float(o['totale'])
    return [
        {'settore': s, 'giornata': g, 'biglietti': biglietti[(s, g)], 'incasso': round(incasso[(s, g)], 2)}
        for (s, g) in sorted(biglietti)
    ]


def riempimento(biglietti_venduti, capienza):
    """Percentuale di riempimento di un settore, arrotondata all'intero."""
    if capienza <= 0:
        return 0
    return round(100 * biglietti_venduti / capienza)
