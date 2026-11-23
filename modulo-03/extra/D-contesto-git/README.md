# Extra D · Contesto git a ogni prompt

Da fare dopo il blocco 03 (hook).

**Obiettivo:** un hook UserPromptSubmit che aggiunge al contesto il branch corrente e gli ultimi commit, prima che Claude legga la richiesta.

## Passi

1. Copia lo script e rendilo eseguibile:
   ```bash
   cp [SIA Labs]/modulo-03/extra/D-contesto-git/soluzione/contesto-git.sh .claude/hooks/
   chmod +x .claude/hooks/contesto-git.sh
   ```
2. Aggiungi la chiave `UserPromptSubmit` di `soluzione/settings.local.json` dentro l'oggetto `hooks` di `.claude/settings.local.json`.
3. Prova:
   ```text
   su che branch sono e cosa ho fatto per ultimo?
   ```

## Cosa osservare

Claude risponde senza lanciare git: l'informazione era già nel contesto.

## Da sapere

- Per UserPromptSubmit il testo stampato su stdout con exit 0 viene aggiunto al contesto.
- Non ha matcher e scatta a ogni prompt: lo script deve essere veloce e l'output corto.
- Variante: produrre con jq un JSON con `additionalContext` dentro `hookSpecificOutput`.
- Domanda: quando è meglio di una riga in CLAUDE.md? Quando l'informazione cambia di continuo.
