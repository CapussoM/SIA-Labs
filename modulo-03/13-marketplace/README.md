# Lab 13 · Il tuo marketplace locale

**Obiettivo:** mettere `kit-corso` in un marketplace, registrarlo e installare il plugin come farebbe un collega.

## Passi

1. Struttura:
   ```bash
   mkdir -p marketplace-corso/.claude-plugin marketplace-corso/plugins
   cp -r kit-corso marketplace-corso/plugins/
   ```
2. Copia `soluzione/marketplace-corso/.claude-plugin/marketplace.json` e metti il tuo nome in `owner`.
3. Valida:
   ```bash
   claude plugin validate ./marketplace-corso
   ```
4. Registra e installa:
   ```bash
   claude plugin marketplace add ./marketplace-corso
   claude plugin install kit-corso@marketplace-corso
   claude plugin list
   ```

## Cosa osservare

L'ID di installazione è sempre `plugin@marketplace`, come `commit-commands@claude-plugins-official`.

## Errori frequenti

- Il `name` della voce nel marketplace è diverso dal `name` in `plugin.json`.
- Il percorso in `source` non parte dalla radice del marketplace (deve iniziare con `./`).

## Per ricominciare

```bash
claude plugin marketplace remove marketplace-corso   # disinstalla anche i suoi plugin
```
