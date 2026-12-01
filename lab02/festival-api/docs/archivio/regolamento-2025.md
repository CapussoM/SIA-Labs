# Regolamento biglietteria · edizione 2025

> Documento archiviato. Edizione 2025.

Specifica completa delle regole di business del sistema di biglietteria, redatta dall'ufficio commerciale per il team di sviluppo.

## Prezzi

| Regola | Descrizione |
|---|---|
| PR1 | Prezzi base: PRATO 45 €, TRIBUNA 70 €, VIP 150 €. |
| PR2 | Sabato: supplemento di 10 € su PRATO e TRIBUNA. Il VIP ha prezzo unico. |
| PR3 | VIP vietato ai minori di 18 anni → errore `VIP_MINORENNE`. |
| PR4 | Sotto i 12 anni PRATO gratuito; sotto i 18 anni metà prezzo su PRATO e TRIBUNA. Nessun altro sconto per i minori. |
| PR5 | Early bird: acquisto almeno 90 giorni prima della giornata → −15 %, escluso VIP. |
| PR6 | Codici: `STUDENTE10` −10 % tutti i settori; `FAN20` −20 % solo TRIBUNA. Codice inesistente → `CODICE_NON_VALIDO`. |
| PR7 | Early bird e codici non si sommano: vale lo sconto più alto. |
| PR8 | Pacchetto gruppo: un biglietto in omaggio ogni 6. |
| PR9 | Commissione di 1,50 € per ogni biglietto, compresi quelli in omaggio. |
| PR10 | Arrotondamento al centesimo, metà per eccesso, sul prezzo unitario. |

## Rimborsi

| Regola | Descrizione |
|---|---|
| RI1 | Annullamento: rimborso di prezzo e commissioni, se richiesto entro 30 giorni dalla data della giornata. Altrimenti `TERMINE_SCADUTO`. |
| RI2 | Rinvio: voucher pari al 100 % del prezzo, oppure rimborso in denaro del solo prezzo. |
| RI3 | Rinuncia senza assicurazione → `NON_RIMBORSABILE`. |
| RI4 | Rinuncia con assicurazione: 75 % se almeno 7 giorni prima; 50 % da 2 a 6 giorni prima; altrimenti `TROPPO_TARDI`. |
| RI5 | Trattenuta di 2,00 € sui rimborsi per rinuncia. Il rimborso non può essere negativo. |

## Fedeltà

| Regola | Descrizione |
|---|---|
| FE1 | 1 punto per euro intero speso in biglietti, commissioni escluse. |
| FE2 | Moltiplicatori: BASE ×1, SILVER ×1,5, GOLD ×3. |
| FE3 | Compleanno: punti dell'importo raddoppiati. |
| FE4 | Bonus VIP: +100 punti a ordine. |
| FE5 | Livelli: SILVER da 800 punti negli ultimi 12 mesi, GOLD da 2.500. Il livello non scende. |
| FE6 | Ordini con importo zero: nessun punto. |
