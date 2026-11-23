"""Deduplica sintetica in ordine cronologico, per chiave."""


def invii_ammessi(eventi: list[tuple[str, int]], finestra_secondi: int = 600) -> list[bool]:
    """Restituisce una decisione per evento; il rifiuto non aggiorna lo stato."""
    if finestra_secondi <= 0:
        raise ValueError("finestra non positiva")
    ultimo_invio: dict[str, int] = {}
    risultato: list[bool] = []
    precedente = -1
    for chiave, secondo in eventi:
        if not chiave or secondo < 0 or secondo < precedente:
            raise ValueError("evento non valido o fuori ordine")
        precedente = secondo
        ammesso = chiave not in ultimo_invio or secondo - ultimo_invio[chiave] >= finestra_secondi
        risultato.append(ammesso)
        if ammesso:
            ultimo_invio[chiave] = secondo
    return risultato
