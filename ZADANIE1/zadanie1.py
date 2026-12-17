"""
Zadanie 1: zegar analogowy ze strefami czasowymi i kalendarz miesiaca.
Uruchomienie z glownego katalogu repozytorium: python -m ZADANIE1.zadanie1
Uklad okna i tarcza sa gotowe; uzupelnij metody oznaczone '# tu kod'.
"""

import tkinter as tk
from datetime import date, datetime
from tkinter import ttk
from zoneinfo import ZoneInfo

from ZADANIE1.zegar import (NAZWY_MIESIECY, STREFY, data_slownie, katy_wskazowek, koniec_wskazowki,
                            nastepny_miesiac, opis_dnia, siatka_miesiaca)

ROZMIAR = 300                 # bok tarczy w pikselach
SRODEK = ROZMIAR / 2
PROMIEN = ROZMIAR / 2 - 14
TLO = "#f6f8fa"
AKCENT = "#1f6feb"


class Aplikacja:
    def __init__(self, okno):
        self.okno = okno
        okno.title("Zegar i kalendarz")
        okno.configure(bg=TLO)
        okno.resizable(False, False)

        dzis = date.today()
        self.rok, self.miesiac = dzis.year, dzis.month
        self.wybrany = dzis

        # ---------------------------------------------------------- lewa kolumna: zegar
        lewa = tk.Frame(okno, bg=TLO, padx=16, pady=12)
        lewa.grid(row=0, column=0, sticky="n")

        self.strefa = tk.StringVar(value="Kraków")
        wybor = ttk.Combobox(lewa, textvariable=self.strefa, values=list(STREFY), state="readonly", width=14)
        wybor.pack(pady=(0, 8))

        self.tarcza = tk.Canvas(lewa, width=ROZMIAR, height=ROZMIAR, bg=TLO, highlightthickness=0)
        self.tarcza.pack()
        self.rysuj_tarcze()
        self.wskazowki = {
            "h": self.tarcza.create_line(0, 0, 0, 0, width=7, fill="#1f2328", capstyle="round"),
            "m": self.tarcza.create_line(0, 0, 0, 0, width=4, fill="#1f2328", capstyle="round"),
            "s": self.tarcza.create_line(0, 0, 0, 0, width=2, fill="#cf222e"),
        }
        self.tarcza.create_oval(SRODEK - 6, SRODEK - 6, SRODEK + 6, SRODEK + 6, fill="#cf222e", outline="")

        self.cyfrowy = tk.Label(lewa, font=("Consolas", 30, "bold"), bg=TLO, fg="#1f2328")
        self.cyfrowy.pack(pady=(8, 0))
        self.data = tk.Label(lewa, font=("Segoe UI", 11), bg=TLO, fg="#57606a")
        self.data.pack()

        # ---------------------------------------------------------- prawa kolumna: kalendarz
        prawa = tk.Frame(okno, bg=TLO, padx=16, pady=12)
        prawa.grid(row=0, column=1, sticky="n")

        naglowek = tk.Frame(prawa, bg=TLO)
        naglowek.grid(row=0, column=0, columnspan=7, sticky="ew", pady=(0, 6))
        ttk.Button(naglowek, text="◀", width=3, command=lambda: self.zmien_miesiac(-1)).pack(side="left")
        ttk.Button(naglowek, text="▶", width=3, command=lambda: self.zmien_miesiac(1)).pack(side="right")
        self.tytul = tk.Label(naglowek, font=("Segoe UI", 13, "bold"), bg=TLO, fg="#1f2328")
        self.tytul.pack(side="left", expand=True)

        for kol, skrot in enumerate(["pn", "wt", "śr", "cz", "pt", "so", "nd"]):
            tk.Label(prawa, text=skrot, width=4, bg=TLO, font=("Segoe UI", 10, "bold"),
                     fg="#cf222e" if kol >= 5 else "#57606a").grid(row=1, column=kol, pady=2)

        self.pola = []                                   # 6 tygodni x 7 dni
        for wiersz in range(6):
            rzad = []
            for kol in range(7):
                pole = tk.Label(prawa, width=4, height=2, font=("Segoe UI", 11), bg=TLO)
                pole.grid(row=wiersz + 2, column=kol, padx=1, pady=1)
                pole.bind("<Button-1>", self.klik_dnia)
                rzad.append(pole)
            self.pola.append(rzad)

        self.opis = tk.Label(prawa, font=("Segoe UI", 10), bg=TLO, fg="#1f2328", wraplength=300, justify="left")
        self.opis.grid(row=8, column=0, columnspan=7, sticky="w", pady=(10, 0))

        self.wypelnij_kalendarz()
        self.pokaz_opis()
        self.tik()

    def rysuj_tarcze(self):
        """Tarcza z podzialka minutowa i cyframi; rysowana raz, wskazowki zmieniamy osobno."""
        if koniec_wskazowki(0, 0, 1, 0) is None:          # funkcja z zegar.py jeszcze nie napisana
            return
        t = self.tarcza
        t.create_oval(SRODEK - PROMIEN - 8, SRODEK - PROMIEN - 8, SRODEK + PROMIEN + 8, SRODEK + PROMIEN + 8,
                      fill="white", outline="#d0d7de", width=3)
        for minuta in range(60):
            kat = minuta * 6
            dlugosc = 14 if minuta % 5 == 0 else 6
            x0, y0 = koniec_wskazowki(SRODEK, SRODEK, PROMIEN, kat)
            x1, y1 = koniec_wskazowki(SRODEK, SRODEK, PROMIEN - dlugosc, kat)
            t.create_line(x0, y0, x1, y1, width=3 if minuta % 5 == 0 else 1, fill="#57606a")
        for godzina in range(1, 13):
            x, y = koniec_wskazowki(SRODEK, SRODEK, PROMIEN - 32, godzina * 30)
            t.create_text(x, y, text=str(godzina), font=("Segoe UI", 14, "bold"), fill="#1f2328")

    def tik(self):
        """Ustawia wskazowki i zegar cyfrowy; wywoluje sie co sekunde przez after()."""
        # tu kod:
        # 1. biezacy czas w strefie wybranej w self.strefa (datetime.now z ZoneInfo, nazwy w STREFY),
        # 2. katy wskazowek, a z nich nowe wspolrzedne linii self.wskazowki["h"], ["m"], ["s"]
        #    (self.tarcza.coords(...); dlugosci np. 0.5, 0.75 i 0.88 promienia PROMIEN),
        # 3. czas HH:MM:SS w self.cyfrowy i nazwa strefy z data slownie w self.data,
        # 4. ponowne wywolanie tik() przez self.okno.after(...).
        pass

    def wypelnij_kalendarz(self):
        """Naglowek 'grudzień 2026' i numery dni w polach self.pola (6 x 7 etykiet).

        Kazdemu polu zapamietujemy numer dnia (pole.dzien = ..., 0 dla pustego pola), zeby
        klik_dnia wiedzial, co kliknieto. Dzisiejszy dzien i dzien wybrany wyrozniamy kolorem tla,
        soboty i niedziele kolorem tekstu.
        """
        # tu kod
        pass

    def zmien_miesiac(self, krok):
        self.rok, self.miesiac = nastepny_miesiac(self.rok, self.miesiac, krok)
        self.wypelnij_kalendarz()

    def klik_dnia(self, zdarzenie):
        """Klikniete pole to zdarzenie.widget; jesli to dzien miesiaca, zostaje dniem wybranym."""
        # tu kod
        pass

    def pokaz_opis(self):
        """Opis dnia wybranego (self.wybrany) w etykiecie self.opis."""
        # tu kod
        pass

def main():
    okno = tk.Tk()
    Aplikacja(okno)
    okno.mainloop()


if __name__ == "__main__":
    main()
