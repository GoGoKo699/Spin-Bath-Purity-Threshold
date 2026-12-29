# From a missing Cartesian frame to a finite bath

The educational anchor is Stephen D. Bartlett, Terry Rudolph and Robert W. Spekkens, [*Reference frames, superselection rules, and quantum information*](https://arxiv.org/abs/quant-ph/0610030v3), Rev. Mod. Phys. **79**, 555 (2007). Page numbers below refer to the authors' third arXiv version.

## Reading the decomposition

Read [§II.C, pp. 6–9](https://arxiv.org/pdf/quant-ph/0610030#page=6), especially Eqs. (2.22)–(2.25). Their charge $`q`$ becomes a total spin $`k`$. Their $`\mathcal M_q`$ becomes $`V_k`$, the space in which rotations act. Their $`\mathcal N_q`$ lists independent copies of this spin. In our problem a register label belongs to the latter space because a rotation acts trivially on it.

The review explains why averaging over a frame loses orientation information. In this model even a known orientation cannot change the result of a fixed allowed unitary on the spinless register. It is the commutation rule that makes averaging exact. We still have to exhibit a unitary on precisely the supplied systems.

## A spin label is not a storage address

Read [§III.A.2, pp. 11–13](https://arxiv.org/pdf/quant-ph/0610030#page=11) for examples with two and three spin halves. Two particles have a singlet and a triplet. The triplet has three magnetic states but only one copy. A unitary commuting with every rotation has no freedom to pick three different actions on those magnetic states. Three particles already have two copies of spin ½, because the first two particles can couple as a singlet or as a triplet.

Now take three aligned particles with a fourth mixed one. The aligned input forces the first three into spin 3/2. Of the three copies of total spin 1 in four particles, only one can be occupied initially. That spare multiplicity is precisely what the [bit reset](../science/packing.md#three-aligned-spins-and-one-bath-spin) uses. Repeat the count in the fully symmetric spin-2 sector to see why a perfect reset fails.

## What the bath must do

Follow the [exact formula](../science/packing.md#exact-optimum-and-protocol). A maximally mixed bath weights each spin by its dimension times its number of copies. The same weights appear on both sides of the reset problem. The [grid construction](../science/threshold.md) makes the two counts close by using many spin labels. The [low-budget construction](../science/subcritical.md) instead arranges for two different parts of the bath to supply one matching pair of distributions. These dimension estimates require additional arguments beyond the frame decomposition.

[Milestones](MILESTONES.md) · [Verification](../verification/README.md)
