# Git: il primo ciclo, a mano

Prima di lasciare che Claude usi git, fai tu un ciclo completo. Il progetto è già sotto git: lavorerai su un branch tuo e alla fine lo cancellerai, così il branch principale resta pulito.

1. Entra nel progetto e controlla di partire puliti:
   ```sh
   cd music-analytics-api
   git status          # nessuna modifica in sospeso
   git branch          # su quale branch sei?
   ```
2. Crea un branch: `git switch -c aggiungi-readme`
3. Crea un file `README.md` con due righe che descrivono il progetto.
4. Osserva lo stato: `git status`, poi `git diff` (vuoto: il file è nuovo e non ancora tracciato).
5. Salva: `git add README.md` e `git commit -m "Aggiunge il README"`.
6. Guarda la storia: `git log --oneline -3`.
7. Torna al branch di partenza: `git switch -`. Il `README.md` è sparito? Ritorna se ripassi su `aggiungi-readme`?
8. Pulisci: dal branch di partenza, `git branch -D aggiungi-readme`.

**Bonus con GitHub:** se hai un fork del repository, prima del punto 8 pubblica il branch con `git push -u origin aggiungi-readme` e apri una pull request con `gh pr create --fill`.

**Cosa osservare:** ogni commit è un punto a cui tornare, e un branch è una strada separata che non tocca quella principale. Ricorda questi passi: più avanti li farà Claude e tu dovrai controllarli.
