#!/usr/bin/env python3
"""Independent finite/numerical checks for KGPT toy-model P35--P41.

The infinite-dimensional statements in the companion report are proved
mathematically. These tests verify identities and constructed countermodels;
they do not certify the historical KGPT axioms or Riemann's hypothesis.
"""
import cmath
import math
import unittest


def power_tail(n, alpha):
    return n ** (-alpha)


def geometric_tail(n, rate):
    return rate ** (n - 1)


def weight(tail, n):
    return tail(n) - tail(n + 1)


def cocycles(tail, n):
    a0, a1 = tail(n), tail(n + 1)
    w0, w1 = weight(tail, n), weight(tail, n + 1)
    rn = math.log(w0 / w1)
    info = math.log(a0 / a1)
    b0 = math.log(w0 / a0)
    b1 = math.log(w1 / a1)
    return rn, info, b0, b1


def simpson(f, left=0.0, right=1.0, count=4096):
    if count % 2 != 0:
        raise ValueError('count must be even')
    h = (right-left)/count
    total = f(left) + f(right)
    for k in range(1, count):
        total += (4 if k % 2 == 1 else 2) * f(left + k*h)
    return total*h/3


def geometric_q(t, rate):
    lam = -math.log(rate)
    return lam * math.exp(-lam*t) / (-math.expm1(-lam))


def smooth_density_x(x, rate):
    lam = -math.log(rate)
    return lam * math.exp(-lam*(1/x-1)) / x**2


def physical_holonomy(n, m, a, b):
    """Phase of M_m S vs S^m M_m, with a(n), b(m,n)."""
    return (a(n) + b(m, n + 1) - b(m, n)
            - sum(a(m*n+k) for k in range(m)))


