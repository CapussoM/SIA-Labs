---
name: errori-log
description: Riassume gli errori in logs/app.log raggruppati per tipo. Usala quando l'utente chiede degli errori nel log dell'applicazione o di cosa non va in produzione.
allowed-tools: Bash(grep:*) Bash(sed:*) Bash(sort:*) Bash(uniq:*)
---

# Errori nel log dell'applicazione

Errori raggruppati per messaggio (i numeri sono sostituiti da N), con il numero di occorrenze:

!`grep ' ERROR ' logs/app.log | sed -E 's/^.*ERROR +[a-z]+ //; s/[0-9]+/N/g' | sort | uniq -c | sort -rn`

Primo e ultimo errore registrati:

!`grep ' ERROR ' logs/app.log | sed -n '1p;$p'`

Con questi dati:

1. Elenca i tipi di errore dal più frequente, con il numero di occorrenze
2. Per ogni tipo, ipotizza la causa più probabile guardando il codice in `packages/`
3. Non leggere `logs/app.log` per intero: se serve un dettaglio, usa `grep` su quella riga
