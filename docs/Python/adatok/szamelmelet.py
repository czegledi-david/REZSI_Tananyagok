"""Számelméleti függvények – a 17. lecke gyakorló feladatának modulja."""


def prim(n):
    """Igaz, ha n prímszám."""
    if n < 2:
        return False
    return all(n % d != 0 for d in range(2, int(n ** 0.5) + 1))


def osztok(n):
    """n pozitív osztóinak listája."""
    return [d for d in range(1, n + 1) if n % d == 0]


def tokeletes(n):
    """Igaz, ha n tökéletes szám (a nála kisebb osztóinak összege n)."""
    return sum(osztok(n)) - n == n
