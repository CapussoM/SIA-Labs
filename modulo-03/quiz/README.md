# Quiz · domande e risposte

## Quiz 1 · Questa description farà scattare la skill?

| Description | Risposta |
| --- | --- |
| "Aiuta con i documenti." | No: troppo vaga, Claude non sa quando usarla |
| "Genera le note di rilascio dai commit dall'ultimo tag. Usala quando l'utente chiede un changelog." | Sì: dice cosa fa e quando usarla |
| "Utile per git, test, deploy e revisioni." | Rischio: si sovrappone ad altre skill |
| Tremila caratteri, con il caso d'uso nell'ultima riga | No: description e when_to_use vengono tagliate a 1.536 caratteri |

Dopo il quiz: riscrivere la description della skill del Lab 1 con lo schema "cosa fa · quando usarla".

## Quiz 2 · Skill, subagent o nessuno dei due?

| Scenario | Risposta |
| --- | --- |
| La guida di stile delle API, da tenere presente mentre scrivi codice | Skill di riferimento |
| Trovare in 300 file dove si usa una funzione deprecata | Subagent Explore |
| La checklist di rilascio, lanciata solo quando lo decidi tu | Skill con `disable-model-invocation` (accettabile anche: skill che lancia un subagent) |
| Una revisione di sicurezza che non deve poter modificare nulla | Subagent con `tools` limitati |
| Formattare ogni file subito dopo ogni modifica | Nessuno dei due: un hook |

## Quiz 3 · CLAUDE.md, skill o hook?

| Frase | Risposta |
| --- | --- |
| "Non modificare mai il file .env" | Hook PreToolUse |
| "In questo progetto usiamo pnpm, non npm" | CLAUDE.md (difendibile: un hook, se il team vuole una garanzia) |
| "Lancia il linter dopo ogni modifica a un file" | Hook PostToolUse |
| "Ecco come si scrive una migrazione del database" | Skill |
| "Avvisami quando aspetti un mio sì" | Hook Notification |

Criterio: se deve accadere ogni volta, è un hook; se è un fatto sempre valido, CLAUDE.md; se è conoscenza o procedura che serve a volte, una skill.
