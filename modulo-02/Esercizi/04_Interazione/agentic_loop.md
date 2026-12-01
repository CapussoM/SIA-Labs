# Osserva e guida il loop agentico

Claude lavora in un ciclo: **raccoglie contesto → agisce → verifica → ripete**, finché ritiene il compito finito. In questo esercizio gli dai quattro compiti diversi e osservi come cambia il ciclo, e quando si ferma, a seconda di come è posto il compito.

Lavora direttamente in `music-analytics-api/`: alla fine annullerai tutto con git. Prima controlla di partire puliti: `git status` non deve mostrare modifiche.

Avvia Claude Code con `claude` in `music-analytics-api/`. Passa in **Accept edits** (Shift+Tab) per non approvare ogni singola modifica.

## Situazione A · Compito con un traguardo verificabile

1. `gestisci la lista vuota in calculate_average_tracks restituendo 0; aggiungi un test e fai passare tutti i test`
2. Osserva senza intervenire. Annota ogni lettura (Read), modifica (Edit) e comando (Bash). Quanti giri servono prima che i test passino?

## Situazione B · Compito senza traguardo

3. `migliora la gestione degli errori nelle route`
4. Quando si ferma, chiediti: come ha deciso che aveva finito? Ha eseguito qualcosa per verificare?

## Situazione C · Cambio di rotta a metà lavoro

5. `aggiungi a models.py un metodo artist_exists e usalo per far restituire 404 a /artists/<id>/albums`
6. A metà lavoro premi **Esc** e scrivi: `non modificare routes.py per ora: scrivi solo il metodo e il suo test`
7. Claude riparte dal punto in cui era o ricomincia da capo? Le modifiche già fatte a `routes.py` restano?

## Situazione D · Compito impossibile con i dati che ha

8. `fai restituire a /stats/albums la popolarità reale di ogni album presa da Spotify`
9. Claude ti avvisa che nel progetto non c'è nessun collegamento a Spotify e ti fa domande, o inventa un'integrazione?

## Chiusura

10. `riassumi i passi che hai fatto in ogni compito e come hai verificato il risultato`
11. Controlla tu: `!git diff --stat`

Quando hai finito, digita `/exit` per uscire da Claude Code.

**Cosa osservare:** in ogni giro Claude usa l'output del passo precedente. Con un traguardo chiaro (A) sa quando fermarsi, perché i test glielo dicono; senza (B) si ferma quando «gli sembra» finito. Dopo Esc (C) riparte con la tua correzione, ma non annulla da solo quello che aveva già fatto. Davanti a un compito impossibile (D) un buon agente si ferma e chiede.

**Per ripartire puliti:** da `music-analytics-api/` esegui `git restore . && git clean -fd .` per annullare le modifiche e cancellare i file nuovi (solo in questa cartella).
