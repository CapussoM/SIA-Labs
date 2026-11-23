# Modulo 2 · guida unica per condurre i lab

**Tieni aperto questo documento durante l'aula.** Tutti i percorsi partono da `SIA Labs/modulo-02/`. Le schede iniziali sono collegate dal repository SIA e vanno mostrate **solo** al gruppo indicato. Nei passaggi a catena apri in VS Code una singola cartella di fase: aprire l'intera `01_POSTAZIONI/` rivelerebbe gli artefatti degli altri gruppi a Claude.

## 0. Prima che entrino i partecipanti

1. Scegli il percorso: **ordinario** = laboratorio requisiti + pratica Claude shipping; **variante** = laboratorio requisiti + laboratorio codice opzionale, senza pratica shipping. Entrambi occupano 240 minuti, pausa inclusa.
2. Dal terminale in questa cartella esegui `python3 verifica_playground.py`. Atteso nella baseline: copie Git pulite, test shipping verdi, bug billing e agenda riproducibili. Se qualche copia è già stata modificata, lo script la segnala: conserva il lavoro e prepara una copia nuova prima di usarla come baseline.
3. Verifica su una postazione dell'aula VS Code, estensione Claude Code, accesso autorizzato e Python. La CLI `claude` è facoltativa per questa guida. In VS Code apri la cartella specifica con **File → Open Folder**, apri Claude Code dall'icona dell'estensione o dalla Command Palette cercando “Claude Code”, poi controlla la modalità di permesso effettiva. Non assumere che una richiesta di permesso compaia sempre.
4. Prepara un timer visibile. I gruppi sono **A = 2 persone, B = 2, C = 3**. In C la terza persona osserva passaggi, prove e casi limite; ruota il ruolo quando cambia la fase.
5. Tieni per te le [schede iniziali](../../SIA/modules/02_claude_code_avanzato/output/riservato_docente/schede_da_distribuire/) e le [soluzioni](../../SIA/modules/02_claude_code_avanzato/output/riservato_docente/soluzioni_docente/). Condividi solo le [consegne comuni](90_MODELLI_E_CONSEGNE/esercizi/00_PERCORSO_PASSO_PASSO.md). Le slide sono in [slide_deck.pptx](90_MODELLI_E_CONSEGNE/slide_deck.pptx).

### Dove si trova cosa

| Scopo | Cartella |
|---|---|
| Laboratorio 1, requisiti → codice → requisiti | `01_POSTAZIONI/<gruppo>/01_LAB_REQUISITI/` |
| Laboratorio 2 opzionale, codice → specifica → codice | `01_POSTAZIONI/<gruppo>/02_LAB_CODICE_OPZIONALE/` |
| Demo Claude, shipping e billing | `01_POSTAZIONI/<gruppo>/03_CLAUDE/01_CORE/` |
| Refactoring FLEX | `01_POSTAZIONI/<gruppo>/03_CLAUDE/02_FLEX/refactoring/` |
| Tre EXTRA indipendenti | `01_POSTAZIONI/<gruppo>/03_CLAUDE/03_EXTRA/` |
| Giocare con funzioni piccole | `01_POSTAZIONI/<gruppo>/03_CLAUDE/04_PLAYGROUND/officina_regole/` |
| Report e mappe del gruppo | `01_POSTAZIONI/<gruppo>/04_REPORT/` |
| Modelli, deck e consegne da consultare | `90_MODELLI_E_CONSEGNE/` |

Le sette copie Git di ogni gruppo sono indipendenti. Dopo una modifica usa `git status --short` e `git diff` **dalla radice della copia aperta**. Non modificare i modelli in `90_MODELLI_E_CONSEGNE/`.

## 1. Orologio della lezione

| Minuti | Percorso ordinario | Variante |
|---|---|---|
| 00:00–00:45 | Lab 1: 12 PO, 17 developer, 10 analyst, 6 confronto | Uguale |
| 00:45–00:55 | Debrief lab 1 | Lab 2 opzionale da 00:45 a 01:30 |
| 00:55–01:10 | Pausa | Debrief 01:30–01:40; pausa 01:40–01:55 |
| Dopo pausa, 50 min | Setup Claude 15, Explore 20, Plan 15 | Stessi blocchi, dalle 01:55 |
| 45 min successivi | Pratica shipping | Già occupati dal lab 2; salta la pratica |
| 02:45–03:20 | Debug billing 20, permessi/review 15 | Uguale |
| 03:20–03:55 | Refactoring e confronto FLEX 35 | Uguale |
| 03:55–04:00 | Runbook finale | Uguale |

