"""KGPT toy-model research tests P22--P27 (22 Nov 2026).

Pure Python / standard library. These tests check examples and finite instances.
The general mathematical results require the proofs in the companion notes.
"""

from __future__ import annotations

import math
import unittest
from fractions import Fraction

EPS = 0.05


def iterate_t(x: Fraction, steps: int) -> Fraction:
    for _ in range(steps):
        x = x / (1 + x)
    return x


def survival_tail(n: int, alpha: float = 1.0) -> float:
    return n ** (-alpha)


def info_energy(n: int, alpha: float = 1.0, kappa: float = 1.0) -> float:
    return -kappa * math.log(survival_tail(n, alpha))


def action_increment(n: int, alpha: float = 1.0, kappa: float = 1.0) -> float:
    return kappa * alpha * math.log1p(1.0 / n)


def cdf_epsilon(x: float, eps: float = EPS) -> float:
    if x == 0.0:
        return 0.0
    return x + eps * x**3 * math.sin(2 * math.pi / x)


def density_epsilon(x: float, eps: float = EPS) -> float:
    return 1.0 + eps * (
        3 * x * x * math.sin(2 * math.pi / x)
        - 2 * math.pi * x * math.cos(2 * math.pi / x)
    )


def cell_weight(n: int) -> Fraction:
    return Fraction(1, n * (n + 1))


def compressed_coeff(n: int) -> float:
    # Stable closed-form for <e_{n+1}, P_obs U e_n> under Lebesgue measure.
    return (n + 1) * math.sqrt(n * (n + 2)) * math.log1p(
        1.0 / (n * (n + 2))
    )


def compressed_coeff_epsilon(n: int, eps: float = EPS, count: int = 10000) -> float:
    # Midpoint quadrature, normalized transfer for positive density rho_epsilon.
    left = 1.0 / (n + 2)
    right = 1.0 / (n + 1)
    step = (right - left) / count
    accum = 0.0
    for i in range(count):
        y = left + (i + 0.5) * step
        x = y / (1.0 - y)
        accum += math.sqrt(
            density_epsilon(x, eps) * density_epsilon(y, eps)
        ) / (1.0 - y)
    weight_product = float(cell_weight(n) * cell_weight(n + 1))
    return accum * step / math.sqrt(weight_product)


class SurvivalSectorResearchTests(unittest.TestCase):
    def test_P22_exact_survivor_sets_and_tail(self):
        for n in range(1, 80):
            for x in [Fraction(2, 5), Fraction(13, 31), Fraction(99, 101)]:
                self.assertEqual(
                    iterate_t(x, n - 1), x / (1 + (n - 1) * x)
                )
            # Length (0, 1/n) = 1/n; exact rational identity.
            cap = n + 200
            self.assertEqual(
                Fraction(1, n),
                sum((cell_weight(k) for k in range(n, cap)), Fraction(0))
                + Fraction(1, cap),
            )

    def test_P22_information_and_action_telescoping(self):
        for alpha in [0.5, 1.0, 2.0, 3.7]:
            for n in [1, 2, 3, 7, 50, 400]:
                self.assertAlmostEqual(info_energy(n, alpha), alpha * math.log(n))
                self.assertAlmostEqual(
                    action_increment(n, alpha),
                    info_energy(n + 1, alpha) - info_energy(n, alpha),
                    places=12,
                )
                for ell in [1, 2, 7]:
                    accrued = sum(action_increment(n + j, alpha) for j in range(ell))
                    self.assertAlmostEqual(
                        accrued,
                        info_energy(n + ell, alpha) - info_energy(n, alpha),
                        places=12,
                    )

    def test_P23_monotone_multiplicative_power_law_examples(self):
        for alpha in [0.25, 1.0, 2.0]:
            prev = 1.0
            for n in range(1, 100):
                self.assertLessEqual(survival_tail(n, alpha), prev)
                prev = survival_tail(n, alpha)
            for m in range(1, 20):
                for n in range(1, 20):
                    self.assertAlmostEqual(
                        survival_tail(m * n, alpha),
                        survival_tail(m, alpha) * survival_tail(n, alpha),
                        places=13,
                    )

    def test_P24_distinct_smooth_measures_have_same_sector_masses(self):
        self.assertLess(EPS, 1 / (3 + 2 * math.pi))
        self.assertAlmostEqual(cdf_epsilon(1.0), 1.0)
        self.assertAlmostEqual(cdf_epsilon(0.0), 0.0)
        self.assertGreater(abs(cdf_epsilon(0.75) - 0.75), 0.01)
        for n in range(1, 101):
            tail_eps = cdf_epsilon(1.0 / n)
            self.assertAlmostEqual(tail_eps, 1.0 / n, places=12)
            weight_eps = tail_eps - cdf_epsilon(1.0 / (n + 1))
            self.assertAlmostEqual(weight_eps, float(cell_weight(n)), places=12)
        for i in range(1, 10001):
            self.assertGreater(density_epsilon(i / 10000.0), 0.0)

    def test_P25_compressed_shift_is_not_isometry(self):
        for n in range(1, 61):
            c = compressed_coeff(n)
            self.assertGreater(c, 0.0)
            self.assertLess(c, 1.0)
        self.assertAlmostEqual(compressed_coeff(1), 0.9965599318263905, places=13)

    def test_P25_polar_shift_fixes_loss_of_amplitude(self):
        # C e_n = c_n e_{n+1}, so C*(C e_n)=c_n^2 e_n.
        # Polar part V=C(C*C)^(-1/2) sends e_n to e_{n+1}.
        coefficients = [math.sin(i + 0.1) for i in range(1, 21)]
        output = [compressed_coeff(i + 1) * a for i, a in enumerate(coefficients)]
        recovered_polar = [b / compressed_coeff(i + 1) for i, b in enumerate(output)]
        self.assertLess(sum(v * v for v in output), sum(v * v for v in coefficients))
        for got, want in zip(recovered_polar, coefficients):
            self.assertAlmostEqual(got, want, places=13)

    def test_P26_compressed_transfer_can_detect_micro_measure(self):
        # Both measures have identical w_n and identical survival spectrum,
        # but the normalized transfer's compressed coefficient differs.
        c0 = compressed_coeff(1)
        ce = compressed_coeff_epsilon(1, count=15000)
        self.assertGreater(abs(ce - c0), 0.0003)
        self.assertLess(ce, 1.0)
        self.assertGreater(ce, 0.0)

    def test_P27_zeta_partition_is_conditional_on_macro_trace(self):
        finite = sum(math.exp(-2 * math.log(n)) for n in range(1, 20001))
        self.assertGreater(finite, 1.6448)
        self.assertLess(finite, math.pi**2 / 6)
        self.assertLess(math.pi**2 / 6 - finite, 1.0 / 20000)


if __name__ == "__main__":
    unittest.main(verbosity=2)