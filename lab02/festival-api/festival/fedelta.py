"""Programma fedeltà: punti e livelli dei clienti."""
from decimal import Decimal

from festival.importi import euro

MOLTIPLICATORI = {'BASE': Decimal('1'), 'SILVER': Decimal('1.5'), 'GOLD': Decimal('2')}
BONUS_VIP = 100
SOGLIE_LIVELLO = [('GOLD', 3000), ('SILVER', 1000)]
LIVELLI = ['BASE', 'SILVER', 'GOLD']


def _livello_per_punti(punti):
    for livello, soglia in SOGLIE_LIVELLO:
        if punti >= soglia:
            return livello
    return 'BASE'


def calcola_punti(ordine, cliente):
    """Calcola i punti di un ordine e aggiorna il livello del cliente.

    `ordine` contiene: importo (pagato per i biglietti), settore, data_ordine.
    `cliente` contiene: livello, punti_12_mesi, mese_compleanno.
    """
    importo = euro(ordine['importo'])
    punti = 0
    if importo > 0:
        base = int(importo)
        if ordine['data_ordine'].month == cliente['mese_compleanno']:
            base *= 2
        punti = int(base * MOLTIPLICATORI[cliente['livello']])
        if ordine['settore'] == 'VIP':
            punti += BONUS_VIP

    punti_12_mesi = cliente['punti_12_mesi'] + punti
    livello = max(cliente['livello'], _livello_per_punti(punti_12_mesi), key=LIVELLI.index)
    return {'punti': punti, 'punti_12_mesi': punti_12_mesi, 'livello': livello}