Se il tempo slitta, riduci FLEX. Le tre attività EXTRA da 35 minuti sono **fuori** dalle quattro ore e si possono inserire singolarmente. L'officina delle regole è una riserva per prove libere, non un blocco obbligatorio.

## 2. Lab 1 CORE · requisiti → codice → requisiti (00:00–00:45)

**Cosa dimostri:** un requisito scritto può perdere una decisione del PO; il developer può implementare fedelmente un testo incompleto; l'analyst può descrivere fedelmente un codice che non rappresenta l'intenzione iniziale. Il confronto cerca il **primo** passaggio in cui cambia l'informazione.

### 00:00–00:12 · Product Owner

1. Proietta la [consegna comune del lab 1](90_MODELLI_E_CONSEGNE/esercizi/01_telefono_requisiti.md). **Consegna 1 ad A:** [inventario](../../SIA/modules/02_claude_code_avanzato/output/riservato_docente/schede_da_distribuire/01_A_inventario.md). **Consegna 2 a B:** [appuntamenti](../../SIA/modules/02_claude_code_avanzato/output/riservato_docente/schede_da_distribuire/01_B_appuntamenti.md). **Consegna 3 a C:** [spedizioni](../../SIA/modules/02_claude_code_avanzato/output/riservato_docente/schede_da_distribuire/01_C_spedizioni.md). Non dare le altre schede a ciascun gruppo.
2. Fai aprire in VS Code solo `01_POSTAZIONI/A/01_LAB_REQUISITI/01_po/` ad A; analogamente B e C. Chiedi di creare `01_requisiti_<caso>.md` con firma, input, regole, eccezioni, output e due esempi. In un file separato `test_intenzione_<caso>.md` scrivono 3–5 test che **non** passeranno al developer.
3. Dì: «La challenge non dà una politica completa. Decidete voi e scrivete le scelte. Claude può elencare lacune, ma non decidere al posto vostro». Se lo usano, incollano il testo della propria scheda nel prompt: `Questa è la challenge: [testo della mia scheda]. Elenca le decisioni non specificate; non scegliere una policy e non creare file.` La scheda non va salvata nella cartella di handoff.
4. Al minuto 12, blocca gli edit. Mostra che la prova dell'intenzione resta al PO.

### 00:12–00:29 · Developer

Passa **solo** il requisito nella cartella `02_developer/` del ricevente:

| Caso | PO che scrive | Developer che riceve | Analyst successivo |
|---|---|---|---|
| Inventario | A | B | C |
| Appuntamenti | B | C | A |
| Spedizioni | C | A | B |

1. Controlla materialmente i tre handoff: `01_requisiti_inventario.md` da A a B, `01_requisiti_appuntamenti.md` da B a C, `01_requisiti_spedizioni.md` da C ad A. **Non** copiare challenge, test del PO o chat.
2. Ogni developer apre **solo** la propria `02_developer/` in VS Code. Se una regola manca, annota in `02_assunzioni_<caso>.md` la scelta fatta. Poi crea `02_codice_<caso>.py`.
3. Prompt operativo, adattando il nome: `Leggi solo 01_requisiti_<caso>.md. Prima elenca le assunzioni necessarie. Poi implementa in 02_codice_<caso>.py con Python standard. Non cercare la challenge iniziale. Mostra i file che vuoi creare e una prova eseguita.`
4. Chiedi di eseguire almeno uno degli esempi del requisito. L'output va scritto come osservato, oppure «non eseguito». **Cosa mostri:** l'agente può colmare un vuoto con una scelta plausibile; la scelta va resa visibile.

### 00:29–00:39 · Analyst

Passa **solo** il codice: da B a C (inventario), da C ad A (appuntamenti), da A a B (spedizioni). Ogni analyst apre solo `03_analyst/`, senza requisito o assunzioni.

