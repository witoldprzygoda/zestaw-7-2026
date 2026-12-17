"""
Zadanie 2: kalkulator w tkinter. Cala logika jest w klasie Kalkulator (kalkulator.py),
okno tylko przekazuje jej klawisze i pokazuje wynik. Uzupelnij miejsca oznaczone '# tu kod'.
Uruchomienie z glownego katalogu repozytorium: python -m ZADANIE2.zadanie2
"""

import tkinter as tk

from ZADANIE2.kalkulator import Kalkulator

# uklad przyciskow: (napis na przycisku, klawisz dla klasy Kalkulator, wiersz, kolumna, szerokosc, wysokosc)
UKLAD = [
    ("C", "C", 0, 0, 1, 1), ("←", "←", 0, 1, 1, 1), ("÷", "/", 0, 2, 1, 1), ("×", "*", 0, 3, 1, 1),
    ("7", "7", 1, 0, 1, 1), ("8", "8", 1, 1, 1, 1), ("9", "9", 1, 2, 1, 1), ("−", "-", 1, 3, 1, 1),
    ("4", "4", 2, 0, 1, 1), ("5", "5", 2, 1, 1, 1), ("6", "6", 2, 2, 1, 1), ("+", "+", 2, 3, 1, 1),
    ("1", "1", 3, 0, 1, 1), ("2", "2", 3, 1, 1, 1), ("3", "3", 3, 2, 1, 1), ("=", "=", 3, 3, 1, 2),
    ("0", "0", 4, 0, 2, 1), (".", ".", 4, 2, 1, 1),
]

# klawisze specjalne klawiatury (nazwa keysym w tkinter) zamieniane na klawisze kalkulatora
KLAWIATURA = {"Return": "=", "KP_Enter": "=", "BackSpace": "←", "Escape": "C", "Delete": "C"}

KOLORY = {"cyfra": "#ffffff", "dzialanie": "#ddf4ff", "C": "#ffebe9", "=": "#1f6feb"}


class Aplikacja:
    def __init__(self, okno):
        self.okno = okno
        self.kalkulator = Kalkulator()
        okno.title("Kalkulator")
        okno.configure(bg="#f6f8fa", padx=12, pady=12)
        okno.resizable(False, False)

        lewa = tk.Frame(okno, bg="#f6f8fa")
        lewa.grid(row=0, column=0, sticky="n")

        self.wyrazenie = tk.Label(lewa, anchor="e", font=("Segoe UI", 12), bg="#f6f8fa", fg="#57606a")
        self.wyrazenie.grid(row=0, column=0, columnspan=4, sticky="ew")
        self.ekran = tk.Label(lewa, text="0", anchor="e", font=("Segoe UI", 28, "bold"), bg="white",
                              fg="#1f2328", relief="solid", bd=1, padx=10, width=12)
        self.ekran.grid(row=1, column=0, columnspan=4, sticky="ew", pady=(0, 10))

        # tu kod: przyciski wedlug listy UKLAD, w siatce (grid) ramki lewa, od wiersza 2;
        # klikniecie przycisku wywoluje self.nacisnij(klawisz), kolory wedlug slownika KOLORY.
        # Uwaga na lambda w petli: command=lambda k=klawisz: self.nacisnij(k)

        prawa = tk.Frame(okno, bg="#f6f8fa", padx=12)
        prawa.grid(row=0, column=1, sticky="ns")
        tk.Label(prawa, text="Historia", font=("Segoe UI", 11, "bold"), bg="#f6f8fa").pack(anchor="w")
        self.historia = tk.Listbox(prawa, width=24, height=14, font=("Consolas", 11), relief="solid", bd=1,
                                   activestyle="none")
        self.historia.pack(fill="both", expand=True)

        okno.bind("<Key>", self.klawisz)

    def nacisnij(self, klawisz):
        self.kalkulator.nacisnij(klawisz)
        self.odswiez()

    def klawisz(self, zdarzenie):
        """Obsluga klawiatury: cyfry, + - * / . (takze przecinek), Enter, Backspace, Esc.

        zdarzenie.char to wpisany znak, a zdarzenie.keysym nazwa klawisza (np. 'Return');
        klawisze specjalne tlumaczy slownik KLAWIATURA.
        """
        # tu kod
        pass

    def odswiez(self):
        """Wyswietlacz, czekajace dzialanie i historia (najnowsze wpisy na gorze listy)."""
        # tu kod
        pass

def main():
    okno = tk.Tk()
    Aplikacja(okno)
    okno.mainloop()


if __name__ == "__main__":
    main()
