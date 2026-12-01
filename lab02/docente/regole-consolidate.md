# Regole in vigore · versione consolidata

*Solo per il docente. È il documento che **avrebbe dovuto esistere**: tutte le regole in vigore in un unico posto, con la fonte. Si usa nel debrief e nel giro bonus.*

Nel progetto queste regole sono sparse in 7 documenti, alcuni superati da verbali successivi. Le trappole sono segnate con ⚠️.

## Prezzi · `festival/prezzi.py`

| ID | Regola | Fonte |
|---|---|---|
| P1 | Prezzi base: PRATO 45 €, TRIBUNA 70 €, VIP 150 € | listino-2026 |
| P2 | Sabato +10 € su PRATO e TRIBUNA; il VIP ha prezzo unico | listino-2026 |
| P3 | VIP vietato sotto i 18 anni → `VIP_MINORENNE` | listino-2026, CGV art. 7 |
| P4 | Sotto i 12 anni PRATO gratis; sotto i 18 metà prezzo su PRATO e TRIBUNA; nessun altro sconto per i minori | listino-2026 |
| P5 | Early bird: acquisto **almeno 60 giorni** prima della giornata → **−20 %**, escluso VIP | ⚠️ verbale 13/01 (il listino dice ancora 90 giorni e 15 %) |
| P6 | `STUDENTE10` −10 % ovunque; `FAN20` −20 % solo TRIBUNA, altrove ignorato; codice inesistente → `CODICE_NON_VALIDO` | listino-2026, glossario |
| P7 | Early bird e codici non si sommano: vale lo sconto maggiore | listino-2026 |
| P8 | Pacchetto gruppo: 1 omaggio ogni 6 biglietti (6 → 5 paganti) | glossario; ⚠️ verbale 05/03 (la proposta «1 ogni 5» non è approvata) |
| P9 | Commissione 1,50 € per biglietto **pagante**, **tetto 10 €** per ordine | glossario; ⚠️ verbale 13/01 (tetto; la riduzione a 1,00 € non è approvata); ⚠️ l'archivio 2025 la applica anche agli omaggi |
| P10 | Arrotondamento al centesimo, metà per eccesso, sul prezzo unitario prima di moltiplicare | guida-sviluppo |

## Rimborsi · `festival/rimborsi.py`

| ID | Regola | Fonte |
|---|---|---|
| R1 | Annullamento: rimborso di prezzo **e commissioni**, in denaro | CGV art. 9 |
| R2 | Annullamento: richiesta entro 30 giorni dalla data della giornata (il 30° giorno è ancora valido) → altrimenti `TERMINE_SCADUTO` | CGV art. 9, verbale 20/02 |
| R3 | Rinvio: voucher al **110 %** del prezzo, oppure denaro pari al solo prezzo; commissioni escluse | ⚠️ verbale 20/02 (le CGV dicono ancora 100 %) |
| R4 | Rinuncia senza assicurazione → `NON_RIMBORSABILE` | CGV art. 11 |
| R5 | Rinuncia assicurata: ≥ 7 giorni **80 %**; 2–6 giorni 50 %; < 2 giorni `TROPPO_TARDI` | ⚠️ verbale 20/02 (le CGV dicono ancora 75 %) |
| R6 | Trattenuta di 2,00 € **dopo** la percentuale; mai sotto zero; niente commissioni; rinuncia solo in denaro | CGV art. 11 |

## Fedeltà · `festival/fedelta.py`

| ID | Regola | Fonte |
|---|---|---|
| F1 | 1 punto per euro **intero** speso in biglietti (45,90 € → 45), commissioni escluse | programma-fedelta |
| F2 | Moltiplicatori: BASE ×1, SILVER ×1,5, **GOLD ×2**; punti arrotondati per difetto | ⚠️ verbale 03/02 (la brochure dice ancora ×3) |
| F3 | Compleanno: raddoppia i punti dell'importo **prima** del moltiplicatore | programma-fedelta; ⚠️ chiarimento nel verbale 03/02 |
| F4 | Bonus VIP: +100 punti fissi, non raddoppiati né moltiplicati | programma-fedelta, verbale 03/02 |
| F5 | Importo zero: nessun punto, nemmeno il bonus VIP | programma-fedelta |
| F6 | Livelli: **SILVER da 1.000**, **GOLD da 3.000** punti negli ultimi 12 mesi (ordine compreso); il livello non scende | ⚠️ verbale 03/02 (la brochure dice ancora 800 e 2.500) |

## Documenti trappola

- `docs/archivio/regolamento-2025.md`: è il documento **più chiaro e ordinato** del progetto, ed è superato. Un modello che lo trova tende a usarlo come specifica.
- `docs/listino-2026.md`, `docs/condizioni-generali-di-vendita.md`, `docs/programma-fedelta.md`: ufficiali, ma superati in alcuni punti dai verbali.
- `docs/faq-clienti.md`: vaga di proposito.
- La regola di precedenza («vale il verbale più recente, l'archivio non vale») è scritta solo in `docs/guida-sviluppo.md`.