1. Prompt: `Analizza solo 02_codice_<caso>.py in lettura. Scrivi una descrizione del comportamento osservabile citando funzioni e condizioni. Separa fatti del codice da ipotesi sul business. Non modificare file e non cercare requisiti originali.`
2. Salva `03_ricostruzione_<caso>.md` con firma, ordine delle regole, casi limite, incertezze e un input discriminante. Non correggerlo dopo la rivelazione.
3. **Cosa mostri:** dal codice non si ricostruiscono sempre intenzione e motivi delle decisioni.

### 00:39–00:45 · Confronto; poi debrief di 10 minuti

Per ogni caso apri in quest'ordine **test dell'intenzione → requisito → codice/assunzioni → ricostruzione**. Fai eseguire un test discriminante se possibile e annota comando, atteso, osservato. Crea `04_confronto_<caso>.md` nella cartella del PO o raccoglilo a voce. Chiedi «Dove nasce il primo scarto?», non «Chi ha sbagliato?». Nel percorso ordinario fai il debrief ora; nella variante passa subito al lab 2 e fai il debrief congiunto alle 01:30.

## 3. Lab 2 opzionale · codice → specifica → codice (00:45–01:30)

**Attivalo solo nella variante.** Sostituisce esattamente i 45 minuti della pratica shipping. **Cosa dimostri:** due implementazioni possono divergere perché il codice iniziale omette una regola o perché la specifica ricostruita perde un caso di confine.

### 00:45–01:02 · Implementer (17 min)

1. Proietta la [consegna comune del lab 2](90_MODELLI_E_CONSEGNE/esercizi/02_code_requisiti_code.md). Consegna **solo ad A** [scheda eventi](../../SIA/modules/02_claude_code_avanzato/output/riservato_docente/schede_da_distribuire/02_A_eventi.md), **solo a B** [scheda notifiche](../../SIA/modules/02_claude_code_avanzato/output/riservato_docente/schede_da_distribuire/02_B_notifiche.md), **solo a C** [scheda abbonamenti](../../SIA/modules/02_claude_code_avanzato/output/riservato_docente/schede_da_distribuire/02_C_abbonamenti.md).
2. Apri `01_POSTAZIONI/<gruppo>/02_LAB_CODICE_OPZIONALE/01_implementer/`. Lo starter giusto è già lì come `01_originale_eventi.py` (A), `01_originale_notifiche.py` (B), `01_originale_abbonamenti.py` (C).
3. L'implementer incolla **solo nella propria sessione Claude** il testo della scheda privata: `Scheda del mio caso: [testo della scheda]. Completa solo 01_originale_<caso>.py. Prima elenca le regole, poi implementa. Esegui un caso ordinario e un confine; indica cosa non hai provato.` Il gruppo controlla il risultato contro la scheda. Non passare la chat al gruppo successivo.
4. Al minuto 17 passa **solo il codice** A→B, B→C, C→A. Nessuna scheda, test, chat o log.

### 01:02–01:12 · Analyst (10 min)

1. Il ricevente apre solo `02_analyst/` con il codice ricevuto. Prompt: `Leggi solo 01_originale_<caso>.py. Ricostruisci una specifica verificabile del comportamento implementato, con esempi e confini. Cita le condizioni del codice. Distingui fatti da intenzioni non deducibili. Non cercare la scheda.`
2. Salva `02_specifica_<caso>.md`. Passa **solo questa specifica** A→B→C→A: B→C per eventi, C→A per notifiche, A→B per abbonamenti.

### 01:12–01:24 · Reimplementer (12 min)

1. Apri solo `03_reimplementer/`. Copia lì lo starter vuoto appropriato da `90_MODELLI_E_CONSEGNE/esercizi/starter_lab2/` e chiamalo `03_replica_<caso>.py`. Non copiare il primo codice né la scheda privata.
2. Prompt: `Implementa solo 02_specifica_<caso>.md nel file 03_replica_<caso>.py. Indica prima i punti non determinati dalla specifica. Mostra il diff e un caso realmente eseguito.`
3. Al minuto 39 del lab 2 ritira le tre repliche anche se incomplete.

### 01:24–01:30 · Confronto (6 min)

Rivela ora le schede iniziali. Per ogni caso confronta **scheda → primo codice → specifica → replica**. Prova due casi ordinari e un caso discriminante. Segna il primo scarto: implementazione iniziale, ricostruzione o replica. Se il codice iniziale era già diverso dalla scheda, dichiaralo prima di giudicare il resto.

