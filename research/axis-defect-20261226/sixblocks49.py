"""G2083-97. Check identities for all block sizes, without enumerating
the roots of J_g-J_g(1). In this script E=(k,i,a), where a is 0 or 1
for absence or presence of the entire sixfold axis."""
from math import comb, gcd
from itertools import product
from fractions import Fraction as Q
from functools import cache
from sympy import symbols, diff, expand, cancel


def equal(u,v):
    assert cancel(u-v) == 0


def polynomial_checks():
    g, v, u, l, C = symbols("g v u l C")
    H = u*(2*u**2+3*v**l)
    assert expand(2*u*diff(H,v)-l*v**(l-1)*diff(H,u)+3*l*v**(2*l-1)).simplify() == 0
    # Weighted initial system after x^2+w^l=1
    equal(u*(2*u**2+3*(1-u**2))-2, -(u-1)**2*(u+2))
    k = 7*g**2-5*g
    q1, q2 = (g+5)/(4*g), (g+5)/(4*g)+(5*g+1)*(g+1)/(4*g**2)
    equal(k*(k-1)/g+2*g**3*(q1-1/g)+2*g**2*(g-1)*(q2-1/g)-k+1,
          (k-1)*(3*(5*g+1)/2-7))
    l, s = (5*g+1)/2, 5*(g-1)
    equal((l-1)*(2*g-1)+C-1+s*(s-1)-2*g*(s-l)+2*g*s,
          5*k-(3*l-6)+s+C-30*(g-1))
    equal(5*g**2-(l/2-1)-(l/2-1)*(g-1)-g*l/2, g*l)
    print("PDE, Puiseux sums, delta and long-branch identities OK")


def check(g):
    l, s, b = (5*g+1)//2, 5*(g-1), (3*g+1)//2
    z = gcd(l, 2*g)
    assert z in (1,2) and s == 2*l-6 and b == l-g
    q = l//z
    J = 2*g*q//z
    h = 2*g*g//z
    axis = 7*g*g-5*g
    dl = (q-1)*(2*g//z-1)//2

    def prefixes(weights):
        sums = [0]
        for w in sorted(weights):
            sums.append(sums[-1]+w)
        return sums

    normal = prefixes([i-g*(i>=l) for i in range(2*l)])
    if z==2:
        c = l//2
        extra = prefixes([i-g*((i>=c)+(i>=3*c)) for i in range(2*l)])

    @cache
    def D(k, i, a):
        n = k+6*a
        if not i:
            return normal[n]
        if i==z:
            return normal[n]+g*n+z*dl+comb(z,2)*J
        return extra[n]+g*n+dl

    @cache
    def graph(k,i,a):
        return D(s,z,1)-D(k,i,a)-D(s-k,z-i,1-a)

    @cache
    def plane(k,i,a):
        # Pairs of short branches have contact g, long vs short has h.
        # For two long branches their first distinction may lie within
        # the last two sets of g leaves. Recover it below by the root tree.
        w = k*(s-k)*g+(k*(z-i)+i*(s-k))*h
        if z==2:
            # A long branch has one of the two top values at each of
            # the g final nodes, all g tails above this value.
            q1 = Q(g+5,4*g)
            w += i*(2-i)*(g*g*g*q1+Q(h*h-g*g*g,g))
        w += 6*((s-k)*g+(z-i)*h if a else k*g+i*h)
        assert w.denominator == 1
        return int(w)

    @cache
    def loss(k,i,a):
        L = plane(k,i,a)-graph(k,i,a)
        assert L >= 0 and L % 2 == 0
        return L

    assert graph(s,z,0)==30*(g-1)
    assert graph(0,z,0)==2*g*l
    assert 2*D(s,z,0)==5*axis-(3*l-6)+s+z-30*(g-1)
    size = (s,z,1)
    count = 0
    for k,i,a in product(range(s+1), range(z+1), range(2)):
        X = (k,i,a)
        if not a:
            assert 2*D(*X)+graph(*X)==5*(k*g+i*h)-i*(q-1)
        assert graph(*X)>=0
        loss(*X)
        # Diminishing returns on the three size variables = submodularity.
        for c in range(3):
            for d in range(c, 3):
                if X[c]+1+(c==d)>size[c] or X[d]+1>size[d]:
                    continue
                U, V, W = list(X), list(X), list(X)
                U[c]+=1
                V[d]+=1
                W[c]+=1
                W[d]+=1
                assert loss(*U)+loss(*V) >= loss(*X)+loss(*W)
                count += 1
    if g==3:
        print("g=3 short size, graph delta, tau with one long, tau with axis")
        for k in range(s+1):
            print(k, D(k,0,0), D(k,1,0)-D(k,0,0)-dl,
                  D(k,0,1)-D(k,0,0)-15)
    return D.cache_info().currsize, count


if __name__ == "__main__":
    polynomial_checks()
    sizes, counts = zip(*(check(g) for g in range(3,102,2)))
    print("size classes", sum(sizes), "submodular squares", sum(counts))
