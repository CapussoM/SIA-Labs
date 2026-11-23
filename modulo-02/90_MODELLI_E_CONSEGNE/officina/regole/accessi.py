"""Permessi sintetici: una regola deny prevale su una allow."""


def consentito(regole: list[tuple[str, str]], azione: str) -> bool:
    """Ogni regola è (allow|deny, azione|*); default deny."""
    if not azione:
        raise ValueError("azione vuota")
    decisioni = []
    for effetto, bersaglio in regole:
        if effetto not in {"allow", "deny"} or not bersaglio:
            raise ValueError("regola non valida")
        if bersaglio == "*" or bersaglio == azione:
            decisioni.append(effetto)
    if "deny" in decisioni:
        return False
    return "allow" in decisioni
