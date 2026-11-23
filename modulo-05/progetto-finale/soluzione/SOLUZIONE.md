# Soluzione di riferimento del progetto finale

Il progetto di prova dopo la dieta. Rispetto all'originale:

| Cosa | Dove |
|---|---|
| CLAUDE.md da 219 a 35 righe | `CLAUDE.md` |
| Convenzioni API caricate solo in `packages/api` | `.claude/rules/api.md` |
| Convenzioni web vicino al codice | `packages/web/CLAUDE.md` |
| Rilascio e migrazioni come skill | `.claude/skills/rilascio`, `.claude/skills/migrazione-db` |
| Analisi del log senza leggerlo tutto | `.claude/skills/errori-log` |
| `.env` e `push --force` bloccati | `.claude/hooks/proteggi.sh` |
| Output dei test filtrato | `.claude/hooks/filtra-test.sh` |
| Status line del progetto | `.claude/statusline/statusline.sh` |
| Note personali | `CLAUDE.local.md` (in `.gitignore`) |
| Bug della spedizione corretto, TODO risolto, test aggiunto | `packages/api` (30 test, tutti verdi) |

Gli script richiedono `jq` e i permessi di esecuzione:

```bash
chmod +x .claude/hooks/*.sh .claude/statusline/*.sh
```

La status line di progetto in `.claude/settings.json` vale per chi apre questo repository; quella personale del Lab 7 sta in `~/.claude/settings.json`. Se esistono entrambe, vince l'impostazione di progetto.
