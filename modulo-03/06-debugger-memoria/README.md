# Lab 6 · Un debugger con la memoria

**Obiettivo:** creare un subagent `debugger` con memoria di progetto, usarlo due volte e leggere cosa ha annotato.

## Passi

1. Copia il subagent:
   ```bash
   cp [SIA Labs]/modulo-03/06-debugger-memoria/soluzione/debugger.md .claude/agents/
   ```
2. Primo uso, sul test che fallisce di proposito:
   ```text
   usa il debugger: perché fallisce npm test?
   ```
3. Secondo uso, su un errore diverso (per esempio chiedi a Claude di introdurre un errore di import in `src/formatta.js`):
   ```text
   usa il debugger: perché fallisce npm test adesso?
   ```
4. Leggi la memoria:
   ```bash
   cat .claude/agent-memory/debugger/MEMORY.md
   ```

## Cosa osservare

La seconda volta il debugger parte da ciò che ha imparato la prima: percorsi, comando dei test, convenzioni.

## Discussione

- Cosa vorreste che il vostro debugger ricordasse del vostro progetto reale?
- Cosa non dovrebbe mai finire in una memoria condivisa via git (segreti, dati personali)?

La causa del test che fallisce: in `applicaSconto` lo sconto va diviso per 100.
