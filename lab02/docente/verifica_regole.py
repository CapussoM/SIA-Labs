"""Verifica TUTTE le regole di business in vigore su una copia di festival-api.

Solo per il docente: i gruppi che cercano il bug NON devono averlo.

Uso:
    python3 verifica_regole.py <cartella-festival-api> [prezzi|rimborsi|fedelta]

Esempi:
    python3 verifica_regole.py ../festival-api              # tutte le regole
    python3 verifica_regole.py ~/caccia-rimborsi rimborsi   # solo un modulo
"""
import sys
from datetime import date
from decimal import Decimal
from pathlib import Path

if len(sys.argv) < 2:
    sys.exit(__doc__)
sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
SOLO = sys.argv[2] if len(sys.argv) > 2 else None

from festival.prezzi import calcola_prezzo        # noqa: E402
from festival.rimborsi import calcola_rimborso    # noqa: E402
from festival.fedelta import calcola_punti        # noqa: E402

D = Decimal
VEN, SAB = date(2026, 7, 10), date(2026, 7, 11)


def ordine(**c):
    o = {'settore': 'PRATO', 'giornata': 'VEN', 'data_acquisto': date(2026, 6, 20), 'eta': 30, 'quantita': 1}
    o.update(c)
    return o


def richiesta(**c):
    r = {'motivo': 'RINUNCIA', 'prezzo': 100, 'commissioni': 3, 'data_richiesta': date(2026, 7, 1),
         'data_evento': VEN, 'assicurazione': True, 'preferenza': 'DENARO'}
    r.update(c)
    return r


def punti(importo=100, settore='PRATO', mese=6, **cliente):
    c = {'livello': 'BASE', 'punti_12_mesi': 0, 'mese_compleanno': 1}
    c.update(cliente)
    return calcola_punti({'importo': importo, 'settore': settore, 'data_ordine': date(2026, mese, 20)}, c)


# ---------------------------------------------------------------- prezzi
def P1_prezzi_base():
    for settore, atteso in [('PRATO', '45.00'), ('TRIBUNA', '70.00'), ('VIP', '150.00')]:
        assert calcola_prezzo(ordine(settore=settore))['prezzo_unitario'] == D(atteso), settore

def P2_supplemento_sabato_non_su_vip():
    assert calcola_prezzo(ordine(giornata='SAB'))['prezzo_unitario'] == D('55.00')
    assert calcola_prezzo(ordine(giornata='SAB', settore='TRIBUNA'))['prezzo_unitario'] == D('80.00')
    assert calcola_prezzo(ordine(giornata='SAB', settore='VIP'))['prezzo_unitario'] == D('150.00')

def P3_vip_vietato_ai_minorenni():
    assert calcola_prezzo(ordine(settore='VIP', eta=17))['errore'] == 'VIP_MINORENNE'
    assert calcola_prezzo(ordine(settore='VIP', eta=18))['errore'] is None

def P4_riduzioni_eta_non_cumulabili():
    assert calcola_prezzo(ordine(eta=11))['prezzo_unitario'] == D('0.00')
    assert calcola_prezzo(ordine(eta=12))['prezzo_unitario'] == D('22.50')
    assert calcola_prezzo(ordine(eta=11, settore='TRIBUNA'))['prezzo_unitario'] == D('35.00')
    assert calcola_prezzo(ordine(eta=17, settore='TRIBUNA', codice='FAN20',
                                 data_acquisto=date(2026, 3, 1)))['prezzo_unitario'] == D('35.00')

def P5_early_bird_60_giorni_20_per_cento():
    assert calcola_prezzo(ordine(data_acquisto=date(2026, 5, 11)))['prezzo_unitario'] == D('36.00')  # 60 gg
    assert calcola_prezzo(ordine(data_acquisto=date(2026, 5, 12)))['prezzo_unitario'] == D('45.00')  # 59 gg
    assert calcola_prezzo(ordine(settore='VIP', data_acquisto=date(2026, 3, 1)))['prezzo_unitario'] == D('150.00')

def P6_codici_sconto():
    assert calcola_prezzo(ordine(codice='STUDENTE10'))['prezzo_unitario'] == D('40.50')
    assert calcola_prezzo(ordine(codice='STUDENTE10', settore='VIP'))['prezzo_unitario'] == D('135.00')
    assert calcola_prezzo(ordine(codice='FAN20', settore='TRIBUNA'))['prezzo_unitario'] == D('56.00')
    r = calcola_prezzo(ordine(codice='FAN20'))
    assert r['errore'] is None and r['prezzo_unitario'] == D('45.00')
    assert calcola_prezzo(ordine(codice='XYZ'))['errore'] == 'CODICE_NON_VALIDO'

def P7_sconti_non_cumulabili_vince_il_maggiore():
    eb = date(2026, 3, 1)
    assert calcola_prezzo(ordine(codice='STUDENTE10', data_acquisto=eb))['prezzo_unitario'] == D('36.00')
    assert calcola_prezzo(ordine(codice='FAN20', settore='TRIBUNA', data_acquisto=eb))['prezzo_unitario'] == D('56.00')

def P8_un_omaggio_ogni_6():
    for quantita, paganti in [(5, 5), (6, 5), (12, 10), (13, 11)]:
        assert calcola_prezzo(ordine(quantita=quantita))['biglietti_paganti'] == paganti, quantita

