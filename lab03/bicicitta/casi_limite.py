# Fase 2 · I casi limite
#
# Qui scrivete i vostri test per le tre funzioni della fase 2:
#   prezzo_comitiva    in noleggio/comitive.py
#   fascia_oraria      in noleggio/orari.py
#   media_valutazioni  in noleggio/valutazioni.py
#
# Ogni caso è una riga con tre parti:
#   ("nome della funzione", (valori in ingresso,), risultato atteso),
#
#   - i valori in ingresso vanno tra parentesi tonde; se è uno solo,
#     mettete una virgola dopo: ("08:30",)
#   - se la regola dice che è un errore, il risultato atteso è "ERRORE"
#   - gli importi sono in centesimi: 1000 vuol dire 10,00 €
#   - il risultato atteso lo decidete leggendo le REGOLE, non il codice
#
# Per eseguire i casi, dalla cartella bicicitta:
#   python3 prova_casi.py

CASI = [
    # Due esempi già pronti: copiateli e cambiate i valori.
    ("prezzo_comitiva", (2, 1000), 2000),
    ("fascia_oraria", ("08:30",), "giorno"),
    ("media_valutazioni", ([3, 4, 4],), 3.7),

    # I vostri casi qui sotto.

]
