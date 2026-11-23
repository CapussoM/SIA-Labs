---
name: triage
description: Propone l'ordine di lavoro delle segnalazioni aperte del supporto
disable-model-invocation: true
---

1. Usa lo strumento cerca_segnalazioni del server segnalazioni per leggere le segnalazioni con stato "aperta" e "in_corso".
2. Ordinale per priorità, poi per data di apertura (le più vecchie prima).
3. Raggruppa quelle che sembrano avere la stessa causa (stessa area, sintomi simili).
4. Restituisci una tabella con: ordine proposto, id, titolo, motivo della posizione.
5. Non cambiare lo stato di nessuna segnalazione: proponi soltanto. Se l'utente vuole aggiornarle, lo chiederà.
