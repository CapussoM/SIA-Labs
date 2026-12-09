"""Test dei bug del Lab 03 · SOLO DOCENTE.

Ogni test corrisponde a un bug (il nome comincia con il codice del bug)
e controlla una regola di business scritta nella docstring della funzione.

Uso, dalla cartella lab03:
    python3 docente/test_bug.py bicicitta          # versione dei team: 34 test falliti
    python3 docente/test_bug.py docente/corretto   # versione corretta: tutti verdi

Ogni test fallisce solo per il proprio bug: se un team dichiara un bug,
il test con quel codice dice se l'input proposto è davvero quello giusto.
"""

import os
import sys
import unittest
from datetime import date

progetto = "bicicitta"
if len(sys.argv) > 1:
    progetto = sys.argv[1]
sys.path.insert(0, os.path.abspath(progetto))

from noleggio.tariffe import costo_noleggio            # noqa: E402
from noleggio.cauzioni import rimborso_cauzione        # noqa: E402
from noleggio.fedelta import punti_guadagnati          # noqa: E402
from noleggio.tessere import tessera_valida            # noqa: E402
from noleggio.abbonamenti import scadenza_abbonamento  # noqa: E402
from noleggio.comitive import prezzo_comitiva          # noqa: E402
from noleggio.orari import fascia_oraria               # noqa: E402
from noleggio.valutazioni import media_valutazioni     # noqa: E402


class TestBugTariffe(unittest.TestCase):
    def test_A1_blocco_iniziato_si_paga_intero(self):
        # R1: 45 minuti sono 2 blocchi
        self.assertEqual(costo_noleggio(45, "bici", 1, False), 200)

    def test_A2_il_venerdi_non_e_weekend(self):
        # R3: la maggiorazione vale solo sabato (6) e domenica (7)
        self.assertEqual(costo_noleggio(60, "bici", 5, False), 200)

    def test_A3_tetto_dopo_la_maggiorazione(self):
        # R5: 7 ore di bici di sabato: 14 blocchi, +20%, poi il tetto di 12,00 €
        self.assertEqual(costo_noleggio(420, "bici", 6, False), 1200)

    def test_A4_abbonati_senza_maggiorazione(self):
        # R2 + R4: 75 minuti -> 60 -> 2 blocchi, di sabato senza maggiorazione
        self.assertEqual(costo_noleggio(75, "bici", 6, True), 200)

    def test_A5_tetto_ebike(self):
        # R5: 15 ore di ebike costano al massimo 25,00 €
        self.assertEqual(costo_noleggio(900, "ebike", 1, False), 2500)


class TestBugCauzioni(unittest.TestCase):
    def test_B1_penale_su_tutti_i_minuti(self):
        # R3: 12 minuti di ritardo = 6,00 € di penale
        self.assertEqual(rimborso_cauzione("bici", 12, 0), 4400)

    def test_B2_tetto_solo_sulla_penale(self):
        # R4 + R5: 40,00 € di danni si trattengono per intero
        self.assertEqual(rimborso_cauzione("bici", 0, 4000), 1000)

    def test_B3_cauzione_ebike(self):
        # R1: la cauzione ebike è 100,00 €
        self.assertEqual(rimborso_cauzione("ebike", 0, 0), 10000)

    def test_B4_tolleranza_abbonati(self):
        # R2: per gli abbonati 18 minuti di ritardo sono tollerati
        self.assertEqual(rimborso_cauzione("bici", 18, 0, True), 5000)


class TestBugFedelta(unittest.TestCase):
    def test_C1_bonus_non_moltiplicato(self):
        # R2 + R3: 5 punti x 2 = 10, poi +10 di bonus
        self.assertEqual(punti_guadagnati(500, "oro", True), 20)

    def test_C2_niente_bonus_se_gratuito(self):
        # R4: spesa 0, niente punti e niente bonus
        self.assertEqual(punti_guadagnati(0, "base", True), 0)

    def test_C3_moltiplicatore_argento(self):
        # R2: 10 punti x 1,5 = 15
        self.assertEqual(punti_guadagnati(1000, "argento", False), 15)

    def test_C4_platino_per_difetto(self):
        # R2: 7 punti x 2,5 = 17,5 -> 17
        self.assertEqual(punti_guadagnati(700, "platino", False), 17)


