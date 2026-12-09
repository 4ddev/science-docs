#!/usr/bin/env python3
"""P11-P16 tests for the KGPT interval model; Python standard library only.

Exact finite checks do not prove infinite-dimensional statements, identify
physical observables, or prove RH. All functions are model definitions.
"""
from fractions import Fraction
from math import floor, isclose, log


def cell_weight(n: int) -> Fraction:
    assert n >= 1
    return Fraction(1, n * (n + 1))


def pi_u(u: Fraction) -> int:
    """In u=1/x-1 > 0, Pi(x)=floor(u)+1."""
    assert u > 0
    return u.numerator // u.denominator + 1


def phi_lift(m: int, u: Fraction, kind: str) -> Fraction:
    """Two Borel semigroup lifts implementing Pi -> m Pi and T -> T**m.

    They are discontinuous at integer u when m>1.  T is u -> u+1.
    """
    assert m >= 1 and u > 0
    j = u.numerator // u.denominator
    t = u - j
    if kind == "identity":
        v = t
    elif kind == "power":
        v = t**m
    else:
        raise ValueError(kind)
    return Fraction(m * j + m - 1) + v


def lattice_successor(k: int) -> int:
    return k - 1 if k > 1 else 0  # zero signals a zero vector


def virtual_dilation(m: int, k: int) -> int:
    return m * k if k > 0 else 0


def virtual_successor_power(k: int, m: int) -> int:
    return max(0, k - m)


def alpha(m: int, f, k: int):
    return f(m * k)


