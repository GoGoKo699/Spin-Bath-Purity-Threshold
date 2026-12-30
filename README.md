# How large a spin bath can unlock the purity of aligned particles?

A supply of $`n`$ aligned spin-½ particles can, by rank counting, reset a maximally mixed spinless register with $`\lfloor 2^n/(n+1)\rfloor`$ levels even when the common direction is unknown. What does it cost to realize that reset while conserving every component of angular momentum?

**The optimum reset error vanishes exactly when the allowed bath dimension grows faster than $`n^{3/2}`$.** A sparse set of high spins achieves this with a maximally mixed bath and one rotation-invariant unitary. Each irreducible spin and every copy count toward the dimension.

| Bath resource at the full register size | Best probability of finding register zero |
|---|---|
| Dimension budget below linear order | Tends to zero |
| Budget $`2n`$ through any $`o(n^{3/2})`$ budget at least that large | Tends to one half |
| Any fixed success target strictly between one half and one | Requires and suffices to spend order $`n^{3/2}`$ dimensions, with constants depending on the target |
| Independent maximally mixed spin halves | Approaches one exactly when their **number** grows faster than $`n^2`$ |

## What makes a bath useful?

The aligned particles have total spin $`n/2`$. Among all spin states, most of the space available for storing the register's entropy has spin of order $`\sqrt n`$. To move information without moving between total-spin sectors, the bath has to make these two different spin distributions overlap.

Choose a grid of bath spins separated by a small multiple of $`\sqrt n`$ and spanning a large multiple of $`n`$. In each joint spin sector, map as many occupied copies as possible into the space with register zero. At $`n=48`$, a grid of 72 spins from 48 to 332 in steps of four achieves population **0.953824**. A single irreducible spin of exactly the same dimension, 27,432, achieves **0.324769**. [Reproduce this comparison](verification/README.md).

The model permits arbitrary spin representations and unrestricted global conserving control. The particles and bath are consumed. The result concerns the purity of a specified initially mixed register. It does not price hardware for large spins, control time, gate count or mechanical work.

## Can one very large spin replace a bath?

For a product of maximally mixed spins of arbitrary sizes, remove the largest spin from the variance calculation. Perfect reset in the limit is possible exactly when the remaining variance divided by $`n^2`$ diverges. Two spins of size $`n^2`$ suffice. One spin of any size alone fails. [Proof and example](science/product-spins.md)

## Read and reproduce

- [Scientific account](science/README.md) · [Finite optimum and four-spin example](science/packing.md)
- [Sharp dimension theorem](science/threshold.md) · [Half ceiling and linear-size construction](science/subcritical.md) · [Ordinary spin bath](science/product.md)
- [Study guide](learning/README.md) · [30 milestones](learning/MILESTONES.md) · [Related work](references/RELATED_WORK.md) · [Reading guide for language models](llms.txt)

Run from the root with Python 3.10 or later. The direct matrix check also requires NumPy.

```sh
python3 verification/verify.py
python3 verification/four_spins.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
