# Zestaw 7 - Język Python

Cztery aplikacje okienkowe w tkinter. Pełna treść zadań znajduje się w dokumencie PDF zestawu.
W każdym zadaniu logika jest w osobnym module (z testami), a okno tylko z niej korzysta.

## Zawartość repozytorium

| Katalog    | Logika (testowana)  | Okno                                | Pliki pomocnicze | Testy                     | Punkty |
|------------|---------------------|-------------------------------------|------------------|---------------------------|--------|
| `ZADANIE1` | `zegar.py`          | `zadanie1.py`                       |                  | `tests/test_zegar.py`     | 1      |
| `ZADANIE2` | `kalkulator.py`     | `zadanie2.py`, `kalkulator_ctk.py`  |                  | `tests/test_kalkulator.py`| 1,5    |
| `ZADANIE3` | `pdf_narzedzia.py`  | `zadanie3.py`                       | `przyklad.pdf`   | `tests/test_pdf.py`       | 1      |
| `ZADANIE4` | `edycja.py`         | `zadanie4.py`                       | `przyklad.png`   | `tests/test_edycja.py`    | 1,5    |

Programy uruchamiamy z głównego katalogu repozytorium:

```
python -m ZADANIE1.zadanie1
python -m ZADANIE2.zadanie2
python -m ZADANIE2.kalkulator_ctk
python -m ZADANIE3.zadanie3
python -m ZADANIE4.zadanie4
```

## Przygotowanie

```
python -m pip install -r requirements.txt
```

Moduł tkinter jest częścią Pythona. Pakiet `tzdata` dostarcza w systemie Windows bazę stref czasowych
dla modułu `zoneinfo` (zadanie 1).

## Uruchamianie testów

```
python -m pytest              # wszystkie testy
python -m pytest ZADANIE2     # testy jednego zadania
python -m pytest -v           # z listą poszczególnych testów
```

Testy sprawdzają tylko logikę, nie otwierają okien. Nie zmieniaj plików z testami ani nazw funkcji
podanych w treści.
