# Lab 2 · GitHub per tutto il team, senza token nel repository

**Obiettivo:** un `.mcp.json` di progetto che collega il server remoto di GitHub leggendo il token da una variabile d'ambiente.

## Passi

1. Crea un token *fine-grained* su GitHub con permessi di sola lettura sui repository del corso.
2. Copia `soluzione/.mcp.json` nella radice del progetto di prova.
3. Nella tua shell (non nel file):
   ```bash
   export GITHUB_PAT=[token]
   claude
   ```
4. Approva il server di progetto quando Claude Code lo chiede, poi:
   ```text
   /mcp
   quali sono le ultime 5 issue aperte di [org/repo]?
   ```
5. Il file si può committare:
   ```bash
   git add .mcp.json && git diff --cached
   ```

## Cosa osservare

- Al primo avvio Claude Code chiede di approvare il server dichiarato in `.mcp.json`.
- Nel file committato non c'è nessun segreto.

## Domanda

Cosa succede se un collega apre il progetto senza aver impostato `GITHUB_PAT`?
(Il valore resta letterale, compare un avviso e il server non si autentica.)

Per azzerare le scelte di approvazione: `claude mcp reset-project-choices`.
