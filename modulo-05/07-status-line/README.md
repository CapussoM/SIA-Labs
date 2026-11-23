# Lab 7 · Una status line con contesto e costo

**Obiettivo:** vedere sempre, sotto il prompt, modello, percentuale di contesto usata e costo della sessione.

Claude Code esegue lo script a ogni aggiornamento e gli passa un JSON su stdin; la prima riga stampata diventa la status line.

## Installazione

```bash
cp statusline.sh ~/.claude/statusline.sh
chmod +x ~/.claude/statusline.sh
```

Poi aggiungi a `~/.claude/settings.json` il blocco di `settings-esempio.json` (unendolo alle impostazioni che hai già).

Richiede `jq` (`brew install jq` su macOS).

## Provalo senza Claude Code

```bash
./statusline.sh < esempio-input.json
# Sonnet 5.5 · ctx 67% · $0.42

./statusline-colori.sh < esempio-input.json
# corso-contesto · Sonnet 5.5 · ctx 67% · $0.42   (67% in giallo)
```

## Campi utili del JSON

| Campo | Contenuto |
|---|---|
| `.model.display_name` | Nome del modello |
| `.context_window.used_percentage` | Percentuale di contesto usata |
| `.context_window.context_window_size` | Dimensione della finestra |
| `.cost.total_cost_usd` | Costo della sessione in dollari (stima sui prezzi API) |
| `.workspace.current_dir` | Cartella corrente |

L'elenco completo è nella pagina "Customize your status line" della documentazione. In alternativa, `/statusline` chiede a Claude di generarne una.