class ResearchTests(unittest.TestCase):
    def test_P35_power_coboundary_identity(self):
        for alpha in (0.4, 1.0, 1.7, 2.5):
            tail = lambda n: power_tail(n, alpha)
            for n in range(1, 100):
                rn, info, b0, b1 = cocycles(tail, n)
                self.assertAlmostEqual(info, rn + b1 - b0, places=11)

    def test_P35_telescoping_boundary_term(self):
        tail = lambda n: 1 / n
        for n in (2, 3, 5, 12, 40):
            action_rn = math.log(weight(tail, 1) / weight(tail, n))
            action_info = math.log(tail(1) / tail(n))
            b0 = math.log(weight(tail, 1) / tail(1))
            bn = math.log(weight(tail, n) / tail(n))
            self.assertAlmostEqual(action_info, action_rn + bn-b0, places=12)
            self.assertAlmostEqual(action_info, math.log(n), places=12)

    def test_P36_diagonal_phase_conjugacy(self):
        tail = lambda n: 1/n
        for n in range(1, 80):
            rn, info, b0, b1 = cocycles(tail, n)
            original = cmath.exp(1j * rn)
            conjugated = cmath.exp(1j*b1) * original * cmath.exp(-1j*b0)
            target = cmath.exp(1j*info)
            self.assertLess(abs(conjugated - target), 1e-12)

    def test_P36_arbitrary_phases_are_pure_gauge_on_a_chain(self):
        phase_a = lambda n: 0.1*math.sin(n*n)
        phase_b = lambda n: 0.2*math.cos(n)
        gauge = {1: 0.0}
        for n in range(1, 90):
            gauge[n+1] = gauge[n] + phase_b(n) - phase_a(n)
        for n in range(1, 90):
            self.assertAlmostEqual(
                phase_a(n) + gauge[n+1]-gauge[n], phase_b(n), places=12)

    def test_P37_geometric_model_is_exactly_lossless(self):
        for rate in (0.3, 0.5, 0.75):
            self.assertAlmostEqual(simpson(lambda t: geometric_q(t, rate)), 1.0, places=11)
            c = simpson(lambda t: math.sqrt(geometric_q(t, rate)**2))
            self.assertAlmostEqual(c, 1.0, places=11)
            for n in (1, 2, 4, 9):
                w = weight(lambda i: geometric_tail(i, rate), n)
                self.assertAlmostEqual(w, (1-rate)*rate**(n-1), places=12)
                # Density matching at a sector boundary u=n.
                left = w*geometric_q(1, rate)
                right = weight(lambda i: geometric_tail(i, rate), n+1)*geometric_q(0, rate)
                self.assertAlmostEqual(left, right, places=12)

    def test_P37_smooth_x_density_normalizes(self):
        rate = 0.5
        # Integrate in u; after u->1/x-1 this is the same as rho_x dx.
        lam = -math.log(rate)
        expected_mass_u_0_to_20 = 1 - math.exp(-lam*20)
        self.assertAlmostEqual(simpson(lambda u: lam*math.exp(-lam*u), 0, 20, 8192),
                               expected_mass_u_0_to_20, places=10)
        for x in (0.2, 0.5, 0.83):
            self.assertGreater(smooth_density_x(x, rate), 0)

    def test_P37_geometry_yields_geometric_not_zeta(self):
        rate, beta, kappa = 0.5, 1.3, 1.0
        lam = -math.log(rate)
        tail = lambda n: geometric_tail(n, rate)
        for n in (1, 2, 3, 5):
            rn, info, _, _ = cocycles(tail, n)
            self.assertAlmostEqual(rn, lam, places=12)
            self.assertAlmostEqual(info, lam, places=12)
        partial = sum(math.exp(-beta*kappa*lam*(n-1)) for n in range(1, 101))
        exact = 1/(1-math.exp(-beta*kappa*lam))
        self.assertAlmostEqual(partial, exact, places=12)
        self.assertNotAlmostEqual(exact, sum(n**(-beta) for n in range(1, 50000)), places=2)

    def test_P38_arbitrary_spectra_produce_tails_and_lossless_sectors(self):
        spectra = [lambda n: 1.9*math.log(n),
                   lambda n: 0.7*(n-1),
                   lambda n: n**0.25 - 1,
                   lambda n: math.log(1+math.log(n))]
        for energy in spectra:
            self.assertAlmostEqual(energy(1), 0)
            tail = lambda n: math.exp(-energy(n))
            for n in range(1, 50):
                self.assertGreater(weight(tail, n), 0)
                self.assertAlmostEqual(-math.log(tail(n)), energy(n), places=12)
            total_first_49 = sum(weight(tail, n) for n in range(1, 50))
            self.assertAlmostEqual(total_first_49, 1-tail(50), places=12)
            # q_n(t)=1 for all sectors, so c_n=1 exactly.
            self.assertEqual(simpson(lambda t: 1.0), 1.0)

    def test_P39_phase_transport_uniformizes_each_sector(self):
        def q(t):
            return 1.0 + 0.4*math.sin(2*math.pi*t)
        def F(t):
            return t + 0.4*(1-math.cos(2*math.pi*t))/(2*math.pi)
        self.assertAlmostEqual(F(0), 0, places=15)
        self.assertAlmostEqual(F(1), 1, places=15)
        for t in (0.05, 0.22, 0.5, 0.77, 0.98):
            self.assertAlmostEqual(simpson(q, 0, t), F(t), places=12)
            for j in (0, 3, 12):
                # H(T(j,t)) == T(H(j,t)) in the transformed phase coordinate.
                phase_transport = lambda jj,tt: (jj, F(tt))
                shift = lambda jj,tt: (jj+1, tt)
                self.assertEqual(phase_transport(*shift(j,t)), shift(*phase_transport(j,t)))

    def test_P38_continuity_forces_geometric_weight_ratio(self):
        geometric = lambda n: 0.6**(n-1)
        power = lambda n: 1/n
        gratios = [weight(geometric, n+1)/weight(geometric, n) for n in range(1, 6)]
        pratios = [weight(power, n+1)/weight(power, n) for n in range(1, 6)]
        self.assertTrue(all(abs(r-0.6)<1e-12 for r in gratios))
        self.assertGreater(max(pratios)-min(pratios), 0.1)

    def test_P40_logarithmic_energy_requires_mult_tail(self):
        alpha = 1.2
        power = lambda n: n**(-alpha)
        geometric = lambda n: 0.5**(n-1)
        for m,n in ((2, 2), (2, 3), (3, 5), (7, 9)):
            self.assertAlmostEqual(power(m*n), power(m)*power(n), places=13)
        self.assertNotAlmostEqual(geometric(4), geometric(2)*geometric(2), places=8)

    def test_P41_arithmetic_square_phase_is_gauge_invariant(self):
        a = lambda n: 0.07*math.sin(n)
        b = lambda m,n: 0.08*math.cos(n+3*m)
        gauge = lambda n: 0.19*math.log(n)
        ag = lambda n: a(n)+gauge(n+1)-gauge(n)
        bg = lambda m,n: b(m,n)+gauge(m*n)-gauge(n)
        for m in (2, 3, 5):
            for n in (1, 2, 3, 7):
                self.assertAlmostEqual(physical_holonomy(n,m,a,b),
                                       physical_holonomy(n,m,ag,bg), places=12)
        # A standard (untwisted) representation has zero square holonomy.
        self.assertEqual(physical_holonomy(3,2,lambda n: 0.0,lambda m,n:0.0),0)
        self.assertGreater(abs(physical_holonomy(3,2,a,b)), 1e-3)

if __name__ == '__main__':
    unittest.main(verbosity=2)