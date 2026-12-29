"""Exact finite spin packing. All dictionary keys denote TWICE the spin."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, exp, pi, sqrt


def couple(left, right):
    result = Counter()
    for j, a in left.items():
        for l, b in right.items():
            for k in range(abs(j-l), j+l+1, 2):
                result[k] += a*b
    return result


def weights(rep):
    z = Counter()
    for j, count in rep.items():
        for k in range(-j, j+1, 2):
            z[k] += count
    return z


def convolution(a, b):
    z = Counter()
    for j, u in a.items():
        for l, v in b.items():
            z[j+l] += u*v
    return z


def via_magnetic_counts(n, bath):
    z = weights(bath)
    p = convolution(z, weights({n: 1}))
    q = convolution(z, {2*i-n: comb(n, i) for i in range(n+1)})

    def irreps(dist):
        return +Counter({k: dist[k]-dist[k+2] for k in dist if k >= 0})
    return irreps(p), irreps(q)


def multiplicities(n):
    return Counter({n-2*i: comb(n, i)-(comb(n, i-1) if i else 0)
                    for i in range(n//2+1)})


def dimension(rep):
    return sum((j+1)*w for j, w in rep.items())


def score(n, bath, levels=None):
    a = couple({n: 1}, bath)
    b = couple(multiplicities(n), bath)
    assert (a, b) == via_magnetic_counts(n, bath)
    d = dimension(bath)
    assert dimension(a) == (n+1)*d and dimension(b) == 2**n*d
    levels = levels or 2**n//(n+1)
    matched = sum((k+1)*min(levels*x, b[k]) for k, x in a.items())
    return Fraction(matched, levels*(n+1)*d)


def product_score(n, m):
    # Weight counting avoids enumerating all allowed couplings for large m.
    def binom_half(N, x):
        return comb(N, (N-x)//2) if x <= N else 0

    num = 0
    levels = 2**n//(n+1)
    for k in range((m+n) % 2, m+n+1, 2):
        a = binom_half(m, abs(k-n)) - binom_half(m, k+n+2)
        b = binom_half(m+n, k) - binom_half(m+n, k+2)
        num += (k+1)*min(levels*a, b)
    return Fraction(num, levels*(n+1)*2**m)


def overlap(a):
    dx = 0.0001
    ans = 0
    for i in range(80000):
        x = (i+0.5)*dx
        g0 = 8*x*x*exp(-2*x*x)
        ga = x/a*(exp(-2*(x-a)**2)-exp(-2*(x+a)**2))
        ans += min(g0, ga)
    return ans*sqrt(2/pi)*dx


def main():
    count = 0
    for n in range(1, 10):
        for multiplicity in product(range(3), repeat=4):
            if not any(multiplicity):
                continue
            bath = {j: c for j, c in enumerate(multiplicity) if c}
            for k in (1, 2, 2**n//(n+1), 2**n):
                assert Fraction(1, k) <= score(n, bath, k) <= 1
                count += 1
        for m in range(13):
            assert product_score(n, m) == score(n, multiplicities(m))
    assert score(3, {0: 1}) == Fraction(1, 2)
    assert score(3, {1: 1}) == Fraction(11, 16)
    print(f"{count} rank tests and 117 product profiles agree.")

    # Saturate a finite budget by a single irrep for comparison.
    n, g, length = 48, 4, 72
    grid = {2*(n+i*g): 1 for i in range(length)}
    d = dimension(grid)
    grid_success = score(n, grid)
    single = score(n, {d-1: 1})
    assert grid_success > single
    print(f"n={n}, D={d}: grid {float(grid_success):.6f}, "
          f"single spin {float(single):.6f}")
    limit = overlap(0.5)
    print(f"m=n^2: limiting overlap approximately {limit:.6f}")
    for n in (8, 16, 32):
        p = float(product_score(n, n*n))
        print(f"n={n}, m={n*n}: {p:.6f}")
    assert abs(p-limit) < 0.02


if __name__ == "__main__":
    main()
