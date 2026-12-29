# A bath made of independent spin halves

[Science map](README.md) · [Exact packing](packing.md) · [Engineered spectra](threshold.md)

Replace the optimized bath by $`m=m_n`$ independent maximally mixed spin-½ particles. Its dimension is $`2^m`$, and its spin distribution is fixed. Keep the aligned input, register size $`K_n`$ and global conserving unitary unchanged.

**Product bath theorem.** Reset error tends to zero exactly when $`m/n^2\to\infty`$. If $`m=o(n^2)`$, success tends to zero. At $`m/n^2\to c\in(0,\infty)`$ the optimum tends to the overlap of two continuous densities given below.

## The two extreme regimes

In the [rotation test](threshold.md#a-bounded-rotation-test-still-detects-the-aligned-input), the bath factor at $`x=1/n`$ is $`\cos(1/n)^m`$. Along any subsequence with $`m=O(n^2)`$, it stays bounded away from zero while the aligned-minus-mixed factor tends to $`\sin(1)-1`$. This proves necessity.

If $`m=o(n^2)`$, the bath spin divided by $`n`$ vanishes in probability by its second moment. Thus the occupied law $`P`$ concentrates at $`k/n=1/2`$. The available law $`Q=r_{m+n}`$ concentrates at $`k/n=0`$. Such a bath can have exponential dimension while failing almost completely.

For sufficiency put $`a_n=t/\sqrt m`$ and suppose $`a_n\to0`$. Define $`h_m(\ell)=r_m(\ell)/d_\ell=f_m(\ell)-f_m(\ell+1)`$ as in [magnetic counting](packing.md#two-distributions-on-total-spin). For an allowed total spin $`k`$, coupling a fixed spin $`j\le t`$ of the source parity gives probability

```math
\frac{d_k}{d_j}\sum_{\ell=|k-j|}^{k+j} h_m(\ell)
```

in unit steps. On any compact range $`0\lt u\le k/\sqrt m\le v\lt\infty`$, eventually $`k\gt t`$, so this averages $`d_j`$ terms, times $`d_k`$. All the terms have ratio $`1+o(1)`$ to the one at the nearest admissible bath spin to $`k`$, uniformly in $`j`$. Indeed $`h_m(\ell)=d_\ell f_m(\ell)/(m/2+\ell+1)`$ and the adjacent binomial ratio is $`(m/2-\ell)/(m/2+\ell+1)=1+O_{u,v}(m^{-1/2})`$. Only $`o(\sqrt m)`$ steps are needed.

The laws for $`j=t`$ and for the mixture $`j\sim r_n`$ therefore agree to vanishing relative error on this range. The mixed bath has probability $`O(u^3)+o(1)`$ below $`2u\sqrt m`$ by the small-spin bound and $`O(v^{-2})`$ above $`v\sqrt m/2`$ by its second moment. Coupling moves its spin by at most $`t=o(\sqrt m)`$. Taking $`u`$ small and $`v`$ large proves convergence in total variation.

## The crossover

Suppose $`a_n\to a=1/(2\sqrt c)\gt0`$. Telescoping the sum with $`j=t`$ gives

```math
P_k=\frac{d_k}{d_t}\big[f_m(|k-t|)-f_m(k+t+1)\big].
```

Write $`x=k/\sqrt m`$ and $`F(x)=\sqrt{2/\pi}\exp(-2x^2)`$. Stirling's formula on bounded intervals gives $`\sqrt m f_m(y)=F(y/\sqrt m)+o(1)`$ uniformly for allowed $`y=O(\sqrt m)`$. The finite difference above and the exact formula for $`r_{m+n}`$ now give, uniformly for bounded $`x\ge0`$,

```math
\begin{aligned}
\sqrt m P_k&=g_a(x)+o(1),&
g_a(x)&=\frac{x}{a}[F(x-a)-F(x+a)],\\
\sqrt m Q_k&=g_0(x)+o(1),&
g_0(x)&=8x^2 F(x).
\end{aligned}
```

Here $`n/m\to0`$, so $`m+n`$ and $`m`$ give the same scaling for the second line. The second moment and triangle rule again give tight tails. The unit lattice in $`k`$ yields the Riemann sum limit

```math
\lim p(B,K_n)=\int_0^\infty \min\{g_a(x),g_0(x)\}\,dx .
```

Both densities are positive away from zero and integrate to one by the same tightness argument. Their ratio tends to $`\exp(-2a^2)`$ at the origin, so the overlap is strictly between zero and one. The [finite checks](../verification/README.md) compare this law with exact spin counts.
