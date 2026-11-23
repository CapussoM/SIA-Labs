# CORE · Laboratorio 1 passo per passo · 45 minuti

**Obiettivo:** vedere come cambiano le informazioni passando da intenzione a requisito scritto, poi a codice, poi a requisito ricostruito. I gruppi A=2, B=2, C=3 lavorano in parallelo. [Consegna sintetica](01_telefono_requisiti.md). Il docente distribuisce a ciascun PO una challenge diversa: A inventario, B appuntamenti, C spedizioni. Non è una specifica già chiusa.

## Prima del timer · preparazione del gruppo

1. Aprire la cartella locale assegnata dal docente; non aprire quella degli altri gruppi.
2. Nominare una persona che scrive e una che controlla le decisioni. In C la terza registra passaggi e casi limite; ruotare chi scrive alla fase successiva.
3. Preparare il file del **ruolo corrente** nella cartella della fase. Il docente crea cartelle di passaggio isolate: il developer deve ricevere soltanto il requisito; l’analyst soltanto il codice. Non tenere challenge e artefatti precedenti nella cartella che aprirà l’analyst.

## 0–12 min · tutti Product Owner della propria challenge

1. Leggere la challenge ricevuta. Decidere **voi** le regole: precedenza, confini, eccezioni, output. Non chiedere al docente quale sia la scelta «corretta».
2. Compilare `01_requisiti_<caso>.md`: obiettivo, input, regole, casi limite, formato dell'output, due esempi con risultato atteso. Scrivere le scelte che avete fatto senza conferma esterna.
3. Tenere in un file personale `test_intenzione_<caso>.md` **3–5 test** basati su ciò che avete davvero in mente. Non passare questo file con i requisiti.
4. Se usate Claude per aiutare a mettere in ordine il testo, consegnate soltanto regole deliberate e controllate dal gruppo. Esempio di richiesta operativa: «Elenca le decisioni che il nostro testo lascia aperte; non scegliere tu la policy». Rileggete e decidete voi.
5. **Al minuto 12**, passare **solo** `01_requisiti_<caso>.md`: A→B, B→C, C→A. Trattenere challenge e test dell'intenzione.

## 12–29 min · tutti Developer su requisiti altrui

1. Aprire **solo** il requisito ricevuto in una cartella vuota o isolata. Non cercare la challenge del PO e non chiedere chiarimenti a voce.
2. Individuare firma, input e output richiesti. Se manca una regola, scrivere una scelta in `02_assunzioni_<caso>.md` prima di implementarla.
3. Se usate Claude Code, aprire quella cartella nell'IDE e dare questa istruzione operativa, adattando il nome del file: «Leggi solo `01_requisiti_<caso>.md`. Implementa la funzione richiesta in `02_codice_<caso>.py` usando Python standard. Se il testo è ambiguo, indica le assunzioni prima di modificare. Non aggiungere regole di business non dichiarate. Mostrami i file che intendi creare». Esaminare ogni richiesta di accesso prima di approvarla.
4. Leggere il codice prodotto. Eseguire almeno uno dei due esempi del requisito, se il tempo e l'ambiente lo permettono. Annotare comando, output o «non eseguito».
5. **Al minuto 29**, passare **solo** `02_codice_<caso>.py` nello stesso verso A→B→C→A. Trattenere requisito e assunzioni.

## 29–39 min · tutti Analyst su codice di un terzo gruppo

1. Aprire **solo** il codice ricevuto. Non leggere challenge, requisiti né file di assunzioni.
2. Ricostruire in `03_ricostruzione_<caso>.md`: firma, output, ordine delle regole, casi limite osservabili e punti non deducibili dal codice.
3. Se usate Claude Code: «Analizza solo `02_codice_<caso>.py` in lettura. Descrivi il comportamento osservabile citando funzioni e condizioni. Separa fatti del codice da ipotesi sul business. Non cercare il requisito originale e non modificare file». Confrontare la risposta con il codice.
4. Scrivere un input che potrebbe distinguere due interpretazioni. Segnare se è stato realmente eseguito.
5. **Al minuto 39**, consegnare la ricostruzione al docente. Non correggerla dopo aver visto il requisito originale.

## 39–45 min · confronto

| Caso | PO | Developer | Analyst |
|---|---|---|---|
| Inventario | A | B | C |
| Appuntamenti | B | C | A |
| Spedizioni | C | A | B |

1. Aprire nell'ordine **test dell'intenzione → requisito scritto → codice e assunzioni → ricostruzione**.
2. Eseguire, se possibile, un test del PO che distingua intenzione e implementazione; scrivere atteso, osservato e comando. Se non si riesce, dire «non eseguito».
3. Individuare il **primo** passaggio in cui è cambiata l'informazione. Il developer può aver seguito un requisito incompleto; l'analyst può aver descritto fedelmente un codice che non corrisponde all'intenzione.
4. Consegnare `04_confronto_<caso>.md`: prima divergenza, prova e domanda rimasta aperta.

**Se Claude Code non funziona:** scrivere il codice manualmente o pseudocodice eseguibile e completare gli stessi quattro artefatti. Se il tempo scade, passare il file incompleto segnalandolo; il confronto resta parte dell'esercizio.
