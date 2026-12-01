
import math


def statistika(hodnoty):
    priemer = sum(hodnoty) / len(hodnoty)
    minimum = min(hodnoty)
    maximum = max(hodnoty)
    zoradene = sorted(hodnoty)

    return priemer, minimum, maximum, zoradene


def vypocitaj_rychlost(priemer, otacky):
    rychlost = (math.pi * priemer * otacky) / 1000
    return rychlost
