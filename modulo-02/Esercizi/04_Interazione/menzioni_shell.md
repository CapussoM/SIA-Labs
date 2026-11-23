# Menzioni con @ e comandi con !

Indica a Claude file precisi e verifica con i tuoi occhi.

Start Claude Code with `claude`.

1. Digita `@` e scegli `routes.py` dal selettore. Chiedi: `quali endpoint restituiscono un errore 404 e quali no?`
2. Esegui un comando senza passare da Claude: `!ls -la`
3. Poi: `!python3 -c "from analytics import calculate_average_tracks as f; print(f([{'track_count': 10}, {'track_count': 12}]))"`
4. Chiedi: `spiegami l'output del comando appena eseguito`
5. Premi `?` per vedere tutte le scorciatoie.

When done, type `/exit` to exit Claude Code.

**Cosa osservare:** l'output dei comandi con `!` entra nella conversazione: Claude lo usa senza rilanciarlo.
