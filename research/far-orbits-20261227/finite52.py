"""Finite part of the reciprocal exclusion. Needs python-flint and SymPy."""
from collections import Counter
from math import isqrt
from flint import nmod_poly
import sympy as s
from reciprocal52 import equation, u

LIMIT = 32768


def make_tests():
    F = equation()
    terms = [ij for ij, c in F.terms()]
    values = s.lambdify(u, [c for ij, c in F.terms()], "math")
    assert all(i<=2 and j<=3 for i,j in terms)
    return terms, values


def check_one(r, a0, ell, data, exceptional):
    # u -> a0 is a reduction to the prime field. Keep the sextic leading term.
    den = (2*a0*a0-3) % ell
    if not den:
        return False
    t = 3*(a0*a0-2)*pow(den,-1,ell)%ell
    v = a0*(a0+1)*pow(2*den,-1,ell)%ell
    coef = [1, t, t*(2*v+t-1)*pow(2,-1,ell)%ell,
            t*(t-1)*(6*v+t-2)*pow(6,-1,ell)%ell]
    if not v or not coef[-1]:
        return False
    A = nmod_poly(coef, ell)
    B = nmod_poly([1, 1, v], ell)
    x = nmod_poly([0, 1], ell)
    one = nmod_poly([1], ell)
    terms, values = data
    ap, bp = [one, A, A*A], [one, B, B*B, B**3]
    J = sum(ap[2-i]*bp[3-j]*(int(c)%ell)
            for (i,j),c in zip(terms, values(a0)))
    if J.degree()!=12:
        return False
    H, rest = divmod(J, x**6)
    assert not rest and H.degree()==6
    removed = x**5
    if exceptional:
        assert r==2 and a0==ell-3
        removed *= x+pow(v,-1,ell)
    modulus = removed*H
    U = pow(A, 2*r+1, modulus)-pow(B, 3*r+1, modulus)
    Q, rest = divmod(U, removed)
    assert not rest
    return H.gcd(Q).degree()==0


def run():
    data = make_tests()
    fields = [(int(p), {i*i%p:i for i in range(1, (p+1)//2)})
              for p in s.primerange(101, 401)]
    stats, square = Counter(), 0
    for r in range(1, LIMIT):
        y = 3*r+3
        d = isqrt(y)
        square += int(d*d==y)
        for ell, roots in fields:
            a = roots.get(y%ell)
            if a is None:
                continue
            if d*d==y:
                assert {a,ell-a}=={d%ell,(-d)%ell}
            if all(check_one(r,z,ell,data,r==2 and z==ell-3) for z in (a,ell-a)):
                stats[ell] += 1
                break
        else:
            raise ArithmeticError(("no certificate",r))
    print("G2339 checked r in [1,%d] with both signs."%(LIMIT-1))
    print("Square values of 3r+3:",square)
    print("Removed the unique nonzero c=1 solution only for (r,u)=(2,-3).")
    print("Successful prime counts:",sorted(stats.items()))
    print("Coprime reductions:",2*sum(stats.values()))


if __name__=="__main__":
    run()
