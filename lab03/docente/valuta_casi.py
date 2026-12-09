"""Valuta i casi limite di una squadra · SOLO DOCENTE.

Uso, dalla cartella lab03:
    python3 docente/valuta_casi.py <casi_limite.py della squadra>
    python3 docente/valuta_casi.py <casi del round 4> --prima <casi del round 3>

Per ogni caso:
  - lo esegue sulla versione corretta: se il risultato non è quello atteso,
    il caso è SBAGLIATO (la squadra ha letto male una regola): -1 punto;
  - se è giusto, lo esegue su 13 varianti, ognuna con un solo bug della
    fase 2: il caso CATTURA un bug se su quella variante il risultato cambia.

Ogni bug catturato vale le sue stelle, una volta sola. Con --prima conta
solo i bug che il file del round 3 non catturava già.
Contano solo i casi per prezzo_comitiva, fascia_oraria e media_valutazioni.
"""

import importlib.util
import os
import runpy
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
CORRETTO = os.path.join(QUI, "corretto", "noleggio")
VARIANTI = os.path.join(QUI, "varianti")

MODULI = {
    "prezzo_comitiva": "comitive",
    "fascia_oraria": "orari",
    "media_valutazioni": "valutazioni",
}

BUG = {
    "G1": (2, "comitive", "5 persone senza lo sconto del 10%"),
    "G2": (2, "comitive", "10 persone con il 10% invece del 20%"),
    "G3": (1, "comitive", "0 persone accettate"),
    "G4": (2, "comitive", "30 persone rifiutate"),
    "H1": (2, "orari", "06:xx classificate come notte"),
    "H2": (2, "orari", "20:xx classificate come giorno"),
    "H3": (2, "orari", "24:00 accettato"),
    "H4": (2, "orari", "minuti 60 accettati"),
    "H5": (3, "orari", "testo più lungo di 5 caratteri accettato"),
    "J1": (2, "valutazioni", "il voto 0 conta nella media"),
    "J2": (2, "valutazioni", "il voto 5 viene ignorato"),
    "J3": (3, "valutazioni", "tutti i voti fuori intervallo: errore invece di None"),
    "J4": (3, "valutazioni", "il mezzo arrotondato per difetto"),
}

_cache = {}


def carica(percorso, nome_modulo):
    if percorso not in _cache:
        spec = importlib.util.spec_from_file_location("lab03_" + str(len(_cache)), percorso)
        modulo = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(modulo)
        _cache[percorso] = modulo
    return _cache[percorso]


def esegui(cartella, funzione, argomenti):
    modulo = carica(os.path.join(cartella, MODULI[funzione] + ".py"), MODULI[funzione])
    try:
        return getattr(modulo, funzione)(*argomenti)
    except ValueError:
        return "ERRORE"
    except Exception as errore:
        return "ERRORE IMPREVISTO: " + type(errore).__name__


def valuta(percorso_casi, stampa=True):
    casi = runpy.run_path(percorso_casi)["CASI"]
    catturati = set()
    sbagliati = 0
    for numero, (funzione, argomenti, atteso) in enumerate(casi, start=1):
        if funzione not in MODULI:
            if stampa:
                print(f"{numero:3}  fuori gara   {funzione}{argomenti}")
            continue
        giusto = esegui(CORRETTO, funzione, argomenti)
        if giusto != atteso:
            sbagliati += 1
            if stampa:
                print(f"{numero:3}  SBAGLIATO    {funzione}{argomenti}: atteso {atteso!r}, secondo le regole {giusto!r}")
            continue
        presi = []
        for codice, (_, modulo, _) in BUG.items():
            if modulo != MODULI[funzione]:
                continue
            if esegui(os.path.join(VARIANTI, codice), funzione, argomenti) != atteso:
                presi.append(codice)
        catturati.update(presi)
        if stampa:
            etichetta = "cattura " + ", ".join(presi) if presi else "nessun bug"
            print(f"{numero:3}  ok           {funzione}{argomenti} -> {atteso!r}   {etichetta}")
    return catturati, sbagliati


def main():
    argomenti = sys.argv[1:]
    if not argomenti:
        print(__doc__)
        sys.exit(1)
    prima = set()
    if "--prima" in argomenti:
        i = argomenti.index("--prima")
        prima, _ = valuta(argomenti[i + 1], stampa=False)
        argomenti = argomenti[:i] + argomenti[i + 2:]
    catturati, sbagliati = valuta(argomenti[0])
    nuovi = sorted(catturati - prima)
    punti = sum(BUG[c][0] for c in nuovi) - sbagliati
    print()
    for codice in sorted(BUG):
        stelle, modulo, descrizione = BUG[codice]
        if codice in nuovi:
            stato = "CATTURATO"
        elif codice in prima:
            stato = "già nel round 3"
        else:
            stato = "-"
        print(f"  {codice}  {'★' * stelle:3}  {stato:16} {descrizione}")
    print()
    print(f"Bug catturati: {len(nuovi)} su {len(BUG) - len(prima)}   Casi sbagliati: {sbagliati}   Punti: {punti}")


if __name__ == "__main__":
    main()
