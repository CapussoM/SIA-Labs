"""Calcolo del prezzo di un ordine di biglietti."""
from decimal import Decimal

from festival.calendario import data_giornata, giorni_mancanti
from festival.importi import arrotonda

PREZZI_BASE = {'PRATO': Decimal('45'), 'TRIBUNA': Decimal('70'), 'VIP': Decimal('150')}
SUPPLEMENTO_SABATO = Decimal('10')
GIORNI_EARLY_BIRD = 60
SCONTO_EARLY_BIRD = Decimal('0.20')
CODICI_SCONTO = {'STUDENTE10': Decimal('0.10'), 'FAN20': Decimal('0.20')}
COMMISSIONE = Decimal('1.50')
TETTO_COMMISSIONI = Decimal('10')
BIGLIETTI_PER_OMAGGIO = 6


def _errore(codice):
    return {'prezzo_unitario': None, 'biglietti_paganti': None,
            'commissioni': None, 'totale': None, 'errore': codice}


def _sconto_migliore(ordine, settore):
    sconti = []
    anticipo = giorni_mancanti(ordine['data_acquisto'], data_giornata(ordine['giornata']))
    if anticipo >= GIORNI_EARLY_BIRD and settore != 'VIP':
        sconti.append(SCONTO_EARLY_BIRD)
    codice = ordine.get('codice')
    if codice == 'FAN20' and settore == 'TRIBUNA':
        sconti.append(CODICI_SCONTO['FAN20'])
    elif codice == 'STUDENTE10':
        sconti.append(CODICI_SCONTO['STUDENTE10'])
    return max(sconti, default=Decimal('0'))


def calcola_prezzo(ordine):
    """Calcola il prezzo di un ordine.

    `ordine` contiene: settore, giornata (VEN/SAB/DOM), data_acquisto (date),
    eta, quantita e, facoltativo, codice (codice sconto).
    """
    settore = ordine['settore']
    eta = ordine['eta']
    quantita = ordine['quantita']
    codice = ordine.get('codice')

    if settore not in PREZZI_BASE:
        return _errore('SETTORE_NON_VALIDO')
    if quantita < 1:
        return _errore('QUANTITA_NON_VALIDA')
    if codice is not None and codice not in CODICI_SCONTO:
        return _errore('CODICE_NON_VALIDO')
    if settore == 'VIP' and eta < 18:
        return _errore('VIP_MINORENNE')

    prezzo = PREZZI_BASE[settore]
    if ordine['giornata'] == 'SAB' and settore != 'VIP':
        prezzo += SUPPLEMENTO_SABATO

    if eta < 12 and settore == 'PRATO':
        prezzo = Decimal('0')
    elif eta < 18:
        prezzo = prezzo / 2
    else:
        prezzo = prezzo * (1 - _sconto_migliore(ordine, settore))

    prezzo_unitario = arrotonda(prezzo)
    paganti = quantita - quantita // BIGLIETTI_PER_OMAGGIO
    if prezzo_unitario == 0:
        paganti = 0
    commissioni = min(COMMISSIONE * paganti, TETTO_COMMISSIONI)
    totale = prezzo_unitario * paganti + commissioni

    return {
        'prezzo_unitario': prezzo_unitario,
        'biglietti_paganti': paganti,
        'commissioni': arrotonda(commissioni),
        'totale': arrotonda(totale),
        'errore': None,
    }
