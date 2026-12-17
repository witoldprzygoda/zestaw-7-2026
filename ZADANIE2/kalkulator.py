"""
Logika kalkulatora, niezalezna od okna. Okno (tkinter albo customtkinter) tylko przekazuje
nacisniete klawisze do metody nacisnij() i pokazuje to, co zwroci.
Uzupelnij miejsca oznaczone '# tu kod'; testy: python -m pytest ZADANIE2
"""

from decimal import Decimal, DivisionByZero, InvalidOperation, localcontext

PRECYZJA = 12          # cyfry znaczace wyniku

DZIALANIA = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: a / b,
}
CYFRY = set("0123456789")


def formatuj(liczba):
    """Liczba Decimal jako tekst bez zbednych zer: 2.50 -> '2.5', 1E+2 -> '100', -0 -> '0'."""
    # tu kod


class Kalkulator:
    """Prosty kalkulator liczacy od lewej do prawej (2 + 3 * 4 = 20), jak kalkulator kieszonkowy."""

    def __init__(self):
        self.historia = []         # napisy w rodzaju '2 + 3 = 5'
        self.wyczysc()

    def wyczysc(self):
        self.wyswietlacz = "0"
        self._lewa = None          # lewy argument czekajacego dzialania (Decimal)
        self._dzialanie = None     # "+", "-", "*" albo "/"
        self._nowa_liczba = True   # kolejna cyfra zaczyna nowa liczbe
        self._blad = False         # po dzieleniu przez zero

    @property
    def wyrazenie(self):
        """Czekajace dzialanie do pokazania nad wyswietlaczem, np. '12 +'; pusty tekst, gdy go brak."""
        # tu kod

    def nacisnij(self, klawisz):
        """Obsluguje jeden klawisz: 0-9, '.', '+', '-', '*', '/', '=', 'C', '←'. Zwraca wyswietlacz.

        Nieznany klawisz zglasza ValueError. Wynik liczymy na liczbach Decimal z dokladnoscia
        PRECYZJA cyfr znaczacych; dzielenie przez zero daje na wyswietlaczu 'ERROR'.
        """
        # tu kod (metody pomocnicze, np. _cyfra, _wybierz_dzialanie, _oblicz, mile widziane)
