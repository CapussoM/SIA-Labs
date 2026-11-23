# Risposte dei quiz

## Quiz 1 · Dove va questa istruzione?

| Istruzione | Dove va | Perché |
|---|---|---|
| "Esegui i test con npm test" | `CLAUDE.md` di progetto | Serve sempre, a tutto il team, ed è breve |
| Convenzioni dei componenti React | Regola in `.claude/rules/` con `paths` | Serve solo quando si toccano quei file |
| "Il mio staging è su localhost:4000" | `CLAUDE.local.md` | Personale e non da committare |
| Procedura di rilascio in 14 passi | Skill | Lunga, serve solo quando si rilascia |
| "Non leggere mai il file .env" | Hook `PreToolUse` | Un'istruzione è un consiglio, un hook è una garanzia |
| "Rispondi in modo breve" | `~/.claude/CLAUDE.md` | Preferenza personale valida in tutti i progetti |

## Quiz 2 · Quale mossa fa risparmiare di più?

| Situazione | Mossa | Perché |
|---|---|---|
| Finito il bug, inizi una feature diversa | `/clear` | Il contesto vecchio non serve e verrebbe riletto a ogni turno |
| A metà sessione vuoi passare a opus | Prima `/clear` | Cambiare modello rompe la cache: tanto vale ripartire puliti |
| CLAUDE.md contiene un rilascio in 14 passi | Spostarlo in una skill | La skill si carica solo quando serve |
| I test stampano migliaia di righe | Hook che filtra l'output | Claude legge solo i fallimenti (Lab 8) |
| Devi capire un modulo enorme | Un subagent Explore | L'esplorazione resta nel contesto del subagent |
| Torni dalla pausa con una sessione lunghissima | `/compact` con un obiettivo | La cache è scaduta: il prossimo turno rielabora tutto comunque, meglio ridurlo |
