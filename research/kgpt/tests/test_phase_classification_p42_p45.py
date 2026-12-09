#!/usr/bin/env python3
"""Regression of conditional phase-sector statements P42-P45, no KGPT/RH proof."""
import cmath, math, unittest
def ph(x): return cmath.exp(1j*x)
def eq(x,y): return abs(x-y)<1e-9
def prod(a,lo,hi):
    z=1+0j
    for n in range(lo,hi): z*=a(n)
    return z
class ProofChecks(unittest.TestCase):
    def test_character_and_gauge(self):
        d=lambda n:ph(.023*n*n)
        a=lambda n:d(n)/d(n+1)
        chi=lambda m:ph(.17*math.log(m))
        b=lambda m,n:chi(m)*d(n)/d(m*n)
        for m in range(1,15):
            for n in range(1,25):
                self.assertTrue(eq(a(n)*b(m,n+1),
                      b(m,n)*prod(a,m*n,m*(n+1))))
            self.assertTrue(eq(b(m,1)/prod(a,1,m),chi(m)))
        for m in range(1,10):
            for l in range(1,10):
                for n in range(1,8):
                    self.assertTrue(eq(b(l,n)*b(m,l*n),b(m*l,n)))
    def test_anchor_eliminates_character(self):
        d=lambda n:ph(.023*n*n)
        a=lambda n:d(n)/d(n+1)
        b=lambda m,n:d(n)/d(m*n)
        for m in range(1,30):
            self.assertTrue(eq(b(m,1),prod(a,1,m)))
    def test_multiplication_without_covariance(self):
        lam=math.pi/7
        b=lambda m,n:ph(lam*(m*m-1)*n*n)
        for m in range(1,8):
            for l in range(1,8):
                for n in range(1,9):
                    self.assertTrue(eq(b(l,n)*b(m,l*n),b(m*l,n)))
        self.assertGreater(abs(b(2,2)/b(2,1)-1),.5)
    def test_log_energy_and_countermodel(self):
        e=lambda n:1.3*math.log(n)
        for m in range(1,35):
            for n in range(1,35):
                self.assertAlmostEqual(e(m*n)-e(n),e(m),places=12)
        def v2(n):
            r=0
            while n%2==0: n//=2;r+=1
            return r
        self.assertEqual(v2(2*20),v2(2)+v2(20))
        self.assertGreater(v2(4),v2(5))
if __name__=="__main__":unittest.main(verbosity=2)
