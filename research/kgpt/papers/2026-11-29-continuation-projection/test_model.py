"""Regression checks for examples, not formal verification of theorems."""
import cmath
import math
import unittest
from fractions import Fraction as F

def birth(x):
    r = 1 / x
    return (r.numerator + r.denominator - 1)//r.denominator - 1

def affinity(p, q):
    return sum(math.sqrt(a*b) for a,b in zip(p,q))

class ModelChecks(unittest.TestCase):
    def test_birth_boundaries_and_descent(self):
        for d in range(2,60):
            self.assertEqual(birth(F(1,d)),d-1)
            for a in range(1,d):
                x=F(a,d)
                self.assertEqual(birth(x/(1+x)),birth(x)+1)

    def test_direct_and_repeated(self):
        p,q=(.8,.2),(.2,.8)
        c=affinity(p,q)
        self.assertAlmostEqual(c,.8)
        residual=[math.sqrt(a)-c*math.sqrt(b) for a,b in zip(p,q)]
        self.assertAlmostEqual(sum(x*x for x in residual),1-c*c)
        self.assertAlmostEqual(sum(x*math.sqrt(b) for x,b in zip(residual,q)),0)
        self.assertAlmostEqual(affinity(p,p),1)
        self.assertLess(c*c,1)

    def test_long_horizon(self):
        for L in (10,100,1000):
            theta=lambda n: math.pi/8+math.pi/4*min((n-1)/L,1)
            q=lambda n:(math.cos(theta(n))**2,math.sin(theta(n))**2)
            c=affinity(q(1),q(2))
            self.assertAlmostEqual(math.sqrt(max(0,1-c*c)),math.sin(math.pi/(4*L)),places=9)
            direct=affinity(q(1),q(L+1))
            repeated=math.prod(affinity(q(n),q(n+1)) for n in range(1,L+1))
            self.assertAlmostEqual(direct,1/math.sqrt(2))
            self.assertAlmostEqual(repeated,math.cos(math.pi/(4*L))**L)
            self.assertGreater(repeated-direct,.25)

    def test_tail_rigidity(self):
        ws=[F(1,n*(n+1)) for n in range(1,100)]
        self.assertEqual(sum(ws),1-F(1,100))
        self.assertNotEqual(ws[1]/ws[0],ws[2]/ws[1])
        r=F(2,3)
        gs=[(1-r)*r**j for j in range(20)]
        self.assertEqual(sum(gs),1-r**20)
        self.assertTrue(all(b/a==r for a,b in zip(gs,gs[1:])))

    def test_inverse_spectrum(self):
        for E in (lambda n:math.log(n),lambda n:math.sqrt(n)-1,lambda n:n-1):
            A=[math.exp(-E(n)) for n in range(1,31)]
            w=[a-b for a,b in zip(A,A[1:])]
            self.assertTrue(all(x>0 for x in w))
            for i in range(len(w)):
                self.assertAlmostEqual(sum(w[i:])+A[-1],A[i])

    def test_boundary_obstruction(self):
        for m in range(2,30):
            self.assertGreater(2*m-1,m)

    def test_twisted_monoid(self):
        lam=math.pi/7
        beta=lambda m,n:cmath.exp(1j*lam*(m*m-1)*n*n)
        for m in range(1,6):
            for l in range(1,6):
                for n in range(1,6):
                    self.assertAlmostEqual(abs(beta(l,n)*beta(m,l*n)-beta(m*l,n)),0,places=10)
                    self.assertAlmostEqual(abs(beta(m,n+1)/beta(m,n)-cmath.exp(1j*lam*(m*m-1)*(2*n+1))),0,places=10)
        self.assertGreater(abs(beta(2,2)/beta(2,1)-1),.1)

    def test_log_covariance(self):
        for m in range(1,30):
            for n in range(1,30):
                self.assertAlmostEqual(math.log(m*n)-math.log(n),math.log(m))

    def test_finite_parity(self):
        signs=[(-1)**(g+f+m) for g in range(2) for f in range(2) for m in range(2)]
        self.assertEqual(signs.count(1),4)
        for g in range(2):
            for f in range(2):
                for m in range(2):
                    s=(-1)**(g+f+m)
                    self.assertEqual((-1)**(1-g+1-f+m),s)
                    self.assertEqual((-1)**(1-g+f+m),-s)

if __name__=="__main__":
    unittest.main()
