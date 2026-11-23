# Lab 11 · Installa un plugin ufficiale

**Obiettivo:** installare `commit-commands` dal marketplace di Anthropic, leggere cosa aggiunge prima di confermare e usarlo.

## Passi

1. Apri i dettagli del plugin:
   ```text
   /plugin install commit-commands@claude-plugins-official
   ```
2. Leggi **Will install** e **Context cost**, poi scegli **Install for you, in this repo only** (ambito locale).
3. Digita `/commit-commands:` e guarda le skill che aggiunge.
4. Usalo su una modifica vera:
   ```text
   /commit-commands:commit
   ```
5. Dalla shell, guarda il suo peso sul contesto:
   ```bash
   claude plugin details commit-commands
   ```

## Cosa osservare

- **Context cost**: quanti token aggiunge a ogni turno e quanti quando lo usi.
- La riga **Always-on** di `claude plugin details`: ogni plugin attivo costa, anche quando non lo usi.

## Per disattivarlo

Barra spaziatrice sul plugin nella scheda **Installed** di `/plugin`, oppure `claude plugin disable commit-commands@claude-plugins-official`.
