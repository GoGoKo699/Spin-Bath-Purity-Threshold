# Related work and attribution

[Scientific account](../science/README.md) · [Bibliography](references.bib)

## Symmetry and usable purity

[Bartlett, Rudolph and Spekkens](https://arxiv.org/abs/quant-ph/0610030v3), §§II.C and III.A.2, explain twirling, the decomposition into irreducible and multiplicity spaces, and the spin-½ example. [Vaccaro, Anselmi, Wiseman and Jacobs](https://arxiv.org/abs/quant-ph/0501121v2), Eqs. (2.7) and (2.24), describe the work benchmark under a superselection rule through the symmetrized state. In the aligned-spin example the corresponding entropy loss in bits is $`\log_2(n+1)`$. [Quantum Learning Dissipation](https://github.com/GoGoKo699/Quantum-Learning-Dissipation/blob/8fb43e5cd5a67c9987a40ecd373e771767dbec1c/science/coherent.md) uses the same symmetric rank for expected work from an unknown pure-qubit stream, with a causal memory and a separate restoration requirement.

The [rank benchmark](../science/packing.md) follows from these familiar structures. The question here is which unpolarized finite baths realize the benchmark as a population transfer to a neutral register under a single invariant unitary. A pure-state work formula or a dimension for storing an unknown direction does not give the needed bath representation.

## Conservation and finite baths

- [Scharlau and Müller](https://arxiv.org/abs/1605.06092v4), Lemma 8, count available states in conserved energy shells. [Thermal Bath Branching Cost](https://github.com/GoGoKo699/Thermal-Bath-Branching-Cost/blob/93aad2d4d0cbc57189c5acfc42aafa163711769e/science/forest-converse.md) uses the same packing principle for thermal multilevel cooling. Here the occupied and accepted subspaces both contain all magnetic numbers within each occupied copy. That permits an exact permutation on multiplicities. A comparison of the two resulting spin laws controls its success.
- [Xuereb et al.](https://arxiv.org/abs/2506.10059v2), Appendix F, examine cooling with energy and an additional commuting charge and raise the noncommuting case. [Noncommuting Charge Cooling](https://github.com/GoGoKo699/Noncommuting-Charge-Cooling/blob/ad66bbe577f0d2072d6c02088af5936a4cb249a7/science/finite-bath.md) also uses invariant multiplicity operations, for a fixed target spin and independent polarized bath spins. Here the polarization is supplied by the extensive input, the target is neutral, and the bath spectrum itself is optimized.
- [Croucher and Vaccaro](https://arxiv.org/abs/2111.10930v2), §II, analyze equilibration and controlled flips with a finite spin reservoir. [Baghali Khanian et al.](https://arxiv.org/abs/2011.08020v3), §§II and III.D, study bath rates with asymptotically approximate charge conservation. The present restriction requires exact conservation in each finite interaction. It keeps track of a register size within one level of the averaged rank ratio.

The [sparse grid and converse](../science/threshold.md) use a common bath in both spin distributions. One distribution is broad conditional on a large bath spin, while the other is concentrated within order $`\sqrt n`$ of its bath label. Combining the required number of distinct labels with their dimension cost gives the threshold. The [half ceiling](../science/subcritical.md) describes a different mechanism at smaller dimensions, where the two useful parts of the bath occupy disjoint ranges.
