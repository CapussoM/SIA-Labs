# Un hook: una regola che vale sempre

Una regola scritta in CLAUDE.md è una richiesta; un hook è un'applicazione garantita, e non costa contesto se non restituisce output. Lavora direttamente in `music-analytics-api/`: alla fine annullerai tutto con git.

Avvia Claude Code con `claude` in `music-analytics-api/`.

1. `/hooks` e guarda gli eventi disponibili (PreToolUse, PostToolUse, SessionStart...).
2. Chiedi a Claude: `configura in .claude/settings.json un hook PostToolUse che dopo ogni modifica a un file .py esegue python3 -m py_compile su quel file. Mostrami la configurazione prima di salvarla.`
3. Riavvia la sessione e chiedi una modifica che introduce un errore di sintassi in models.py: l'hook deve segnalarlo.
4. Discuti: come useresti un hook PreToolUse per bloccare le modifiche a `.env`?

Quando hai finito, digita `/exit` per uscire da Claude Code.

**Cosa osservare:** l'hook scatta senza che Claude lo decida. Controlla sempre il comando di un hook prima di attivarlo: viene eseguito sul tuo computer.

**Per ripartire puliti:** da `music-analytics-api/` esegui `git restore . && git clean -fd .` per annullare le modifiche e cancellare i file nuovi (solo in questa cartella).
