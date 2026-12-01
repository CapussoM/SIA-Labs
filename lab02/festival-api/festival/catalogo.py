"""Line-up del festival e informazioni sui settori."""

LINEUP = {
    'VEN': ['The Paper Kites', 'Sofia Varela', 'Nord Est Brass Band', 'Lumen Drive'],
    'SAB': ['Orchestra Fantasma', 'Kiko & The Waves', 'Margherita Blu', 'Low Tide Club', 'DJ Ferro'],
    'DOM': ['Coro Valle Aurea', 'Bianca Neve Trio', 'The Last Ferry', 'Ruggine'],
}

SETTORI = {
    'PRATO': {'descrizione': 'Area in piedi davanti al palco principale', 'capienza': 12000},
    'TRIBUNA': {'descrizione': 'Posto a sedere numerato in tribuna coperta', 'capienza': 3500},
    'VIP': {'descrizione': 'Area riservata con open bar e accesso al backstage tour', 'capienza': 400},
}


def artisti_della_giornata(giornata):
    return list(LINEUP.get(giornata, []))


def capienza(settore):
    return SETTORI[settore]['capienza']


def cerca_artista(nome):
    """Restituisce la giornata in cui suona un artista, o None."""
    nome = nome.strip().lower()
    for giornata, artisti in LINEUP.items():
        if any(a.lower() == nome for a in artisti):
            return giornata
    return None
