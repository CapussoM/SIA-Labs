import unittest
from datetime import date
from decimal import Decimal

from festival.prezzi import calcola_prezzo


def ordine(**campi):
    base = {'settore': 'PRATO', 'giornata': 'VEN', 'data_acquisto': date(2026, 6, 20),
            'eta': 30, 'quantita': 1}
    base.update(campi)
    return base


class TestPrezzi(unittest.TestCase):

    def test_prato_venerdi_adulto(self):
        r = calcola_prezzo(ordine())
        self.assertEqual(r['prezzo_unitario'], Decimal('45.00'))
        self.assertEqual(r['totale'], Decimal('46.50'))

    def test_tribuna_due_biglietti(self):
        r = calcola_prezzo(ordine(settore='TRIBUNA', quantita=2))
        self.assertEqual(r['totale'], Decimal('143.00'))

    def test_vip_minorenne(self):
        self.assertEqual(calcola_prezzo(ordine(settore='VIP', eta=16))['errore'], 'VIP_MINORENNE')

    def test_settore_non_valido(self):
        self.assertEqual(calcola_prezzo(ordine(settore='PALCO'))['errore'], 'SETTORE_NON_VALIDO')

    def test_codice_non_valido(self):
        self.assertEqual(calcola_prezzo(ordine(codice='GRATIS'))['errore'], 'CODICE_NON_VALIDO')


if __name__ == '__main__':
    unittest.main()
