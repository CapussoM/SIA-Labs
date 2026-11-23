# Lab 2 · Una skill di progetto con argomenti e contesto dinamico

**Obiettivo:** creare `/messaggio-commit`, che legge il diff in stage e propone un messaggio del tipo indicato.

## Passi

1. Nel progetto di prova:
   ```bash
   mkdir -p .claude/skills/messaggio-commit
   cp [SIA Labs]/modulo-03/02-messaggio-commit/soluzione/messaggio-commit/SKILL.md .claude/skills/messaggio-commit/
   ```
2. Modifica un file qualsiasi (per esempio aggiungi un commento in `src/formatta.js`) e mettilo in stage:
   ```bash
   git add src/formatta.js
   ```
3. In Claude Code:
   ```text
   /messaggio-commit fix
   ```
4. Poi chiedi la stessa cosa senza nominare la skill:
   ```text
   proponimi un messaggio di commit
   ```

## Cosa osservare

- Il diff viene inserito da `` !`git diff --cached` `` prima che Claude legga la skill.
- Al passo 4 Claude non usa la skill: con `disable-model-invocation: true` solo tu puoi lanciarla.

## Variante veloce

Usa due argomenti (`/messaggio-commit fix carrello`) e nel testo `$0` per il tipo e `$1` per l'ambito.
