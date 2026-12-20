"""Small isolated checks, not substitutes for the exhaustive Lean proof."""
from fractions import Fraction
from itertools import product
import unittest

SEEDS = '''
2 0 8 -2 0 1 -2 1 2
3 0 8 0 -1 -1 0
3 0 18 0 1 1 -1
3 0 4 1 -2
3 0 18 0 1 1 -2
3 0 2 1 1 1 -2
3 0 6 1 -2 1 2
2 1 10 -1 0 0 2
2 1 3 0 1 0 2 -2 1
2 1 1 0 2 1 -2 -2 1
2 1 1 0 2 -2 1 2 -2
2 1 2 0 2 0 3 4 0
2 1 4 -1 1 0 3 4 0
2 1 4 2 -1 0 3 3 -1
2 1 1 0 2 -2 1 3 -1
2 1 12 -1 2 4 0 1 3
2 1 6 1 -2 -1 2 3 -1
2 1 13 0 2 -2 1 4 0
2 1 12 -1 0 -1 2 4 0
2 1 4 1 -2 -1 2 4 0
2 1 12 -1 1 -2 1 -1 2 4 0
2 1 4 -2 1 2 -2 1 3
2 1 4 1 -2 -2 1 1 3
4 0 2 1 1 2 -1
4 0 4 1 -1 2 -1 2 1
4 0 12 1 0 1 1 2 -2
3 1 18 0 1
3 1 6 0 2
3 1 6 1 0 0 2
3 1 15 0 1 0 2
3 1 1 -1 1 0 2
3 1 12 0 1 -1 1 0 2
3 1 4 1 2
3 1 12 -1 1 0 2 1 2
3 1 6 1 0 1 3
2 2 8 1 0 3 0
2 2 4 1 0 3 0 2 -2
2 2 2 3 0 0 3 0 4
'''


def ball(r):
    return {complex(i,j) for i,j in product(range(-r,r+1),repeat=2) if abs(i)+abs(j)<=r}


B = ball(2)
D = ball(4)
R = (2,11,17,21,25)


def sensor(z):
    return int(z.real + 12*z.imag) % 29 in R


def signature(z):
    return {z+p for p in B if sensor(z+p)}


def patterns():
    table = {}
    for line in SEEDS.strip().splitlines():
        a,b,w,*tail = map(int,line.split())
        q = complex(a,b)
        on = {0,q} | set(map(complex,tail[::2],tail[1::2]))
        for rotation,mirror in product((1,1j,-1,-1j),(False,True)):
            def tr(t):
                return rotation * (t.conjugate() if mirror else t)
            key = tr(q), frozenset(map(tr,on))
            if table.setdefault(key,w) != w:
                raise ValueError('conflicting weight')
    return table


class Window(unittest.TestCase):
    def test_geometry_and_identification(self):
        self.assertEqual((len(B),len(D)),(13,41))
        for t in range(29):
            self.assertTrue(signature(t))
            for p in D-{0}:
                self.assertNotEqual(signature(t),signature(t+p))
        for t in range(-29,30):
            self.assertEqual(sum(sensor(t+i) for i in range(29)),5)

    def test_actual_flow(self):
        table = patterns()
        self.assertEqual(len(table),296)
        for q, on in table:
            self.assertTrue(on <= D & {q+w for w in D})
        def receive(z,q):
            on = frozenset(p for p in D if p-q in D and sensor(z+p))
            return table.get((q,on),0)
        for z in R:
            incoming = sum(receive(z,q) for q in D-{0})
            outgoing = sum(receive(z-q,q) for q in D-{0})
            share = sum(Fraction(120,len(signature(z+p))) for p in B)
            self.assertEqual((incoming,outgoing),(16,0 if z==21 else 20))
            self.assertEqual(share+incoming-outgoing,696)

    def test_rounding_and_duplicate_bound(self):
        for k in range(1,15):
            rounded = 119//k + 1
            self.assertLessEqual(Fraction(120,k),rounded)
            self.assertLess(rounded-1,Fraction(120,k))
        # The unchanged set can be at any position. The bound is on the sum.
        for d in range(1,13):
            for multiplicity in range(1,7):
                for j in range(multiplicity):
                    term = sum(Fraction(120,d+(i!=j)) for i in range(multiplicity))
                    self.assertEqual(term,Fraction(120,d)+(multiplicity-1)*Fraction(120,d+1))

    def test_windows(self):
        for n in (0,1,2,4,28,29,57):
            m = sum(sensor(complex(x,y)) for x,y in product(range(-n,n+1),repeat=2))
            self.assertLessEqual(29*m,5*(2*(n+28)+1)**2)
            if n>=28:
                self.assertLessEqual(5*(2*(n-28)+1)**2,29*m)


if __name__=='__main__':
    unittest.main()
