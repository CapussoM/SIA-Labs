# Osserva e guida il loop agentico

Claude lavora in un ciclo: raccoglie contesto, agisce, verifica, e ripete finché ritiene il compito completo. Tu puoi interromperlo e cambiare direzione in qualsiasi momento. Lavora su una copia con git:

```sh
cp -R music-analytics-api music-lab-loop
cd music-lab-loop && git init && git add . && git commit -m "Baseline"
```

Start Claude Code with `claude` in `music-lab-loop/`.

1. Dai un compito con un criterio di successo verificabile:
   `gestisci la lista vuota in calculate_average_tracks restituendo 0; aggiungi un test e fai passare tutti i test`
2. Osserva senza intervenire: annota ogni lettura (Read), modifica (Edit) e comando (Bash). Quanti giri servono prima che i test passino?
3. Nuovo compito: `aggiungi a models.py un metodo artist_exists e usalo per far restituire 404 a /artists/<id>/albums`
4. A metà lavoro premi **Esc** e scrivi: `non modificare routes.py per ora: scrivi solo il metodo e il suo test`
5. Chiedi: `riassumi i passi che hai fatto e come hai verificato il risultato`
6. Controlla tu: `!git diff --stat`

When done, type `/exit` to exit Claude Code.

**Cosa osservare:** in ogni giro Claude usa l'output del passo precedente. Con un criterio di successo chiaro sa quando fermarsi; senza, si ferma quando «gli sembra» finito. Dopo Esc riparte dal punto in cui era, con la tua correzione.
