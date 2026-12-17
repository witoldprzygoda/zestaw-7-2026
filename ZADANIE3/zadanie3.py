"""
Zadanie 3: przegladarka PDF z wyszukiwaniem.
Uruchomienie z glownego katalogu repozytorium: python -m ZADANIE3.zadanie3
Uklad okna, menu i otwieranie pliku sa gotowe; uzupelnij metody oznaczone '# tu kod'.
"""

import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

from ZADANIE3.pdf_narzedzia import obraz_strony, otworz, podsumowanie, wyszukaj

POWIEKSZENIA = [0.5, 0.75, 1.0, 1.25, 1.5, 2.0]
PRZYKLAD = Path(__file__).parent / "przyklad.pdf"


class Aplikacja:
    def __init__(self, okno):
        self.okno = okno
        okno.title("Przeglądarka PDF")
        okno.geometry("820x900")

        self.dokument = None
        self.nr = 0                       # biezaca strona, liczona od 0
        self.zoom = 1.0
        self.trafienia = {}               # wynik wyszukaj(): {nr_strony: [prostokaty]}
        self.obraz = None                 # PhotoImage musi byc zapamietany, inaczej zniknie z Canvas

        # ---------------------------------------------------------- menu
        menu = tk.Menu(okno)
        plik = tk.Menu(menu, tearoff=False)
        plik.add_command(label="Otwórz…", accelerator="Ctrl+O", command=self.otworz_plik)
        plik.add_command(label="Zamknij dokument", command=self.zamknij_dokument)
        plik.add_separator()
        plik.add_command(label="Zakończ", command=okno.destroy)
        menu.add_cascade(label="Plik", menu=plik)
        widok = tk.Menu(menu, tearoff=False)
        widok.add_command(label="Powiększ", accelerator="+", command=lambda: self.zmien_zoom(1))
        widok.add_command(label="Pomniejsz", accelerator="−", command=lambda: self.zmien_zoom(-1))
        menu.add_cascade(label="Widok", menu=widok)
        okno.config(menu=menu)

        # ---------------------------------------------------------- pasek narzedzi
        pasek = ttk.Frame(okno, padding=6)
        pasek.pack(fill="x")
        ttk.Button(pasek, text="◀", width=3, command=lambda: self.idz(-1)).pack(side="left")
        self.licznik = ttk.Label(pasek, text="brak dokumentu", width=14, anchor="center")
        self.licznik.pack(side="left", padx=4)
        ttk.Button(pasek, text="▶", width=3, command=lambda: self.idz(1)).pack(side="left")
        self.etykieta_zoom = ttk.Label(pasek, text="100%", width=6, anchor="center")
        self.etykieta_zoom.pack(side="left", padx=(12, 0))

        self.wynik = ttk.Label(pasek, text="", foreground="#57606a")
        self.wynik.pack(side="right")
        ttk.Button(pasek, text="Szukaj", command=self.szukaj).pack(side="right", padx=4)
        self.fraza = tk.StringVar()
        pole = ttk.Entry(pasek, textvariable=self.fraza, width=18)
        pole.pack(side="right")
        pole.bind("<Return>", lambda e: self.szukaj())

        # ---------------------------------------------------------- strona z paskami przewijania
        ramka = ttk.Frame(okno)
        ramka.pack(fill="both", expand=True)
        self.plotno = tk.Canvas(ramka, bg="#8c959f", highlightthickness=0)
        przewijanie_y = ttk.Scrollbar(ramka, orient="vertical", command=self.plotno.yview)
        przewijanie_x = ttk.Scrollbar(ramka, orient="horizontal", command=self.plotno.xview)
        self.plotno.configure(yscrollcommand=przewijanie_y.set, xscrollcommand=przewijanie_x.set)
        self.plotno.grid(row=0, column=0, sticky="nsew")
        przewijanie_y.grid(row=0, column=1, sticky="ns")
        przewijanie_x.grid(row=1, column=0, sticky="ew")
        ramka.rowconfigure(0, weight=1)
        ramka.columnconfigure(0, weight=1)

        # ---------------------------------------------------------- klawisze
        okno.bind("<Control-o>", lambda e: self.otworz_plik())
        for klawisz, krok in (("<Next>", 1), ("<Prior>", -1), ("<Right>", 1), ("<Left>", -1)):
            okno.bind(klawisz, lambda e, k=krok: self.idz(k))
        okno.bind("<plus>", lambda e: self.zmien_zoom(1))
        okno.bind("<minus>", lambda e: self.zmien_zoom(-1))

    # ------------------------------------------------------------------ obsluga dokumentu

    def otworz_plik(self, sciezka=None):
        sciezka = sciezka or filedialog.askopenfilename(
            title="Wybierz plik PDF", initialdir=PRZYKLAD.parent,
            filetypes=[("Pliki PDF", "*.pdf"), ("Wszystkie pliki", "*.*")])
        if not sciezka:
            return
        try:
            dokument = otworz(sciezka)
        except Exception as blad:                                 # np. uszkodzony plik
            messagebox.showerror("Błąd", f"Nie udało się otworzyć pliku:\n{blad}")
            return
        self.zamknij_dokument()
        self.dokument, self.nr = dokument, 0
        self.okno.title(f"Przeglądarka PDF - {Path(sciezka).name}")
        self.pokaz()

    def zamknij_dokument(self):
        if self.dokument:
            self.dokument.close()
        self.dokument, self.trafienia, self.obraz = None, {}, None
        self.plotno.delete("all")
        self.licznik.config(text="brak dokumentu")
        self.wynik.config(text="")
        self.okno.title("Przeglądarka PDF")

    def idz(self, krok):
        """Przejscie o krok stron (1 dalej, -1 wstecz), o ile taka strona istnieje."""
        # tu kod
        pass

    def zmien_zoom(self, krok):
        """Nastepne (krok 1) lub poprzednie (krok -1) powiekszenie z listy POWIEKSZENIA."""
        # tu kod
        pass

    def pokaz(self):
        """Rysuje biezaca strone, a na niej ramki wokol trafien wyszukiwania."""
        self.etykieta_zoom.config(text=f"{self.zoom:.0%}")
        if not self.dokument:
            return
        # tu kod:
        # 1. obraz strony (obraz_strony) jako tk.PhotoImage zapamietany w self.obraz,
        # 2. obraz na self.plotno z marginesem, a na nim prostokaty trafien z self.trafienia
        #    dla biezacej strony (wspolrzedne PDF razy self.zoom),
        # 3. scrollregion plotna i napis 'strona 3 z 4' w self.licznik.

    def szukaj(self):
        """Wyszukuje fraze, pokazuje podsumowanie i przechodzi do pierwszej strony z trafieniem."""
        # tu kod
        pass

def main():
    okno = tk.Tk()
    Aplikacja(okno)
    okno.mainloop()


if __name__ == "__main__":
    main()
