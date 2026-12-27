"""A second calculation in two variables. All polynomials here are over F_71."""
from sympy import Poly, symbols
from sympy.polys.matrices import DomainMatrix
from sympy import GF

u,z = symbols("u z")
K = GF(71)
B = 47
assert (405*B**3 - 270*B**2 + 63*B - 5) % 71 == 0


def jac(p, q):
    return p.diff(u)*q.diff(z) - p.diff(z)*q.diff(u)


def part(f, n):
    p = Poly(f, u, z, domain=K)
    return [K.convert(p.nth(i, n-i)) for i in range(n+1)]


def obstruction():
    p, q = 0*u, u**3+z*u**2+B*z**2*u+u**2
    h = z**7*u**2
    for k in range(6):
        n = 9-k
        vec = [(u**i*z**(n-1-i), 0*u, 0*u)
               for i in range(n) if (n-1) % 3 or i != n-1]
        if k == 1:
            vec += [(0*u, u*z, 0*u)]
        if k == 2:
            vec += [(0*u, u, 0*u), (0*u, -B*z, -2*u*z**6)]
        if k == 3:
            vec += [(0*u, 0*u, -2*u*z**5)]
        if k == 4:
            vec += [(0*u, 0*u, -2*u*z**4)]
        init = jac(p,q)-h
        data = [part(jac(p+r,q+s)-h-t-init,n) for r,s,t in vec]
        data += [part(-init,n)]
        matrix = DomainMatrix.from_list(data,K).transpose()
        sol,pivots = matrix.rref()
        print("total", n, "rows", n+1, "unknown", len(vec),
              "augmented pivots", list(pivots))
        if k == 5:
            assert len(pivots)==len(vec)+1
            print("rank augmented = 4 > 3")
            return
        assert tuple(pivots) == tuple(range(len(vec)))
        ans = [int(x[-1]) for x in sol.to_list()[:len(vec)]]
        for y,(r,s,t) in zip(ans,vec):
            p += y*r
            q += y*s
            h += y*t
        if k == 2:
            h += ans[-1]**2*z**5
        assert not any(part(jac(p,q)-h,n))
    raise AssertionError


if __name__ == "__main__":
    obstruction()
