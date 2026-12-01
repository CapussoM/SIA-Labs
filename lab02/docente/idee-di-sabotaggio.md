# Idee di sabotaggio · piano B

*Solo per il docente.* Da usare se un gruppo è bloccato nella fase di sabotaggio, o per preparare in anticipo i rami `caccia-*` se il tempo è poco. Tutti questi sabotaggi sono stati provati: lasciano **verdi i test del progetto** e vengono presi da `verifica_regole.py`.

Difficoltà: ★ confine o costante · ★★ ordine delle operazioni · ★★★ regola superata (il codice «torna» con un documento vecchio).

## Prezzi

| Diff. | Sabotaggio | Modifica | Regola violata |
|---|---|---|---|
| ★ | Confine dell'early bird | `anticipo >= GIORNI_EARLY_BIRD` → `>` | P5 |
| ★ | Bambini di 12 anni gratis | `eta < 12` → `eta <= 12` | P4 |
| ★★ | Commissione anche sugli omaggi | `COMMISSIONE * paganti` → `COMMISSIONE * quantita` | P9 |
| ★★ | Niente tetto alle commissioni | togliere `min(..., TETTO_COMMISSIONI)` | P9 |
| ★★★ | Early bird del 2025 | `GIORNI_EARLY_BIRD = 90`, `SCONTO_EARLY_BIRD = Decimal('0.15')` | P5, P7 |

## Rimborsi

| Diff. | Sabotaggio | Modifica | Regola violata |
|---|---|---|---|
| ★ | Termine di 29 giorni | `> GIORNI_TERMINE_ANNULLATO` → `>=` | R2 |
| ★★ | Trattenuta prima della percentuale | `prezzo * percentuale - TRATTENUTA` → `(prezzo - TRATTENUTA) * percentuale` | R5, R6 |
| ★★ | Rinvio in denaro con commissioni | `_esito(prezzo, 'DENARO')` → `_esito(prezzo + commissioni, 'DENARO')` | R3 |
| ★★★ | Voucher delle CGV | `VALORE_VOUCHER = Decimal('1.00')` | R3 |
| ★★★ | Assicurazione delle CGV | `(7, Decimal('0.80'))` → `(7, Decimal('0.75'))` | R5 |

## Fedeltà

| Diff. | Sabotaggio | Modifica | Regola violata |
|---|---|---|---|
| ★ | Arrotondamento invece di troncamento | `int(importo)` → `round(importo)` | F1 |
| ★★ | Compleanno dopo il moltiplicatore | raddoppiare `punti` invece di `base` | F3 |
| ★★ | Bonus VIP moltiplicato | sommare `BONUS_VIP` a `base` prima del moltiplicatore | F4 |
| ★★★ | Gold della brochure | `'GOLD': Decimal('3')` | F2, F4 |
| ★★★ | Soglie della brochure | `('GOLD', 2500), ('SILVER', 800)` | F6 |

## Sabotaggio da scartare

«Il livello può scendere» (`livello = _livello_per_punti(...)`) viola F6 ma **fa fallire un test del progetto**: i cacciatori lo troverebbero in 10 secondi. È un buon esempio da mostrare ai gruppi su cosa *non* fare.
