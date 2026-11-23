# Un subagent per tenere pulito il contesto

Un subagent lavora in un contesto separato: legge quello che serve e restituisce solo un riassunto. Nella radice di SIA Labs trovi un esempio: `.claude/agents/test-writer.md`.

Lavora su una copia: `cp -R music-analytics-api music-lab-agent`. Start Claude Code with `claude` in `music-lab-agent/`.

1. `/context` e annota il totale.
2. `usa un subagent per leggere tutti i file .py e restituirmi solo una tabella file → responsabilità`
3. `/context`: confronta con l'esercizio 08_Contesto/context_crescita.md, dove i file venivano letti nella conversazione principale.
4. `/agents` e crea un subagent di progetto `revisore` che fa code review in sola lettura (strumenti: Read, Grep, Glob).
5. `chiedi al revisore di controllare routes.py`

When done, type `/exit` to exit Claude Code.

**Cosa osservare:** il lavoro del subagent consuma token, ma nel suo contesto: alla conversazione principale arriva solo il riassunto.
