# Git: il primo ciclo, a mano

Prima di lasciare che Claude usi git, fai tu un ciclo completo. Lavora su una copia del progetto.

1. Crea la copia e il repository:
   ```sh
   cp -R music-analytics-api music-lab-git
   cd music-lab-git
   git init
   git add .
   git commit -m "Baseline del progetto"
   ```
2. Crea un branch: `git switch -c aggiungi-readme`
3. Crea un file `README.md` con due righe che descrivono il progetto.
4. Osserva lo stato: `git status`, poi `git diff` (vuoto: il file è nuovo e non ancora tracciato).
5. Salva: `git add README.md` e `git commit -m "Aggiunge il README"`.
6. Guarda la storia: `git log --oneline`.

**Bonus con GitHub:** crea un repository vuoto su github.com, collegalo con `git remote add origin <url>`, poi `git push -u origin aggiungi-readme` e `gh pr create --fill`.

**Cosa osservare:** ogni commit è un punto a cui tornare. Ricorda questi passi: più avanti li farà Claude e tu dovrai controllarli.
