# Extra F · Pubblica il marketplace e rilascia una versione

Da fare dopo il blocco 04 (plugin). Serve la GitHub CLI autenticata (`gh auth login`).

**Obiettivo:** portare `marketplace-corso` su GitHub, installarlo da lì, poi rilasciare `kit-corso` 1.1.0 e aggiornarlo.

## Passi

1. Pubblica il marketplace in un repository privato:
   ```bash
   cd marketplace-corso
   git init -b main && git add . && git commit -m "kit-corso 1.0.0"
   gh repo create marketplace-corso --private --source . --push
   cd ..
   ```
2. Sostituisci il marketplace locale con quello su GitHub (rimuoverlo disinstalla anche i suoi plugin):
   ```bash
   claude plugin marketplace remove marketplace-corso
   claude plugin marketplace add [utente]/marketplace-corso
   claude plugin install kit-corso@marketplace-corso
   claude plugin list
   ```
3. Rilascia una nuova versione: aggiungi una skill a `plugins/kit-corso/skills/` (per esempio quella dell'Extra A),
   porta `version` a `1.1.0` in `plugins/kit-corso/.claude-plugin/plugin.json`, poi commit e push.
4. Aggiorna:
   ```bash
   claude plugin marketplace update marketplace-corso
   claude plugin update kit-corso@marketplace-corso
   claude plugin list
   ```

## Cosa osservare

`claude plugin list` mostra la riga `Version`: prima 1.0.0, dopo l'aggiornamento 1.1.0.

## Da sapere

- Per i marketplace non ufficiali l'aggiornamento automatico è spento di default: si accende dalla scheda **Marketplaces** di `/plugin`.
- Il repository può restare privato: Claude Code clona con le credenziali git già presenti sulla macchina.
