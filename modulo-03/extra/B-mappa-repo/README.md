# Extra B · Una skill che esegue uno script

Da fare dopo il blocco 01 (skill).

**Obiettivo:** una skill che lancia uno script Python incluso nella sua cartella e genera una pagina HTML con le righe di codice per cartella.

## Passi

1. Copia la skill:
   ```bash
   cp -r [SIA Labs]/modulo-03/extra/B-mappa-repo/mappa-repo .claude/skills/
   ```
2. Leggi cosa fa prima di lanciarla: `SKILL.md` e `scripts/mappa.py`.
3. Lanciala e apri il risultato:
   ```text
   /mappa-repo
   ```
   ```bash
   open mappa-repo.html      # Linux: xdg-open
   ```
4. Estendila a parole:
   ```text
   modifica lo script della skill perché mostri anche i 5 file più lunghi
   ```

## Cosa osservare

Lo script fa il lavoro pesante senza entrare nel contesto: Claude legge solo il riepilogo che stampa.
`allowed-tools: Bash(python3 *)` pre-approva l'esecuzione mentre la skill è attiva.

Requisito: Python 3 (solo libreria standard).
