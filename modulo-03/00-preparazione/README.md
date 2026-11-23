# Preparazione

**Obiettivo:** avere il progetto di prova su un branch dedicato, Claude Code aggiornato e jq installato.

## Passi

```bash
claude update
claude --version
jq --version            # macOS: brew install jq · Debian/Ubuntu: sudo apt-get install jq
node --version          # 18 o successivo

cp -r progetto-di-prova ~/corso-estensioni
cd ~/corso-estensioni
git init -b main && git add . && git commit -m "Stato iniziale"
git switch -c corso-estensioni
cp .env.example .env
claude
```

Dentro la sessione:

```text
/skills
```

## Cosa osservare

`/skills`, `/agents`, `/hooks` e `/plugin` sono i quattro comandi da cui controlleremo ogni estensione.
Nell'elenco delle skill compaiono anche quelle incluse in Claude Code.

Su Windows conviene lavorare in WSL o Git Bash, perché gli script degli hook sono in bash.
