"""Testy logiki kalkulatora (python -m pytest ZADANIE2)."""

from decimal import Decimal

import pytest

from ZADANIE2.kalkulator import Kalkulator, formatuj


def wpisz(klawisze, k=None):
    """Naciska kolejne klawisze; 'B' oznacza klawisz cofania (←). Zwraca kalkulator."""
    k = k or Kalkulator()
    for znak in klawisze:
        k.nacisnij("←" if znak == "B" else znak)
    return k


def test_stan_poczatkowy():
    k = Kalkulator()
    assert k.wyswietlacz == "0"
    assert k.historia == []
    assert k.wyrazenie == ""


@pytest.mark.parametrize("klawisze, wynik", [
    ("12+7=", "19"),
    ("2+3*4=", "20"),                 # od lewej do prawej, jak kalkulator kieszonkowy
    ("3-5=", "-2"),
    ("10/4=", "2.5"),
    ("0.1+0.2=", "0.3"),              # liczby dziesietne bez bledow zaokraglen
    ("1/3=", "0.333333333333"),       # 12 cyfr znaczacych
    ("2/3=", "0.666666666667"),
    ("2.5*4=", "10"),
    ("007", "7"),
    ("1..5", "1.5"),
    (".5", "0.5"),
    ("2+*3=", "6"),                   # dwa dzialania pod rzad: liczy sie ostatnie
    ("2+3=*2=", "10"),                # dalsze liczenie od wyniku
    ("5=", "5"),
    ("123BB", "1"),
    ("1BB", "0"),
    ("2+3=B", "5"),                   # wyniku sie nie cofa
])
def test_wyswietlacz(klawisze, wynik):
    assert wpisz(klawisze).wyswietlacz == wynik


def test_nacisnij_zwraca_wyswietlacz():
    k = Kalkulator()
    assert k.nacisnij("4") == "4"
    assert k.nacisnij("2") == "42"


def test_historia():
    k = wpisz("2+3*4=")
    assert k.historia == ["2 + 3 = 5", "5 * 4 = 20"]


def test_wyrazenie():
    k = wpisz("12+")
    assert k.wyrazenie == "12 +"
    wpisz("5", k)
    assert k.wyrazenie == "12 +"
    wpisz("=", k)
    assert k.wyrazenie == ""


def test_dzielenie_przez_zero():
    k = wpisz("7/0=")
    assert k.wyswietlacz == "ERROR"
    assert k.historia[-1] == "7 / 0 = ERROR"
    assert wpisz("+", k).wyswietlacz == "ERROR"      # dzialanie po bledzie jest ignorowane
    assert wpisz("5", k).wyswietlacz == "5"          # cyfra zaczyna od nowa
    assert wpisz("+1=", k).wyswietlacz == "6"


def test_zero_przez_zero():
    assert wpisz("0/0=").wyswietlacz == "ERROR"


def test_kasowanie():
    k = wpisz("12+5")
    assert wpisz("C", k).wyswietlacz == "0"
    assert k.wyrazenie == ""
    assert wpisz("3=", k).wyswietlacz == "3"


def test_nieznany_klawisz():
    with pytest.raises(ValueError):
        Kalkulator().nacisnij("x")


@pytest.mark.parametrize("liczba, tekst", [
    ("100", "100"), ("2.50", "2.5"), ("-0", "0"), ("0.000", "0"), ("-1.20", "-1.2"),
])
def test_formatuj(liczba, tekst):
    assert formatuj(Decimal(liczba)) == tekst
