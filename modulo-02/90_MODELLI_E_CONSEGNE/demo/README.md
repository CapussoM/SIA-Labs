# Repository didattico sintetico · Modulo 02

Contiene tre piste indipendenti: **shipping** per esplorazione/pianificazione; **billing** per un bug riproducibile. Gli starter dei tre casi del laboratorio 2 sono in `../esercizi/starter_lab2/`. Nessuna regola, dato o integrazione INSIA reale.

## Preparazione dell'aula

Aprire questa cartella nell'IDE come workspace isolato. Verificare prima dell'incontro installazione, login e policy Claude Code. Dalla cartella demo:

```sh
python3 -m unittest discover -s tests -v
python3 -m shipping.cli
python3 -m unittest discover -s tests_bug -v
```

I primi 3 test passano. L'ultimo comando **deve fallire**: `net_price(100, 10)` produce `-900.00` invece di `90.00`. È un bug intenzionale, non un malfunzionamento della demo.

Per i comandi, le richieste a Claude Code e le verifiche di ogni blocco seguire la [guida passo per passo](../esercizi/04_PASSI_CLAUDE_CODE.md).

## Sequenza della lezione

**Prima dell'apertura:** il docente prepara workspace, starter e schede da distribuire. Nel percorso ordinario, i primi 55 minuti comprendono il [laboratorio 1](../esercizi/01_telefono_requisiti.md) e il debrief; il [laboratorio 2](../esercizi/02_code_requisiti_code.md) aggiunge 45 minuti solo nella variante, sostituendo la [pratica applicativa shipping](../esercizi/05_pratica_claude_shipping.md). Questa cartella demo è usata come repository per la parte Claude Code **dopo la pausa**.

1. **Explore:** `shipping/model.py` → `policy.py` → `service.py` → `tests/test_shipping.py`. Chiedere all'agente un'analisi con riferimenti a file/funzioni, senza edit.
2. **Plan:** proporre una modifica della priorità per evitare attese troppo lunghe; fermarsi sulla regola mancante (soglia e precedenza).
3. **Debugging:** riprodurre il fallimento del test billing; chiedere causa, fix minimo e verifica. La soluzione è conservata dal docente.
4. **Permissions/review:** in una copia del repo, mostrare differenza tra lettura, modifica e comando. Controllare richieste di permesso e diff.
5. **Refactoring FLEX:** semplificare `shipping/service.py` senza cambiare output osservabile, confrontando diff e test di regressione.

## Fallback

Se Claude Code o rete non sono disponibili, i comandi Python e le schede consegnate permettono la discussione. Non presentare un output simulato come risposta effettiva di Claude. Se Python manca, dichiarare «verifica live non eseguita»; il docente conserva un output atteso separato.
