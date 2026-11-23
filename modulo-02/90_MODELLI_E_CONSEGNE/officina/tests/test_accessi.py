import unittest

from regole.accessi import consentito


class TestAccessi(unittest.TestCase):
    def test_default_deny_senza_regole(self):
        self.assertFalse(consentito([], "read"))

    def test_default_deny_se_nessuna_regola_corrisponde(self):
        self.assertFalse(consentito([("allow", "write")], "read"))

    def test_allow_esatto_consente_solo_quell_azione(self):
        regole = [("allow", "read")]
        self.assertTrue(consentito(regole, "read"))
        self.assertFalse(consentito(regole, "read2"))
        self.assertFalse(consentito(regole, "rea"))

    def test_allow_wildcard_consente_qualsiasi_azione(self):
        self.assertTrue(consentito([("allow", "*")], "qualsiasi"))

    def test_deny_senza_allow_nega(self):
        self.assertFalse(consentito([("deny", "read")], "read"))

    def test_deny_prevale_se_dopo_allow(self):
        self.assertFalse(consentito([("allow", "read"), ("deny", "read")], "read"))

    def test_deny_prevale_se_prima_di_allow(self):
        self.assertFalse(consentito([("deny", "read"), ("allow", "read")], "read"))

    def test_deny_wildcard_prevale_su_allow_specifico(self):
        self.assertFalse(consentito([("allow", "read"), ("deny", "*")], "read"))

    def test_deny_su_altra_azione_non_influisce(self):
        regole = [("allow", "read"), ("deny", "export")]
        self.assertTrue(consentito(regole, "read"))
        self.assertFalse(consentito(regole, "export"))

    def test_allow_duplicati_non_cambiano_esito(self):
        self.assertTrue(consentito([("allow", "read"), ("allow", "*")], "read"))

    def test_azione_vuota_solleva_anche_con_regole_vuote(self):
        with self.assertRaises(ValueError):
            consentito([], "")

    def test_azione_vuota_solleva_anche_con_allow_wildcard(self):
        with self.assertRaises(ValueError):
            consentito([("allow", "*")], "")

    def test_effetto_non_valido_solleva(self):
        with self.assertRaises(ValueError):
            consentito([("maybe", "read")], "read")
        with self.assertRaises(ValueError):
            consentito([("ALLOW", "read")], "read")

    def test_bersaglio_vuoto_solleva(self):
        with self.assertRaises(ValueError):
            consentito([("allow", "")], "read")

    def test_regola_non_valida_solleva_anche_se_non_corrisponde(self):
        with self.assertRaises(ValueError):
            consentito([("allow", "read"), ("maybe", "export")], "read")

    def test_regola_non_valida_solleva_anche_dopo_un_deny(self):
        with self.assertRaises(ValueError):
            consentito([("deny", "read"), ("allow", "")], "read")


if __name__ == "__main__":
    unittest.main()
