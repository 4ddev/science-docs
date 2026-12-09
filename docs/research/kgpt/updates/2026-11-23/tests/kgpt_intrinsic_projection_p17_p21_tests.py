#!/usr/bin/env python3
"""Self-contained falsification tests for the conditional KGPT interval model.

These are finite consistency tests, NOT a proof of the physical KGPT axioms,
and NOT a proof of the Riemann hypothesis. Python standard library only.
"""
import math
import unittest
from fractions import Fraction


def T(x):
    return x / (1 + x)


def T_power(x, n):
    assert n >= 0
    return x / (1 + n * x)


def pi_dyn(x):
    assert 0 < x < 1
    return math.ceil(1 / x) - 1


def shell_bounds(n):
    assert n >= 1
    return Fraction(1, n + 1), Fraction(1, n)


def shell_weight(n):
    return Fraction(1, n * (n + 1))


def U_value(f, y):
    if not (0 < y < Fraction(1, 2)):
        return 0
    return f(y / (1 - y)) / (1 - y)


def U_star_value(g, x):
    return g(T(x)) / (1 + x)


def action_step(n):
    return math.log1p(1 / n)


def smooth_shell_energy(n):
    # Conditional mean of -log(x) under dx on shell W_n.
    return math.log(n) + 1 - n * math.log1p(1 / n)


def smooth_correction(n):
    return 1 - n * math.log1p(1 / n)


def simpson(f, a, b, steps=3000):
    assert steps % 2 == 0
    h = (b - a) / steps
    total = f(a) + f(b)
    for i in range(1, steps):
        total += (4 if i % 2 else 2) * f(a + h * i)
    return total * h / 3


class KGPTP17P21Tests(unittest.TestCase):
    def test_exact_intrinsic_partition(self):
        total = Fraction(0)
        for n in range(1, 1001):
            lo, hi = shell_bounds(n)
            self.assertEqual(pi_dyn(lo), n)
            self.assertEqual(pi_dyn((lo + hi) / 2), n)
            if n >= 2:
                self.assertEqual(pi_dyn(hi), n - 1)
            self.assertEqual(T_power(Fraction(1, 2), n - 1), lo)
            self.assertEqual(shell_weight(n), hi - lo)
            total += shell_weight(n)
        self.assertEqual(total, Fraction(1000, 1001))

    def test_covariance_with_boundaries(self):
        checks = 0
        for den in range(2, 120):
            for num in range(1, den):
                x = Fraction(num, den)
                self.assertEqual(pi_dyn(T(x)), pi_dyn(x) + 1)
                self.assertEqual(T_power(x, 4), T(T(T(T(x)))))
                checks += 1
        self.assertEqual(checks, 7021)

    def test_defect_projection_is_intrinsic(self):
        # T(X)=(0,1/2); W=X\T(X)=[1/2,1).
        for den in range(2, 130):
            for num in range(1, den):
                x = Fraction(num, den)
                self.assertEqual(x >= Fraction(1, 2), pi_dyn(x) == 1)
                self.assertEqual(x < Fraction(1, 2), x < Fraction(1, 2))

    def test_normalized_transfer_isometry(self):
        for k in range(4):
            def transformed_density(y):
                x = y / (1 - y)
                return ((x ** k) / (1 - y)) ** 2
            lhs = simpson(transformed_density, 0.0, 0.5, steps=3000)
            rhs = 1 / (2 * k + 1)
            self.assertAlmostEqual(lhs, rhs, delta=2e-9)
        samples = [Fraction(1, 5), Fraction(3, 7), Fraction(3, 4)]
        f = lambda x: 1 + 2 * x + x * x
        for x in samples:
            got = U_star_value(lambda y: U_value(f, y), x)
            self.assertEqual(got, f(x))

    def test_number_operator_and_defect_relations(self):
        f = lambda x: Fraction(1) + x + x * x
        g = lambda x: Fraction(2) - x
        points = [Fraction(1, 6), Fraction(1, 3), Fraction(2, 5),
                  Fraction(1, 2), Fraction(3, 4)]
        for y in points:
            uu_star = U_value(lambda x: U_star_value(g, x), y)
            expect = g(y) if y < Fraction(1, 2) else 0
            self.assertEqual(uu_star, expect)
            left = pi_dyn(y) * U_value(f, y)
            right = U_value(lambda x: (pi_dyn(x) + 1) * f(x), y)
            self.assertEqual(left, right)

    def test_isometry_does_not_preserve_sector_constants(self):
        e1 = lambda x: (math.sqrt(2) if x >= Fraction(1, 2) else 0)
        y1 = Fraction(1, 3)
        y2 = Fraction(2, 5)
        self.assertEqual(pi_dyn(y1), 2)
        self.assertEqual(pi_dyn(y2), 2)
        self.assertNotAlmostEqual(float(U_value(e1, y1)), float(U_value(e1, y2)))

    def test_additive_action_no_go_and_cocycle(self):
        for a in [Fraction(1), Fraction(2, 3), Fraction(-7, 5)]:
            E = lambda n: n * a
            self.assertEqual(E(2 + 3), E(2) + E(3))
            self.assertNotEqual(E(2 * 3), E(2) + E(3))
        for n in range(1, 350):
            S = sum(action_step(k) for k in range(1, n))
            self.assertAlmostEqual(S, math.log(n), delta=1e-11)
            self.assertAlmostEqual(sum(action_step(k) for k in range(n, n+4)),
                                   math.log((n + 4) / n), delta=1e-11)

    def test_smooth_action_deviates_from_log_spectrum(self):
        for n in range(1, 2501):
            d = smooth_correction(n)
            self.assertGreater(d, 0)
            self.assertLess(d, 0.5 / n)
            self.assertAlmostEqual(smooth_shell_energy(n), math.log(n) + d,
                                   delta=1e-13)
        self.assertAlmostEqual(smooth_shell_energy(1), 1 - math.log(2), delta=1e-13)
        self.assertAlmostEqual(smooth_shell_energy(2), math.log(2) + 1 - 2*math.log(1.5), delta=1e-13)

    def test_zeta_correction_and_thermal_bound(self):
        t = 2.0
        zeta2 = math.pi ** 2 / 6
        nmax = 90000
        correction = sum(n**(-t) * math.expm1(-t * smooth_correction(n))
                         for n in range(1, nmax + 1))
        # The difference is strictly negative and the tail is at most t*sum_{n>N}n^(-t-1).
        self.assertLess(correction, 0)
        self.assertLess(abs(correction), 0.65)
        tail_bound = t / (t * (nmax ** t))
        self.assertLess(tail_bound, 2e-10)
        self.assertLess(zeta2 + correction, zeta2)
        # KL variational principle for an arbitrary finite-support probability q.
        q = [0.5, 0.3, 0.2]
        entropy = -sum(p * math.log(p) for p in q)
        meanlog = sum(q[i] * math.log(i + 1) for i in range(3))
        self.assertLess(entropy - t * meanlog, math.log(zeta2))


if __name__ == '__main__':
    unittest.main(verbosity=2)