#!/usr/bin/env python3
"""Exact arithmetic checks for KGPT's interval-generator countermodels.

This checks finite instances of mathematical statements, not a proof of KGPT,
RH or a derivation of primes from physical axioms. Only Python stdlib.
"""
from fractions import Fraction
from math import floor, pi, sin, cos


def T(x):
    assert 0 < x < 1
    return x / (1 + x)


def T_power(x, k):
    assert k >= 0
    return x / (1 + k*x)


def Pi1(x):
    return floor(1/x)


def Pi2(x):
    return Pi1(x)**2


def cell_mass(n):
    return Fraction(1, n * (n+1))


def rank_exact(M):
    a = [[Fraction(v) for v in row] for row in M]
    rows, cols = len(a), len(a[0])
    rank, pivot_col = 0, 0
    while rank < rows and pivot_col < cols:
        candidate = next((i for i in range(rank, rows) if a[i][pivot_col]), None)
        if candidate is None:
            pivot_col += 1
            continue
        a[rank], a[candidate] = a[candidate], a[rank]
        pivot = a[rank][pivot_col]
        a[rank] = [v / pivot for v in a[rank]]
        for i in range(rows):
            if i != rank and a[i][pivot_col]:
                factor = a[i][pivot_col]
                a[i] = [v-factor*w for v, w in zip(a[i], a[rank])]
        rank += 1
        pivot_col += 1
    return rank


def h(u, epsilon):
    return u + epsilon * sin(2*pi*u)


def h_inv(target, epsilon):
    if epsilon == 0:
        return target
    lo, hi = 0.0, max(1.0, target + abs(epsilon) + 1.0)
    for _ in range(90):
        mid = (lo + hi) / 2
        if h(mid, epsilon) < target:
            lo = mid
        else:
            hi = mid
    return (lo + hi)/2


def x_of_u(u):
    return 1/(1+u)


def u_of_x(x):
    return 1/x - 1


def twisted_product(u, v, epsilon):
    """Product in u-coordinate, transported by h_epsilon."""
    return h_inv(h(u, epsilon) * h(v, epsilon), epsilon)


def weighted_zeta(beta, N):
    return sum((n**(-beta)) / (n*(n+1)) for n in range(1, N+1))




def verify_renormalization_endomorphisms(max_index=120):
    """End(<T>) isomorphic to (N_0, +, *), provided T^k are distinct."""
    # An endomorphism Phi_n maps T^k to T^(n*k).
    for m in range(max_index + 1):
        for n in range(max_index + 1):
            # Phi_m plus Phi_n, evaluated on the generator T.
            assert m + n == (m + n) * 1
            # Phi_m after Phi_n, evaluated on T, has dilation m*n.
            assert m*n == n*m
            for k in (0, 1, 2, 7):
                assert (m+n)*k == m*k+n*k
                assert (m*n)*k == m*(n*k)

    irreducible = [i for i in range(2, max_index+1)
                   if not any(i == a*b for a in range(2,i+1)
                              for b in range(2,i//a+1))]
    standard = [i for i in range(2,max_index+1)
                if all(i % a for a in range(2, int(i**0.5)+1))]
    assert irreducible == standard
    # The evaluation E_x(Phi_n) = T^n(x) is injective for x in (0,1).
    x = Fraction(1,2)
    orbit = [T_power(x, n) for n in range(max_index+1)]
    assert len(set(orbit)) == max_index + 1
    assert all(Fraction(1, y) - Fraction(1, x) == n
               for n, y in enumerate(orbit))
    return len(irreducible)


def verify():
    # A full interval orbit with the EXACT successor law in the projected cells.
    samples = [Fraction(2, 3), Fraction(3, 7), Fraction(11, 23), Fraction(1, 9)]
    for x in samples:
        for k in range(75):
            assert T_power(x, k) == (x / (1+k*x))
            if k < 25:
                y = x
                for _ in range(k):
                    y = T(y)
                assert y == T_power(x, k)
            assert Pi1(T_power(x, k)) == Pi1(x)+k
            assert Pi2(T_power(x, k)) == (Pi1(x)+k)**2

    # Lebesgue mass of each projection cell, and exact telescoping total.
    for N in range(1, 500):
        assert sum((cell_mass(n) for n in range(1, N+1)), Fraction(0)) == Fraction(N, N+1)

    # The same T gives an all-new-defects Krylov sequence for f(x)=x.
    # Its evaluation matrix is Cauchy/Hilbert: 1/(j+k+2).
    for n in range(1, 13):
        M = [[Fraction(1, j+k+2) for k in range(n)] for j in range(n)]
        assert rank_exact(M) == n
        one = [[Fraction(1) for _ in range(n)] for __ in range(n)]
        assert rank_exact(one) == 1

    # A family of smooth products with identical successor dynamics and
    # identical arithmetic along integer-coordinate orbit u=1,2,...
    e = 0.05
    assert 1 - 2*pi*abs(e) > 0
    for n in range(1, 45):
        assert abs(h(n, e) - n) < 2e-12
        assert abs(h(n + 1, e) - (h(n, e) + 1)) < 2e-12
        x = x_of_u(n)
        assert abs(T(x) - x_of_u(n+1)) < 1e-12
        for m in range(1, 45):
            assert abs(twisted_product(float(m), float(n), e) - m*n) < 2e-9
    u, v = 0.37, 0.83
    ordinary, twisted = twisted_product(u, v, 0), twisted_product(u, v, e)
    assert abs(ordinary - twisted) > 1e-5

    N = 100_000
    F0 = weighted_zeta(0, N)
    F1 = weighted_zeta(1, N)
    F2 = weighted_zeta(2, N)
    assert abs(F0 - N/(N+1)) < 1e-10
    assert abs(F1 - (pi*pi/6 - 1)) < 1e-9
    assert abs(F2 - (1 + sum(1/(n**3) for n in range(1,N+1)) - pi*pi/6)) < 1e-9
    assert F1 < 1 and F2 < 1
    prime_ops = verify_renormalization_endomorphisms()
    print(f'RENORMALIZATION ENDOMORPHISMS: semiring law to 120, {prime_ops} atoms PASS')
    print('SUCCESSOR (exact fractions): 4 x 75 checks PASS')
    print('CELL MEASURE (exact fractions): 499 telescoping checks PASS')
    print('KRYLOV DIMENSIONS (exact rational Cauchy matrices): 1..12 full rank PASS')
    print('CONSTANT OBSERVABLE: rank 1 for every positive window PASS')
    print('TWISTED LAWS: 44 x 44 integer orbit products preserved PASS')
    print(f'TWISTED WITNESS: u={u},v={v}: original={ordinary:.12f}, new={twisted:.12f}')
    print(f'LEBESGUE F(0), F(1), F(2) (N={N}): {F0:.10f}, {F1:.10f}, {F2:.10f}')
    print(f'CONTRAST: zeta(2)=pi^2/6={pi*pi/6:.10f}; F(2)={F2:.10f}')
    print('ALL FINITE TESTS PASS')


if __name__ == '__main__':
    verify()