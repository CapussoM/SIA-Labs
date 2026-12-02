# Prova le funzioni di BiciCittà: cambia i valori e lancia
#     python3 prova.py
# dalla cartella del progetto. Gli importi sono in centesimi (1200 = 12,00 €).

from datetime import date

from noleggio.tariffe import costo_noleggio
from noleggio.cauzioni import rimborso_cauzione
from noleggio.fedelta import punti_guadagnati
from noleggio.tessere import tessera_valida
from noleggio.abbonamenti import scadenza_abbonamento

# costo_noleggio(minuti, mezzo, giorno, abbonato)   giorno: 1 = lunedì ... 7 = domenica
print("Costo, bici 30 minuti di lunedì:", costo_noleggio(30, "bici", 1, False))

# rimborso_cauzione(mezzo, minuti_ritardo, danni)
print("Rimborso, bici puntuale senza danni:", rimborso_cauzione("bici", 0, 0))

# punti_guadagnati(spesa, livello, primo_del_mese)
print("Punti, 7,90 € livello base:", punti_guadagnati(790, "base", False))

# tessera_valida(codice)
print("Tessera BC-012345-P valida?", tessera_valida("BC-012345-P"))

# scadenza_abbonamento(inizio, tipo)
print("Scadenza, mensile dal 10 marzo 2026:", scadenza_abbonamento(date(2026, 3, 10), "mensile"))
