"""Laat oude aanroepen van roulette het spel uit de games-map gebruiken."""

from decimal import Decimal

from games.roulette import play_roulette


def SpeelRoulette(Speelsaldo, Voornaam, Achternaam):
    """Geef het saldo en de naam uit de oude aanroep door aan het spel."""
    name = Voornaam + " " + Achternaam
    return play_roulette(Speelsaldo, name)


if __name__ == "__main__":
    play_roulette(Decimal("50.00"), "Jan Janssen")
