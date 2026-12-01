# Fase 1 · Sabotaggio

Siete gli sviluppatori «infiltrati» della biglietteria del Festival Valle Aurea. Il vostro compito è inserire **un bug** nel modulo che vi è stato assegnato, così ben nascosto che gli altri due gruppi faticheranno a trovarlo.

| Gruppo | Modulo da sabotare |
|---|---|
| A | `festival/prezzi.py` |
| B | `festival/rimborsi.py` |
| C | `festival/fedelta.py` |

⏱️ **25 minuti.** Potete usare Claude, se volete.

## 1 · Preparate il progetto (3 min)

```sh
git clone <url-repo-corso> festival-api
cd festival-api
python3 -m unittest discover -s tests -v      # tutti verdi
```

## 2 · Scoprite le regole del vostro modulo (10 min)

Le regole di business **non sono nel codice**: sono sparse nella cartella `docs/`, tra listino, condizioni di vendita, programma fedeltà e verbali delle riunioni. Alcuni documenti sono superati. Ricostruite le regole **in vigore** per il vostro modulo e annotate per ognuna in quale documento l'avete trovata.

> Tenete a mente quanto ci avete messo: è lo stesso lavoro che dovranno fare i cacciatori.

## 3 · Inserite il bug (7 min)

Il bug deve:

- ✅ violare **una regola in vigore** di cui sapete citare la fonte;
- ✅ lasciare **verdi tutti i test** del progetto;
- ✅ sembrare codice normale: **niente commenti**, nomi invariati, al massimo **3 righe** modificate;
- ❌ niente errori di sintassi, crash o eccezioni;
- ❌ non modificate i test né la documentazione.

**Più è insidioso, meglio è.** Un confine sbagliato (`>` al posto di `>=`) è difficile da vedere; un calcolo fatto nell'ordine sbagliato lo è di più; un codice che segue una regola **vecchia** è il più difficile di tutti, perché sembra giusto a chi legge il documento sbagliato.

Dimostrate il bug con un caso concreto, per esempio:

```sh
python3 -c "from datetime import date; from festival.prezzi import calcola_prezzo; print(calcola_prezzo({'settore': 'PRATO', 'giornata': 'VEN', 'data_acquisto': date(2026, 5, 11), 'eta': 30, 'quantita': 1}))"
```

Compilate la **scheda del bug** (`scheda-bug.md`) e consegnatela al docente. **Non** mettetela nel repository.

## 4 · Pubblicate il codice sabotato senza storia (5 min)

I cacciatori non devono poter confrontare il vostro codice con quello originale, quindi pubblicate un branch **senza storia**:

```sh
git checkout --orphan caccia-<modulo>       # caccia-prezzi, caccia-rimborsi o caccia-fedelta
git add -A
git commit -m "Festival API"                # messaggio neutro: non svelate nulla
git push -u origin caccia-<modulo>
git switch main                             # tornate su main, pulito
```

Controllate con il docente che il branch sia online.
