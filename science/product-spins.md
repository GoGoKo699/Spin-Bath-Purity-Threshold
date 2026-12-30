# Can one very large spin replace a bath?

Consider the [full-size register](packing.md) and a bath consisting of independent maximally mixed spins $`J_1\ge J_2\ge\cdots`$. The list may change with $`n`$. Zero spins may pad it. For any sublist let $`S^2`$ be its magnetic variance, the sum of $`J_i(J_i+1)/3`$ over the list. Write $`S_-`$ for the standard deviation after deleting the first spin.

**Criterion.** Optimal reset error vanishes if and only if $`S_-/n\to\infty`$. This recovers the [spin-half threshold](product.md). A divergent *total* standard deviation in units of $`n`$ is insufficient.

By the [multiplicity formula](packing.md), it suffices to compare the two total-spin laws for the bath combined with the aligned and fully mixed sources. The register rounding changes success by $`O(n2^{-n})`$. The aligned source is a maximally mixed spin $`t=n/2`$ after averaging directions. The mixed source is a mixture of spins $`j\le t`$ of the same parity. Combining either with extra independent mixed spins acts on the two laws by the same Markov kernel and cannot increase total variation.

## Why the largest spin must be discounted

Take a subsequence with $`S_-=O(n)`$. For an invariant system of total spin $`k`$ the characteristic function of a magnetic measurement at angle $`u`$ is

```math
\chi_k(u)=\frac{1}{2k+1}\sum_{m=-k}^{k}e^{imu}.
```

It has modulus at most one. At $`u=c/n`$ the aligned and mixed source factors tend to $`\sin(c/2)/(c/2)`$ and one, respectively. If $`J_1=O(n)`$ the full bath factor is at least $`1-u^2 S^2/2`$ by symmetry and the cosine inequality. Fixing sufficiently small positive $`c`$ leaves a detectable gap, which also separates the spin laws.

Otherwise take a further subsequence with $`J_1/n\to\infty`$. Couple the source first to the smaller spins, obtaining a random spin $`j`$. In either experiment $`\mathbb E[j(j+1)]=O(n^2)`$ since the magnetic variance adds and equals one third of this expectation. For $`j\le J_1`$, the conditional law of $`k-J_1`$ after adding the large spin has probabilities

```math
\frac{1+2m/(2J_1+1)}{2j+1},\qquad -j\le m\le j
```

in unit steps. Its distance from the uniform magnetic law is $`O(j/J_1)`$. The exceptional event $`j\gt J_1`$ has vanishing probability. Thus the bounded test $`e^{iu(k-J_1)}`$ reproduces the magnetic characteristic function of the smaller system to $`o(1)`$. Its bath factor is bounded away from zero by the earlier estimate with $`S_-`$. The gap persists even if the large spin has arbitrarily high variance.

## Two large spins

Suppose $`J_2/n\to\infty`$. Keep only the first two spins for the comparison. Their total spin $`l`$ has mass $`(2l+1)/C`$ on the unit lattice from $`J_1-J_2`$ through $`J_1+J_2`$, where $`C=(2J_1+1)(2J_2+1)`$. Coupling a source spin $`j\le t`$ gives probability

```math
\frac{2k+1}{C(2j+1)}
\#\{l:\ |k-j|\le l\le k+j,\ J_1-J_2\le l\le J_1+J_2\}
```

at each compatible $`k`$. At distance at least $`t`$ inside the interval all $`2j+1`$ terms occur. All resulting laws coincide there and have common lattice parity. The two boundary strips and their extensions have $`O(n+1)`$ sites of mass $`O(1/J_2)`$ each. Their contribution vanishes uniformly.

## Many smaller spins

The remaining case along subsequences is $`J_2=O(n)`$ and $`S_-/n\to\infty`$. Ignore the first spin for now and put $`s=S_-`$. The magnetic coordinate is a sum of independent discrete uniforms. Each has range $`o(s)`$, so the centered coordinate divided by $`s`$ converges to a standard normal by the Lindeberg theorem. Write its mass function as $`f(l)`$ on the appropriate unit lattice and let $`\phi`$ be the normal density.

We need a local derivative as well as a central limit. On every compact interval inside the positive half-line,

```math
s f(l)=\phi(l/s)+o(1),\qquad
s^2[f(l)-f(l+1)]=(l/s)\phi(l/s)+o(1).
```

Here are details. The masses are symmetric and log-concave on consecutive sites. Indeed a discrete uniform has a Toeplitz matrix of translates with nonnegative minors of size two, by its interval support. The property survives convolution by matrix multiplication and Cauchy–Binet, and adjacent minors give log-concavity. Therefore the masses decrease on the positive side. Bound each scaled mass between the average densities on short adjacent left and right intervals. Weak convergence to a continuous law makes these averages converge uniformly for any fixed interval length, by uniform convergence of distribution functions. Shrinking the intervals proves the first estimate. Piecewise linear interpolation of $`\ln(s f(l))`$ on the scaled lattice now converges locally uniformly to $`\ln\phi`$. Concavity traps each segment slope between nearby secants. Shrinking the secant width gives slope $`-l/s+o(1)`$ uniformly, proving the second estimate by exponentiation.

The bath multiplicity per unit dimension at spin $`l`$ is $`f(l)-f(l+1)`$ by magnetic counting. On a compact positive range of $`k/s`$, coupling any source spin $`j\le t=o(s)`$ gives mass

```math
\frac{2k+1}{2j+1}\sum_{l=k-j}^{k+j}[f(l)-f(l+1)]
=\frac{2(k/s)^2\phi(k/s)+o(1)}s .
```

The estimate is uniform in $`j`$. The limiting density integrates to one on the positive half-line. Exhausting it by compact intervals proves total variation convergence between the two laws. Restoring the omitted spin preserves the conclusion. Every subsequence with $`S_-/n\to\infty`$ has a further subsequence covered by one of the two sufficiency arguments.

## Resource check

Take one spin $`n^3`$ and $`n`$ independent spin halves. Their combined variance grows as $`n^6/3`$, yet the residual variance is only $`n/4`$ and the criterion rules out vanishing error. Replacing one half by a spin $`n^2`$ reverses the conclusion. All irreducible dimensions multiply in the physical cost. This result concerns a product architecture, distinct from optimizing an arbitrary direct sum. The [symmetry literature](https://arxiv.org/abs/quant-ph/0501121) supplies the general resource setting. The decision here uses the angular momentum multiplicities of this particular reset task.

## Reproduce the finite check

From the repository root use Python 3.10 or newer. Run the [standard-library calculation](../verification/check_product_spins.py) with `python3 verification/check_product_spins.py`. Its final line ends in `OK`. The check counts angular momentum multiplicities exactly for finite products. The limit also needs the argument for many small spins.

[Learning route](../learning/README.md) · [Project overview](../README.md)
