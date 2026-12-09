"""Controllo dei codici delle tessere BiciCittà."""


def tessera_valida(codice):
    """Dice se un codice tessera è valido (True) oppure no (False).

    Parametri
      codice  il codice scritto dal cliente o letto dal lettore, come testo

    Regole di business
      R1  Formato: "BC-", poi 6 cifre, poi "-", poi una lettera di
          controllo. In tutto 11 caratteri. Esempio: BC-123456-V
      R2  La lettera di controllo si calcola così: si sommano TUTTE le 6
          cifre, si prende il resto della divisione per 26 e lo si
          converte in lettera (0 = A, 1 = B, ..., 25 = Z).
          Esempio: 1+2+3+4+5+6 = 21 -> V, quindi BC-123456-V è valido.
      R3  Maiuscole e minuscole sono equivalenti: bc-123456-v è valido.
      R4  Gli spazi all'inizio e alla fine si ignorano (spesso il codice
          viene copiato da un'email o da un foglio di calcolo).
      R5  Qualsiasi altro formato non è valido: la funzione restituisce
          False e non solleva errori.
      R6  BC-000000-A è il codice di prova del costruttore dei lettori:
          ha la lettera giusta, ma non è mai una tessera valida.
    """
    codice = codice.strip().upper()

    if len(codice) != 11:
        return False
    if codice[0:3] != "BC-":
        return False

    cifre = codice[3:9]
    if not cifre.isdigit():
        return False
    if codice[9] != "-":
        return False
    if cifre == "000000":
        return False

    somma = 0
    for i in range(0, 6):
        somma = somma + int(cifre[i])

    lettera_attesa = chr(ord("A") + somma % 26)
    return codice[10] == lettera_attesa
