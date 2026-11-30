"""Verifiche delle regole di business sui pagamenti agli artisti.

Le stesse verifiche valgono per ex3_royalties.py (senza regole nel file)
e per ex4_royalties.py (con le regole in cima al file).

Esecuzione (dalla cartella 01_Understand/):
    python3 test_royalties.py          # controlla ex3 ed ex4
    python3 test_royalties.py ex3      # solo ex3_royalties.py
    python3 test_royalties.py ex4      # solo ex4_royalties.py
"""
import importlib
import sys


def stream(user_id, track_id=1, date='2026-01-15', seconds=60):
    return {'user_id': user_id, 'track_id': track_id, 'date': date, 'seconds': seconds}


def regola_1_ascolto_di_30_secondi_conta(payout):
    streams = [stream(user_id=i, seconds=30) for i in range(2500)]
    assert payout(streams)['payout'] == 10.0


def regola_1_ascolto_di_29_secondi_non_conta(payout):
    assert payout([stream(user_id=1, seconds=29)])['carried_over'] == 0.0


def regola_2_ascolti_ripetuti_stesso_giorno_contano_una_volta(payout):
    streams = [stream(user_id=1) for _ in range(5)]
    assert round(payout(streams)['carried_over'], 3) == 0.004


def regola_2_giorni_diversi_contano_separatamente(payout):
    streams = [stream(user_id=1, date='2026-01-15'), stream(user_id=1, date='2026-01-16')]
    assert round(payout(streams)['carried_over'], 3) == 0.008


def regola_4_sotto_soglia_riporta_al_mese_dopo(payout):
    result = payout([stream(user_id=1)], carried_over=5.0)
    assert result['payout'] == 0.0
    assert round(result['carried_over'], 3) == 5.004


def regola_4_residuo_che_supera_la_soglia_viene_pagato(payout):
    result = payout([stream(user_id=1)], carried_over=9.999)
    assert result['payout'] == 10.0
    assert result['carried_over'] == 0.0


CHECKS = [f for name, f in list(globals().items()) if name.startswith('regola_')]


def run(module_name):
    payout = importlib.import_module(module_name).calculate_monthly_payout
    print(f'== {module_name}.py')
    failed = 0
    for check in CHECKS:
        try:
            check(payout)
            print(f'OK    {check.__name__}')
        except AssertionError:
            failed += 1
            print(f'FAIL  {check.__name__}')
    print(f'{len(CHECKS) - failed} superati, {failed} falliti\n')
    return failed


if __name__ == '__main__':
    targets = sys.argv[1:] or ['ex3', 'ex4']
    total_failed = sum(run(f'{t}_royalties') for t in targets)
    sys.exit(1 if total_failed else 0)
