"""Test dei 16 bug del Lab 03 · SOLO DOCENTE.

Ogni test corrisponde a un bug (il nome comincia con il codice del bug)
e controlla una regola di business scritta nella docstring della funzione.

Uso, dalla cartella lab03:
    python3 docente/test_bug.py bicicitta          # versione dei team: 16 test falliti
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


if __name__ == "__main__":
    unittest.main(argv=[sys.argv[0], "-v"])
