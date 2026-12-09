"""Tests for KGPT conditional-phase selection P28--P33 (2026-11-23).

The code verifies finite and numeric consequences. The companion Markdown
contains mathematical proofs; these tests are not formal verification of KGPT.
"""

from __future__ import annotations

import math
import unittest
from fractions import Fraction


def weight(j: int, alpha: float = 1.0) -> float:
    assert j >= 0 and alpha > 0.0
    return (j + 1) ** (-alpha) - (j + 2) ** (-alpha)


def probability_tail(n: int, alpha: float = 1.0) -> float:
    assert n >= 1
    return n ** (-alpha)


def leb_phase_density(j: int, t: float) -> float:
    return 1.0 / ((j + 1 + t) ** 2 * weight(j))


def uniform_phase_density(t: float) -> float:
    return 1.0


def nonuniform_phase_density(t: float) -> float:
    return 1.0 + 0.4 * math.cos(2.0 * math.pi * t)


def simpson(fun, intervals: int = 2000) -> float:
    assert intervals > 0 and intervals % 2 == 0
    h = 1.0 / intervals
    total = fun(0.0) + fun(1.0)
    total += 4.0 * sum(fun(i * h) for i in range(1, intervals, 2))
    total += 2.0 * sum(fun(i * h) for i in range(2, intervals, 2))
    return total * h / 3.0


def phase_affinity(q1, q2) -> float:
    return simpson(lambda t: math.sqrt(q1(t) * q2(t)))


def selected_x_density(n: int, t: float, alpha: float = 1.0, q=uniform_phase_density) -> float:
    # u=(1/x)-1=(n-1)+t, so x=1/(n+t).
    # mu in (u=j+t) coordinates: w_j q(t) dt.
    # dx/du=-x^2, hence rho_x(x)=w_j q(t) / x^2.
    return weight(n - 1, alpha) * q(t) * (n + t) ** 2


def selected_x_cdf(x: float) -> float:
    assert 0.0 < x < 1.0
    n = math.floor(1.0 / x)  # boundary cases unnecessary for this diagnostic
    n = max(1, n)
    # u=(1/x)-1, j=floor(u), t=fractional u.
    u = 1.0 / x - 1.0
    j = math.floor(u)
    t = u - j
    # Mass with larger u: tail W_(j+2) onward = 1/(j+2).
    # In cell j, mass x'<x corresponds to t'>t and is w_j*(1-t).
    return 1.0 / (j + 2) + weight(j) * (1.0 - t)


def sector_cocycle(n: int) -> float:
    # Information action derived from survival tails A(n)=1/n.
    return math.log(n)


def transfer_jacobian_action(n: int) -> float:
    # RN cocycle from T_*mu_*(W_n) / mu_*(W_n) when starting W_1.
    return math.log(n * (n + 1) / 2.0)


