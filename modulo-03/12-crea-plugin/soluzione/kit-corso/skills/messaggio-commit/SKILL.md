---
name: messaggio-commit
description: Propone un messaggio di commit per le modifiche in stage
disable-model-invocation: true
argument-hint: "[feat|fix|docs]"
---

## Modifiche in stage

!`git diff --cached`

## Compito

Proponi un messaggio di commit di tipo $ARGUMENTS:

- oggetto sotto i 72 caratteri, nel formato `tipo: descrizione`
- corpo che spiega il perché della modifica, non il come
- se non ci sono modifiche in stage, dillo e suggerisci `git add`
