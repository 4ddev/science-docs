#!/usr/bin/env python3
"""KGPT toy model: finite pointed cycles with a local carry composition.

This script is a falsifiable finite test, not a proof of the Riemann
hypothesis, of KGPT's physical axioms, or of a novel prime theorem.
Only uses the Python standard library.
"""
from math import pi


def cycle(n: int) -> tuple[int, ...]:
    """Successor permutation of a single pointed cycle rooted at 0."""
    if n < 1:
        raise ValueError('Cycle size must be positive')
    return tuple((i + 1) % n for i in range(n))


def insert_site(successor: tuple[int, ...]) -> tuple[int, ...]:
    """Add a new site on the directed edge into root 0."""
    n = len(successor)
    assert sorted(successor) == list(range(n)), 'Not a permutation'
    predecessor = successor.index(0)
    updated = list(successor)
    updated[predecessor] = n
    updated.append(0)
    return tuple(updated)


def carry_product(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
    """Local odometer: advance a; on passing root advance b."""
    m, n = len(a), len(b)
    assert sorted(a) == list(range(m)) and sorted(b) == list(range(n))
    successor = []
    for j in range(n):
        for i in range(m):
            nxt_i = a[i]
            nxt_j = b[j] if nxt_i == 0 else j
            successor.append(nxt_i + m * nxt_j)
    return tuple(successor)


def is_single_rooted_cycle(successor: tuple[int, ...]) -> bool:
    n = len(successor)
    visited = set()
    state = 0
    for _ in range(n):
        if state in visited:
            return False
        visited.add(state)
        state = successor[state]
    return state == 0 and len(visited) == n


def prime_by_trial_division(n: int) -> bool:
    return n > 1 and all(n % d for d in range(2, int(n**0.5) + 1))


def verify(max_n: int = 250, tensor_limit: int = 32):
    # The growth operation is a single local graph rewrite.
    state = cycle(1)
    for n in range(1, max_n + 1):
        assert state == cycle(n), ('growth', n)
        assert is_single_rooted_cycle(state), ('single cycle', n)
        state = insert_site(state)

    # The product operation is a single local carry rule; it makes a cycle
    # of length |A||B|. Check multiple nontrivial and unit cases.
    for m in range(1, tensor_limit + 1):
        for n in range(1, tensor_limit + 1):
            product = carry_product(cycle(m), cycle(n))
            assert product == cycle(m*n), ('product', m, n)
            assert (m*n)**2 == (m**2)*(n**2), ('second projection', m, n)

    # Identify reducibles by explicitly producing products of non-unit cycles,
    # not by seeding the construction with a list of prime numbers.
    composite_lengths = set()
    for m in range(2, max_n + 1):
        for n in range(2, max_n // m + 1):
            product = carry_product(cycle(m), cycle(n))
            assert product == cycle(m*n)
            composite_lengths.add(len(product))
    irreducible_lengths = [n for n in range(2, max_n + 1)
                           if n not in composite_lengths]
    expected_primes = [n for n in range(2, max_n + 1)
                       if prime_by_trial_division(n)]
    assert irreducible_lengths == expected_primes

    # A different multiplicative projection Pi_2(C_n)=n^2 preserves the
    # product law but sends the irreducible C_2 to composite 4.
    assert len(cycle(2))**2 == 4 and not prime_by_trial_division(4)
    print(f'Growth rule verified: C_1 ... C_{max_n}')
    print(f'Carry rule and alternative multiplicative projection verified: {tensor_limit} x {tensor_limit} combinations')
    print(f'Irreducibles through {max_n}: {len(irreducible_lengths)}')
    print(f'First irreducible cycle sizes: {irreducible_lengths[:20]}')
    print('Projection countermodel: Pi_2(C_2)=4 (not prime)')
    print('All finite checks: PASS')


if __name__ == '__main__':
    verify()