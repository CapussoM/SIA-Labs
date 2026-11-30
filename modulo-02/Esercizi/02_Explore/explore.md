# Esplora prima di toccare: /init e architettura

Hai ereditato la Music Analytics API da un collega che ha lasciato l'azienda. Prima di cambiare qualsiasi cosa vuoi capire com'è fatta. Il workflow esplora → pianifica → scrivi di Claude Code ti aiuta a orientarti senza rompere nulla.

Il progetto è in `music-analytics-api/`:

```text
music-analytics-api/
├── app.py        # Punto di ingresso dell'applicazione
├── config.py     # Impostazioni della sessione
├── middleware.py # Logging delle richieste
├── models.py     # Modelli dati di artisti e album
├── routes.py     # Endpoint dell'API
└── analytics.py  # Funzioni statistiche
```

Avvia Claude Code con `claude` in `music-analytics-api/`.

1. Inizializza il progetto con `/init`: Claude crea un file `CLAUDE.md`.
2. Apri il `CLAUDE.md` generato e leggilo: cosa ha capito Claude del progetto?
3. Chiedi: `qual è l'architettura di questo progetto e come si collegano i componenti? Non modificare nulla.`
4. Chiedi: `segui il percorso di una richiesta a GET /artists dall'arrivo alla risposta`

Quando hai finito, digita `/exit` per uscire da Claude Code.

**Cosa osservare:** quali file ha letto Claude per rispondere? La sua descrizione corrisponde all'albero qui sopra? Il `CLAUDE.md` servirà di nuovo in `03_ClaudeMD/`: se vuoi lasciare pulito l'originale, cancellalo o lavora su una copia (`cp -R music-analytics-api music-lab-explore`).
