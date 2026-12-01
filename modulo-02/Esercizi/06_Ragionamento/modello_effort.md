# Modello, sforzo e ragionamento

Lo stesso problema, tre configurazioni diverse. (Vedi anche `02_Explore/think.md`.)

Avvia Claude Code con `claude` in `music-analytics-api/`.

1. `/model`: guarda quali modelli sono disponibili e quale è attivo.
2. Imposta uno sforzo basso con `/effort` e chiedi: `come aggiungeresti una cache a calculate_album_stats? rispondi in 3 righe`
3. Alza lo sforzo con `/effort` e chiedi: `pensa a fondo: proponi 3 approcci per aggiungere una cache a calculate_album_stats, confronta pro e contro e consigliane uno. Non scrivere codice.`
4. Cambia modello con `/model` e ripeti la domanda del punto 3.
5. Esci e riavvia già configurato: `claude --model sonnet --permission-mode plan`

Quando hai finito, digita `/exit` per uscire da Claude Code.

**Cosa osservare:** tempi di risposta, alternative considerate, rischi citati. Il ragionamento compare in grigio: più sforzo significa più token di output.
