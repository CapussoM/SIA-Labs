import unittest

from regole.accessi import consentito


class TestAccessiExtra(unittest.TestCase):
    def test_deny_wildcard_da_solo_nega(self):
        self.assertFalse(consentito([("deny", "*")], "read"))

    def test_allow_wildcard_con_deny_specifico_nega_solo_quello(self):
        regole = [("allow", "*"), ("deny", "export")]
        self.assertTrue(consentito(regole, "read"))
        self.assertFalse(consentito(regole, "export"))

    def test_deny_specifico_prima_di_allow_wildcard(self):
        regole = [("deny", "export"), ("allow", "*")]
        self.assertTrue(consentito(regole, "read"))
        self.assertFalse(consentito(regole, "export"))

    def test_confronto_sensibile_a_maiuscole(self):
        self.assertFalse(consentito([("allow", "read")], "READ"))
        self.assertTrue(consentito([("allow", "READ"), ("deny", "read")], "READ"))

    def test_asterisco_nel_bersaglio_non_e_un_pattern(self):
        self.assertFalse(consentito([("allow", "re*")], "read"))
        self.assertFalse(consentito([("allow", "*read")], "read"))

    def test_azione_letterale_asterisco_non_e_wildcard_sul_lato_azione(self):
        self.assertFalse(consentito([("allow", "read")], "*"))
        self.assertTrue(consentito([("allow", "*")], "*"))

    def test_piu_deny_e_allow_misti_nega(self):
        regole = [("allow", "read"), ("allow", "*"), ("deny", "write"), ("deny", "read")]
        self.assertFalse(consentito(regole, "read"))
        self.assertFalse(consentito(regole, "write"))
        self.assertTrue(consentito(regole, "altro"))

    def test_input_non_modificato_e_risultato_ripetibile(self):
        regole = [("allow", "read"), ("deny", "read")]
        copia = list(regole)
        self.assertFalse(consentito(regole, "read"))
        self.assertFalse(consentito(regole, "read"))
        self.assertEqual(regole, copia)

    def test_regola_non_valida_dopo_deny_wildcard_solleva(self):
        with self.assertRaises(ValueError):
            consentito([("deny", "*"), ("allow", "")], "read")

    def test_effetto_vuoto_solleva(self):
        with self.assertRaises(ValueError):
            consentito([("", "read")], "read")


if __name__ == "__main__":
    unittest.main()
