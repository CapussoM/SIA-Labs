# Lab 10 · "Hai finito davvero?"

**Obiettivo:** un hook Stop di tipo `prompt`: un modello controlla se tutti i compiti richiesti sono completi prima di lasciar chiudere il turno.

## Passi

1. Metti il contenuto di `soluzione/settings.local.json` in `.claude/settings.local.json`
   (è un esperimento personale: non va nel file condiviso con il team).
2. Prova con una richiesta in più parti:
   ```text
   crea somma, sottrazione e moltiplicazione in src/matematica.js, ognuna con il suo test, ed esegui i test
   ```
3. **Alla fine togli l'hook.**

## Cosa osservare

Se manca qualcosa, Claude riprende a lavorare e usa il motivo come istruzione successiva.

## Da sapere

- Stop non ha matcher e scatta ogni volta che Claude finisce di rispondere: aggiunge una chiamata al modello per turno.
- Claude Code scavalca un hook Stop dopo otto blocchi consecutivi senza chiamate di strumenti in mezzo.
- Negli hook Stop di tipo `command`, per evitare cicli si legge `stop_hook_active` dall'input e si esce subito se vale `true`.