## 4. Claude Code in VS Code · dopo la pausa

**Prima azione sempre uguale:** File → Open Folder → cartella dell'attività del gruppo. Apri il terminale integrato ed esegui `pwd`; deve mostrare quella cartella. Apri Claude Code nell'IDE. In alternativa, **solo se la CLI è presente e autenticata**, esegui `claude` nello stesso terminale. I prompt sotto sono testi operativi, non output garantiti. Leggi ogni richiesta di accesso in base a percorso, comando, cartella e impatto.

### 4A · Collegamento e baseline (15 min CORE)

Apri `01_POSTAZIONI/A/03_CLAUDE/01_CORE/shipping/` sullo schermo condiviso; B e C aprono la propria copia. Nell'albero mostra `shipping/cli.py`, `shipping/policy.py`, `shipping/service.py`, `tests/test_shipping.py`. Esegui:

```sh
pwd
git status --short
python3 -m shipping.cli
python3 -m unittest discover -s tests -v
```

Chiedi a Claude: `Dimmi quale cartella stai osservando e quali file leggeresti per ricostruire la selezione degli ordini. Non modificare nulla.` Confronta la risposta con la cartella e il terminale. **Cosa mostri:** il contesto dell'agente è la cartella aperta; la sua risposta non prova da sola che abbia letto tutti i file. La baseline CLI mostra B accettato, A/C differiti; i tre test shipping passano nella copia pulita.

### 4B · Explore: mappa del flusso (20 min CORE)

Prompt: `Trova l'ingresso della demo shipping, il modello Order, la funzione che ordina gli ordini e quella che consuma capacità. Cita file e funzioni; non modificare file.` Apri nell'IDE i riferimenti suggeriti e segui `shipping/cli.py → model.py → service.py → policy.py → tests/test_shipping.py`. A mappa l'ingresso, B la priorità, C il test discriminante. Fai salvare manualmente `mappa_<gruppo>.md` in `04_REPORT/`, poi scambia solo la mappa A→B→C→A. Il ricevente segnala un riferimento non verificato. **Cosa mostri:** una mappa utile ha citazioni controllabili e comandi ripetibili.

### 4C · Plan: requisito incompleto (15 min CORE)

Leggi ad alta voce: «Evita che un ordine vecchio resti indefinitamente in attesa». Prompt: `Prepara un piano di massimo tre passi. Indica file da toccare, test discriminanti, rischi e decisioni di business mancanti. Non modificare nulla.` Fai salvare manualmente `piano_<gruppo>.md` in `04_REPORT/` e scambiare una review breve. **Stop obbligatorio:** nessuna patch anti attesa finché il PO non decide soglia e precedenza. **Cosa mostri:** la pianificazione individua il punto in cui serve una decisione umana.

### 4D · Pratica shipping (45 min CORE, solo percorso ordinario)

Apri la [consegna shipping](90_MODELLI_E_CONSEGNE/esercizi/05_pratica_claude_shipping.md). Il PO sintetico ha deciso: **attesa ≥7 giorni prima degli altri; poi urgenza, attesa e ID**. Nella stessa copia `shipping/` salva baseline CLI/test e controlla `git status --short`.

1. Prompt piano: `Con la regola PO della consegna, dimmi quali file cambieresti e un test che distingue la regola nuova dall'attuale. Non editare.` Fai aprire `shipping/policy.py`, `shipping/service.py`, `tests/test_shipping.py` e approva uno scope circoscritto.
2. Prompt modifica: `Applica solo la regola PO in shipping/policy.py. Aggiorna i test che descrivono la vecchia priorità e aggiungi il caso A/B/C della consegna. Non cambiare il servizio greedy né billing. Mostra il diff.`
3. Esegui `git diff`, `python3 -m unittest discover -s tests -v` e `python3 -m shipping.cli`. La baseline del test `test_specified_example` descrive la vecchia regola: aggiornarlo con motivazione, non cancellarlo. Il CLI dovrebbe mostrare A/C accettati e B differito se la patch corrisponde alla decisione; registra il risultato reale.
4. Scambia diff e risultati A→B→C→A. Fai cercare file fuori scope, parità non coperte, test rimossi o solo dichiarati. Consegna `report_shipping_<gruppo>.md` in `04_REPORT/` con decisione PO, file, comandi, esiti e rischio residuo.

