# Esercizi pratici · Claude Code

Schede brevi, una per concetto, da fare subito dopo la slide corrispondente. Quasi tutte usano il progetto condiviso **`music-analytics-api/`** (Flask, dati in memoria). Si lavora sempre direttamente in `music-analytics-api/`, che è sotto git: a fine esercizio annulla tutto con `git restore . && git clean -fd .` dalla cartella `music-analytics-api/` (tocca solo quella cartella). Prima di iniziare, `git status` deve essere pulito.

Test del progetto (senza dipendenze esterne): `python3 -m unittest discover -s tests -v` dalla cartella `music-analytics-api/`.

La cartella `music-analytics-api/tests_goal/` contiene invece 5 test, 4 dei quali falliscono di proposito: sono il traguardo dell'esercizio `12_Goal_Loop/goal_test.md`. Non correggerli nell'originale.

| Cartella | Blocco della presentazione | Schede |
|---|---|---|
| `00_Preparazione/` | 01 App Claude · 02 VS Code · 04 Git | app_claude, vscode, git_base |
| `01_Understand/` | 05 Primi prompt | ex1_understand, ex2 (bug della media), ex3 · ex4 (bug di business senza e con le regole) |
| `02_Explore/` | 05 Primi prompt · 06 Ragionamento | explore (/init), think |
| `03_ClaudeMD/` | 07 Memoria | classify, update |
| `04_Interazione/` | 03 Loop agentico · 05 Prompt, scorciatoie e shell | agentic_loop, prompt_semplici, menzioni_shell, vago_specifico |
| `05_Permessi/` | 06 Permessi | modalita, plan_assessment |
| `06_Ragionamento/` | 03 Interfacce e controlli · 06 Ragionamento | modello_effort |
| `07_Workflow/` | 07 Workflow | fix_con_test, git_con_claude, feature_guidata (progetto guidato, 30–35 min) |
| `08_Contesto/` | 08 Contesto e costi | context_crescita, classify_costi, skill_costo, claudemd_snello |
| `09_Checkpoint/` | 08 Checkpoint e rewind | rewind_doppio_esc, riformula, limiti_bash |
| `10_Sessioni/` | 08 Resume, branch e fork | resume, branch_fork |
| `11_Estensioni/` | 08 Estensioni | subagent, hook, headless |
| `12_Goal_Loop/` | 03 /goal e /loop | goal_test, goal_condizioni, loop_test, goal_loop_confronto |

Ordine consigliato per chi segue il corso dall'inizio: 00 → 04/agentic_loop → 12 → 01 → 02 → 04 → 05 → 06 → 07 → 03 → 08 → 09 → 10 → 11.
