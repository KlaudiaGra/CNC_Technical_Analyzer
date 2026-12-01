# CNC Technical Analyzer

## Popis projektu
CNC Technical Analyzer je Python aplikácia na technickú analýzu otáčok a obrábacích parametrov.

## Funkcie
- Generovanie 50 náhodných hodnôt otáčok.
- Výpočet priemeru, minima a maxima.
- Zoradenie hodnôt.
- Výpočet obvodovej rýchlosti nástroja.
- Grafické zobrazenie pôvodných a vypočítaných hodnôt.
- Zobrazenie detailov merania po kliknutí na bod grafu.

## Použité technológie
- Python
- Tkinter
- Matplotlib
- NumPy

## Výpočtový vzorec

vc = (π × D × n) / 1000

Kde:
- vc – obvodová rýchlosť (m/min)
- D – priemer nástroja (mm)
- n – otáčky (ot/min)

## Spustenie aplikácie

Nainštalovanie knižníc:

`pip install -r requirements.txt`

Spustenie aplikácie:

`python main.py`
