# Git con Claude

Ripeti il ciclo di `00_Preparazione/git_base.md`, ma questa volta lo fa Claude e tu controlli. Usa la copia `music-lab-fix/` di fix_con_test.md.

Start Claude Code with `claude`.

1. `crea un branch chiamato validazione-artisti`
2. `fai restituire 404 a GET /artists/<id>/albums quando l'artista non esiste. Mostrami il diff prima di salvare.`
3. Verifica tu: `!git status` e `!git diff`
4. `crea un commit con un messaggio chiaro`
5. Bonus con GitHub collegato: `apri una pull request con gh`

When done, type `/exit` to exit Claude Code.

**Cosa osservare:** Claude usa gli stessi comandi git che hai usato tu. Sapere cosa succede ti permette di fermarlo se tocca file fuori scope.
