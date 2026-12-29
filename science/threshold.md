# Which bath dimensions allow reliable reset?

[Science map](README.md) · [Exact packing](packing.md) · [Below the threshold](subcritical.md)

Let $`P,Q,t,d_j,w_\ell`$ be as in [the model](packing.md), and set $`K=K_n=\lfloor 2^n/(n+1)\rfloor`$. Let $`p_n^*(D_n)`$ be the best register-zero population over all bath representations of dimension **at most** the integer $`D_n\ge1`$ and all allowed unitaries. There are finitely many representation types under each cap.

**Dimension theorem.** Along any sequence of budgets,

```math
p_n^*(D_n)\longrightarrow1
\quad\Longleftrightarrow\quad
D_n/n^{3/2}\longrightarrow\infty.
```

For each fixed admissible error strictly between zero and one half, the minimum dimension is of order $`n^{3/2}`$. This follows from the construction below and the [half ceiling](subcritical.md). The theorem also excludes vanishing error at any fixed multiple of that scale.

## Construction with a sparse spin spectrum

Choose $`W\ge1`$, $`0\lt\eta\le1`$, and for sufficiently large $`n`$ set

```math
g=\lfloor\eta\sqrt n\rfloor,\qquad
L=\lceil Wn/g\rceil,\qquad
\ell_i=n+ig,\quad 0\le i\lt L.
```

Take one copy of each spin $`\ell_i`$, prepare the maximally mixed bath and use the [multiplicity permutation](packing.md#exact-optimum-and-protocol). The dimension is

```math
D=L[2n+1+(L-1)g]
=O\!\left(W(1+W)n^{3/2}/\eta\right).
```

The largest spin is at most $`(1+W)n`$. This construction assumes access to such high spins and to arbitrary invariant control on the chosen direct sum.

**Why the spacing works.** Let $`\mu`$ be the *uniform* law on the $`L`$ spin labels, $`U`$ the uniform law on magnetic numbers $`-t,\ldots,t`$, and $`F`$ the law with masses $`f_n(x)`$ from [magnetic counting](packing.md#two-distributions-on-total-spin). Write $`\bar d=D/L`$. Cancellation of $`d_{\ell_i}`$ against the denominator of the addition law gives

```math
P_k=\frac{d_k}{\bar d}(\mu*U)_k,\qquad
Q_k=\frac{d_k}{\bar d}(\mu*F)_k.
```

Indeed $`\ell_i\ge t`$, so the condition on the smaller spin $`j`$ is simply $`j\ge |k-\ell_i|`$ on the correct parity. Summing $`r_n(j)/d_j`$ telescopes to $`f_n(k-\ell_i)`$. The factor $`d_k/\bar d`$ is at most 2 on the common support, since $`k\le n+(L-1)g+t`$. Thus it suffices to bound twice the variation distance between the two convolutions.

Let $`\nu`$ be $`\mu`$ shifted by an independent uniform integer from 0 through $`g-1`$. It is uniform on a contiguous interval of length $`Lg`$. For either kernel, smoothing the grid changes the convolution in total variation by at most $`g`$ times the largest kernel atom. A unit shift of a unimodal law on a unit lattice costs exactly this largest atom, by summing successive differences up to and down from a mode. Average the shifts and use the triangle inequality. The atoms are $`1/(n+1)`$ and at most $`2/\sqrt n`$ by the central binomial bound. Finally, two translates of $`\nu`$ by elements of the common kernel support differ by at most $`n/(Lg)`$ in total variation. Averaging over any coupling of the translates yields

```math
\mathrm{TV}(P,Q)
\le 2\left(\frac{g}{n+1}+\frac{2g}{\sqrt n}+\frac{n}{Lg}\right).
```

For any target accuracy first take $`W`$ large and $`\eta`$ small, then take $`n`$ large. The required dimension fits any supercritical budget eventually. These estimates give, for example, dimension $`O(\epsilon^{-3} n^{3/2})`$ at each fixed small error $`\epsilon`$ with maximum spin $`O(n/\epsilon)`$. No optimal dependence on $`\epsilon`$ is claimed.

## Necessity for every bath representation

Suppose a subsequence has $`D_n\le Cn^{3/2}`$ and error tending to zero. Exact packing forces $`\mathrm{TV}(P,Q)\to0`$. Two tests give incompatible requirements on the bath-spin distribution.

### A sparse high-spin tail cannot carry most of the mass

If the bath label is $`\ell`$, a draw under $`Q`$ is within $`A\sqrt n`$ of $`\ell`$ except with probability at most $`3/(4A^2)`$ by the second moment of the mixed spin and the triangle rule. Above $`k\ge Rn/2`$ for fixed $`R\ge2`$, such neighborhoods eventually come only from labels $`\ell\ge Rn/3`$. There are at most $`3C\sqrt n/(2R)`$ distinct such labels, because each costs at least $`2Rn/3`$ dimensions.

Let $`U_R`$ be their union of neighborhoods. Each contains at most $`4A\sqrt n+2`$ possible half-integer labels, including both parities. Under $`P`$, all draws from $`\ell\ge Rn`$ have $`k\ge Rn/2`$, and each conditional point probability is at most $`2/(n+1)`$ by spin addition. Counting the points inside $`U_R`$ and testing its complement above $`Rn/2`$ gives

```math
\sum_{\ell\ge Rn} w_\ell
\le \frac{2}{n+1}\frac{3C\sqrt n}{2R}(4A\sqrt n+2)
  +\frac{3}{4A^2}+\mathrm{TV}(P,Q).
```

Choose fixed $`A`$ large and then $`R`$ large enough that at least three quarters of the mass lies below $`Rn`$ for all sufficiently large indices. No bound on the bath's mean squared spin was used.

### A bounded rotation test still detects the aligned input

For a rotation through angle $`2x`$, the normalized trace in spin $`j`$ is

```math
u_j(x)=\frac{\sin(d_jx)}{d_j\sin x}.
```

It is the average of the phases $`e^{2imx}`$ over magnetic numbers, so $`|u_j|\le1`$. Traces multiply on tensor products. In particular $`u_{1/2}(x)=\cos x`$ and

```math
\mathbb E_P u_k(x)-\mathbb E_Q u_k(x)
 =[u_t(x)-(\cos x)^n]\sum_\ell w_\ell u_\ell(x).
```

Set $`x=1/(5Rn)`$. For $`\ell\lt Rn`$, we have $`d_\ell x\le 0.41`$ eventually, so $`u_\ell(x)\gt0.9`$ using $`\sin y\ge y-y^3/6`$ on this interval. Even allowing the remaining mass to contribute with the opposite sign, the bath factor is at least $`0.75(0.9)-0.25`$. The bracket tends to

```math
\frac{\sin(1/(5R))}{1/(5R)}-1\ne 0.
```

The absolute difference of expectations is bounded by $`2\,\mathrm{TV}(P,Q)`$. This contradicts vanishing error and proves necessity.

A very large spin alone helps little. If a bath consists of one spin $`\ell\ge t`$, its occupied law has maximum atom at most $`2/(n+1)`$. Its available law concentrates in a window of width $`O(\sqrt n)`$ at any fixed tail tolerance. Their overlap tends to zero, however large that spin is. The construction spreads the bath across many nearby spin values.
