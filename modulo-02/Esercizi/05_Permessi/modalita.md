# Le modalità di permesso

Impara a riconoscere e cambiare il livello di autonomia di Claude. Lavora su una copia: `cp -R music-analytics-api music-lab-permessi`.

Start Claude Code with `claude` in `music-lab-permessi/`.

1. Guarda sotto il prompt quale modalità è attiva. Premi **Shift+Tab** più volte e annota l'ordine delle modalità.
2. Fermati su **Manual** (default) e chiedi: `aggiungi una docstring a get_albums in routes.py`. Leggi il diff proposto e **rifiutalo**.
3. Passa ad **Accept edits** e ripeti la stessa richiesta. Cosa cambia?
4. Chiedi: `esegui python3 -m py_compile routes.py`. Claude chiede il permesso anche in Accept edits?
5. In VS Code o nell'app desktop trova il selettore di modalità equivalente.

When done, type `/exit` to exit Claude Code.

**Cosa osservare:** Manual chiede prima di ogni modifica e comando; Accept edits applica le modifiche ai file ma chiede ancora per i comandi di shell; Plan non modifica nulla; Auto fa controllare le azioni da un secondo modello.
