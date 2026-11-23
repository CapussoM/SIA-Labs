# Condizioni deboli e condizioni solide

Una buona condizione per `/goal` ha tre parti: un traguardo misurabile, una prova dichiarata (quale comando, quale output) e i vincoli, più un limite di turni. Il valutatore legge solo la conversazione, non esegue comandi.

Classifica ogni condizione come **solida** o **debole**. Per le deboli, riscrivila.

- `/goal sistema il progetto`
- `/goal python3 -m unittest discover -s tests esce con 0 e nessun file di test è cancellato`
- `/goal rendi il codice più pulito`
- `/goal ogni funzione in analytics.py ha una docstring e i test passano, oppure fermati dopo 10 turni`
- `/goal il server funziona`
- `/goal grep "print(" su middleware.py non trova nulla e il logging usa il modulo logging`
- `/goal tutti i bug sono corretti`
- `/goal GET /artists/99/albums restituisce 404 in un test unittest che passa, senza modificare app.py`

**Domanda:** perché «il server funziona» non basta, anche se a te sembra chiaro? Cosa dovrebbe comparire nella conversazione perché il valutatore possa dire «raggiunto»?
