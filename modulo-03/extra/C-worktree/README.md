# Extra C · Un subagent che sperimenta in un worktree

Da fare dopo il blocco 02 (subagent).

**Obiettivo:** con `isolation: worktree` il subagent lavora su una copia separata del repository e il tuo albero di lavoro resta intatto.

## Passi

1. Copia `soluzione/sperimentatore.md` in `.claude/agents/`.
2. Lancia un refactoring rischioso:
   ```text
   usa sperimentatore per rinominare la funzione subtotale in calcolaSubtotale in tutto il progetto
   ```
3. Controlla:
   ```bash
   git status
   git worktree list
   ```

## Cosa osservare

`git status` non mostra nulla di nuovo, ma `git worktree list` mostra dove ha lavorato il subagent.
Se il subagent non modifica nulla, il worktree viene ripulito da solo.

## Discussione

Quando conviene combinare `isolation: worktree` con `background: true`, per esempio per provare due approcci in parallelo?
