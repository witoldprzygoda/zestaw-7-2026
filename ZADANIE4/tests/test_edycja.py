"""Testy operacji na obrazach (python -m pytest ZADANIE4). Korzystaja z malych, sztucznych obrazkow."""

import pytest
from PIL import Image

from ZADANIE4.edycja import (FILTRY, Historia, histogram_rgb, lustro, negatyw, obrot_w_prawo, przeskaluj, sepia,
                             skala_szarosci)


def piksel(kolor):
    return Image.new("RGB", (1, 1), kolor)


def czerwony_rog(szer=3, wys=2):
    """Czarny obraz z czerwonym pikselem w lewym gornym rogu."""
    obraz = Image.new("RGB", (szer, wys))
    obraz.putpixel((0, 0), (255, 0, 0))
    return obraz


def gdzie_czerwony(obraz):
    return [(x, y) for y in range(obraz.height) for x in range(obraz.width) if obraz.getpixel((x, y)) == (255, 0, 0)]


@pytest.mark.parametrize("kolor, szary", [((255, 0, 0), 76), ((0, 255, 0), 150), ((10, 20, 30), 18)])
def test_skala_szarosci(kolor, szary):
    wynik = skala_szarosci(piksel(kolor))
    assert wynik.mode == "RGB"
    assert wynik.getpixel((0, 0)) == (szary, szary, szary)


@pytest.mark.parametrize("kolor, brazowy", [
    ((100, 100, 100), (135, 120, 94)),
    ((50, 100, 150), (125, 111, 87)),
    ((255, 255, 255), (255, 255, 239)),      # wartosci ponad 255 sa obcinane
    ((0, 0, 0), (0, 0, 0)),
])
def test_sepia(kolor, brazowy):
    assert sepia(piksel(kolor)).getpixel((0, 0)) == pytest.approx(brazowy, abs=1)


def test_negatyw():
    assert negatyw(piksel((10, 20, 30))).getpixel((0, 0)) == (245, 235, 225)


def test_obrot_w_prawo():
    wynik = obrot_w_prawo(czerwony_rog())
    assert wynik.size == (2, 3)
    assert gdzie_czerwony(wynik) == [(1, 0)]          # lewy gorny rog przechodzi w prawy gorny


def test_lustro():
    assert gdzie_czerwony(lustro(czerwony_rog())) == [(2, 0)]


def test_filtry():
    assert list(FILTRY) == ["Skala szarości", "Sepia", "Negatyw", "Rozmycie", "Wyostrzenie",
                            "Kontury", "Lustro", "Obrót w prawo"]
    obraz = Image.new("RGB", (40, 30), (90, 160, 220))
    for nazwa, filtr in FILTRY.items():
        wynik = filtr(obraz)
        assert wynik.mode == "RGB", nazwa
        assert wynik.size == ((30, 40) if nazwa == "Obrót w prawo" else (40, 30)), nazwa
        assert obraz.getpixel((0, 0)) == (90, 160, 220), f"{nazwa} zmienil oryginal"


@pytest.mark.parametrize("rozmiar, procent, wynik", [
    ((200, 100), 50, (100, 50)),
    ((200, 100), 100, (200, 100)),
    ((333, 201), 150, (500, 302)),
    ((50, 50), 1, (1, 1)),                    # co najmniej 1 piksel
])
def test_przeskaluj(rozmiar, procent, wynik):
    assert przeskaluj(Image.new("RGB", rozmiar), procent).size == wynik


def test_histogram_rgb():
    obraz = Image.new("RGB", (2, 2))
    obraz.putpixel((0, 0), (255, 0, 0))
    obraz.putpixel((1, 0), (255, 0, 0))
    obraz.putpixel((0, 1), (0, 128, 0))
    r, g, b = histogram_rgb(obraz)
    assert len(r) == len(g) == len(b) == 256
    assert r[255] == 2 and r[0] == 2
    assert g[128] == 1 and g[0] == 3
    assert b[0] == 4
    assert sum(r) == sum(g) == sum(b) == 4


def test_histogram_obrazu_szarego():
    r, g, b = histogram_rgb(Image.new("L", (5, 4), 77))
    assert r[77] == g[77] == b[77] == 20


def test_historia_cofa_w_odwrotnej_kolejnosci():
    h = Historia()
    a, b = piksel((1, 1, 1)), piksel((2, 2, 2))
    h.zapamietaj(a)
    h.zapamietaj(b)
    assert len(h) == 2
    assert h.cofnij() is b
    assert h.cofnij() is a
    assert h.cofnij() is None
    assert len(h) == 0


def test_historia_limit():
    h = Historia(limit=3)
    obrazy = [piksel((i, i, i)) for i in range(5)]
    for o in obrazy:
        h.zapamietaj(o)
    assert len(h) == 3
    assert [h.cofnij() for _ in range(3)] == [obrazy[4], obrazy[3], obrazy[2]]


def test_historia_wyczysc():
    h = Historia()
    h.zapamietaj(piksel((0, 0, 0)))
    h.wyczysc()
    assert len(h) == 0 and h.cofnij() is None
