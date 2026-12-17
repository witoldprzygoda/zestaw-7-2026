"""
Zadanie 4: mini edytor zdjec (Pillow + tkinter).
Uruchomienie z glownego katalogu repozytorium: python -m ZADANIE4.zadanie4
Uklad okna, menu, otwieranie i zapis pliku sa gotowe; uzupelnij metody oznaczone '# tu kod'.
"""

import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

from PIL import Image, ImageTk

from ZADANIE4.edycja import FILTRY, Historia, histogram_rgb, przeskaluj

PRZYKLAD = Path(__file__).parent / "przyklad.png"
HIST_SZER, HIST_WYS = 256, 110


class Aplikacja:
    def __init__(self, okno):
        self.okno = okno
        okno.title("Mini edytor zdjęć")
        okno.geometry("1100x720")

        self.oryginal = None              # obraz po otwarciu pliku
        self.obraz = None                 # obraz po filtrach (w pelnym rozmiarze)
        self.podglad = None               # PhotoImage na Canvas (trzeba go przechowywac)
        self.historia = Historia()
        self.sciezka = None

        # ---------------------------------------------------------- menu
        menu = tk.Menu(okno)
        plik = tk.Menu(menu, tearoff=False)
        plik.add_command(label="Otwórz…", accelerator="Ctrl+O", command=self.otworz)
        plik.add_command(label="Zapisz jako…", accelerator="Ctrl+S", command=self.zapisz)
        plik.add_separator()
        plik.add_command(label="Zakończ", command=okno.destroy)
        menu.add_cascade(label="Plik", menu=plik)
        edycja = tk.Menu(menu, tearoff=False)
        edycja.add_command(label="Cofnij", accelerator="Ctrl+Z", command=self.cofnij)
        edycja.add_command(label="Przywróć oryginał", command=self.przywroc)
        menu.add_cascade(label="Edycja", menu=edycja)
        okno.config(menu=menu)
        okno.bind("<Control-o>", lambda e: self.otworz())
        okno.bind("<Control-s>", lambda e: self.zapisz())
        okno.bind("<Control-z>", lambda e: self.cofnij())

        self.status = ttk.Label(okno, text="Otwórz obraz: Plik → Otwórz…", padding=(10, 4), relief="groove")
        self.status.pack(side="bottom", fill="x")

        # ---------------------------------------------------------- panel boczny
        panel = ttk.Frame(okno, padding=10)
        panel.pack(side="left", fill="y")
        ttk.Label(panel, text="Filtry", font=("Segoe UI", 11, "bold")).pack(anchor="w")
        for nazwa in FILTRY:
            ttk.Button(panel, text=nazwa, command=lambda n=nazwa: self.zastosuj(n)).pack(fill="x", pady=2)
        ttk.Button(panel, text="Cofnij (Ctrl+Z)", command=self.cofnij).pack(fill="x", pady=(10, 2))

        ttk.Label(panel, text="Powiększenie", font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=(16, 0))
        self.zoom = tk.IntVar(value=100)
        ttk.Scale(panel, from_=10, to=300, variable=self.zoom, command=lambda w: self.odswiez()).pack(fill="x")
        self.etykieta_zoom = ttk.Label(panel, text="100%")
        self.etykieta_zoom.pack(anchor="e")

        ttk.Label(panel, text="Histogram RGB", font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=(16, 2))
        self.histogram = tk.Canvas(panel, width=HIST_SZER, height=HIST_WYS, bg="#0d1117", highlightthickness=0)
        self.histogram.pack()

        # ---------------------------------------------------------- obraz z paskami przewijania
        ramka = ttk.Frame(okno)
        ramka.pack(side="left", fill="both", expand=True)
        self.plotno = tk.Canvas(ramka, bg="#57606a", highlightthickness=0)
        py = ttk.Scrollbar(ramka, orient="vertical", command=self.plotno.yview)
        px = ttk.Scrollbar(ramka, orient="horizontal", command=self.plotno.xview)
        self.plotno.configure(yscrollcommand=py.set, xscrollcommand=px.set)
        self.plotno.grid(row=0, column=0, sticky="nsew")
        py.grid(row=0, column=1, sticky="ns")
        px.grid(row=1, column=0, sticky="ew")
        ramka.rowconfigure(0, weight=1)
        ramka.columnconfigure(0, weight=1)


    # ------------------------------------------------------------------ pliki

    def otworz(self, sciezka=None):
        sciezka = sciezka or filedialog.askopenfilename(
            title="Wybierz obraz", initialdir=PRZYKLAD.parent,
            filetypes=[("Obrazy", "*.png *.jpg *.jpeg *.bmp *.gif *.webp"), ("Wszystkie pliki", "*.*")])
        if not sciezka:
            return
        try:
            with Image.open(sciezka) as plik:
                self.oryginal = plik.convert("RGB")
        except OSError as blad:
            messagebox.showerror("Błąd", f"Nie udało się otworzyć obrazu:\n{blad}")
            return
        self.sciezka = Path(sciezka)
        self.obraz = self.oryginal
        self.historia.wyczysc()
        self.okno.title(f"Mini edytor zdjęć - {self.sciezka.name}")
        self.odswiez()

    def zapisz(self):
        if self.obraz is None:
            return
        sciezka = filedialog.asksaveasfilename(
            title="Zapisz jako", defaultextension=".png",
            initialfile=f"{self.sciezka.stem}_edycja.png" if self.sciezka else "obraz.png",
            filetypes=[("PNG", "*.png"), ("JPEG", "*.jpg *.jpeg")])
        if not sciezka:
            return
        if Path(sciezka).suffix.lower() in (".jpg", ".jpeg"):
            self.obraz.save(sciezka, quality=90)
        else:
            self.obraz.save(sciezka)
        self.status.config(text=f"Zapisano: {sciezka}")

    # ------------------------------------------------------------------ edycja

    def zastosuj(self, nazwa):
        """Filtr o danej nazwie (slownik FILTRY) na biezacym obrazie; poprzednia wersja trafia do historii."""
        # tu kod
        pass

    def cofnij(self):
        # tu kod
        pass

    def przywroc(self):
        """Powrot do oryginalu (tez do cofniecia)."""
        # tu kod
        pass

    def odswiez(self):
        """Podglad w powiekszeniu ze suwaka, scrollregion, histogram i pasek stanu."""
        procent = self.zoom.get()
        self.etykieta_zoom.config(text=f"{procent}%")
        if self.obraz is None:
            return
        # tu kod (podglad przez ImageTk.PhotoImage zapamietany w self.podglad)

    def rysuj_histogram(self):
        """Trzy linie (R, G, B) na plotnie self.histogram (HIST_SZER x HIST_WYS pikseli)."""
        # tu kod
        pass

def main():
    okno = tk.Tk()
    Aplikacja(okno)
    okno.mainloop()


if __name__ == "__main__":
    main()
