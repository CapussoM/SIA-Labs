# Lab 2 · Il CLAUDE.md a dieta

**Obiettivo:** portare il `CLAUDE.md` del monorepo sotto le 200 righe (meglio: sotto le 80) senza perdere nulla di importante. Ogni sezione va **tenuta**, **spostata** o **cancellata**.

## Passi

1. Fai l'inventario con Claude, **senza modificare nulla**:

   ```
   analizza CLAUDE.md: per ogni sezione dimmi se tenerla, spostarla in una skill,
   in una regola con paths, in CLAUDE.local.md, in un hook, o cancellarla.
   Segnala contraddizioni e informazioni obsolete
   ```

2. Confronta la proposta con `scheda.md` in questa cartella.
3. Applica le modifiche (a mano o con Claude), poi misura **in una sessione nuova**:

   ```bash
   wc -l CLAUDE.md
   claude
   > /context
   ```

Le modifiche a CLAUDE.md entrano in vigore solo in una nuova sessione, dopo `/clear` o `/compact`.

## Soluzione

`soluzione/` contiene il risultato completo, con la stessa struttura del progetto:

```
soluzione/
├── CLAUDE.md                          # 35 righe
├── CLAUDE.local.md                    # note personali (in .gitignore)
├── packages/web/CLAUDE.md             # convenzioni del web, caricate su richiesta
└── .claude/
    ├── settings.json                  # registra l'hook
    ├── hooks/proteggi.sh              # blocca .env e push --force
    ├── rules/api.md                   # convenzioni API con paths
    └── skills/
        ├── rilascio/SKILL.md
        └── migrazione-db/SKILL.md
```

Per applicarla a una copia del progetto:

```bash
cp -r soluzione/. ~/corso-contesto/
chmod +x ~/corso-contesto/.claude/hooks/proteggi.sh
```

L'hook richiede `jq`.
