# Why linear dimension can reset half the time

[Science map](README.md) · [Exact packing](packing.md) · [Reliable reset](threshold.md)

For the full rank benchmark $`K_n=\lfloor 2^n/(n+1)\rfloor`$ and dimension cap $`D_n=o(n^{3/2})`$, the optimum is

```math
p_n^*(D_n)=\min\left\{\frac12,\left(1-\frac{n}{D_n}\right)_+\right\}+o(1).
```

Here $`x_+=\max(x,0)`$. Thus a budget of $`2n`$ reaches one half in the limit. Even $`n^{1.49}`$ cannot improve that limit.

**Changing the register size.** More generally, take $`K\sim\alpha 2^n/(n+1)`$ for a fixed $`\alpha\gt0`$. The same formula holds with $`1/(1+\alpha)`$ in place of $`1/2`$. A fixed reduction by a factor of two allows two-thirds success. These statements are pointwise in $`\alpha`$.

## Why only one transfer survives

Recall the exact overlap $`\sum_k\min(P_k,c_nQ_k)`$ from [packing](packing.md), now with $`c_n\to1/\alpha`$. Under $`P`$ the bath couples to a spin $`t=n/2`$. Under $`Q`$ it couples to a mixed spin of typical size $`\sqrt n`$.

Fix $`0\lt\delta\lt1/10`$ and $`A\gt1`$. We bound the overlap contributed by the part of $`P`$ originating at bath spins $`\ell\ge\delta n`$.

1. Total spins $`k\lt2\delta n`$ receive $`O(\delta^2)`$ mass under $`P`$ for large $`n`$. Only $`|\ell-t|\lt2\delta n`$ can contribute there. In the spin addition formula the denominator is then of order $`n^2`$ and the sum of $`d_k`$ over those small spins is $`O(\delta^2 n^2)`$.
2. Apart from $`3/(4A^2)`$ mass, $`Q`$ lies within $`A\sqrt n`$ of occupied bath labels. For $`k\ge2\delta n`$, these labels are at least $`\delta n`$ eventually. There are at most $`D_n/(2\delta n)`$ of them. Their neighborhoods cover $`O(AD_n/(\delta\sqrt n))`$ possible total spins.
3. Each point mass conditional on $`\ell\ge\delta n`$ under $`P`$ is at most $`1/d_t+1/d_\ell`$. Its contribution within the neighborhoods is therefore $`O(AD_n/(\delta^2 n^{3/2}))=o(1)`$.

The remaining occupied mass originates at $`\ell\lt\delta n`$, with total weight $`L`$. It lands within $`\delta n`$ of $`t`$. Up to the same tail bound, the available mass there originates at $`|\ell-t|\lt2\delta n`$, with total weight $`U`$. These bath regions are disjoint. Combining the estimates gives

```math
p(B,K)\le\min(L,c_nU)+O_\alpha(\delta^2+A^{-2})+o(1),
\qquad L+U\le1.
```

The minimum cannot exceed $`c_n/(1+c_n)`$. If $`U\gt0`$, at least one of its irreducible representations costs $`(1-4\delta)n`$ dimensions, so $`L\le1-(1-4\delta)n/D_n`$. When $`D_n\lt(1-4\delta)n`$, $`U=0`$. Otherwise the correction $`4\delta n/D_n`$ is uniformly $`O(\delta)`$. Taking $`n`$ large, then $`A`$ large and $`\delta`$ small proves both upper bounds.

## A bath that makes the two masses agree

Take **one copy of spin** $`t`$ and a direct sum of low spins. Use a budget for the low component of

```math
B_n=\min\left\{\left\lfloor\frac{n+1}{\alpha}\right\rfloor,
                   (D_n-n-1)_+\right\}.
```

If $`D_n\lt n+1`$, skip this construction. It suffices to handle subsequences with $`B_n/n`$ bounded away from zero, since the upper bound tends to zero when $`B_n/n\to0`$.

The ideal low-spin weights would be $`r_n(j)`$, the law of the total spin of the mixed particles. On coupling to the aligned input, this component would give the law

```math
\sum_j r_n(j)H(t,j;k)=\sum_j r_n(j)H(j,t;k).
```

The right side is precisely the available law from the single high-spin component. A literal copy of the mixed particles would cost exponential dimension. The following rounding uses at most $`B_n`$ dimensions.

- Discard labels $`j\gt n^{9/16}`$. The lost mass is $`O(n^{-1/8})`$ by the second moment.
- Partition the retained allowed labels into bins of $`\lceil n^{1/4}\rceil`$ consecutive values, with a possibly shorter final bin. For each bin $`I`$, pick its smallest label $`\ell_I`$ and use $`\lfloor B_n r_n(I)/d_{\ell_I}\rfloor`$ copies of this spin. There are $`O(n^{5/16})`$ bins, each losing at most $`O(n^{9/16})`$ dimensions to rounding. The actual low dimension $`B'_n`$ is $`B_n-o(n)`$.
- Replacing $`j\ge n^{1/3}`$ by its representative costs $`O(n^{-1/12})`$ in conditional total variation. Indeed both addition laws are proportional to $`d_k`$ on nested supports of the same parity, so the distance is $`1-d_{\ell_I}/d_j`$. For smaller $`j`$, the [mixed spin formula](packing.md#two-distributions-on-total-spin) gives $`r_n(j)\le C(j+1)^2/n^{3/2}`$. Their combined mass is $`O(n^{-1/2})`$.

After normalizing the low component, its coupled law therefore differs from the high component's available law by $`o(1)`$ in total variation. Counting just these matched terms gives success at least

```math
\frac{\min(B'_n,c_n(n+1))}{B'_n+n+1}-o(1).
```

Substitution gives the stated formula, with all copies counted as whole irreducible representations. This mechanism works even when $`n`$ is odd because the low labels have the same spin parity as $`t`$.
