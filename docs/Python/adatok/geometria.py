"""Egyszerű geometriai függvények – saját modul példája."""
import math

PI = math.pi


def kor_terulet(r):
    """A kör területe."""
    return PI * r ** 2


def kor_kerulet(r):
    """A kör kerülete."""
    return 2 * PI * r


def teglalap_terulet(a, b):
    """A téglalap területe."""
    return a * b


if __name__ == "__main__":
    # csak akkor fut, ha a modult közvetlenül indítjuk, importáláskor nem
    print("Próba:", kor_terulet(1))
