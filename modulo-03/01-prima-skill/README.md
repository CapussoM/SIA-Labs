# Lab 1 · La tua prima skill

**Obiettivo:** creare la skill personale `spiega-codice` e provarla in due modi: lasciando decidere Claude e lanciandola tu.

## Passi

1. Crea la cartella personale:
   ```bash
   mkdir -p ~/.claude/skills/spiega-codice
   ```
2. Copia lì `soluzione/spiega-codice/SKILL.md`, oppure scrivilo a mano dalla slide.
3. Avvia `claude` nel progetto di prova e chiedi, senza nominare la skill:
   ```text
   come funziona il file src/carrello.js?
   ```
4. Lanciala tu su un file preciso:
   ```text
   /spiega-codice @src/formatta.js
   ```
5. Controlla che compaia in `/skills`.

## Cosa osservare

Al passo 3 non nomini la skill, eppure Claude la usa: è la `description` a farla scattare.
Se non succede, riscrivi la description con le parole che useresti davvero ("come funziona", "spiegami").

## Se non funziona

- Il frontmatter deve iniziare alla prima riga del file con `---`.
- Avvia `claude --debug` per vedere se la skill è stata caricata.
