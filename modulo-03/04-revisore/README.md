# Lab 4 · Un revisore che non può toccare il codice

**Obiettivo:** creare il subagent di progetto `revisore`, con soli strumenti di lettura, e fargli rivedere le modifiche non committate.

## Passi

1. Introduci qualche modifica non committata nel progetto di prova (per esempio una funzione senza controlli in `src/formatta.js`).
2. Crea il subagent:
   ```bash
   mkdir -p .claude/agents
   cp [SIA Labs]/modulo-03/04-revisore/soluzione/revisore.md .claude/agents/
   ```
3. È la prima cartella `agents` del progetto: esci e riavvia `claude`.
4. Chiedilo a parole:
   ```text
   usa il subagent revisore sulle modifiche non committate
   ```
5. Oppure nominalo:
   ```text
   @"revisore (agent)" controlla @src/carrello.js
   ```
6. Chiedigli di correggere:
   ```text
   @"revisore (agent)" correggi il primo problema critico
   ```

## Cosa osservare

- Nella conversazione principale torna solo il riassunto della revisione.
- Al passo 6 il revisore non può correggere: non ha Edit né Write.

## Discussione

Il revisore ha ancora Bash. Gli serve? Come lo toglieresti? (`tools` senza Bash, oppure `disallowedTools: Bash`.)
