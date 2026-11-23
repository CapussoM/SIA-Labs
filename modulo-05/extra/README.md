# Laboratori extra

Quattro esercizi indipendenti, in qualsiasi ordine. Utili anche come compiti a casa.

## A · Leggi il tuo rapporto /insights

1. In Claude Code: `/insights`
2. Apri il rapporto: `open ~/.claude/usage-data/report.html` (su Linux `xdg-open`)
3. Trova un'abitudine costosa: sessioni molto lunghe, richieste ripetute, compiti che potrebbero essere skill
4. Trasforma il consiglio più utile in una riga di `~/.claude/CLAUDE.md`

Funziona meglio con qualche settimana di sessioni alle spalle: chi ha appena iniziato può farlo in coppia.

## B · Un solo file per più agenti

Il repository usa già `AGENTS.md` per altri strumenti. Claude Code legge `CLAUDE.md`, non `AGENTS.md`: serve un import.

```bash
cd ~/corso-contesto
printf '# Istruzioni per gli agenti\n\n- Test: npm test\n- Indentazione a 2 spazi\n' > AGENTS.md
```

In `CLAUDE.md`, in cima:

```markdown
@AGENTS.md

## Solo per Claude Code
- Usa il plan mode per modifiche in packages/api/src
```

Verifica con `/memory` che `AGENTS.md` compaia tra i file caricati. Un link simbolico `CLAUDE.md → AGENTS.md` funziona, ma non permette aggiunte specifiche per Claude.

## C · Vedi la cache con i tuoi occhi

```bash
cd ~/corso-contesto
claude -p "riassumi il README" --output-format json > uno.json
claude -p "riassumi il README" --output-format json > due.json
jq '.usage | {cache_creation_input_tokens, cache_read_input_tokens, input_tokens}' uno.json due.json
```

La seconda chiamata dovrebbe leggere dalla cache (`cache_read_input_tokens`) ciò che la prima ha creato (`cache_creation_input_tokens`).

Varianti:
- ripeti la seconda chiamata con `--model haiku`: la cache dell'altro modello non serve;
- aspetta più di cinque minuti tra le due chiamate: in modalità `-p` la cache dura cinque minuti salvo diversa impostazione (`promptCacheTtl`).

## D · Fai controllare le istruzioni a Claude

Su una copia **originale** del progetto (con il CLAUDE.md gonfio):

```
/doctor prompt-audit
```

Confronta i suggerimenti con `../02-claude-md-a-dieta/scheda.md`: cosa ha trovato Claude che tu non avevi visto, e viceversa?

Se il sottocomando non è disponibile nella tua versione, usa un prompt:

```
rivedi CLAUDE.md e le regole in .claude/rules e segnala contraddizioni,
istruzioni vaghe e contenuti da spostare altrove
```