class PhaseSelectionResearchTests(unittest.TestCase):
    def test_P28_coordinate_conjugacy_exact(self):
        for n in range(1, 90):
            for t in [Fraction(1, 10), Fraction(2, 7), Fraction(9, 10)]:
                u = Fraction(n - 1, 1) + t
                x = 1 / (1 + u)
                tx = x / (1 + x)
                new_u = 1 / tx - 1
                self.assertEqual(new_u, u + 1)

    def test_P29_phase_densities_normalized(self):
        for j in [0, 1, 2, 10, 30]:
            self.assertAlmostEqual(simpson(lambda t: leb_phase_density(j, t)), 1.0, places=10)
        self.assertAlmostEqual(simpson(nonuniform_phase_density), 1.0, places=12)
        self.assertAlmostEqual(simpson(uniform_phase_density), 1.0, places=12)

    def test_P29_hellinger_leakage_matches_prior_compression(self):
        q0 = lambda t: leb_phase_density(0, t)
        q1 = lambda t: leb_phase_density(1, t)
        aff = phase_affinity(q0, q1)
        exact = math.sqrt(12.0) * math.log(4.0 / 3.0)
        self.assertAlmostEqual(aff, exact, places=10)
        self.assertAlmostEqual(aff, 0.9965599318263905, places=10)
        self.assertGreater(1.0 - aff**2, 0.006)

    def test_P30_exact_macro_closure_for_all_constant_conditional_phases(self):
        for q in [uniform_phase_density, nonuniform_phase_density]:
            self.assertAlmostEqual(phase_affinity(q, q), 1.0, places=12)
        # But two different conditional laws yield distinct microscopic densities.
        self.assertGreater(abs(selected_x_density(10, 0.3, q=uniform_phase_density)
                               - selected_x_density(10, 0.3, q=nonuniform_phase_density)), 0.1)

    def test_P30_weights_sum_to_one_and_tail_law(self):
        for alpha in [0.4, 1.0, 1.7, 3.0]:
            for n in [1, 2, 3, 11, 40]:
                finite_sum = sum(weight(j, alpha) for j in range(n - 1, n + 200))
                remainder = (n + 201) ** (-alpha)
                self.assertAlmostEqual(finite_sum + remainder, probability_tail(n, alpha), places=12)

    def test_P31_boundary_regularization_selects_alpha_one(self):
        for alpha in [0.7, 1.0, 1.3]:
            rho10k = selected_x_density(10000, 0.3, alpha)
            if alpha < 1:
                self.assertGreater(rho10k, 4.0)
            elif alpha > 1:
                self.assertLess(rho10k, 0.2)
            else:
                self.assertLess(abs(rho10k - 1.0), 0.0002)
        for t in [0.1, 0.5, 0.9]:
            self.assertLess(abs(selected_x_density(10000, t) - 1.0), 0.0002)
        self.assertGreater(abs(selected_x_density(10000, 0.1, q=nonuniform_phase_density)
                               - selected_x_density(10000, 0.5, q=nonuniform_phase_density)), 0.3)

    def test_P31_unique_density_differs_from_lebesgue(self):
        self.assertAlmostEqual(selected_x_cdf(0.75), 5.0 / 6.0, places=12)
        self.assertAlmostEqual(selected_x_cdf(0.6), 0.5 + 0.5 * (2.0 - (1.0 / 0.6)), places=12)
        self.assertGreater(abs(selected_x_cdf(0.75) - 0.75), 0.08)
        for n in [2, 3, 17]:
            # The macro cell weights still agree with Lebesgue.
            self.assertAlmostEqual(weight(n - 1), 1.0 / (n * (n + 1)), places=14)

    def test_P32_global_positive_continuity_incompatible(self):
        for alpha in [0.4, 1.0, 2.0]:
            r01 = weight(1, alpha) / weight(0, alpha)
            r12 = weight(2, alpha) / weight(1, alpha)
            self.assertGreater(abs(r01 - r12), 1e-3)
        # Uniform conditional phase yields discontinuities at x = 1/2 and 1/3.
        left = weight(1) * 2.0**2
        right = weight(0) * 2.0**2
        self.assertAlmostEqual(left, 2.0 / 3.0)
        self.assertAlmostEqual(right, 2.0)

    def test_P33_conditional_relative_entropy_variation(self):
        kl_nonuniform = simpson(lambda t: nonuniform_phase_density(t)
                              * math.log(nonuniform_phase_density(t)))
        self.assertGreater(kl_nonuniform, 0.03)
        self.assertAlmostEqual(simpson(lambda t: uniform_phase_density(t)
                                      * math.log(uniform_phase_density(t))), 0.0)

    def test_P34_RN_cocycle_is_not_information_cocycle(self):
        for n in [2, 3, 6, 13, 100]:
            rn = transfer_jacobian_action(n)
            info = sector_cocycle(n)
            self.assertGreater(rn, info)
            self.assertAlmostEqual(rn, math.log(weight(0) / weight(n - 1)), places=12)


if __name__ == '__main__':
    unittest.main(verbosity=2)