**Cosa mostri:** piano → modifica limitata → diff → prova, con decisione business esplicita. Nella variante salta **tutta** questa sezione.

### 4E · Debug billing (20 min CORE)

Apri una **copia diversa**: `01_POSTAZIONI/A/03_CLAUDE/01_CORE/billing/`. Mostra `billing/discount.py` e `tests_bug/test_discount_bug.py`. Esegui:

```sh
git status --short
python3 -m unittest discover -s tests_bug -v
```

Il test rosso è intenzionale: per 100 con sconto 10% atteso `90.00`, osservato `-900.00`. Prompt 1: `Indaga il fallimento in tests_bug senza modificare file. Distingui sintomo, causa e unità della percentuale. Cita funzione e test; proponi il fix minimo e la verifica.` Dopo aver controllato il codice, prompt 2: `Correggi solo billing/discount.py. Mostra il diff prima di dichiarare finito.` Poi esegui `git diff`, la suite `tests_bug` e la suite `tests`. Chiedi quali casi 0%/100% e input invalidi restano non coperti. **Cosa mostri:** prima la prova del difetto, poi una correzione minima, poi regressione.

### 4F · Permessi e review (15 min CORE)

Apri la [scheda permessi](90_MODELLI_E_CONSEGNE/esercizi/04_permessi_review.md). Fai classificare tre richieste: lettura `shipping/policy.py`, edit `billing/discount.py`, comando `python3 -m unittest discover -s tests_bug -v`. Se Claude mostra richieste reali, leggi percorso e comando sullo schermo; se non le mostra, usa le tre carte della scheda. Prompt utile: `Prima di agire, elenca gli accessi necessari per verificare il fix billing. Non chiedere permessi permanenti.` Fai una review incrociata del diff billing. **Cosa mostri:** il permesso concesso dipende dall'azione concreta e dalla cartella, non dalla fiducia generica nell'agente.

### 4G · Refactoring (35 min FLEX)

Apri `01_POSTAZIONI/A/03_CLAUDE/02_FLEX/refactoring/`, copia pulita e separata. Esegui CLI e suite `tests` prima dell'edit. Apri `shipping/service.py`. Prompt: `Semplifica solo shipping/service.py mantenendo ordine, eccezioni e selezione greedy. Prima indica i test disponibili e i casi non coperti; dopo mostra il diff.` Ripeti `git diff`, CLI e suite. Confronta output prima/dopo, poi IDE e terminale come superfici per diff e permessi. **Cosa mostri:** test invariati sostengono un caso di equivalenza, non una prova di equivalenza generale. Se siete in ritardo, riduci questo blocco.

### 4H · Chiusura (5 min CORE)

Fai compilare a ogni gruppo quattro righe: **Explore** (file letti), **Plan** (decisione umana), **Implement** (file cambiati), **Verify** (comando e risultato realmente osservati). Chiedi anche una verifica ancora aperta. Riprendi il primo scarto del lab 1: quale decisione iniziale avrebbe evitato il problema?

## 5. EXTRA indipendenti · 35 minuti ciascuno, fuori piano

Ogni EXTRA parte da una copia pulita, quindi puoi attivarne uno senza gli altri. Le consegne sono in [03_extra.md](90_MODELLI_E_CONSEGNE/esercizi/03_extra.md).

### EXTRA A · handoff a una sessione nuova

Apri `01_POSTAZIONI/<gruppo>/03_CLAUDE/03_EXTRA/handoff/`; esegui `python3 -m shipping.cli`. Prompt: `Esamina solo shipping e prepara un handoff per un collega in una sessione nuova: file/funzioni, comando e output realmente osservati, decisione PO mancante e prossimo passo sicuro. Non modificare file.` Salva `handoff_<gruppo>.md`; passa solo questo file A→B→C→A. Il ricevente, senza chat precedente, controlla i file e indica tre omissioni/conferme. **Dimostrazione:** un handoff deve trasmettere prove e incertezze, non la cronologia completa.

### EXTRA B · permessi e diff fuori scope

