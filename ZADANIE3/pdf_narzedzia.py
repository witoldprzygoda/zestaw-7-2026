"""
Operacje na dokumencie PDF (biblioteka PyMuPDF), niezalezne od okna, dzieki czemu da sie je testowac.
Uzupelnij funkcje oznaczone '# tu kod'; testy: python -m pytest ZADANIE3
"""

import pymupdf


def otworz(sciezka):
    """Otwiera plik PDF i zwraca dokument PyMuPDF."""
    return pymupdf.open(sciezka)


def obraz_strony(dokument, nr, zoom=1.0):
    """Strona nr (liczona od 0) jako obraz w formacie PPM: zwraca (szerokosc, wysokosc, dane).

    Przy zoom = 1 jeden punkt PDF (1/72 cala) to jeden piksel. Dane PPM tkinter wczytuje
    bezposrednio: tk.PhotoImage(data=dane).
    """
    pix = dokument[nr].get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), alpha=False)
    return pix.width, pix.height, pix.tobytes("ppm")


def wyszukaj(dokument, fraza):
    """Slownik {nr_strony: [(x0, y0, x1, y1), ...]} z prostokatami trafien, tylko dla stron z trafieniami.

    Strony liczone od 0, wspolrzedne w punktach PDF. Pusta fraza (lub same spacje) daje pusty slownik.
    """
    # tu kod


def odmiana(n, jeden, kilka, wiele):
    """Polska odmiana po liczebniku: 1 trafienie, 2 trafienia, 5 trafien, 22 trafienia."""
    # tu kod


def podsumowanie(wyniki):
    """Opis wyniku wyszukiwania, np. '5 trafień na stronach 1, 3' albo 'brak trafień'.

    Strony w opisie numerujemy od 1, tak jak w przegladarce; jedna strona: 'na stronie 3'.
    """
    # tu kod
