import unittest
from datetime import date

from festival.ordini import elabora_ordine


class TestOrdini(unittest.TestCase):

    def test_ordine_completo(self):
        ordine = {'settore': 'PRATO', 'giornata': 'VEN', 'data_acquisto': date(2026, 6, 20),
                  'eta': 30, 'quantita': 2}
        cliente = {'livello': 'BASE', 'punti_12_mesi': 0, 'mese_compleanno': 1}
        r = elabora_ordine(ordine, cliente)
        self.assertIsNone(r['prezzo']['errore'])
        self.assertEqual(r['fedelta']['punti'], 90)


if __name__ == '__main__':
    unittest.main()
