# Un subagent per tenere pulito il contesto

Un subagent lavora in un contesto separato: legge quello che serve e restituisce solo un riassunto. Nella radice di SIA Labs trovi un esempio: `.claude/agents/test-writer.md`.

Lavora direttamente in `music-analytics-api/`: alla fine annullerai tutto con git. Avvia Claude Code con `claude` in `music-analytics-api/`.

1. `/context` e annota il totale.
2. `usa un subagent per leggere tutti i file .py e restituirmi solo una tabella file → responsabilità`
3. `/context`: confronta con l'esercizio 08_Contesto/context_crescita.md, dove i file venivano letti nella conversazione principale.
4. `/agents` e crea un subagent di progetto `revisore` che fa code review in sola lettura (strumenti: Read, Grep, Glob).
5. `chiedi al revisore di controllare routes.py`

Quando hai finito, digita `/exit` per uscire da Claude Code.

**Cosa osservare:** il lavoro del subagent consuma token, ma nel suo contesto: alla conversazione principale arriva solo il riassunto.

**Per ripartire puliti:** da `music-analytics-api/` esegui `git restore . && git clean -fd .` per annullare le modifiche e cancellare i file nuovi (solo in questa cartella).
