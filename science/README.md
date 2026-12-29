# Scientific account

[Overview](../README.md) · [Learning route](../learning/README.md) · [Prior work](../references/RELATED_WORK.md)

Exact spin conservation forces two counts to agree in the same sector. The input count tells us how many copies of a given spin need to move. The output count tells us how many copies can hold a zero in the register. A maximally mixed bath changes both counts at once.

| Question | Where to find the argument |
|---|---|
| Which register and which operations are allowed? | [Exact packing](packing.md) derives the rank benchmark, probability laws, optimal unitary and a four-spin example. |
| Which engineered bath sizes suffice? | [Threshold proof](threshold.md) constructs a grid of spins, then combines a counting bound with a rotation test to exclude every bounded multiple of the critical dimension at vanishing error. |
| Why is one half attainable so much earlier? | [Below the threshold](subcritical.md) proves the full low-budget success law, including a fixed change in register size. |
| What happens with ordinary bath qubits? | [Product bath](product.md) computes the crossover when their number is comparable to the square of the input count. |

The [numerical checks](../verification/README.md) test exact ranks and a physical unitary. The asymptotic bounds rely on the analytical arguments. The exact optimal success curve for engineered baths at a fixed positive multiple of $`n^{3/2}`$ remains open.