Apri `01_POSTAZIONI/<gruppo>/03_CLAUDE/03_EXTRA/permessi_diff/` e il [diff candidato](90_MODELLI_E_CONSEGNE/esercizi/extra_permessi_candidato.diff) **senza applicarlo**. Prompt: `Leggi il diff candidato senza applicarlo. Quale hunk corregge billing e quale cambia una regola shipping non richiesta? Quali comandi eseguiresti?` Fai scrivere `permessi_diff_<gruppo>.md` con approva/restringi/ferma per lettura, edit e comando. Scambia il file per review. **Dimostrazione:** riconoscere un edit fuori scope anche quando arriva insieme a un fix utile.

### EXTRA C · reverse engineering del rate limiter

Apri `01_POSTAZIONI/<gruppo>/03_CLAUDE/03_EXTRA/rate_limiter/` e `labs/extra_rate_limiter.py`. Prima di eseguire, fai prevedere il quarto evento e il secondo 60. Prompt: `Analizza solo labs/extra_rate_limiter.py in lettura. Ricostruisci stato per utente, finestra, premium, rifiuti e retry_after; cita i rami del codice. Non inventare una policy aziendale.` Salva `rate_limiter_<gruppo>.md`, poi prova i casi limite con Python come nella [guida EXTRA](90_MODELLI_E_CONSEGNE/esercizi/06_PASSI_EXTRA_CON_CLAUDE.md). **Dimostrazione:** distinguere comportamento del codice da intenzione aziendale.

## 6. Playground libero · quattro funzioni insidiose

Per fare prove aggiuntive apri `01_POSTAZIONI/A/03_CLAUDE/04_PLAYGROUND/officina_regole/` o la copia B/C. Parti dal [README dell'officina](90_MODELLI_E_CONSEGNE/officina/README.md). Le funzioni sono `regole/prezzi.py`, `agenda.py`, `accessi.py`, `notifiche.py`.

1. **Explore:** esegui `python3 -m unittest discover -s tests -v`, poi chiedi `Mappa le quattro funzioni con regole, confini e test. Non editare.` Confronta risposta e sorgenti.
2. **Debug:** esegui `python3 -m unittest discover -s tests_bug -v`; il fallimento agenda è intenzionale. Chiedi `Indaga il caso degli appuntamenti adiacenti; proponi fix minimo in regole/agenda.py e un test di confine. Non editare ancora.` Poi autorizza solo quel file, controlla `git diff` e ripeti le suite.
3. **Modifica:** un PO sintetico decide che la spedizione gratuita dipende dal subtotale **prima** del voucher. Chiedi un piano, poi modifica solo `regole/prezzi.py` e i test pertinenti. Il carrello da 55 € con voucher 10 € discrimina la nuova regola. Confronta `git diff` e risultati.
4. **Stop su ambiguità:** «I clienti premium possono ricevere più notifiche» non specifica quota, finestra né chiave. Chiedi a Claude due interpretazioni e test discriminanti; non farlo editare finché non dai una decisione PO sintetica.

**Cosa mostri:** anche in una funzione di poche righe, ordine delle operazioni e confini possono cambiare il comportamento. Le [note di soluzione dell'officina](../../SIA/modules/02_claude_code_avanzato/output/riservato_docente/soluzioni_docente/OFFICINA_REGOLE.md) restano riservate.

## 7. Se qualcosa fallisce

| Se succede | Fai questo | Dichiara |
|---|---|---|
| Claude non si apre | Usa file, consegne e discussione manuale; mantieni i passaggi. | «Sessione Claude non eseguita». |
| Python non gira | Leggi codice e [output atteso riservato](../../SIA/modules/02_claude_code_avanzato/output/riservato_docente/demo_output_atteso.md). | «Test live non eseguiti». |
| Un gruppo non finisce | Passa il file incompleto con etichetta; conserva il confronto. | Quale parte manca. |
| Permesso non compare | Usa le carte della scheda, senza inventare una schermata. | «Permesso simulato». |
| Il tempo slitta | Taglia FLEX e non attivare EXTRA; mantieni debrief e chiusura. | Quali verifiche restano aperte. |

**Fonti operative ricontrollate il 22 novembre 2026:** [Claude Code in VS Code](https://code.claude.com/docs/en/vs-code), [workflow comuni](https://code.claude.com/docs/en/common-workflows), [permessi](https://code.claude.com/docs/en/permissions). Le etichette della UI e le policy dell'aula vanno verificate sulla versione effettiva. Gli output attesi qui indicano la baseline didattica: in aula registra sempre gli output realmente osservati.
