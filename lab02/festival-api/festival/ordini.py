"""Elaborazione completa di un ordine: prezzo e punti fedeltà."""
from festival.fedelta import calcola_punti
from festival.prezzi import calcola_prezzo


def elabora_ordine(ordine, cliente):
    """Calcola il prezzo dell'ordine e i punti guadagnati dal cliente."""
    prezzo = calcola_prezzo(ordine)
    if prezzo['errore']:
        return {'prezzo': prezzo, 'fedelta': None}
    importo_biglietti = prezzo['totale'] - prezzo['commissioni']
    fedelta = calcola_punti(
        {'importo': importo_biglietti, 'settore': ordine['settore'],
         'data_ordine': ordine['data_acquisto']},
        cliente,
    )
    return {'prezzo': prezzo, 'fedelta': fedelta}
