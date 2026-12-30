"""Count spin multiplicities exactly, using twice each spin for integer indexing."""

from collections import Counter
from fractions import Fraction


def couple(reps, spin):
    out = Counter()
    for j, multiplicity in reps.items():
        for k in range(abs(spin - j), spin + j + 1, 2):
            out[k] += multiplicity
    assert dimension(out) == (spin + 1) * dimension(reps)
    return out


def dimension(reps):
    return sum((j + 1) * count for j, count in reps.items())


def distance(a, b):
    da, db = dimension(a), dimension(b)
    numerator = sum((k + 1) * abs(a[k] * db - b[k] * da) for k in a.keys() | b.keys())
    return Fraction(numerator, 2 * da * db)


for n in (6, 12, 24):
    source = Counter({0: 1})
    for _ in range(n):
        source = couple(source, 1)
    aligned = Counter({n: 1})
    big = 2 * n**2
    left, right = couple(aligned, big), couple(source, big)
    single = distance(left, right)
    double = distance(couple(left, big), couple(right, big))
    assert single > Fraction(1, 4)
    assert 0 < double < Fraction(1, n)
    print(f"n={n}, one spin {float(single):.6f}, two spins {float(double):.6f}")
print("OK")
