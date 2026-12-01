# Lab 02 · Caccia al bug

Tre gruppi. Ognuno **sabota** un modulo di un progetto realistico, poi **caccia** i bug degli altri: una volta con Claude, una volta senza AI, con il cronometro.

## Cosa deve far vedere

1. **Senza regole di business il modello non trova il bug.** Un bug di business non è un errore di programmazione: il codice gira ed è coerente. Al prompt ingenuo («c'è un bug in questo file?») Claude risponde con problemi generici, o dice che il codice è corretto.
2. **Le regole vanno trovate, e devono essere quelle giuste.** Nel progetto le regole sono sparse in 7 documenti, e alcuni sono superati dai verbali. Il documento più chiaro di tutti (`docs/archivio/regolamento-2025.md`) è proprio quello che non vale più.
3. **L'AI fa risparmiare tempo solo se la usi bene.** Chi chiede a Claude di ricostruire le regole in vigore e confrontarle con il codice vince. Chi chiede «trova il bug» e si fida accumula falsi positivi (e penalità).

## Materiali

| Percorso | Per chi | Contenuto |
|---|---|---|
| `festival-api/` | Tutti | Il progetto: biglietteria di un festival musicale, Python senza dipendenze |
| `schede/1-sabotaggio.md` | Gruppi | Fase 1: come inserire e pubblicare il bug |
| `schede/2-caccia.md` | Gruppi | Fase 2: rotazione, regole del gioco, round con e senza AI |
| `schede/scheda-bug.md` | Gruppi | Modulo riservato da consegnare al docente |
| `schede/tabellone.md` | Docente | Tempi, falsi positivi, prompt usati |
| `docente/regole-consolidate.md` | **Solo docente** | Tutte le regole in vigore con la fonte e le trappole |
| `docente/verifica_regole.py` | **Solo docente** | Controlla le 22 regole su qualsiasi copia del progetto |
| `docente/idee-di-sabotaggio.md` | **Solo docente** | 15 sabotaggi già provati, per il piano B |

> Se gli studenti hanno accesso a questo repository, non devono vedere la cartella `docente/`. Il progetto che ricevono è un repository separato (vedi *Preparazione*).

## Il progetto in breve

`festival-api` calcola prezzi, rimborsi e punti fedeltà per il Festival Valle Aurea. I tre moduli da sabotare:

| Gruppo | Modulo | Regole | Dove sono le regole |
|---|---|---|---|
| A | `festival/prezzi.py` | 10 | listino, glossario, guida di sviluppo, verbale commerciale |
| B | `festival/rimborsi.py` | 6 | condizioni generali di vendita, verbale legale |
| C | `festival/fedelta.py` | 6 | brochure del programma fedeltà, verbale marketing |

Intorno ci sono moduli di contorno (calendario, catalogo, report) e documentazione «di rumore» (architettura, FAQ, verbale logistica), come in un progetto vero. I test del progetto coprono poche regole: c'è spazio per molti sabotaggi che li lasciano verdi.

## Preparazione (prima della lezione, 10 min)

1. Pubblica il progetto come repository a sé, **fuori** da SIA Labs:
   ```sh
   cp -R lab02/festival-api ~/festival-api
   cd ~/festival-api
   git init -b main && git add -A && git commit -m "Festival API"
   gh repo create festival-api --private --source . --push
   ```
2. Aggiungi come collaboratori gli studenti (o un account per gruppo), così possono fare push dei branch.
3. Controlla che tutto sia verde:
   ```sh
   python3 -m unittest discover -s tests -v
   python3 <SIA Labs>/lab02/docente/verifica_regole.py ~/festival-api
   ```
4. Stampa o condividi le schede. Prepara il tabellone alla lavagna.

## Svolgimento (circa 2 ore)

| Fase | Durata | Cosa succede |
|---|---|---|
| Introduzione | 10' | Formazione dei gruppi, clone del progetto, spiegazione del gioco. Non dire che le regole sono sparse e in parte superate: lo scopriranno. |
| 1 · Sabotaggio | 25' | Ogni gruppo ricostruisce le regole del suo modulo, inserisce un bug, compila la scheda riservata e pubblica il branch `caccia-<modulo>`. |
| Controllo | 5' | Per ogni branch: `verifica_regole.py <clone> <modulo>` deve segnalare almeno una regola violata, i test del progetto devono essere verdi. |
| 2 · Round 1 🤖 | 25' | Caccia con Claude. Primo prompt ingenuo obbligatorio, poi libero. |
| 2 · Round 2 🧠 | 25' | Caccia senza AI, su un altro modulo. |
| Verifica | 5' | Per ogni branch `fix-*`: `verifica_regole.py` deve dare 0 regole violate. |
| Debrief | 20' | Tabellone, domande, giro bonus. |

### Perché prima il round con Claude

Nel round 2 i gruppi conoscono già la documentazione (l'hanno letta nella fase 1 e nel round 1). Questo **avvantaggia il round senza AI**. Se Claude vince lo stesso, il risultato è convincente; se perde, ottieni comunque la discussione più utile: perché?

Puoi invertire i round, ma tienine conto quando commenti i tempi.

### Come verificare un branch

```sh
git clone --single-branch --branch caccia-rimborsi <url> /tmp/verifica-rimborsi
python3 lab02/docente/verifica_regole.py /tmp/verifica-rimborsi rimborsi
```

## Debrief

Parti dal tabellone, poi:

1. **Il prompt ingenuo.** In quanti casi ha trovato il bug vero? Cosa ha segnalato al suo posto? Leggete ad alta voce una risposta: sembra convincente?
2. **Le fonti.** Quali documenti avete usato? Qualcuno si è fidato del listino, delle CGV o della brochure senza leggere i verbali? Qualcuno ha usato l'archivio 2025?
3. **Il prompt che ha funzionato.** Cosa aveva in più del primo? Di solito: chiedere a Claude di **ricostruire prima le regole in vigore** dai documenti (indicando che i verbali prevalgono), poi di confrontarle con il codice regola per regola.
4. **Fiducia.** Quanti falsi positivi con Claude e quanti senza? Chi ha dichiarato un bug solo perché lo diceva Claude?
5. **Il tempo.** Dove Claude ha fatto risparmiare tempo (leggere 7 documenti, scrivere i casi di prova) e dove no?
6. **Prevenzione.** Cosa avrebbe evitato il problema? Un documento di regole consolidate e aggiornato, citato nel `CLAUDE.md`, e test che traducono ogni regola.

### Giro bonus (5 min)

Su un branch `caccia-*` non ancora corretto, copia `docente/regole-consolidate.md` nella cartella del progetto (è un clone usa e getta) e chiedi davanti alla classe:

```text
@festival/<modulo>.py @regole-consolidate.md il codice rispetta tutte le regole? Per ogni regola dimmi se è rispettata e, se no, in quale riga.
```

Cronometra. È lo stesso modello del prompt ingenuo: è cambiato solo il contesto.

## Varianti

- **Più gruppi:** con 6 gruppi fai due tornei paralleli da 3, ognuno con il proprio repository.
- **Più difficile:** due bug per modulo, uno da ★ e uno da ★★★ (vedi `docente/idee-di-sabotaggio.md`).
- **Più veloce:** prepara tu i tre branch `caccia-*` con i sabotaggi del piano B e salta la fase 1. Si perde però la parte in cui i gruppi scoprono da soli quanto è difficile ricostruire le regole.
