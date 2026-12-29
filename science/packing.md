# Angular momentum and the exact reset probability

[Science map](README.md) · [Dimension threshold](threshold.md) · [Checks](../verification/README.md)

## The resource and the task

Supply $`n`$ spin-½ particles in the same pure state, with unknown common orientation, a bath $`B`$ of dimension $`D`$ in $`I_B/D`$, and a register $`R`$ of dimension $`K`$ in $`I_R/K`$. The three inputs are independent. Rotations act trivially on the register. The bath can carry **any** finite-dimensional unitary representation of SU(2), including repeated irreducible representations. All Hamiltonians are degenerate.

Use one unitary on these systems, commuting exactly with all three components of total angular momentum. The spins and bath can be discarded. There is no other system, measurement, postselection, direction reference or requirement to return the bath. Optimize the population of a fixed pure register state $`|0\rangle`$. The optimum applies uniformly over orientations.

This tests the transfer of purity to spinless storage. It makes no claim about mechanical work, extractable energy, reset of an arbitrary reference-entangled register, or the complexity of the control.

## Why this register size?

Let $`V_j`$ be spin $`j`$ with dimension $`d_j=2j+1`$. Write $`t=n/2`$. The aligned spins occupy the symmetric subspace $`V_t`$. A common rotation of the input leaves the register output unchanged by invariance of the other inputs, the unitary and the partial trace. We can therefore replace the aligned state by its Haar average, the normalized projector onto $`V_t`$. This is a calculation of the output for each direction. No random rotation is needed in a protocol.

The averaged input has rank $`d_t DK`$, with equal nonzero eigenvalues. The subspace with register zero has dimension $`2^nD`$. Ignoring spin restrictions after averaging, exact reset is possible precisely at

```math
K\le K_n=\left\lfloor\frac{2^n}{n+1}\right\rfloor.
```

A unitary can then pack the entire support into this subspace. This is also the unrestricted threshold for a single operation working perfectly for all directions, since the aligned vectors span $`V_t`$. Conservation forces the packing to succeed separately in every total spin.

## Two distributions on total spin

Write $`B=\bigoplus_\ell V_\ell\otimes\mathbb C^{m_\ell}`$, so the probability of bath spin $`\ell`$ is $`w_\ell=d_\ell m_\ell/D`$. The Clebsch–Gordan rule gives one copy of each spin $`k`$ from $`|j-\ell|`$ through $`j+\ell`$ in unit steps. For two independent maximally mixed irreducible spins, set

```math
H(j,\ell;k)=
\begin{cases}
d_k/(d_jd_\ell), & k=|j-\ell|, |j-\ell|+1,\ldots,j+\ell,\\
0, & \text{otherwise}.
\end{cases}
```

Let $`r_n(j)`$ denote the spin distribution of $`n`$ maximally mixed spin halves. Define

```math
P_k=\sum_\ell w_\ell H(t,\ell;k),\qquad
Q_k=\sum_{j,\ell}r_n(j)w_\ell H(j,\ell;k).
```

The occupied input has law $`P`$. A uniform draw from the available register-zero subspace has law $`Q`$. Neither law requires measuring a charge.

For later use put $`f_n(x)=2^{-n}\binom{n}{n/2-x}`$, with zero for invalid lower indices. Each spin $`j`$ contains one state of each magnetic number from $`-j`$ to $`j`$. Subtracting counts for magnetic numbers $`j`$ and $`j+1`$ gives

```math
\begin{aligned}
r_n(j)&=d_j[f_n(j)-f_n(j+1)]\\
&=\frac{d_j^2}{n/2+j+1}f_n(j).
\end{aligned}
```

The allowed labels are nonnegative with $`n/2-j`$ integral. Also $`\mathbb E_{r_n} j(j+1)=3n/4`$, since the individual squared spins contribute $`3/4`$ each and all cross terms have zero trace. Thus the spin of mixed particles is typically of order $`\sqrt n`$, far below $`t`$.

## Exact optimum and protocol

With $`c_n=2^n/(K d_t)`$ the optimum for the specified bath is

```math
p(B,K)=\sum_k \min(P_k,c_n Q_k).
```

**Proof and implementation.** Let $`a_k`$ and $`b_k`$ count the copies of $`V_k`$ in $`V_t\otimes B`$ and the full spins-plus-bath space, respectively. Thus $`P_k=d_k a_k/(d_t D)`$ and $`Q_k=d_k b_k/(2^n D)`$. By Schur's lemma every conserving unitary acts as the identity on each $`V_k`$ and as an arbitrary unitary on its multiplicity space, including the register. In that space the occupied input projector has rank $`Ka_k`$ and the accepted output projector has rank $`b_k`$. Their overlap after any rotation is at most the smaller rank.

Choose bases resolving the initial spin of the particles, the bath spin, each coupling branch and the register. In each total spin, send as many occupied multiplicity labels as possible to distinct register-zero labels. Map the rest to unused labels and complete to a permutation. Apply this same assignment for every magnetic component. This single invariant unitary attains the bound, since each matched multiplicity contributes $`d_k/(d_t D K)`$ to the output population. Its register is diagonal, so the minimum half trace distance from the target is also exactly $`1-p(B,K)`$ by the two-outcome test of register zero.

At $`K=K_n`$, $`c_n=1+O(n2^{-n})`$. With total variation defined as half the sum of absolute differences,

```math
0\le p(B,K_n)-[1-\mathrm{TV}(P,Q)]\le c_n-1.
```

The estimate is uniform over baths. The [threshold proof](threshold.md) exploits both the width and the support of these laws.

## Three aligned spins and one bath spin

For $`n=3`$, the target is a bit. With no bath, the maximal spin occurs only once, so the bit remains mixed. With one mixed spin half, addition to the symmetric spin $`3/2`$ gives spin 1 or 2. All four spin halves together have multiplicities 2, 3 and 1 at total spins 0, 1 and 2.

| Total spin | Occupied mass | Available mass | Matched mass |
|---|---:|---:|---:|
| 0 | 0 | 2/16 | 0 |
| 1 | 3/8 | 9/16 | 3/8 |
| 2 | 5/8 | 5/16 | 5/16 |

The target population is **11/16**. Spin 2 has no spare multiplicity to absorb a bit. Spin 1 has enough room to reset it exactly. The [matrix check](../verification/four_spins.py) constructs this unitary directly from permutations of the physical spins.
