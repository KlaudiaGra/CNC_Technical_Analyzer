
import tkinter as tk
from tkinter import messagebox
import math

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from generator import generuj_hodnoty
from vypocty import statistika, vypocitaj_rychlost
from graf import zobraz_graf


TMAVA = "#172638"
MODRA = "#2463A6"
SVETLA = "#F0F4F8"
BIELA = "#FFFFFF"
TEXT = "#243447"
SEKUNDARNY = "#718096"
ZELENA = "#23865B"
ORANZOVA = "#E58A32"
FIALOVA = "#7956A8"


def spusti_aplikaciu():

    okno = tk.Tk()
    okno.title("CNC Technical Analyzer")
    okno.geometry("1150x900")
    okno.minsize(900, 750)
    okno.configure(bg=SVETLA)

    # HLAVIČKA
    hlavicka = tk.Frame(okno, bg=TMAVA, height=90)
    hlavicka.pack(fill=tk.X)
    hlavicka.pack_propagate(False)

    tk.Label(
        hlavicka,
        text="⚙  CNC TECHNICAL ANALYZER",
        font=("Arial", 23, "bold"),
        bg=TMAVA,
        fg=BIELA
    ).pack(anchor="w", padx=25, pady=(15, 2))

    tk.Label(
        hlavicka,
        text="TECHNICKÁ ANALÝZA OTÁČOK A OBRÁBACÍCH PARAMETROV",
        font=("Arial", 9),
        bg=TMAVA,
        fg="#B9C9D8"
    ).pack(anchor="w", padx=28)

    # HLAVNÝ OBSAH
    obsah = tk.Frame(okno, bg=SVETLA)
    obsah.pack(fill=tk.BOTH, expand=True, padx=22, pady=15)

    # VSTUPNÉ PARAMETRE
    tk.Label(
        obsah,
        text="VSTUPNÉ PARAMETRE",
        font=("Arial", 12, "bold"),
        bg=SVETLA,
        fg=TEXT
    ).pack(anchor="w", pady=(0, 7))

    vstupny_ramec = tk.Frame(
        obsah,
        bg=BIELA,
        highlightbackground="#DCE3EB",
        highlightthickness=1
    )
    vstupny_ramec.pack(fill=tk.X, pady=(0, 10))

    vnutro = tk.Frame(vstupny_ramec, bg=BIELA)
    vnutro.pack(fill=tk.X, padx=16, pady=13)

    tk.Label(
        vnutro,
        text="Priemer nástroja D (mm):",
        font=("Arial", 11, "bold"),
        bg=BIELA,
        fg=TEXT
    ).pack(side=tk.LEFT, padx=(0, 12))

    vstup = tk.Entry(
        vnutro,
        font=("Arial", 12),
        width=12,
        relief=tk.FLAT,
        bg=SVETLA,
        fg=TEXT,
        justify="center"
    )

    # PREDVOLENÁ HODNOTA
    vstup.insert(0, "0")
    vstup.pack(side=tk.LEFT, ipady=7)

    tk.Label(
        vnutro,
        text="Zadaj priemer nástroja v milimetroch.",
        font=("Arial", 9),
        bg=BIELA,
        fg=SEKUNDARNY
    ).pack(side=tk.LEFT, padx=15)

    # TLAČIDLO
    tlacidlovy_ramec = tk.Frame(obsah, bg=SVETLA)
    tlacidlovy_ramec.pack(fill=tk.X, pady=(0, 14))

    # ŠTATISTICKÉ VÝSLEDKY
    tk.Label(
        obsah,
        text="ŠTATISTICKÉ VÝSLEDKY",
        font=("Arial", 12, "bold"),
        bg=SVETLA,
        fg=TEXT
    ).pack(anchor="w", pady=(0, 7))

    karty = tk.Frame(obsah, bg=SVETLA)
    karty.pack(fill=tk.X, pady=(0, 14))

    hodnoty_kart = {}

    def vytvor_kartu(nazov, kluc, farba):

        karta = tk.Frame(
            karty,
            bg=BIELA,
            highlightbackground="#DCE3EB",
            highlightthickness=1
        )

        karta.pack(
            side=tk.LEFT,
            fill=tk.BOTH,
            expand=True,
            padx=4
        )

        tk.Frame(
            karta,
            bg=farba,
            height=4
        ).pack(fill=tk.X)

        tk.Label(
            karta,
            text=nazov,
            font=("Arial", 8, "bold"),
            bg=BIELA,
            fg=SEKUNDARNY
        ).pack(anchor="w", padx=10, pady=(9, 4))

        hodnota = tk.Label(
            karta,
            text="---",
            font=("Arial", 13, "bold"),
            bg=BIELA,
            fg=TEXT
        )

        hodnota.pack(anchor="w", padx=10, pady=(0, 12))

        hodnoty_kart[kluc] = hodnota

    vytvor_kartu("PRIEMER OTÁČOK", "priemer", MODRA)
    vytvor_kartu("MINIMUM OTÁČOK", "minimum", ZELENA)
    vytvor_kartu("MAXIMUM OTÁČOK", "maximum", ORANZOVA)
    vytvor_kartu("PRIEMERNÁ RÝCHLOSŤ", "rychlost", FIALOVA)

    # GRAFICKÁ ANALÝZA
    tk.Label(
        obsah,
        text="GRAFICKÁ ANALÝZA",
        font=("Arial", 12, "bold"),
        bg=SVETLA,
        fg=TEXT
    ).pack(anchor="w", pady=(0, 7))

    graficka_cast = tk.Frame(
        obsah,
        bg=BIELA,
        highlightbackground="#DCE3EB",
        highlightthickness=1
    )

    graficka_cast.pack(
        fill=tk.BOTH,
        expand=True,
        pady=(0, 8)
    )

    figura = Figure(figsize=(9, 5.5), dpi=100)
    figura.set_facecolor(BIELA)

    platno = FigureCanvasTkAgg(
        figura,
        master=graficka_cast
    )

    platno.get_tk_widget().pack(
        fill=tk.BOTH,
        expand=True,
        padx=10,
        pady=8
    )

    # STAV APLIKÁCIE
    stav = tk.Label(
        okno,
        text="● ČAKÁM NA SPUSTENIE ANALÝZY",
        font=("Arial", 9, "bold"),
        bg=SVETLA,
        fg=SEKUNDARNY,
        anchor="w"
    )

    stav.pack(fill=tk.X, padx=25, pady=(0, 8))

    # VÝPOČET
    def vypocet():

        try:
            priemer_nastroja = float(
                vstup.get().replace(",", ".")
            )

            if (
                not math.isfinite(priemer_nastroja)
                or priemer_nastroja <= 0
            ):
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Neplatný vstup",
                "Zadaj platný kladný priemer nástroja!"
            )
            vstup.focus_set()
            return

        hodnoty = generuj_hodnoty(50)

        priemer, minimum, maximum, zoradene = statistika(
            hodnoty
        )

        vypocitane = [
            vypocitaj_rychlost(priemer_nastroja, n)
            for n in hodnoty
        ]

        priemerna_rychlost = (
            sum(vypocitane) / len(vypocitane)
        )

        # AKTUALIZÁCIA ŠTATISTÍK
        hodnoty_kart["priemer"].config(
            text=f"{priemer:.0f} ot/min"
        )

        hodnoty_kart["minimum"].config(
            text=f"{minimum} ot/min"
        )

        hodnoty_kart["maximum"].config(
            text=f"{maximum} ot/min"
        )

        hodnoty_kart["rychlost"].config(
            text=f"{priemerna_rychlost:.2f} m/min"
        )

        # AKTUALIZÁCIA GRAFU
        zobraz_graf(
            figura,
            hodnoty,
            vypocitane,
            priemer_nastroja,
            okno
        )

        platno.draw()

        stav.config(
            text="● ANALÝZA ÚSPEŠNE DOKONČENÁ  |  50 MERANÍ",
            fg=ZELENA
        )

    # TLAČIDLO GENEROVANIA
    tlacidlo = tk.Button(
        tlacidlovy_ramec,
        text="⚙  GENEROVAŤ A VYPOČÍTAŤ",
        font=("Arial", 11, "bold"),
        bg=MODRA,
        fg=BIELA,
        activebackground="#194D82",
        activeforeground=BIELA,
        relief=tk.FLAT,
        cursor="hand2",
        command=vypocet,
        padx=25,
        pady=11
    )

    tlacidlo.pack(anchor="center")

    okno.mainloop()


if __name__ == "__main__":
    spusti_aplikaciu()
