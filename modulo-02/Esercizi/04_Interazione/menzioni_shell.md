# Menzioni con @ e comandi con !

Con `@` indichi a Claude **quali file guardare**; con `!` esegui **tu** un comando e il suo output entra nella conversazione. Qui li usi in quattro situazioni diverse.

Avvia Claude Code con `claude` in `music-analytics-api/`. In questo esercizio non si modifica nulla.

## Situazione A · Con e senza @

1. Senza menzione: `quali endpoint restituiscono un errore 404 e quali no?` Conta quanti file legge Claude per rispondere.
2. `/clear`, poi digita `@`, scegli `routes.py` dal selettore e fai la stessa domanda. Quanti file legge ora? La risposta cambia?

## Situazione B · @ su una cartella

3. `@tests/ cosa coprono questi test e cosa manca?`

## Situazione C · Un errore visto con i tuoi occhi

4. Esegui tu il comando, senza passare da Claude:
   `!python3 -c "from analytics import calculate_average_tracks as f; print(f([]))"`
5. Chiedi: `spiegami l'errore appena visto e dimmi in quale riga nasce`
6. Claude rilancia il comando o usa l'output che c'è già nella conversazione?

## Situazione D · Test rossi come punto di partenza

7. `!python3 -m unittest discover -s tests_goal`
8. Chiedi: `dei test che falliscono qui sopra, quale è il più facile da sistemare e perché? Non modificare nulla.`

## Situazione E · Le scorciatoie

9. Premi `?` per vedere tutte le scorciatoie. Trova quella per inserire un a capo nel prompt senza inviarlo.

Quando hai finito, digita `/exit` per uscire da Claude Code.

**Cosa osservare:** con `@` risparmi a Claude la ricerca (e a te il costo in contesto); con `!` gli dai un fatto già verificato. L'output dei comandi con `!` entra nella conversazione: Claude lo usa senza rilanciarlo.
