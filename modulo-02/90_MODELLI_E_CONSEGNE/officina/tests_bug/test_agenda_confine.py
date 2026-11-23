import unittest

from regole.agenda import disponibile


class TestBugAgenda(unittest.TestCase):
    def test_adiacente_senza_buffer_e_disponibile(self):
        self.assertTrue(disponibile([(600, 630)], 630, 660))

    def test_adiacente_con_buffer_e_occupato(self):
        self.assertFalse(disponibile([(600, 630)], 630, 660, buffer_minuti=10))


if __name__ == "__main__":
    unittest.main()
