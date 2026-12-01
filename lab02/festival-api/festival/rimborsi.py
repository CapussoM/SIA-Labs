"""Calcolo dei rimborsi."""
from decimal import Decimal

from festival.calendario import giorni_mancanti
from festival.importi import arrotonda, euro

GIORNI_TERMINE_ANNULLATO = 30
VALORE_VOUCHER = Decimal('1.10')
FASCE_ASSICURAZIONE = [(7, Decimal('0.80')), (2, Decimal('0.50'))]
TRATTENUTA_RINUNCIA = Decimal('2.00')


def _esito(importo, tipo):
    return {'rimborso': arrotonda(importo), 'tipo': tipo, 'errore': None}


def _errore(codice):
    return {'rimborso': None, 'tipo': None, 'errore': codice}


def calcola_rimborso(richiesta):
    """Calcola il rimborso di un ordine.

    `richiesta` contiene: motivo (ANNULLATO, RINVIATO, RINUNCIA), prezzo
    (importo pagato per i biglietti), commissioni, data_richiesta,
    data_evento, assicurazione (bool) e preferenza (DENARO o VOUCHER).
    """
    motivo = richiesta['motivo']
    prezzo = euro(richiesta['prezzo'])
    commissioni = euro(richiesta['commissioni'])
    giorni_all_evento = giorni_mancanti(richiesta['data_richiesta'], richiesta['data_evento'])

    if motivo == 'ANNULLATO':
        if -giorni_all_evento > GIORNI_TERMINE_ANNULLATO:
            return _errore('TERMINE_SCADUTO')
        return _esito(prezzo + commissioni, 'DENARO')

    if motivo == 'RINVIATO':
        if richiesta.get('preferenza') == 'VOUCHER':
            return _esito(prezzo * VALORE_VOUCHER, 'VOUCHER')
        return _esito(prezzo, 'DENARO')

    if motivo == 'RINUNCIA':
        if not richiesta.get('assicurazione'):
            return _errore('NON_RIMBORSABILE')
        for giorni_minimi, percentuale in FASCE_ASSICURAZIONE:
            if giorni_all_evento >= giorni_minimi:
                return _esito(max(prezzo * percentuale - TRATTENUTA_RINUNCIA, Decimal('0')), 'DENARO')
        return _errore('TROPPO_TARDI')

    return _errore('MOTIVO_NON_VALIDO')
