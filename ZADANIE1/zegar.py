"""
Logika zegara i kalendarza. Ten modul nie korzysta z tkinter, dzieki czemu da sie go testowac.
Uzupelnij funkcje oznaczone '# tu kod'; testy: python -m pytest ZADANIE1
"""

import calendar
import math
from datetime import date

DNI = ["poniedziałek", "wtorek", "środa", "czwartek", "piątek", "sobota", "niedziela"]

# dopelniacz ("23 grudnia") do opisu dnia i mianownik ("grudzień 2026") do naglowka kalendarza
MIESIACE = ["stycznia", "lutego", "marca", "kwietnia", "maja", "czerwca", "lipca", "sierpnia",
            "września", "października", "listopada", "grudnia"]
NAZWY_MIESIECY = ["styczeń", "luty", "marzec", "kwiecień", "maj", "czerwiec", "lipiec", "sierpień",
                  "wrzesień", "październik", "listopad", "grudzień"]

STREFY = {
    "Kraków": "Europe/Warsaw",
    "Londyn": "Europe/London",
    "Nowy Jork": "America/New_York",
    "Tokio": "Asia/Tokyo",
    "Sydney": "Australia/Sydney",
}


def katy_wskazowek(godz, minuty, sekundy):
    """Katy wskazowek (godzinowej, minutowej, sekundowej) w stopniach, jako krotka trzech liczb.

    Kat liczymy od godziny 12, zgodnie z ruchem wskazowek zegara. Wskazowka godzinowa
    i minutowa przesuwaja sie plynnie, sekundowa skacze co sekunde.
    """
    # tu kod


def koniec_wskazowki(x0, y0, dlugosc, kat):
    """Wspolrzedne (x, y) konca wskazowki o danej dlugosci i kacie, zaczepionej w punkcie (x0, y0).

    Os y na Canvas biegnie w dol, dlatego dla kata 0 (godzina 12) koniec ma mniejsze y.
    """
    # tu kod


def siatka_miesiaca(rok, miesiac):
    """Tygodnie miesiaca jako lista list po 7 liczb, od poniedzialku; 0 to dzien spoza miesiaca."""
    # tu kod


def kiedy(dzien, dzis):
    """'dziś', 'jutro', 'wczoraj', 'za N dni' albo 'N dni temu'."""
    # tu kod


def data_slownie(dzien):
    """Np. 'wtorek, 29 grudnia 2026'."""
    # tu kod


def opis_dnia(dzien, dzis):
    """Np. 'wtorek, 29 grudnia 2026 · 363. dzień roku · tydzień 53 · za 12 dni' (tydzien wedlug ISO)."""
    # tu kod


def nastepny_miesiac(rok, miesiac, krok):
    """Krotka (rok, miesiac) przesunieta o krok miesiecy (krok moze byc ujemny)."""
    # tu kod
