# Laboratorio 1 · Requisiti → codice → requisiti · 45 minuti

Tre catene parallele, gruppi **A = 2, B = 2, C = 3**. Il docente dà a ciascun gruppo una challenge diversa. Ogni gruppo definisce i requisiti della propria challenge: le regole non sono già decise. Si lavora su dati sintetici, con Python e AI se disponibili. Non ci sono domande orali tra gruppi durante i passaggi.

| Passaggio | Tempo | Gruppo A | Gruppo B | Gruppo C |
|---|---:|---|---|---|
| 1 · Product Owner | 12 min | Definisce inventario | Definisce appuntamenti | Definisce spedizioni |
| 2 · Developer | 17 min | Implementa requisiti C | Implementa requisiti A | Implementa requisiti B |
| 3 · Analyst | 10 min | Ricostruisce codice C (appuntamenti) | Ricostruisce codice A (spedizioni) | Ricostruisce codice B (inventario) |
| Confronto | 6 min | Mostra un test della propria intenzione | Mostra un test della propria intenzione | Mostra un test della propria intenzione |

**Passaggi:** A → B → C → A. Il PO scrive `01_requisiti_<caso>.md` con il modello sotto e conserva per sé 3–5 casi di test basati sull'intenzione originaria. Al minuto 12 passa **solo il requisito scritto**. Il developer crea `02_codice_<caso>.py` e `02_assunzioni_<caso>.md`; non chiede chiarimenti. Al minuto 29 passa **solo il codice**. L'analyst crea `03_ricostruzione_<caso>.md` senza vedere challenge, requisito o assunzioni. Al confronto si aprono gli artefatti e si cerca la prima divergenza fra intenzione, specifica scritta, comportamento e ricostruzione.

## Modello PO

- Obiettivo:
- Input e formato:
- Regole di business decise dal gruppo:
- Eccezioni e casi limite:
- Output e formato:
- 2 esempi con risultato atteso:
- Decisioni che il gruppo ha preso senza conferma esterna:

## Modello analyst

- Comportamento osservabile, con riferimento alla funzione o al ramo:
- Ipotesi non dimostrabili dal solo codice:
- Un input che distingue due interpretazioni:

**Consegna:** per ogni catena, i tre file e un test discriminante. Se non si riesce a completare il codice, consegnare la parte funzionante e segnare esplicitamente cosa manca. Il confronto resta obbligatorio.
