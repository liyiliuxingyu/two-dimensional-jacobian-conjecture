"""G910, G915. Independent finite two-coefficient test for three base points."""
from flint import nmod_poly
from math import comb


def cubic(c, p):
    mk = lambda *a: nmod_poly(a and list(a) or [], p)
    b = mk(0, 1)
    one, zero = mk(1), mk()
    n = 3*c-4
    def at(n, j):
        # [s^j](1-3s^2+bs^3)^(n/3), using a binomial expansion.
        v = [0]*(j//3+1)
        cur = 1
        for a in range(j//2+1):
            i = j-2*a
            if 0 <= i <= a:
                v[i] = cur*comb(a, i)*pow(-3, a-i, p) % p
            cur = cur*(n-3*a)*pow(3*(a+1), -1, p) % p
        return mk(*v)
    g = at(n, n+1)
    assert g.degree() == c-1 and p > 3*(n+6)
    if c%2==0:
        # Exclude b=0 by G914a, not by a modular specialization.
        assert not g[0] and g[1]
        g = g // b
    A = (at(n+2, n+3)*(n+3)) % g
    B = (at(n+2, n+4)*(n+4)) % g
    # In t^3=3t-b multiply by t using a shifted triple.
    def t_times(a):
        x,y,z = a
        return [(-b*z)%g, x+3*z, y]
    def mulD(a):
        return [(x*B+y*A)%g for x,y in zip(a,t_times(a))]
    def mulP(a):
        # use t^2-1 in place of F'/3
        return [x-y for x,y in zip(t_times(t_times(a)),a)]

    # D=At+B, P=t^2-1. Columns D^(n-i) P^(i+2)
    # At each step multiply every entry by D and append the pure P term.
    v = mulP(mulP([one,zero,zero]))
    w = [v]
    for j in range(n):
        w = [mulD(row) for row in w]+[mulP(w[-1])]
    f = [row[1]*comb(n,i) for i,row in enumerate(w)]
    e = [row[2]*comb(n,i) for i,row in enumerate(w)]
    def trim(a):
        while a and not a[-1]:
            a.pop()
        return a
    # Every pivot in the Euclidean algorithm must be a unit modulo g.
    def inv(a):
        d,x,_ = a.xgcd(g)
        if d != one:
            raise ValueError(str(d))
        return x
    assert f[n].gcd(e[n]).gcd(g)==one  # no point at infinity in any fiber
    f, e = trim(f), trim(e)
    assert max(len(f),len(e))==n+1
    if len(f)<len(e):
        f,e = e,f
    steps = 0
    while e:
        u=inv(e[-1])
        while len(f)>=len(e):
            i=len(f)-len(e)
            v = (f[-1]*u)%g
            for k in range(len(e)):
                f[i+k] -= (e[k]*v)%g
            trim(f)
        f,e=e,f
        steps+=1
    assert len(f)==1 and (inv(f[0])*f[0])%g==one
    return c, p, n, g.degree(), steps

if __name__ == "__main__":
    from math import isqrt
    p = 1000003
    assert all(p%d for d in range(2,isqrt(p)+1))
    print("c prime n degree_after_removing_zero euclidean_steps")
    for c in range(3, 43):
        print(*cubic(c,p),flush=True)
    print("G910: no projective pair in these reductions for b nonzero.")
