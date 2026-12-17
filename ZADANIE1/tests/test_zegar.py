"""Testy logiki zegara i kalendarza (python -m pytest ZADANIE1)."""

from datetime import date

import pytest

from ZADANIE1.zegar import (data_slownie, katy_wskazowek, koniec_wskazowki, kiedy, nastepny_miesiac, opis_dnia,
                            siatka_miesiaca)


@pytest.mark.parametrize("czas, katy", [
    ((12, 0, 0), (0, 0, 0)),
    ((3, 0, 0), (90, 0, 0)),
    ((15, 0, 0), (90, 0, 0)),
    ((6, 30, 0), (195, 180, 0)),
    ((0, 0, 30), (0.25, 3, 180)),
    ((9, 45, 15), (292.625, 271.5, 90)),
])
def test_katy_wskazowek(czas, katy):
    assert katy_wskazowek(*czas) == pytest.approx(katy)


@pytest.mark.parametrize("kat, koniec", [
    (0, (100, 50)),
    (90, (150, 100)),
    (180, (100, 150)),
    (270, (50, 100)),
    (45, (100 + 50 / 2 ** 0.5, 100 - 50 / 2 ** 0.5)),
])
def test_koniec_wskazowki(kat, koniec):
    assert koniec_wskazowki(100, 100, 50, kat) == pytest.approx(koniec)


def test_siatka_grudnia_2026():
    siatka = siatka_miesiaca(2026, 12)
    assert all(len(tydzien) == 7 for tydzien in siatka)
    assert siatka[0] == [0, 1, 2, 3, 4, 5, 6]          # 1 grudnia 2026 to wtorek
    assert siatka[-1][:4] == [28, 29, 30, 31]
    assert sorted(d for t in siatka for d in t if d) == list(range(1, 32))


def test_siatka_lutego_2027():
    siatka = siatka_miesiaca(2027, 2)
    assert siatka[0] == [1, 2, 3, 4, 5, 6, 7]           # 1 lutego 2027 to poniedzialek
    assert len(siatka) == 4


@pytest.mark.parametrize("dzien, oczekiwane", [
    (date(2026, 12, 17), "dziś"),
    (date(2026, 12, 18), "jutro"),
    (date(2026, 12, 16), "wczoraj"),
    (date(2026, 12, 29), "za 12 dni"),
    (date(2026, 12, 1), "16 dni temu"),
])
def test_kiedy(dzien, oczekiwane):
    assert kiedy(dzien, date(2026, 12, 17)) == oczekiwane


@pytest.mark.parametrize("dzien, tekst", [
    (date(2026, 12, 29), "wtorek, 29 grudnia 2026"),
    (date(2027, 3, 1), "poniedziałek, 1 marca 2027"),
    (date(2027, 10, 3), "niedziela, 3 października 2027"),
])
def test_data_slownie(dzien, tekst):
    assert data_slownie(dzien) == tekst


def test_opis_dnia():
    assert (opis_dnia(date(2026, 12, 29), date(2026, 12, 17))
            == "wtorek, 29 grudnia 2026 · 363. dzień roku · tydzień 53 · za 12 dni")


def test_opis_dnia_poczatek_roku():
    # 1 stycznia 2027 to piatek, ale wedlug ISO nalezy jeszcze do 53. tygodnia 2026 roku
    assert (opis_dnia(date(2027, 1, 1), date(2027, 1, 1))
            == "piątek, 1 stycznia 2027 · 1. dzień roku · tydzień 53 · dziś")


@pytest.mark.parametrize("start, krok, wynik", [
    ((2026, 12), 1, (2027, 1)),
    ((2027, 1), -1, (2026, 12)),
    ((2026, 5), 0, (2026, 5)),
    ((2026, 3), 14, (2027, 5)),
])
def test_nastepny_miesiac(start, krok, wynik):
    assert nastepny_miesiac(*start, krok) == wynik
