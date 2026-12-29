"""Explicit swaps on four physical spins and one spinless bit. Requires NumPy."""
from functools import reduce
from itertools import permutations

import numpy as np

TOL = 1e-12


def tensor(*factors):
    return reduce(np.kron, factors)


def permutation(order):
    """Reorder the output tensor factors of an identity matrix."""
    n = len(order)
    return (np.eye(2**n).reshape((2,)*n + (2**n,))
            .transpose((*order, n)).reshape(2**n, -1))


def symmetric(n):
    return np.mean([permutation(p) for p in permutations(range(n))], axis=0)


def check():
    ident = np.eye
    # The part of Sym^3 x C^2 outside Sym^4 has three dimensions.
    full = symmetric(4)
    occupied = tensor(symmetric(3), ident(2)) - full
    spare = tensor(ident(4) - symmetric(2), symmetric(2))
    assert abs(np.trace(full)-5) < TOL and abs(np.trace(occupied)-3) < TOL
    assert np.linalg.norm(spare @ occupied) < TOL
    # Exchange a spin from each pair, then project. Normalize the intertwiner.
    w = spare @ permutation([0, 3, 2, 1]) @ occupied
    w *= (3 / np.trace(w.T @ w))**0.5
    assert np.linalg.norm(w.T @ w - occupied) < TOL
    assert np.linalg.norm(w @ w.T - spare) < TOL
    zero, one = ident(2)[:, :1], ident(2)[:, 1:]
    move = tensor(w, zero @ one.T)
    u = ident(32) + move + move.T - move.T @ move - move @ move.T
    assert np.linalg.norm(u.T @ u - ident(32)) < TOL
    for pauli in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]):
        spin = np.array(pauli)/2
        total = sum(tensor(ident(2**i), spin, ident(2**(4-i))) for i in range(4))
        assert np.linalg.norm(total @ u - u @ total) < TOL

    for vec in (zero, one, zero + 1j*one, zero + (0.6+0.4j)*one):
        projector = vec @ vec.T.conj() / np.linalg.norm(vec)**2
        state = tensor(projector, projector, projector, ident(2)/2, ident(2)/2)
        # Multiplicity one leaves the target mixed in the fully symmetric block.
        cap = 1 - np.trace(state @ tensor(full, ident(2))).real/2
        result = u @ state @ u.T
        bit = np.trace(result.reshape(16, 2, 16, 2), axis1=0, axis2=2)
        assert np.linalg.norm(bit - np.diag([cap, 1-cap])) < TOL
        assert abs(cap - 11/16) < TOL
    print("Four input directions, three conserved components, population 11/16.")


if __name__ == "__main__":
    check()
