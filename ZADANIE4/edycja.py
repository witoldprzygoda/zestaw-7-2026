"""
Operacje na obrazach (biblioteka Pillow), niezalezne od okna, dzieki czemu da sie je testowac.
Uzupelnij funkcje oznaczone '# tu kod'; testy: python -m pytest ZADANIE4
"""

from PIL import Image, ImageFilter, ImageOps


# ---------------------------------------------------------------------- filtry: obraz RGB -> nowy obraz RGB

def skala_szarosci(obraz):
    """Obraz w odcieniach szarosci, ale nadal w trybie RGB."""
    # tu kod


def sepia(obraz):
    """Ton sepii: R' = 0.393 R + 0.769 G + 0.189 B, G' = 0.349 R + 0.686 G + 0.168 B,
    B' = 0.272 R + 0.534 G + 0.131 B; wartosci powyzej 255 obcinamy do 255."""
    # tu kod


def negatyw(obraz):
    # tu kod
    pass


def obrot_w_prawo(obraz):
    """Obrot o 90 stopni zgodnie z ruchem wskazowek zegara."""
    # tu kod


def rozmycie(obraz):
    return obraz.filter(ImageFilter.GaussianBlur(2))


def wyostrzenie(obraz):
    return obraz.filter(ImageFilter.SHARPEN)


def kontury(obraz):
    return obraz.filter(ImageFilter.CONTOUR)


def lustro(obraz):
    return ImageOps.mirror(obraz)


FILTRY = {
    "Skala szarości": skala_szarosci,
    "Sepia": sepia,
    "Negatyw": negatyw,
    "Rozmycie": rozmycie,
    "Wyostrzenie": wyostrzenie,
    "Kontury": kontury,
    "Lustro": lustro,
    "Obrót w prawo": obrot_w_prawo,
}


# ---------------------------------------------------------------------- skalowanie, histogram, historia

def przeskaluj(obraz, procent):
    """Obraz zmniejszony lub powiekszony do podanego procentu, z zachowaniem proporcji (min. 1 piksel)."""
    # tu kod


def histogram_rgb(obraz):
    """Trzy listy po 256 liczb: ile pikseli ma dana wartosc skladowej R, G i B."""
    # tu kod


class Historia:
    """Stos poprzednich wersji obrazu do cofania zmian; pamieta najwyzej `limit` wersji."""

    def __init__(self, limit=20):
        self.limit = limit
        self._stos = []

    def zapamietaj(self, obraz):
        """Dodaje wersje na stos; najstarsza wypada, gdy jest ich wiecej niz limit."""
        # tu kod

    def cofnij(self):
        """Ostatnio zapamietana wersja (zdjeta ze stosu) albo None, gdy nie ma czego cofac."""
        # tu kod

    def wyczysc(self):
        self._stos.clear()

    def __len__(self):
        return len(self._stos)
