# Finite checks

[Overview](../README.md) · [Exact packing](../science/packing.md) · [Product bath proof](../science/product.md)

Run from the repository root with Python 3.10 or later, with assertions enabled.

```sh
python3 verification/verify.py
python3 verification/four_spins.py
```

The [counting script](verify.py) uses the standard library. All spin keys are twice the physical spin. It compares two ways to find irreducible multiplicities, directly coupling irreducible spins and multiplying magnetic-number counts followed by adjacent differences. Both total dimensions and the resulting rational probability are checked. The tests include odd and even inputs, mixed spin parities, repeated copies and alternate register sizes.

| Check | Expected result |
|---|---|
| Four level counts for each of 80 bath choices at each input size 1–9 | 2,880 rank tests |
| Product bath formula versus direct coupling, bath sizes 0–12 | 117 matching profiles |
| 48 inputs, 72 spin labels spaced by four versus one spin, each bath of dimension 27,432 | 0.953824 versus 0.324769 |
| Product bath with $`m=n^2`$, at $`n=8,16,32`$ | 0.889499, 0.872108, 0.866135 |

The last comparison uses midpoint quadrature on the interval from 0 to 8 with step 0.0001 to estimate the limiting overlap, about 0.859857. This is an illustration. No certified integration error or monotonicity in particle count is assumed.

The [direct matrix check](four_spins.py) also requires NumPy. It builds the symmetric projectors by averaging permutations, projects a transposition between two equivalent three-dimensional subspaces and swaps them conditional on the register. It checks unitarity, all three spin commutators and the full output bit for four orientations to tolerance $`10^{-12}`$. The observed population is 11/16. No spin-distribution formula is used to build that unitary. Finite tests do not certify limiting laws.
