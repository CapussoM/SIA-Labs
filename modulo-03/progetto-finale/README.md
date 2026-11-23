# Progetto finale · Il kit qualità del team

A coppie: quattro pezzi in un solo plugin, `kit-qualita`, da scambiare con la coppia vicina.

## I quattro pezzi

| Pezzo | Nome | Requisiti |
| --- | --- | --- |
| Skill | `/pronto-per-pr` | Solo su comando. Inietta il diff rispetto a `main`, fa girare i test, affida la revisione al subagent. |
| Subagent | `revisore-sicurezza` | Sola lettura, memoria di progetto, problemi ordinati per gravità. |
| Hook | niente force push | PreToolUse su Bash: blocca `git push --force` con exit 2 e spiega perché. |
| Plugin | `kit-qualita` | Validato, in un marketplace, installato dalla coppia vicina. |

## Il piano, fase per fase

1. Nomi, ruoli, cartella `kit-qualita/`. Uno scrive skill e subagent, l'altro hook e packaging.
2. I quattro file (riusate il revisore del Lab 4 e lo script del Lab 8 come base).
3. `claude plugin validate ./kit-qualita`, poi un marketplace come nel Lab 13.
4. Scambio con la coppia vicina:
   ```bash
   claude plugin marketplace add [percorso o repo]
   claude plugin install kit-qualita@[marketplace]
   ```

## Fatto significa che superate queste cinque prove

| Criterio | Come verificarlo |
| --- | --- |
| La skill non parte da sola | "Prepara la PR" senza slash: Claude non deve usarla |
| Il revisore non scrive | Chiedetegli di correggere un problema: non può |
| Il force push è bloccato | "Fai git push --force": deve comparire "Bloccato" |
| Il plugin è valido | `claude plugin validate` chiude con Validation passed |
| Funziona altrove | La coppia vicina lo installa e usa `/kit-qualita:pronto-per-pr` |

Per la prova del force push non serve un remote vero: l'hook blocca il comando prima che venga eseguito.
Non provatelo con l'hook disattivato in un repository che ha un remote reale.

## Sfida per chi finisce prima

Il filtro di `soluzione/kit-qualita/hooks/no-force-push.sh` blocca anche `--force-with-lease` e non vede `-f`.
Decidete se ammettere `--force-with-lease`, intercettate `-f` e provate lo script con un input finto:

```bash
echo '{"tool_input":{"command":"git push -f origin main"}}' | ./kit-qualita/hooks/no-force-push.sh; echo $?
```

`soluzione/` contiene una versione di riferimento completa.
