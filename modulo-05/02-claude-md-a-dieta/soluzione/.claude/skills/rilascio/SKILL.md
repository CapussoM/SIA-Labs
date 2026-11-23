---
name: rilascio
description: Procedura di rilascio del monorepo negozio, dal controllo dei test al monitoraggio dopo il deploy. Usala quando l'utente chiede di rilasciare, pubblicare una versione o creare un tag.
disable-model-invocation: true
---

# Rilascio di una nuova versione

Argomento opzionale: il tipo di incremento semver (`patch`, `minor`, `major`). Se manca, chiedilo.

## Preparazione

1. Verifica di essere su `main` e aggiornato: `git switch main && git pull`
2. Esegui `npm test`: se un test fallisce, fermati e segnalalo
3. Aggiorna `version` in `package.json` secondo semver
4. Aggiorna `docs/CHANGELOG.md` con le modifiche dall'ultimo tag (`git log $(git describe --tags --abbrev=0)..HEAD --oneline`)

## Pubblicazione

5. Commit `release: vX.Y.Z` e tag `vX.Y.Z`
6. **Chiedi conferma all'utente** prima del push di commit e tag
7. Ricorda all'utente di: pubblicare la release su GitHub con il changelog, avvisare #negozio-rilasci

## Dopo il rilascio

8. Ricorda di controllare i log di produzione per 30 minuti
9. In caso di errori nuovi, rollback: tag dalla versione precedente e nuovo deploy, aggiornamento della pagina di stato, nota nel post-mortem
