---
name: migrazione-db
description: Crea e verifica una migrazione del database del negozio. Usala quando l'utente chiede di modificare lo schema del database o scrivere una migrazione.
---

# Migrazione del database

1. Crea `scripts/migrazioni/AAAAMMGG_descrizione.sql` con la data di oggi
2. Scrivi sempre anche la migrazione inversa, in `AAAAMMGG_descrizione.down.sql`
3. Indica all'utente come provarla su una copia del database di sviluppo e misurarne la durata
4. Se dura più di un minuto, segnala che va pianificata fuori orario
5. Ricorda i passi manuali: revisione di un collega del team dati, esecuzione in staging, verifica delle query più frequenti, produzione, nota nel registro delle migrazioni

Non eseguire mai migrazioni su staging o produzione: prepara i file e le istruzioni.
