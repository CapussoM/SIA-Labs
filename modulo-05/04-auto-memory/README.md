# Lab 4 · Cosa ricorda Claude di te

**Obiettivo:** capire la differenza tra **auto memory** (personale, scritta da Claude) e **CLAUDE.md** (del team, nel repository).

## Passi

1. In una sessione chiedi due cose diverse:

   ```
   ricorda che preferisco test piccoli, uno per comportamento
   aggiungi a CLAUDE.md che i log stanno in logs/app.log
   ```

2. Controlla dove sono finite:
   - `/memory` → apri la cartella dell'auto memory: c'è `MEMORY.md` più eventuali file per argomento
   - `git diff CLAUDE.md` → la seconda richiesta ha modificato il file del repository
3. Chiudi, apri una sessione nuova e chiedi: `scrivi i test per speseSpedizione`. I test sono piccoli e separati?

## Dove sta l'auto memory

```
~/.claude/projects/<progetto>/memory/
├── MEMORY.md        # indice: si caricano le prime 200 righe o 25 KB
└── *.md             # note per argomento, lette quando servono
```

Sono normali file markdown: si possono leggere, correggere o cancellare.

## Accendere e spegnere

- Toggle in `/memory`
- Impostazione `"autoMemoryEnabled": false`
- Variabile `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`

## Discussione

Cosa è giusto che finisca nella memoria personale e cosa nel file del team? Preferenze personali → auto memory o `~/.claude/CLAUDE.md`. Fatti sul progetto utili a tutti → `CLAUDE.md` committato.
