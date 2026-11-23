# Progetto finale · Mettete a dieta un repository

**In coppia.** Partite da una copia **pulita** del progetto di prova e portatelo da "costoso" a "snello", dimostrandolo con i numeri.

```bash
cp -r "[SIA Labs]/modulo-05/progetto-di-prova" ~/dieta-coppia
cd ~/dieta-coppia && git init -b main && git add . && git commit -m "Prima della dieta"
```

## Il brief

1. **Misura il prima.** In una sessione nuova: `/context` all'avvio, poi il compito di riferimento, poi `/usage`.
2. **Taglia.** `CLAUDE.md` sotto le 80 righe. Ogni contenuto rimosso va nel posto giusto: regola con `paths`, CLAUDE.md annidato, skill, hook, `CLAUDE.local.md`, oppure cancellato con una ragione.
3. **Automatizza.** Un hook che filtra l'output dei test e una status line con il contesto.
4. **Misura il dopo.** `git stash` o `git checkout` del codice, sessione nuova, stesso compito, stesso modello, stesso effort.
5. **Dimostra che niente è perso.** Chiedi a Claude una modifica all'API e verifica che segua le convenzioni (ora caricate dalla regola).

**Compito di riferimento:** `correggi speseSpedizione e fai passare tutti i test`

## Criteri

| Criterio | Cosa guardiamo |
|---|---|
| Numeri | Memoria a sessione nuova e costo del compito, prima e dopo |
| Niente perso | Ogni istruzione utile del vecchio CLAUDE.md ha una nuova casa (controllate con `../02-claude-md-a-dieta/scheda.md`) |
| Posto giusto | Ogni contenuto è nel meccanismo adatto, con una ragione |
| Riproducibile | Regole, skill e hook in `.claude/` dentro il repo; le note personali in `CLAUDE.local.md`, ignorato da git |

Compilate `resoconto.md` e presentatelo in pochi minuti: la tabella del prima e dopo e una scelta di cui andate fieri.

`soluzione/` contiene un repository di riferimento già messo a dieta: guardatelo **dopo** le presentazioni.
