# Lab 1 · Un server locale con un confine preciso

**Obiettivo:** collegare il server filesystem di riferimento, limitato alla cartella `docs/` del progetto di prova, e fargli scrivere un file.

## Passi

Dalla cartella del progetto di prova:

```bash
mkdir -p docs
claude mcp add --transport stdio docs -- npx -y @modelcontextprotocol/server-filesystem "$PWD/docs"
claude mcp list
claude
```

In Claude Code:

```text
/mcp
con il server docs crea docs/glossario.md con i termini del negozio
con il server docs leggi src/carrello.js
```

## Cosa osservare

- La richiesta di permesso nomina lo strumento `mcp__docs__...`.
- Il server rifiuta di leggere fuori da `docs/`: il confine vale per il server, non per Claude, che può comunque usare il proprio strumento Read.

## Da sapere

- `"$PWD/docs"` viene espanso dalla shell al momento dell'aggiunta: in configurazione resta un percorso assoluto.
- Ambito predefinito: `local` (solo tu, solo questo progetto), salvato in `~/.claude.json`.
- Per toglierlo: `claude mcp remove docs`.
