# Modulo 5 · Contesto, memoria e costi

Materiali dei laboratori del modulo 5. Ogni cartella corrisponde a un laboratorio della presentazione.

## Prima di iniziare

```bash
cp -r "[SIA Labs]/modulo-05/progetto-di-prova" ~/corso-contesto
cd ~/corso-contesto
git init -b main && git add . && git commit -m "Stato iniziale"
npm test          # 29 test, 1 fallisce di proposito
wc -l CLAUDE.md logs/app.log
```

Requisiti: Node.js 20 o successivo, `jq` (per i lab 7 e 8), Claude Code aggiornato.

Lavora sempre nella copia `~/corso-contesto`, mai nella cartella originale: così puoi ripartire da zero con un nuovo `cp -r`.

## Laboratori

| Cartella | Laboratorio | Cosa porti a casa |
|---|---|---|
| `01-radiografia-contesto` | Lab 1 · Radiografia del contesto | I numeri di riferimento "prima" |
| `02-claude-md-a-dieta` | Lab 2 · Il CLAUDE.md a dieta | Scheda delle decisioni e soluzione completa |
| `03-regole-con-paths` | Lab 3 · Regole che si accendono da sole | Una regola con `paths` e un CLAUDE.md annidato |
| `04-auto-memory` | Lab 4 · Cosa ricorda Claude di te | Dove finisce la memoria automatica |
| `05-compattazione` | Lab 5 · Cosa si perde in una compattazione | Una sezione "Compact instructions" |
| `06-modelli-effort` | Lab 6 · Stesso compito, tre configurazioni | Tabella di confronto |
| `07-status-line` | Lab 7 · Status line con contesto e costo | Due script pronti |
| `08-hook-filtra-test` | Lab 8 · Hook che riduce l'output dei test | Hook PreToolUse con `updatedInput` |
| `09-tre-modi-log` | Lab 9 · Tre modi di analizzare un log | Skill con iniezione di comandi |
| `progetto-finale` | Mettete a dieta un repository | Modello di resoconto e soluzione |
| `extra` | Laboratori A–D se avanza tempo | |

`quiz-risposte.md` contiene le risposte dei due quiz.

## Il progetto di prova

`progetto-di-prova` è un piccolo monorepo senza dipendenze:

- `CLAUDE.md` di 219 righe, **volutamente sbagliato** (contraddizioni, procedure, note personali, storia del progetto…);
- `packages/api`: ordini e catalogo, con un bug voluto in `speseSpedizione` (soglia 500 invece di 50) e un TODO in `validaOrdine`;
- `packages/web`: formattazione dei prezzi;
- `logs/app.log`: 8.000 righe, 94 errori;
- `npm test` usa il reporter TAP di `node:test`.

## Una nota sui numeri

Comandi, limiti e prezzi citati nel modulo vengono dalla documentazione di Claude Code di novembre 2026 e possono cambiare. In caso di dubbio fa fede https://code.claude.com/docs e `/help`.