class TestBugTessere(unittest.TestCase):
    def test_D1_spazi_ignorati(self):
        # R4: spazi prima e dopo il codice
        self.assertTrue(tessera_valida("  BC-012345-P "))

    def test_D2_somma_di_tutte_le_cifre(self):
        # R2: l'esempio della documentazione deve essere valido
        self.assertTrue(tessera_valida("BC-123456-V"))

    def test_D3_secondo_trattino_obbligatorio(self):
        # R1 + R5: al posto del secondo trattino c'è una barra
        self.assertFalse(tessera_valida("BC-012345/P"))

    def test_D4_codice_di_prova(self):
        # R6: il codice di prova del costruttore non è mai valido
        self.assertFalse(tessera_valida("BC-000000-A"))


class TestBugAbbonamenti(unittest.TestCase):
    def test_E1_dicembre_passa_all_anno_dopo(self):
        # R1: 15 dicembre 2026 -> 15 gennaio 2027
        self.assertEqual(scadenza_abbonamento(date(2026, 12, 15), "mensile"), date(2027, 1, 15))

    def test_E2_febbraio_bisestile(self):
        # R2: 31 gennaio 2028 -> 29 febbraio 2028
        self.assertEqual(scadenza_abbonamento(date(2028, 1, 31), "mensile"), date(2028, 2, 29))

    def test_E3_annuale_dal_29_febbraio(self):
        # R3: 29 febbraio 2028 -> 28 febbraio 2029 (e nessun errore)
        self.assertEqual(scadenza_abbonamento(date(2028, 2, 29), "annuale"), date(2029, 2, 28))

    def test_E4_trimestrale_tre_mesi(self):
        # R3: 15 marzo -> 15 giugno, non 90 giorni dopo
        self.assertEqual(scadenza_abbonamento(date(2026, 3, 15), "trimestrale"), date(2026, 6, 15))


# Fase 2 · bug sui casi limite

class TestBugComitive(unittest.TestCase):
    def test_G1_cinque_persone_hanno_lo_sconto(self):
        self.assertEqual(prezzo_comitiva(5, 1000), 4500)

    def test_G2_dieci_persone_hanno_il_venti(self):
        self.assertEqual(prezzo_comitiva(10, 1000), 8000)

    def test_G3_zero_persone_errore(self):
        with self.assertRaises(ValueError):
            prezzo_comitiva(0, 1000)

    def test_G4_trenta_persone_ammesse(self):
        self.assertEqual(prezzo_comitiva(30, 1000), 24000)


class TestBugOrari(unittest.TestCase):
    def test_H1_le_sei_sono_giorno(self):
        self.assertEqual(fascia_oraria("06:00"), "giorno")

    def test_H2_le_venti_sono_sera(self):
        self.assertEqual(fascia_oraria("20:00"), "sera")

    def test_H3_ore_24_errore(self):
        with self.assertRaises(ValueError):
            fascia_oraria("24:00")

    def test_H4_minuti_60_errore(self):
        with self.assertRaises(ValueError):
            fascia_oraria("10:60")

    def test_H5_testo_troppo_lungo_errore(self):
        with self.assertRaises(ValueError):
            fascia_oraria("10:30:00")


class TestBugValutazioni(unittest.TestCase):
    def test_J1_zero_si_ignora(self):
        self.assertEqual(media_valutazioni([0, 4]), 4.0)

    def test_J2_cinque_vale(self):
        self.assertEqual(media_valutazioni([5, 4]), 4.5)

    def test_J3_tutti_fuori_intervallo(self):
        self.assertIsNone(media_valutazioni([7, 9]))

    def test_J4_mezzo_per_eccesso(self):
        self.assertEqual(media_valutazioni([3, 3, 3, 4]), 3.3)


if __name__ == "__main__":
    unittest.main(argv=[sys.argv[0], "-v"])
