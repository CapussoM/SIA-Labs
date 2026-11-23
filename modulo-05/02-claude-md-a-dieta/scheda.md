# Scheda delle decisioni · CLAUDE.md del monorepo negozio

Per ogni sezione del CLAUDE.md originale (219 righe), la decisione attesa e il motivo. Le decisioni non sono l'unica risposta possibile: conta la ragione.

| # | Sezione | Decisione | Dove va | Perché |
|---|---|---|---|---|
| 1 | Commento HTML iniziale | Cancella | | Nota per l'istruttore; i commenti HTML a blocco vengono comunque rimossi prima del caricamento |
| 2 | Panoramica | Riduci a una riga | CLAUDE.md | "Codice di qualità" e "formatta correttamente" sono vaghe: Claude non può verificarle |
| 3 | Comandi | Tieni, correggi | CLAUDE.md | `yarn install` è **obsoleto**: il progetto usa npm e non ha dipendenze |
| 4 | Struttura del repository | Cancella | | Claude la ricava da solo con `ls` e `find`; diventa falsa al primo file nuovo |
| 5 | Stile del codice | Tieni, correggi | CLAUDE.md | **Contraddizione**: 2 spazi e poi 4 spazi per l'API. Il codice usa 2 spazi ovunque: vale quello |
| 6 | Convenzioni dell'API | Sposta | `.claude/rules/api.md` con `paths: packages/api/**` | Servono solo quando si tocca l'API |
| 7 | Convenzioni del web | Sposta | `packages/web/CLAUDE.md` (o regola con paths) | Servono solo quando si tocca il web |
| 8 | Procedura di rilascio | Sposta | Skill `rilascio` | 14 passi usati raramente: la skill si carica solo quando serve |
| 9 | Migrazione del database | Sposta | Skill `migrazione-db` | Come sopra |
| 10 | Sicurezza: `.env` | Sposta | Hook `PreToolUse` | Un'istruzione è un consiglio; un hook la rende una garanzia |
| 11 | Sicurezza: `push --force` | Sposta | Hook `PreToolUse` (o regola `deny` nei permessi) | Come sopra |
| 12 | Dipendenze | Cancella, tieni Node 20 | CLAUDE.md | Si ricavano da `package.json`; "nessuna dipendenza senza parlarne col team" è utile e va tenuta |
| 13 | Storia del progetto (2023–2025) | Cancella | | Non aiuta a lavorare; la storia è in git. Contiene anche righe ripetute |
| 14 | Note personali di Marco | Sposta | `CLAUDE.local.md` | Personali e da non committare; "risposte brevi" sta meglio in `~/.claude/CLAUDE.md` |
| 15 | Glossario | Riduci | CLAUDE.md | Utile la soglia di 50 euro (regola di dominio); il resto è ovvio |
| 16 | Esempi di codice | Cancella | | Il codice esistente è già l'esempio migliore; se servono, vanno nella regola API |
| 17 | Domande frequenti | Cancella | | Ripetono il resto del file o si ricavano dal codice |
| 18 | Storia del progetto (2026) | Cancella | | Come la 13 |

## Problemi da trovare

- [ ] Istruzioni vaghe (sezione 2)
- [ ] Comando obsoleto `yarn install` (sezione 3)
- [ ] Contraddizione sull'indentazione (sezione 5)
- [ ] Informazioni derivabili: struttura e dipendenze (sezioni 4 e 12)
- [ ] Contenuti che valgono solo per una parte del codice (sezioni 6 e 7)
- [ ] Procedure lunghe (sezioni 8 e 9)
- [ ] Divieti che devono essere garantiti (sezioni 10 e 11)
- [ ] Note personali (sezione 14)
- [ ] Contenuti duplicati o inutili (sezioni 13, 16, 17, 18)

## Risultato atteso

| | Prima | Dopo |
|---|---|---|
| Righe di CLAUDE.md | 219 | circa 40 |
| Caricato sempre all'avvio | tutto | solo CLAUDE.md di progetto |
| Caricato su richiesta | niente | regola API, CLAUDE.md del web, due skill |
| Garantito da un hook | niente | `.env` e `push --force` |
