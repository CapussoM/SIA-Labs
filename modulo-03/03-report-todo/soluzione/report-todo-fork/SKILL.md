---
name: report-todo
description: Raccoglie i TODO del progetto e scrive un report ordinato per priorità. Usala quando l'utente chiede cosa resta da fare o un elenco dei TODO.
context: fork
agent: Explore
---

## TODO trovati

!`grep -rn "TODO" --exclude-dir=.git --exclude-dir=node_modules --exclude-dir=.claude . | head -40`

## Compito

1. Raggruppa i TODO per file.
2. Per ciascuno stima l'impatto (alto, medio, basso) leggendo il codice intorno.
3. Leggi il modello in ${CLAUDE_SKILL_DIR}/modello.md e restituisci il report in quel formato.
