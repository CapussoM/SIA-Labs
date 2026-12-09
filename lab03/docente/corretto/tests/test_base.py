"""Test del progetto BiciCittà.

Si lanciano dalla cartella del progetto con:
    python3 -m unittest discover -s tests -v
"""

import unittest
from datetime import date

from noleggio.tariffe import costo_noleggio
from noleggio.cauzioni import rimborso_cauzione
from noleggio.fedelta import punti_guadagnati
from noleggio.tessere import tessera_valida
from noleggio.abbonamenti import scadenza_abbonamento
from noleggio.comitive import prezzo_comitiva
from noleggio.orari import fascia_oraria
from noleggio.valutazioni import media_valutazioni


class TestTariffe(unittest.TestCase):
    def test_bici_mezzora_in_settimana(self):
        self.assertEqual(costo_noleggio(30, "bici", 1, False), 100)

    def test_ebike_un_ora_in_settimana(self):
        self.assertEqual(costo_noleggio(60, "ebike", 3, False), 400)

    def test_bici_domenica_maggiorata(self):
        self.assertEqual(costo_noleggio(60, "bici", 7, False), 240)

    def test_abbonato_dieci_minuti_gratis(self):
        self.assertEqual(costo_noleggio(10, "bici", 2, True), 0)

    def test_tetto_bici_in_settimana(self):
        self.assertEqual(costo_noleggio(600, "bici", 2, False), 1200)

    def test_mezzo_sconosciuto(self):
        with self.assertRaises(ValueError):
            costo_noleggio(30, "monopattino", 1, False)


class TestCauzioni(unittest.TestCase):
    def test_bici_puntuale_senza_danni(self):
        self.assertEqual(rimborso_cauzione("bici", 0, 0), 5000)

    def test_ritardo_tollerato(self):
        self.assertEqual(rimborso_cauzione("bici", 5, 0), 5000)

    def test_danni_trattenuti(self):
        self.assertEqual(rimborso_cauzione("bici", 0, 1000), 4000)

    def test_penale_massima(self):
        self.assertEqual(rimborso_cauzione("bici", 100, 0), 2000)

    def test_abbonato_ritardo_breve(self):
        self.assertEqual(rimborso_cauzione("bici", 5, 0, True), 5000)


class TestFedelta(unittest.TestCase):
    def test_base_centesimi_scartati(self):
        self.assertEqual(punti_guadagnati(790, "base", False), 7)

    def test_oro_doppio(self):
        self.assertEqual(punti_guadagnati(1000, "oro", False), 20)

    def test_platino(self):
        self.assertEqual(punti_guadagnati(1000, "platino", False), 25)

    def test_base_primo_del_mese(self):
        self.assertEqual(punti_guadagnati(500, "base", True), 15)

    def test_livello_sconosciuto(self):
        with self.assertRaises(ValueError):
            punti_guadagnati(500, "diamante", False)


class TestTessere(unittest.TestCase):
    def test_codice_valido(self):
        self.assertTrue(tessera_valida("BC-012345-P"))

    def test_minuscole(self):
        self.assertTrue(tessera_valida("bc-012345-p"))

    def test_lettera_sbagliata(self):
        self.assertFalse(tessera_valida("BC-012345-Q"))

    def test_prefisso_sbagliato(self):
        self.assertFalse(tessera_valida("XY-012345-P"))

    def test_troppo_corto(self):
        self.assertFalse(tessera_valida("BC-01234-P"))


class TestAbbonamenti(unittest.TestCase):
    def test_mensile(self):
        self.assertEqual(scadenza_abbonamento(date(2026, 3, 10), "mensile"), date(2026, 4, 10))

    def test_mensile_fine_gennaio(self):
        self.assertEqual(scadenza_abbonamento(date(2026, 1, 31), "mensile"), date(2026, 2, 28))

    def test_trimestrale(self):
        self.assertEqual(scadenza_abbonamento(date(2026, 1, 10), "trimestrale"), date(2026, 4, 10))

    def test_annuale(self):
        self.assertEqual(scadenza_abbonamento(date(2026, 6, 15), "annuale"), date(2027, 6, 15))

    def test_tipo_sconosciuto(self):
        with self.assertRaises(ValueError):
            scadenza_abbonamento(date(2026, 6, 15), "settimanale")


class TestComitive(unittest.TestCase):
    def test_due_persone(self):
        self.assertEqual(prezzo_comitiva(2, 1000), 2000)

    def test_sette_persone(self):
        self.assertEqual(prezzo_comitiva(7, 1000), 6300)

    def test_dodici_persone(self):
        self.assertEqual(prezzo_comitiva(12, 1000), 9600)

    def test_troppe_persone(self):
        with self.assertRaises(ValueError):
            prezzo_comitiva(50, 1000)


class TestOrari(unittest.TestCase):
    def test_giorno(self):
        self.assertEqual(fascia_oraria("08:30"), "giorno")

    def test_notte(self):
        self.assertEqual(fascia_oraria("02:00"), "notte")

    def test_sera(self):
        self.assertEqual(fascia_oraria("22:15"), "sera")

    def test_lettere(self):
        with self.assertRaises(ValueError):
            fascia_oraria("ab:cd")


class TestValutazioni(unittest.TestCase):
    def test_media_semplice(self):
        self.assertEqual(media_valutazioni([3, 4, 4]), 3.7)

    def test_lista_vuota(self):
        self.assertIsNone(media_valutazioni([]))

    def test_arrotondamento(self):
        self.assertEqual(media_valutazioni([2, 2, 3]), 2.3)


if __name__ == "__main__":
    unittest.main()
