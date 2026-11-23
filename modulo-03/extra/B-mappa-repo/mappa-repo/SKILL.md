---
name: mappa-repo
description: Genera una mappa HTML delle righe di codice per cartella del progetto. Usala quando l'utente chiede quanto è grande il progetto o dove si concentra il codice.
allowed-tools: Bash(python3 *)
---

1. Esegui lo script dalla radice del progetto:

   `python3 ${CLAUDE_SKILL_DIR}/scripts/mappa.py`

2. Lo script scrive `mappa-repo.html` e stampa un riepilogo.
3. Commenta il riepilogo in tre righe: dove si concentra il codice e cosa salta all'occhio.
4. Ricorda all'utente di aprire `mappa-repo.html` nel browser.
