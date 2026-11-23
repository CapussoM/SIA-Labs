# Lab 5 · Tre ricerche in parallelo

**Obiettivo:** far esplorare il progetto da tre subagent Explore contemporaneamente e confrontare il contesto consumato.

## Passi

1. Parti da una sessione pulita e misura:
   ```text
   /clear
   /context
   ```
2. Lancia le tre ricerche:
   ```text
   usa tre subagent Explore in parallelo: uno studia come si gestiscono gli errori, uno la configurazione, uno i test. Poi riassumi in una tabella
   ```
3. Mentre lavorano, continua tu:
   ```text
   intanto dimmi quali dipendenze usa il progetto
   ```
4. Misura di nuovo con `/context`.

## Cosa osservare

Tre esplorazioni complete, ma la conversazione principale riceve solo tre riassunti.
Nelle sessioni interattive i subagent lanciati da Claude partono in background, per questo il passo 3 funziona.

## Domanda di chiusura

Quanto contesto avremmo consumato facendo leggere a Claude tutti quei file direttamente?
Il progetto di prova è piccolo: su un repository vero la differenza è molto più evidente.
