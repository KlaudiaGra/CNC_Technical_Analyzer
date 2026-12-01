
import tkinter as tk

TMAVA = "#172638"
MODRA = "#2463A6"
ORANZOVA = "#E58A32"
TEXT = "#243447"
SEKUNDARNY = "#718096"
BIELA = "#FFFFFF"
SVETLA = "#F0F4F8"


def zobraz_graf(figura, povodne, vypocitane, priemer_nastroja, rodic):

    # Odpojenie predchádzajúceho callbacku
    if hasattr(figura, "_klik_callback"):
        figura.canvas.mpl_disconnect(figura._klik_callback)

    figura.clear()
    figura.set_facecolor(BIELA)

    # Vytvorenie dvoch grafov
    os1 = figura.add_subplot(211)
    os2 = figura.add_subplot(212)

    x = list(range(1, len(povodne) + 1))

    # =================================
    # GRAF 1 - PÔVODNÉ OTÁČKY
    # =================================

    ciara1, = os1.plot(
        x,
        povodne,
        color=MODRA,
        linewidth=1.8,
        marker="o",
        markersize=5,
        markerfacecolor=MODRA,
        markeredgecolor=BIELA,
        picker=8,
        label="Otáčky"
    )

    os1.set_title(
        "Pôvodné otáčky nástroja",
        fontsize=12,
        fontweight="bold",
        color=MODRA
    )

    os1.set_ylabel("Otáčky (ot/min)")
    os1.set_xlabel("Číslo merania")
    os1.grid(True, linestyle="--", alpha=0.3)
    os1.set_xlim(0, len(povodne) + 1)
    os1.set_xticks(range(1, len(povodne) + 1, 5))

    # =================================
    # GRAF 2 - OBVODOVÁ RÝCHLOSŤ
    # =================================

    ciara2, = os2.plot(
        x,
        vypocitane,
        color=ORANZOVA,
        linewidth=1.8,
        marker="s",
        markersize=5,
        markerfacecolor=ORANZOVA,
        markeredgecolor=BIELA,
        picker=8,
        label="Obvodová rýchlosť"
    )

    os2.set_title(
        "Vypočítaná obvodová rýchlosť",
        fontsize=12,
        fontweight="bold",
        color=ORANZOVA
    )

    os2.set_ylabel("Rýchlosť (m/min)")
    os2.set_xlabel("Číslo merania")
    os2.grid(True, linestyle="--", alpha=0.3)
    os2.set_xlim(0, len(povodne) + 1)
    os2.set_xticks(range(1, len(povodne) + 1, 5))

    # =================================
    # VZHĽAD GRAFOV
    # =================================

    for os in (os1, os2):

        os.spines["top"].set_visible(False)
        os.spines["right"].set_visible(False)

        os.tick_params(labelsize=8)
        os.set_facecolor("#FCFDFE")

    figura.tight_layout(pad=2.2)

    # =================================
    # DETAIL MERANIA
    # =================================

    def otvor_detail(index, typ_grafu):

        if index < 0 or index >= len(povodne):
            return

        cislo = index + 1
        otacky = povodne[index]
        rychlost = vypocitane[index]

        detail = tk.Toplevel(rodic)
        detail.title(f"Detail merania č. {cislo}")
        detail.geometry("390x310")
        detail.resizable(False, False)
        detail.configure(bg=SVETLA)
        detail.transient(rodic)

        # HLAVIČKA
        hlavicka = tk.Frame(
            detail,
            bg=TMAVA
        )

        hlavicka.pack(fill=tk.X)

        tk.Label(
            hlavicka,
            text=f"DETAIL MERANIA č. {cislo}",
            font=("Arial", 14, "bold"),
            bg=TMAVA,
            fg=BIELA,
            pady=16
        ).pack()

        # OBSAH
        obsah = tk.Frame(
            detail,
            bg=BIELA,
            highlightbackground="#DCE3EB",
            highlightthickness=1
        )

        obsah.pack(
            fill=tk.BOTH,
            expand=True,
            padx=15,
            pady=15
        )

        # ÚDAJE O MERANÍ
        udaje = [
            ("Číslo merania", str(cislo)),
            ("Zdrojový graf", typ_grafu),
            ("Priemer nástroja", f"{priemer_nastroja:.2f} mm"),
            ("Pôvodné otáčky", f"{otacky} ot/min"),
            ("Obvodová rýchlosť", f"{rychlost:.2f} m/min")
        ]

        for nazov, hodnota in udaje:

            riadok = tk.Frame(
                obsah,
                bg=BIELA
            )

            riadok.pack(
                fill=tk.X,
                padx=12,
                pady=6
            )

            tk.Label(
                riadok,
                text=nazov + ":",
                font=("Arial", 9),
                bg=BIELA,
                fg=SEKUNDARNY
            ).pack(side=tk.LEFT)

            farba_hodnoty = (
                MODRA if nazov == "Zdrojový graf"
                and typ_grafu == "Pôvodné otáčky"
                else ORANZOVA if nazov == "Zdrojový graf"
                else TEXT
            )

            tk.Label(
                riadok,
                text=hodnota,
                font=("Arial", 9, "bold"),
                bg=BIELA,
                fg=farba_hodnoty
            ).pack(side=tk.RIGHT)

        # TLAČIDLO ZATVORENIA
        tk.Button(
            obsah,
            text="ZAVRIEŤ",
            command=detail.destroy,
            bg=MODRA,
            fg=BIELA,
            activebackground="#194D82",
            activeforeground=BIELA,
            relief=tk.FLAT,
            font=("Arial", 9, "bold"),
            padx=20,
            pady=7,
            cursor="hand2"
        ).pack(pady=8)

    # =================================
    # KLIKNUTIE NA BOD GRAFU
    # =================================

    def kliknutie_na_bod(event):

        if event.artist not in (ciara1, ciara2):
            return

        if len(event.ind) == 0:
            return

        os = event.artist.axes
        ydata = event.artist.get_ydata()

        # Výber najbližšieho bodu ku kurzoru
        index = min(
            event.ind,
            key=lambda i: (
                (os.transData.transform(
                    (x[i], ydata[i])
                )[0] - event.mouseevent.x) ** 2
                +
                (os.transData.transform(
                    (x[i], ydata[i])
                )[1] - event.mouseevent.y) ** 2
            )
        )

        # Určenie zdrojového grafu
        if event.artist == ciara1:
            typ_grafu = "Pôvodné otáčky"
        else:
            typ_grafu = "Obvodová rýchlosť"

        otvor_detail(int(index), typ_grafu)

    # Pripojenie kliknutia
    figura._klik_callback = figura.canvas.mpl_connect(
        "pick_event",
        kliknutie_na_bod
    )
