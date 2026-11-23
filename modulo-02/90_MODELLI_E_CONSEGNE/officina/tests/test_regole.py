import unittest
from decimal import Decimal

from regole.accessi import consentito
from regole.agenda import disponibile
from regole.notifiche import invii_ammessi
from regole.prezzi import totale_carrello


class TestRegole(unittest.TestCase):
    def test_prezzi_soglia_sul_netto(self):
        self.assertEqual(totale_carrello([(Decimal("55"), 1)], Decimal("10")), Decimal("51.00"))
        self.assertEqual(totale_carrello([(Decimal("60"), 1)], Decimal("10")), Decimal("50.00"))

    def test_prezzi_voucher_limitato_e_arrotondamento(self):
        self.assertEqual(totale_carrello([(Decimal("0.335"), 1)], Decimal("10")), Decimal("6.00"))
        self.assertEqual(totale_carrello([(Decimal("50.005"), 1)]), Decimal("50.01"))

    def test_agenda_intervalli_distinti(self):
        self.assertTrue(disponibile([(600, 630)], 640, 660))
        self.assertFalse(disponibile([(600, 630)], 620, 650))

    def test_accessi_deny_prevale_anche_su_wildcard(self):
        self.assertFalse(consentito([("allow", "*"), ("deny", "export")], "export"))
        self.assertTrue(consentito([("allow", "*"), ("deny", "export")], "read"))
        self.assertFalse(consentito([], "read"))

    def test_notifiche_confine_e_rifiuto(self):
        self.assertEqual(invii_ammessi([("a", 0), ("a", 599), ("b", 599), ("a", 600)]), [True, False, True, True])

    def test_validazione(self):
        with self.assertRaises(ValueError):
            totale_carrello([(Decimal("-1"), 1)])
        with self.assertRaises(ValueError):
            disponibile([], 30, 20)
        with self.assertRaises(ValueError):
            consentito([("maybe", "*")], "read")
        with self.assertRaises(ValueError):
            invii_ammessi([("a", 2), ("a", 1)])


if __name__ == "__main__":
    unittest.main()
