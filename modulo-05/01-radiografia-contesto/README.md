# Lab 1 · Radiografia del contesto

**Obiettivo:** misurare quanto spazio occupa il contesto all'avvio, dopo una lettura pesante e dopo `/clear`.

## Passi

1. Nella copia del progetto avvia `claude` e scrivi `/context`.
2. Chiedi: `leggi logs/app.log e dimmi di che tipo di applicazione è il log`, poi di nuovo `/context`.
3. Scrivi `/usage` e annota il costo o il consumo della sessione.
4. `/clear`, poi `/context`.

## Annota qui

| Momento | Token totali | Voce più pesante | Note |
|---|---|---|---|
| All'avvio | | | |
| Dopo la lettura del log | | | |
| Dopo /clear | | | |

Tieni questa tabella: è il riferimento "prima" per il Lab 2 e per il progetto finale.

## Cosa osservare

- All'avvio la voce dei file di memoria include il CLAUDE.md gonfio.
- Dopo la lettura del log sale la voce dei messaggi. Claude potrebbe leggere solo una parte del file o usare `grep`: va bene, ne parliamo nel Lab 9.
- `/clear` inizia una sessione nuova. Per ritrovare quella vecchia: `/rename` prima, `/resume` dopo.
