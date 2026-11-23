# Lab 8 · Un hook che riduce l'output dei test

**Obiettivo:** quando Claude esegue `npm test`, fargli vedere solo i test falliti e il riepilogo invece di tutto l'output.

L'hook `PreToolUse` intercetta il comando prima che parta e lo riscrive con `updatedInput`. L'idea viene dall'esempio `filter-test-output.sh` della guida "Manage costs effectively".

## Installazione nel progetto

```bash
cp -r "[SIA Labs]/modulo-05/08-hook-filtra-test/.claude" ~/corso-contesto/
chmod +x ~/corso-contesto/.claude/hooks/filtra-test.sh
```

Se hai già un `.claude/settings.json` (per esempio dal Lab 2), unisci a mano il blocco `PreToolUse` invece di sovrascriverlo.

Richiede `jq`.

## Prova

1. **Prima**, senza hook: in una sessione chiedi `esegui npm test`, poi `/context`. Annota la voce dei messaggi.
2. Installa l'hook, apri una sessione **nuova** e ripeti.
3. Confronta: l'output passa da circa 210 righe a circa 16 (il test fallito con il dettaglio dell'errore, più il riepilogo).

Puoi provare l'hook anche a mano:

```bash
cd ~/corso-contesto
echo '{"tool_name":"Bash","tool_input":{"command":"npm test"}}' | .claude/hooks/filtra-test.sh
```

## Come funziona

- Il comando viene eseguito **una sola volta**, l'output finisce in una variabile della shell
- `grep -A12 '^not ok'` tiene ogni test fallito con le 12 righe di dettaglio che seguono
- `grep '^# (tests|pass|fail) '` tiene il riepilogo
- `permissionDecision: "allow"` approva il comando riscritto senza chiedere: va bene per `npm test`, non usarlo per comandi che modificano qualcosa
- Per qualsiasi altro comando l'hook non stampa nulla ed esce con 0: il comando parte invariato

## Attenzione

Il comando filtrato termina sempre con il codice di uscita dell'ultimo `grep`, non dei test. Claude capisce l'esito dalle righe `# fail`; se ti serve il codice di uscita reale, aggiungi `exit` con il valore salvato.

Il filtro funziona perché `package.json` usa `--test-reporter=tap`: con un altro reporter i pattern vanno adattati.
