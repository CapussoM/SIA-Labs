# Quanto pesa ogni funzionalità sul contesto?

Ogni estensione di Claude Code entra nel contesto in un momento diverso e con un costo diverso. Fonte: documentazione «Estendi Claude Code», sezione costi del contesto.

Abbina ogni funzionalità alla categoria corretta.

**Categorie**
- A. Nel contesto a ogni richiesta, per intero
- B. Costo basso finché non viene usata
- C. Contesto separato, torna solo un riassunto
- D. Costo zero, salvo l'output che restituisce

**Funzionalità**
- CLAUDE.md del progetto
- Output style personalizzato
- Descrizione di una skill
- Contenuto completo di una skill che non hai ancora invocato
- Strumenti di un server MCP collegato ma non usato
- Un subagent che legge 40 file
- Un hook PostToolUse che lancia il linter e non stampa nulla
- Un hook che restituisce errori del linter a Claude

**Domanda finale:** dove metteresti la regola «non modificare mai il file .env» perché valga sempre? Perché?
