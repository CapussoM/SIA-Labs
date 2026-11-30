# =============================================================================
# REGOLE DI BUSINESS: royalties degli artisti
# (documento dell'ufficio amministrazione, valido dal 1° gennaio)
#
# 1. Ascolto valido: un ascolto conta solo se dura ALMENO 30 secondi
#    (30 secondi compresi).
# 2. Anti-frode: gli ascolti dello STESSO utente sullo STESSO brano nello
#    STESSO giorno contano UNA VOLTA SOLA, qualunque sia il numero di
#    riproduzioni.
# 3. Tariffa: ogni ascolto valido vale 0,004 euro.
# 4. Soglia minima: si paga solo se l'importo del mese, sommato al residuo
#    dei mesi precedenti, è di ALMENO 10 euro. Altrimenti non si paga nulla
#    e l'importo viene riportato al mese successivo.
# 5. Arrotondamento: l'importo pagato è arrotondato al centesimo.
# =============================================================================


RATE_PER_STREAM = 0.004  # euro
MIN_PAYOUT = 10.0         # euro
MIN_DURATION = 30         # seconds


def calculate_monthly_payout(streams, carried_over=0.0):
    """Calculate an artist's monthly payout from the month's streams.

    Each stream is a dict with: user_id, track_id, date (YYYY-MM-DD), seconds.
    Returns the amount to pay now and the amount carried over to next month.
    """
    valid = [s for s in streams if s['seconds'] > MIN_DURATION]
    amount = len(valid) * RATE_PER_STREAM + carried_over

    if amount < MIN_PAYOUT:
        return {'payout': 0.0, 'carried_over': amount}
    return {'payout': round(amount, 2), 'carried_over': 0.0}
