
import random


def generuj_hodnoty(pocet=50):
    """Vygeneruje náhodné otáčky v rozsahu 500 až 5000 ot/min."""
    hodnoty = []

    for i in range(pocet):
        hodnota = random.randint(500, 5000)
        hodnoty.append(hodnota)

    return hodnoty
