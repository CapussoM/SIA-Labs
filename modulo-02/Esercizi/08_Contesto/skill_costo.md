# Misura quanto pesa una skill

Le skill caricano nome e descrizione in ogni richiesta, il contenuto completo solo quando le usi. Verificalo. Lavora direttamente in `music-analytics-api/`: alla fine annullerai tutto con git.

Avvia Claude Code con `claude` in `music-analytics-api/`.

1. `/context`: annota la voce delle skill.
2. `crea la skill .claude/skills/spiega/SKILL.md: dato un file, lo spiega in 5 righe a un nuovo collega. Scrivi una descrizione chiara nel frontmatter.`
3. `/exit`, poi riavvia `claude` e lancia `/context`: la descrizione ora compare.
4. Usala: `/spiega analytics.py`, poi `/context`: il contenuto completo è entrato nella conversazione.
5. Aggiungi `disable-model-invocation: true` al frontmatter della skill, riavvia e controlla di nuovo `/context`.

Quando hai finito, digita `/exit` per uscire da Claude Code.

**Cosa osservare:** con `disable-model-invocation: true` la skill non costa nulla finché non la invochi tu con `/spiega`, ma Claude non la userà più da solo.

**Per ripartire puliti:** da `music-analytics-api/` esegui `git restore . && git clean -fd .` per annullare le modifiche e cancellare i file nuovi (solo in questa cartella).
