import unittest

from festival.catalogo import artisti_della_giornata, cerca_artista


class TestCatalogo(unittest.TestCase):

    def test_cerca_artista_ignora_maiuscole(self):
        self.assertEqual(cerca_artista('margherita blu'), 'SAB')

    def test_artista_sconosciuto(self):
        self.assertIsNone(cerca_artista('Nessuno'))

    def test_lineup_domenica(self):
        self.assertIn('Ruggine', artisti_della_giornata('DOM'))


if __name__ == '__main__':
    unittest.main()
