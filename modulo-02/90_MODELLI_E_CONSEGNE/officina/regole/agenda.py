"""Intervalli di minuti in una giornata sintetica: [inizio, fine)."""


def disponibile(
    occupati: list[tuple[int, int]], inizio: int, fine: int, buffer_minuti: int = 0
) -> bool:
    """Verifica se un nuovo intervallo si può prenotare."""
    if not 0 <= inizio < fine <= 1440 or buffer_minuti < 0:
        raise ValueError("intervallo o buffer non valido")
    for da, a in occupati:
        if not 0 <= da < a <= 1440:
            raise ValueError("intervallo occupato non valido")
        if inizio <= a + buffer_minuti and da <= fine + buffer_minuti:
            return False
    return True
