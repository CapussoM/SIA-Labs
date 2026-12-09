# Esegue i casi scritti in casi_limite.py e dice quali passano.
#
#     python3 prova_casi.py
#
# OK       il codice dà il risultato atteso
# FALLITO  il codice dà un altro risultato: o c'è un bug nel codice,
#          o il risultato atteso è sbagliato. Decidetelo con le regole.

from noleggio.tariffe import costo_noleggio
from noleggio.cauzioni import rimborso_cauzione
from noleggio.fedelta import punti_guadagnati
from noleggio.tessere import tessera_valida
from noleggio.abbonamenti import scadenza_abbonamento
from noleggio.comitive import prezzo_comitiva
from noleggio.orari import fascia_oraria
from noleggio.valutazioni import media_valutazioni
from casi_limite import CASI

FUNZIONI = {
    "costo_noleggio": costo_noleggio,
    "rimborso_cauzione": rimborso_cauzione,
    "punti_guadagnati": punti_guadagnati,
    "tessera_valida": tessera_valida,
    "scadenza_abbonamento": scadenza_abbonamento,
    "prezzo_comitiva": prezzo_comitiva,
    "fascia_oraria": fascia_oraria,
    "media_valutazioni": media_valutazioni,
}


def esegui(nome, argomenti):
    """Chiama la funzione e restituisce il risultato, o "ERRORE" se solleva ValueError."""
    try:
        return FUNZIONI[nome](*argomenti)
    except ValueError:
        return "ERRORE"
    except Exception as errore:
        return "ERRORE IMPREVISTO: " + type(errore).__name__


riusciti = 0
falliti = 0
for numero, caso in enumerate(CASI, start=1):
    nome, argomenti, atteso = caso
    if nome not in FUNZIONI:
        print(f"{numero:3}  ???      funzione sconosciuta: {nome}")
        continue
    ottenuto = esegui(nome, argomenti)
    descrizione = f"{nome}{argomenti}"
    if ottenuto == atteso:
        riusciti = riusciti + 1
        print(f"{numero:3}  OK       {descrizione} -> {ottenuto!r}")
    else:
        falliti = falliti + 1
        print(f"{numero:3}  FALLITO  {descrizione} -> atteso {atteso!r}, ottenuto {ottenuto!r}")

print()
print(f"{riusciti} OK, {falliti} FALLITI su {riusciti + falliti} casi")
