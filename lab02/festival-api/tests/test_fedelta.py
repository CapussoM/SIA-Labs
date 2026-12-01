import unittest
from datetime import date

from festival.fedelta import calcola_punti


def cliente(**campi):
    base = {'livello': 'BASE', 'punti_12_mesi': 0, 'mese_compleanno': 1}
    base.update(campi)
    return base


class TestFedelta(unittest.TestCase):

    def test_un_punto_per_euro(self):
        r = calcola_punti({'importo': 45, 'settore': 'PRATO', 'data_ordine': date(2026, 6, 20)}, cliente())
        self.assertEqual(r['punti'], 45)

    def test_ordine_gratuito_non_da_punti(self):
        r = calcola_punti({'importo': 0, 'settore': 'PRATO', 'data_ordine': date(2026, 6, 20)}, cliente())
        self.assertEqual(r['punti'], 0)

    def test_il_livello_non_scende(self):
        r = calcola_punti({'importo': 10, 'settore': 'PRATO', 'data_ordine': date(2026, 6, 20)},
                          cliente(livello='GOLD', punti_12_mesi=0))
        self.assertEqual(r['livello'], 'GOLD')


if __name__ == '__main__':
    unittest.main()
