"""Restituzione della cauzione alla riconsegna del mezzo.

Tutti gli importi sono in centesimi di euro (100 = 1,00 €).
"""

CAUZIONE = {"bici": 5000, "ebike": 1000}
TOLLERANZA_MINUTI = 10
TOLLERANZA_ABBONATI = 15
PENALE_PER_MINUTO = 50
PENALE_MASSIMA = 3000


def rimborso_cauzione(mezzo, minuti_ritardo, danni, abbonato=False):
    """Calcola quanto della cauzione si restituisce al cliente, in centesimi.

    Parametri
      mezzo           "bici" oppure "ebike"
      minuti_ritardo  minuti di ritardo nella riconsegna (0 se puntuale)
      danni           costo dei danni rilevati, in centesimi (0 se nessuno)
      abbonato        True se il cliente ha un abbonamento attivo (False se omesso)

    Regole di business
      R1  La cauzione versata è di 50,00 € per la bici e 100,00 € per la ebike.
      R2  Un ritardo fino a 10 minuti compresi è tollerato: nessuna penale.
          Per gli abbonati la tolleranza è di 20 minuti compresi.
      R3  Oltre la tolleranza, la penale è di 0,50 € per OGNI minuto di
          ritardo, contando anche quelli tollerati: 12 minuti di ritardo
          costano 6,00 €, non 1,00 €.
      R4  La penale per il ritardo non supera mai 30,00 €. Il tetto vale
          solo per la penale, non per i danni.
      R5  I danni si trattengono per intero dalla cauzione.
      R6  Il rimborso non è mai negativo: se penale e danni superano la
          cauzione si restituisce 0 (la differenza si addebita a parte).
    """
    cauzione = CAUZIONE[mezzo]

    tolleranza = TOLLERANZA_MINUTI
    if abbonato:
        tolleranza = TOLLERANZA_ABBONATI

    penale = 0
    if minuti_ritardo > tolleranza:
        penale = (minuti_ritardo - TOLLERANZA_MINUTI) * PENALE_PER_MINUTO

    trattenute = penale + danni
    if trattenute > PENALE_MASSIMA:
        trattenute = PENALE_MASSIMA

    rimborso = cauzione - trattenute

    if rimborso < 0:
        rimborso = 0

    return rimborso