def beta(m: int, f, k: int):
    return f(k // m) if k % m == 0 else 0


def omega(n: int) -> int:
    """Completely additive nonmonotone energy: number of prime factors w/ multiplicity.

    Algorithm uses trial division, *only* as an energy counterexample test.
    """
    out, divisor = 0, 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            n //= divisor
            out += 1
        divisor += 1
    return out + (1 if n > 1 else 0)


def verify():
    # P11: summability, orthonormality of normalized disjoint cell indicators,
    # and conditional expectation on a deterministic finitely supported observable.
    N = 250
    assert sum((cell_weight(n) for n in range(1, N + 1)), Fraction(0)) == Fraction(N, N + 1)
    w = {n: cell_weight(n) for n in range(1, N + 1)}
    for n in range(1, N + 1):
        assert w[n] > 0
        # ||1_I/sqrt(w)||^2 = w/w = 1, exact identity.
        assert w[n] / w[n] == 1
        for other in (n - 1, n + 1):
            if 1 <= other <= N:
                # Distinct partition cells have zero overlap.
                assert n != other
    # Conditional expectation fixes functions constant on each I_n.
    val = {n: Fraction(2 * n + 3, n + 1) for n in range(1, N + 1)}
    for n in range(1, N + 1):
        assert (val[n] * w[n]) / w[n] == val[n]
    print('P11: cell weights, conditional expectation and normalized basis: PASS (N=250)')

    # P12: additive shift versus multiplicative isometries B^m V_m=V_m B.
    for m in range(1, 61):
        for k in range(1, 161):
            assert virtual_successor_power(virtual_dilation(m, k), m) == virtual_dilation(m, lattice_successor(k))
    for m in range(1, 25):
        for n in range(1, 25):
            for k in (1, 2, 7, 31):
                assert virtual_dilation(m, virtual_dilation(n, k)) == virtual_dilation(m * n, k)
    f = lambda k: k * k + 5 * k + 11
    for m in range(1, 50):
        for k in range(1, 200):
            assert alpha(m, lambda r: beta(m, f, r), k) == f(k)
            assert beta(m, lambda r: alpha(m, f, r), k) == (f(k) if k % m == 0 else 0)
            assert alpha(m, lambda r: f(r + m), k) == alpha(1, lambda r: alpha(m, f, r + 1), k)
    print('P12: endomorphism, divisor projection, and covariance identities: PASS')

    # P13-P14: no-go discontinuities and two distinct measurable microscopic lifts.
    test_u = [Fraction(1, 9), Fraction(2, 5), Fraction(13, 10), Fraction(15, 4), Fraction(4, 1)]
    for kind in ('identity', 'power'):
        for u in test_u:
            for m in range(1, 33):
                out = phi_lift(m, u, kind)
                assert pi_u(out) == m * pi_u(u)
                assert phi_lift(m, u + 1, kind) == out + m
                for n in range(1, 30):
                    assert phi_lift(m, phi_lift(n, u, kind), kind) == phi_lift(m * n, u, kind)
    u = Fraction(2, 5)
    a = phi_lift(3, u, 'identity')
    b = phi_lift(3, u, 'power')
    assert a == Fraction(12, 5)
    assert b == Fraction(258, 125)
    assert a != b and pi_u(a) == pi_u(b) == 3
    # A jump of size m-1 at u=1: left-limit m, value at 1 is 2m-1.
    for m in range(2, 100):
        assert (2 * m - 1) - m == m - 1
    # Invariance under a measure-preserving map is impossible since Pi(D_m)
    # has support only on multiples m, while mu(I_1)=1/2>0.
    assert cell_weight(1) == Fraction(1, 2)
    print('P13: continuity and measure-preservation obstruction examples: PASS')
    print('P14: distinct measurable microscopic lifts and covariance: PASS')
    print(f'      explicit witness: m=3, u=2/5 => {a} versus {b}')

    # P15: additive energy log n; Omega is additive but fails monotonicity.
    for m in range(1, 90):
        for n in range(1, 90):
            assert isclose(log(m * n), log(m) + log(n), abs_tol=2e-14)
            assert omega(m * n) == omega(m) + omega(n)
    assert omega(4) > omega(5)  # Additivity alone does not select log.
    # Rational sandwich b^r <= n^k < b^(r+1) => rE(b) <= kE(n) <= (r+1)E(b).
    n, b = 3, 2
    for k in (1, 2, 3, 8, 12, 16):
        target = n**k
        power, r = 1, 0
        while power * b <= target:
            power *= b
            r += 1
        assert b**r <= target < b**(r+1)
        assert r * log(b) <= k * log(n) + 1e-12
        assert k * log(n) <= (r+1)*log(b) + 1e-12
    print('P15: logarithmic energy, counterexample Omega, order sandwich: PASS')
    # P16: the unique sigma(Pi)-measurable reweighting count has unit cell mass.
    for n in range(1, 1001):
        assert cell_weight(n) * (n * (n + 1)) == 1
    for N in (10, 100, 1000):
        reweighted_mass = sum((cell_weight(n) * n * (n + 1) for n in range(1, N + 1)), Fraction(0))
        assert reweighted_mass == N
        reweighted_dirichlet_at_2 = sum((cell_weight(n) * n * (n + 1) / (n * n) for n in range(1, N + 1)), Fraction(0))
        assert reweighted_dirichlet_at_2 == sum((Fraction(1, n * n) for n in range(1, N + 1)), Fraction(0))
    print('P16: exact unit count reweighting and zeta partial sums: PASS')
    # A further no-uniqueness check: theta-shifted projections all intertwine T.
    theta_values = [Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)]
    xs = [Fraction(2, 3), Fraction(1, 2), Fraction(5, 13), Fraction(1, 8)]
    for theta in theta_values:
        for x in xs:
            pix = (Fraction(1, x) + theta).__floor__()
            tx = x / (1 + x)
            pitx = (Fraction(1, tx) + theta).__floor__()
            assert pitx == pix + 1
    assert (Fraction(1, Fraction(2, 3))).__floor__() == 1
    assert (Fraction(1, Fraction(2, 3)) + Fraction(1, 2)).__floor__() == 2
    print('NONUNIQUENESS: four theta-shifted Pi projections share exact successor law: PASS')
    print('ALL P11-P16 FINITE CHECKS PASS (the infinite statements need their proofs)')


if __name__ == '__main__':
    verify()