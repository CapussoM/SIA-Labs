# Progetto finale · Il server MCP "segnalazioni" del team

A coppie: un server MCP per le segnalazioni del supporto clienti, una skill che lo usa, permessi giusti, tutto in un plugin `kit-supporto` da scambiare con la coppia vicina.

I dati sono in `segnalazioni.json`: dodici segnalazioni finte del negozio online. Copiatelo nella radice del progetto di prova.

## I quattro pezzi

| Pezzo | Requisiti |
| --- | --- |
| Strumenti | `cerca_segnalazioni` con filtri per stato, priorità e area; `aggiorna_stato` che modifica il file |
| Risorsa e prompt | la risorsa `segnalazioni://aperte` e il prompt `riepilogo_settimana` |
| Permessi | lettura in `allow`, `aggiorna_stato` in `ask` |
| Plugin | `kit-supporto` con server e skill `/triage`, validato e installato dalla coppia vicina |

Potete partire da `server-negozio/server.js` (Node, senza dipendenze) o da `server-negozio-sdk/server.py` (SDK Python).
Il percorso del file di dati va passato al server con una variabile d'ambiente, per esempio `SEGNALAZIONI_FILE`,
impostata nel campo `env` di `.mcp.json`.

## Fatto significa che superate queste cinque prove

| Criterio | Come verificarlo |
| --- | --- |
| Il protocollo è pulito | Uno script di prova a mano riceve risposte valide |
| Claude sceglie lo strumento giusto | "Cosa c'è di urgente?" usa `cerca_segnalazioni` senza nominarlo |
| Le modifiche chiedono conferma | "Chiudi la segnalazione 7" mostra la richiesta di permesso |
| Gli errori aiutano | Un id inesistente produce un messaggio che fa correggere Claude |
| Funziona altrove | La coppia vicina installa `kit-supporto` e usa `/kit-supporto:triage` |

## Attenzione

Dentro il plugin il nome degli strumenti diventa `mcp__plugin_kit-supporto_segnalazioni__...`:
le regole di permesso vanno scritte con quel nome (vedi `soluzione/settings.json`).

## Soluzione di riferimento

`soluzione/kit-supporto/` è un plugin completo e validato:

```bash
cp progetto-finale/segnalazioni.json ~/corso-estensioni/
cd ~/corso-estensioni
claude plugin validate [SIA Labs]/modulo-04/progetto-finale/soluzione/kit-supporto
claude --plugin-dir [SIA Labs]/modulo-04/progetto-finale/soluzione/kit-supporto
```

```text
/kit-supporto:triage
/mcp__plugin_kit-supporto_segnalazioni__riepilogo_settimana
chiudi la segnalazione 9
```

Il server scrive davvero nel file `segnalazioni.json`: tenetene una copia per ripartire.
