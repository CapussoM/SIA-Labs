# Le modalità di permesso

Impara a riconoscere e cambiare il livello di autonomia di Claude. Lavora direttamente in `music-analytics-api/`: alla fine annullerai tutto con git.

Avvia Claude Code con `claude` in `music-analytics-api/`.

1. Guarda sotto il prompt quale modalità è attiva. Premi **Shift+Tab** più volte e annota l'ordine delle modalità.
2. Fermati su **Manual** (default) e chiedi: `aggiungi una docstring a get_albums in routes.py`. Leggi il diff proposto e **rifiutalo**.
3. Passa ad **Accept edits** e ripeti la stessa richiesta. Cosa cambia?
4. Chiedi: `esegui python3 -m py_compile routes.py`. Claude chiede il permesso anche in Accept edits?
5. In VS Code o nell'app desktop trova il selettore di modalità equivalente.

Quando hai finito, digita `/exit` per uscire da Claude Code.

**Cosa osservare:** Manual chiede prima di ogni modifica e comando; Accept edits applica le modifiche ai file ma chiede ancora per i comandi di shell; Plan non modifica nulla; Auto fa controllare le azioni da un secondo modello.

**Per ripartire puliti:** da `music-analytics-api/` esegui `git restore . && git clean -fd .` per annullare le modifiche e cancellare i file nuovi (solo in questa cartella).