def P9_commissioni_solo_paganti_con_tetto():
    assert calcola_prezzo(ordine(quantita=2))['commissioni'] == D('3.00')
    assert calcola_prezzo(ordine(quantita=6))['commissioni'] == D('7.50')
    assert calcola_prezzo(ordine(quantita=8))['commissioni'] == D('10.00')
    assert calcola_prezzo(ordine(quantita=3, eta=8))['commissioni'] == D('0.00')

def P10_arrotondamento_unitario_meta_per_eccesso():
    r = calcola_prezzo(ordine(settore='TRIBUNA', eta=12, giornata='SAB', quantita=3))
    assert r['prezzo_unitario'] == D('40.00') and r['totale'] == D('124.50')
    r = calcola_prezzo(ordine(codice='STUDENTE10', quantita=3, giornata='SAB'))  # 49.50
    assert r['totale'] == D('153.00')


# -------------------------------------------------------------- rimborsi
def R1_annullato_tutto_comprese_commissioni():
    r = calcola_rimborso(richiesta(motivo='ANNULLATO', assicurazione=False))
    assert r['rimborso'] == D('103.00') and r['tipo'] == 'DENARO'

def R2_annullato_termine_30_giorni():
    assert calcola_rimborso(richiesta(motivo='ANNULLATO', data_richiesta=date(2026, 8, 9)))['errore'] is None
    assert calcola_rimborso(richiesta(motivo='ANNULLATO', data_richiesta=date(2026, 8, 10)))['errore'] == 'TERMINE_SCADUTO'

def R3_rinvio_voucher_110_o_denaro_senza_commissioni():
    r = calcola_rimborso(richiesta(motivo='RINVIATO', preferenza='VOUCHER'))
    assert r['rimborso'] == D('110.00') and r['tipo'] == 'VOUCHER'
    r = calcola_rimborso(richiesta(motivo='RINVIATO', preferenza='DENARO'))
    assert r['rimborso'] == D('100.00') and r['tipo'] == 'DENARO'

def R4_rinuncia_senza_assicurazione():
    assert calcola_rimborso(richiesta(assicurazione=False))['errore'] == 'NON_RIMBORSABILE'

def R5_fasce_assicurazione():
    assert calcola_rimborso(richiesta(data_richiesta=date(2026, 7, 3)))['rimborso'] == D('78.00')   # 7 gg
    assert calcola_rimborso(richiesta(data_richiesta=date(2026, 7, 4)))['rimborso'] == D('48.00')   # 6 gg
    assert calcola_rimborso(richiesta(data_richiesta=date(2026, 7, 8)))['rimborso'] == D('48.00')   # 2 gg
    assert calcola_rimborso(richiesta(data_richiesta=date(2026, 7, 9)))['errore'] == 'TROPPO_TARDI'  # 1 g

def R6_trattenuta_mai_negativo_niente_commissioni():
    assert calcola_rimborso(richiesta(prezzo=2, commissioni=5))['rimborso'] == D('0.00')
    r = calcola_rimborso(richiesta(prezzo=50, commissioni=10, preferenza='VOUCHER'))
    assert r['rimborso'] == D('38.00') and r['tipo'] == 'DENARO'


# --------------------------------------------------------------- fedeltà
def F1_un_punto_per_euro_intero():
    assert punti(importo='45.90')['punti'] == 45

def F2_moltiplicatori():
    assert punti(livello='SILVER')['punti'] == 150
    assert punti(livello='GOLD')['punti'] == 200
    assert punti(importo=45, livello='SILVER')['punti'] == 67

def F3_compleanno_prima_del_moltiplicatore():
    assert punti(mese=1)['punti'] == 200
    assert punti(importo=45, mese=1, livello='SILVER')['punti'] == 135
    assert punti(importo=150, settore='VIP', mese=1)['punti'] == 400

def F4_bonus_vip_fisso():
    assert punti(importo=150, settore='VIP')['punti'] == 250
    assert punti(importo=150, settore='VIP', livello='GOLD')['punti'] == 400

def F5_importo_zero_nessun_punto():
    assert punti(importo=0, settore='VIP')['punti'] == 0

def F6_soglie_livelli_e_livello_che_non_scende():
    assert punti(importo=100, punti_12_mesi=899)['livello'] == 'BASE'
    assert punti(importo=100, punti_12_mesi=900)['livello'] == 'SILVER'
    assert punti(importo=100, punti_12_mesi=2849, livello='SILVER')['livello'] == 'SILVER'  # 2849 + 150 = 2999
    assert punti(importo=100, punti_12_mesi=2850, livello='SILVER')['livello'] == 'GOLD'
    assert punti(importo=0, livello='GOLD')['livello'] == 'GOLD'


MODULI = {'prezzi': 'P', 'rimborsi': 'R', 'fedelta': 'F'}

if __name__ == '__main__':
    prefissi = [MODULI[SOLO]] if SOLO else list(MODULI.values())
    regole = [f for n, f in list(globals().items())
              if callable(f) and n[0] in prefissi and n[1].isdigit()]
    falliti = 0
    for regola in regole:
        try:
            regola()
            print(f'OK    {regola.__name__}')
        except Exception as e:  # noqa: BLE001
            falliti += 1
            print(f'FAIL  {regola.__name__}  {type(e).__name__}: {e}')
    print(f'\n{len(regole) - falliti} regole rispettate, {falliti} violate')
    sys.exit(1 if falliti else 0)
