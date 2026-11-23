import unittest

from regole.notifiche import invii_ammessi


class TestNotifiche(unittest.TestCase):
    def test_lista_vuota(self):
        self.assertEqual(invii_ammessi([]), [])

    def test_primo_evento_sempre_ammesso(self):
        self.assertEqual(invii_ammessi([("a", 0)]), [True])
        self.assertEqual(invii_ammessi([("a", 5000)]), [True])

    def test_confine_esatto_finestra_personalizzata(self):
        # differenza == finestra: ammesso; finestra-1: rifiutato
        self.assertEqual(invii_ammessi([("a", 10), ("a", 14)], 5), [True, False])
        self.assertEqual(invii_ammessi([("a", 10), ("a", 15)], 5), [True, True])

    def test_rifiuto_non_sposta_la_finestra(self):
        # se il rifiuto aggiornasse lo stato, 1100 sarebbe rifiutato (1100-700 < 600)
        self.assertEqual(
            invii_ammessi([("a", 0), ("a", 500), ("a", 600), ("a", 1100), ("a", 1200)], 600),
            [True, False, True, False, True],
        )

    def test_rifiuto_non_sposta_la_finestra_variante_2(self):
        # 599 rifiutato: 600 deve essere ammesso rispetto a 0, non rifiutato rispetto a 599
        self.assertEqual(invii_ammessi([("a", 0), ("a", 599), ("a", 600)]), [True, False, True])

    def test_chiavi_indipendenti(self):
        self.assertEqual(
            invii_ammessi([("a", 0), ("b", 1), ("a", 2), ("b", 3)], 100),
            [True, True, False, False],
        )

    def test_chiavi_case_sensitive(self):
        self.assertEqual(invii_ammessi([("a", 0), ("A", 1)], 100), [True, True])

    def test_stesso_secondo_ammesso_ordine_non_decrescente(self):
        # stesso secondo non e' fuori ordine; stessa chiave nello stesso istante e' duplicato
        self.assertEqual(invii_ammessi([("a", 5), ("b", 5), ("a", 5)], 10), [True, True, False])

    def test_default_finestra_600(self):
        self.assertEqual(invii_ammessi([("a", 0), ("a", 600)]), [True, True])
        self.assertEqual(invii_ammessi([("a", 0), ("a", 599)]), [True, False])

    def test_finestra_non_valida(self):
        for f in (0, -1):
            with self.assertRaises(ValueError):
                invii_ammessi([("a", 0)], f)
        # validata anche con lista vuota
        with self.assertRaises(ValueError):
            invii_ammessi([], 0)

    def test_eventi_non_validi(self):
        with self.assertRaises(ValueError):
            invii_ammessi([("", 1)])
        with self.assertRaises(ValueError):
            invii_ammessi([("a", -1)])
        # fuori ordine tra chiavi diverse
        with self.assertRaises(ValueError):
            invii_ammessi([("a", 10), ("b", 9)])

    def test_errore_su_evento_tardivo(self):
        with self.assertRaises(ValueError):
            invii_ammessi([("a", 0), ("b", 1), ("", 2)])


if __name__ == "__main__":
    unittest.main()
