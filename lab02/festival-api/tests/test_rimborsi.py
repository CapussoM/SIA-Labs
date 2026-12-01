import unittest
from datetime import date
from decimal import Decimal

from festival.rimborsi import calcola_rimborso


def richiesta(**campi):
    base = {'motivo': 'ANNULLATO', 'prezzo': 90, 'commissioni': 3,
            'data_richiesta': date(2026, 7, 1), 'data_evento': date(2026, 7, 11),
            'assicurazione': False, 'preferenza': 'DENARO'}
    base.update(campi)
    return base


class TestRimborsi(unittest.TestCase):

    def test_evento_annullato_rimborso_completo(self):
        r = calcola_rimborso(richiesta())
        self.assertEqual(r['rimborso'], Decimal('93.00'))
        self.assertEqual(r['tipo'], 'DENARO')

    def test_rinuncia_senza_assicurazione(self):
        r = calcola_rimborso(richiesta(motivo='RINUNCIA'))
        self.assertEqual(r['errore'], 'NON_RIMBORSABILE')

    def test_motivo_non_valido(self):
        self.assertEqual(calcola_rimborso(richiesta(motivo='MALTEMPO'))['errore'], 'MOTIVO_NON_VALIDO')


if __name__ == '__main__':
    unittest.main()
