# Lab 9 · Tre modi di analizzare un log

**Obiettivo:** trovare gli errori più frequenti in `logs/app.log` (8.000 righe, 94 errori) in tre modi diversi e misurare con `/context` quanto pesa ognuno sul contesto principale.

Ogni variante in una **sessione nuova**, e dopo ognuna `/context`.

## A · Lettura diretta

```
leggi logs/app.log e dimmi gli errori più frequenti
```

## B · Un subagent fa il lavoro sporco

```
usa un subagent Explore per riassumere gli errori in logs/app.log
```

## C · Una skill che inietta solo gli errori

```bash
cp -r "[SIA Labs]/modulo-05/09-tre-modi-log/.claude/skills" ~/corso-contesto/.claude/
```

Poi in una sessione nuova:

```
/errori-log
```

Le righe che iniziano con `` !` `` vengono eseguite **prima** che la skill arrivi a Claude: Claude riceve solo l'output di `grep`, tre righe invece di ottomila.

## Tabella

| Variante | Messaggi in /context | Risposta corretta? | Note |
|---|---|---|---|
| A · lettura diretta | | | |
| B · subagent | | | |
| C · skill | | | |

## La risposta attesa

| Occorrenze | Errore |
|---|---|
| 43 | spese spedizione errate per ordine N: attese N, calcolate N.N |
| 30 | connessione al database persa, riprovo |
| 21 | timeout del pagamento per ordine N |

Il primo errore punta dritto al bug in `speseSpedizione` (soglia 500 invece di 50).

## Discussione

Nella variante A Claude potrebbe scegliere da solo di usare `grep`: è un buon segno, e mostra che un prompt che dice **come** cercare fa risparmiare contesto. La variante B tiene pulito il contesto principale ma il subagent consuma comunque token nel suo. La C è la più leggera ed è ripetibile da tutto il team.
