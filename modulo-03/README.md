# Modulo 3 · Laboratori · Estendere Claude Code: skill, subagent, hook e plugin

Materiali per i laboratori del corso. Ogni cartella contiene un `README.md` con consegna,
passi e cosa osservare, e dove serve una cartella `soluzione/` con i file finiti.

## Prerequisiti

- Claude Code aggiornato (`claude update`, poi `claude --version`)
- git, jq, Node.js 18 o successivo (per il progetto di prova e per Prettier nel Lab 9)
- Facoltativi: Python 3 (Extra B), GitHub CLI `gh` autenticata (Extra F)

## Il progetto di prova

`progetto-di-prova/` è un piccolo progetto Node.js senza dipendenze, pensato per i laboratori:
ha un bug, alcuni TODO, test con `node --test` e un `.env.example`.

```bash
cp -r progetto-di-prova ~/corso-estensioni
cd ~/corso-estensioni
git init -b main && git add . && git commit -m "Stato iniziale"
git switch -c corso-estensioni
cp .env.example .env      # serve al Lab 8
npm test                  # un test fallisce di proposito: serve al Lab 6
```

## Indice

| Cartella | Laboratorio | Blocco |
| --- | --- | --- |
| `00-preparazione` | Preparazione dell'ambiente | 00 |
| `01-prima-skill` | La tua prima skill | 01 Skill |
| `02-messaggio-commit` | Skill con argomenti e contesto dinamico | 01 Skill |
| `03-report-todo` | File di supporto ed esecuzione in fork | 01 Skill |
| `04-revisore` | Un revisore che non può toccare il codice | 02 Subagent |
| `05-ricerca-parallela` | Tre ricerche in parallelo | 02 Subagent |
| `06-debugger-memoria` | Un debugger con la memoria | 02 Subagent |
| `07-notifica` | Una notifica quando Claude ti aspetta | 03 Hook |
| `08-proteggi-file` | Proteggi i file sensibili | 03 Hook |
| `09-formatter` | Formattazione automatica | 03 Hook |
| `10-stop-prompt` | "Hai finito davvero?" | 03 Hook |
| `11-installa-plugin` | Installa un plugin ufficiale | 04 Plugin |
| `12-crea-plugin` | Trasforma i laboratori in un plugin | 04 Plugin |
| `13-marketplace` | Il tuo marketplace locale | 04 Plugin |
| `progetto-finale` | Kit qualità del team | 05 |
| `quiz` | Domande e risposte dei tre quiz | — |
| `extra/A`–`extra/F` | Laboratori extra se avanza tempo | dopo ogni blocco |

## Note per il docente

- I laboratori si appoggiano l'uno all'altro: conviene usare sempre lo stesso progetto di prova.
- Le soluzioni sono un riferimento, non l'unica risposta giusta: confrontale con quelle scritte in aula.
- Contenuti verificati sulla documentazione ufficiale (code.claude.com/docs) a novembre 2026.
  Claude Code cambia spesso: ricontrolla i comandi prima di ogni edizione.
