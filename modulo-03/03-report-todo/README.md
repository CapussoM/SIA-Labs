# Lab 3 · File di supporto ed esecuzione in fork

**Obiettivo:** costruire `/report-todo` con un modello di report in un file a parte, poi eseguirla in un subagent Explore e confrontare il contesto consumato.

## Passi

1. Fatti scrivere la skill da Claude (è parte dell'esercizio rileggerla):
   ```text
   crea in .claude/skills/report-todo una SKILL.md e un modello.md: la skill raccoglie i TODO con !`grep -rn "TODO" . | head -40` e scrive un report nel formato di ${CLAUDE_SKILL_DIR}/modello.md
   ```
   Confronta il risultato con `soluzione/report-todo/`.
2. Provala e misura il contesto:
   ```text
   /report-todo
   /context
   ```
3. Aggiungi al frontmatter:
   ```yaml
   context: fork
   agent: Explore
   ```
   (oppure usa `soluzione/report-todo-fork/`).
4. Nuova sessione, stessa prova:
   ```text
   /clear
   /report-todo
   /context
   ```

## Cosa osservare

Con il fork la ricerca avviene in un contesto separato: in chat arriva solo il report e `/context` sale di meno.

## Perché `${CLAUDE_SKILL_DIR}`

Il subagent non vede la conversazione: gli serve un percorso esplicito al modello, indipendente dalla cartella in cui gira la sessione.
