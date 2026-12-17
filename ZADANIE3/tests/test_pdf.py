"""Testy operacji na PDF (python -m pytest ZADANIE3). Korzystaja z pliku przyklad.pdf."""

from pathlib import Path

import pytest

from ZADANIE3.pdf_narzedzia import obraz_strony, odmiana, otworz, podsumowanie, wyszukaj

PRZYKLAD = Path(__file__).parent.parent / "przyklad.pdf"


@pytest.fixture(scope="module")
def dokument():
    dok = otworz(PRZYKLAD)
    yield dok
    dok.close()


def test_liczba_stron(dokument):
    assert len(dokument) == 4


@pytest.mark.parametrize("zoom, rozmiar", [(1.0, (595, 842)), (2.0, (1190, 1684)), (0.5, (298, 421))])
def test_obraz_strony(dokument, zoom, rozmiar):
    szer, wys, dane = obraz_strony(dokument, 0, zoom)
    assert (szer, wys) == rozmiar
    assert dane.startswith(b"P6")
    assert len(dane) > szer * wys * 3


@pytest.mark.parametrize("fraza, trafienia", [
    ("Python", {0: 4, 2: 3}),         # takze 'Pythonie' i tytuly stron
    ("python", {0: 4, 2: 3}),         # wielkosc liter lacinskich bez znaczenia
    ("CERN", {2: 1}),
    ("NumPy", {1: 1}),
    ("język", {0: 1, 2: 2}),
    ("kwantowy", {}),
])
def test_wyszukaj_liczba_trafien(dokument, fraza, trafienia):
    wyniki = wyszukaj(dokument, fraza)
    assert {nr: len(p) for nr, p in wyniki.items()} == trafienia


def test_wyszukaj_prostokaty(dokument):
    (x0, y0, x1, y1), = wyszukaj(dokument, "CERN")[2]
    assert 0 < x0 < x1 < 595 and 0 < y0 < y1 < 842
    assert x1 - x0 == pytest.approx(36, abs=6)       # slowo 'CERN' ma ok. 36 pt szerokosci
    assert 100 < y0 < 140                             # pierwszy wiersz tekstu na stronie 3


@pytest.mark.parametrize("fraza", ["", "   "])
def test_wyszukaj_pusta_fraza(dokument, fraza):
    assert wyszukaj(dokument, fraza) == {}


@pytest.mark.parametrize("n, slowo", [
    (1, "trafienie"), (2, "trafienia"), (4, "trafienia"), (5, "trafień"), (11, "trafień"),
    (12, "trafień"), (14, "trafień"), (21, "trafień"), (22, "trafienia"), (112, "trafień"), (124, "trafienia"),
])
def test_odmiana(n, slowo):
    assert odmiana(n, "trafienie", "trafienia", "trafień") == slowo


@pytest.mark.parametrize("wyniki, opis", [
    ({}, "brak trafień"),
    ({2: [(0, 0, 1, 1)]}, "1 trafienie na stronie 3"),
    ({0: [(0, 0, 1, 1)] * 4, 2: [(0, 0, 1, 1)] * 3}, "7 trafień na stronach 1, 3"),
    ({3: [(0, 0, 1, 1)], 0: [(0, 0, 1, 1)] * 2}, "3 trafienia na stronach 1, 4"),
])
def test_podsumowanie(wyniki, opis):
    assert podsumowanie(wyniki) == opis


def test_podsumowanie_prawdziwego_wyszukiwania(dokument):
    assert podsumowanie(wyszukaj(dokument, "Python")) == "7 trafień na stronach 1, 3"
