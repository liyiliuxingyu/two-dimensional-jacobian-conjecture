"""G1981-88. Compute the multiset (period, rational axis intersection).

Root data are exact Puiseux prefixes for the first coordinate. Only equality
of coefficients and distinction from zero are used, so integer labels suffice.
The table assumes an actual germ with smooth critical axis. It is not an
existence test. None denotes infinite contact (one identical conjugate).
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("Enable assertions")


def integral(q):
    assert q.denominator == 1, q
    return int(q)


def rational_gcd(values):
    den = lcm(*(q.denominator for q in values))
    return Q(gcd(*(integral(q*den) for q in values)), den)


def vertex_table(roots, e, kappa):
    """Each row is (q, sigma, size, number of children, zero child, prefix)."""
    def visit(ids, base, prev):
        n = len(ids)
        q = (e-kappa*base)/(kappa*n-1)
        assert q > prev
        for power in supports:
            if power <= prev:
                continue
            groups = {}
            for i in ids:
                groups.setdefault(roots[i].get(power,0),[]).append(i)
            if len(groups)>1:
                if power<q:
                    for sub in groups.values():
                        yield from visit(sub, base+(n-len(sub))*power, power)
                    return
                break
        labels = {roots[i].get(q,0) for i in ids}
        prefix = tuple(p for p,x in roots[ids[0]].items() if p<q and x)
        sigma = base+n*q
        assert kappa*sigma == e+q
        yield q, sigma, n, len(labels), (0 in labels), prefix
    supports = sorted(set().union(*roots))
    return list(visit(list(range(len(roots))),Q(0),Q(0)))


def cycles(r,e,m,j,roots,char,R,contacts,verbose=False):
    """Use common height units r/R. char gives the axis characteristic indices."""
    assert m%j == 0 and gcd(e,j) == 1 and len(roots) == m*r
    assert len(contacts) == r and contacts.count(None)<=1
    levels = sorted(set(char).union(x for x in contacts if x is not None),reverse=True)
    out = Counter()
    last = 1
    for h in levels:
        kappa = 1+Q(h,r)
        before = sum(x is None or x>=h for x in contacts)
        after  = sum(x is None or x>h for x in contacts)
        vertices = vertex_table(roots,e,kappa)
        assert len(vertices)==last
        last = sum(v[3] for v in vertices)
        assert sum(v[2] for v in vertices)==r*m
        for q,sigma,n,b,zero,prefix in vertices:
            H = kappa*n
            length = before*(H-b)-after*(H-1)
            assert length >= 0
            g = rational_gcd([Q(j)]+[e+p for p in prefix])
            alpha = R/sigma
            orbit = integral(j/g)
            k0 = (alpha*g).denominator
            k1 = lcm(k0, (R*Q(h,r)).denominator)
            short = before if k0!=k1 and not zero else 0
            if verbose:
                print("level",h,"q",q,"size",n,"b",b,"L*",length,"g",g,
                      "periods",k0,k1,"short",short)
            for k,L in ((k0,short),(k1,length-short)):
                if not L:
                    continue
                assert L>0
                count = integral(sigma*L/(r*g*k))
                out[k,k*alpha] += Q(count,orbit)
    assert last == m*r
    out = Counter({p:integral(n) for p,n in out.items()})
    total = sum(n*I for (k,I),n in out.items())
    expected = Q(m*R,r*j)*sum(x for x in contacts if x is not None)
    if None in contacts:
        expected += Q(R,r*j)*(1-m*r)
    assert total == expected, (total,expected)
    return out


def degree(C):
    return sum(k*n for (k,I),n in C.items())


def ram(C):
    return degree(C)-sum(C.values())


def rank_one():
    count = 0
    for e,r in product(range(2,8),range(2,9)):
        n = r*(e-1)+1
        roots = [{Q(1,r):i+1} for i in range(r)]
        c = cycles(r,e,1,1,roots,[n],r,[None]+[n]*(r-1))
        assert c=={(1,r):n-e}
        count += 1
        for R,N in product(range(1,9),range(1,14)):
            if N*r == n*R:
                continue
            h = min(Q(N*r,R), n)
            c = cycles(r,e,1,1,roots,[n],R,[h]*r)
            # Check using only v^n=t^N, or t^(R/r) times roots of
            # int_0^v(1-w^r)^(e-1)dw including one simple zero.
            if N*r<n*R:
                d = gcd(n,N)
                expect = {(n//d,Q(r*N,d)):d}
            else:
                d = gcd(r,R)
                expect = Counter({(1,R):1})
                expect[r//d,R*r//d] += (e-1)*d
            assert c==expect,(r,e,R,N,c,expect)
            count += 1
        for a,b in product(range(1,4),range(1,9)):
            R = a*r
            c = cycles(r,e,1,1,roots,[n],R,[n]*(r-1)+[n+Q(b,a)])
            d = gcd(e,b)
            expect = Counter({(1,R):n-e})
            expect[e//d,Q(R*e+b,d)] += d
            assert c==expect
            count += 1
    print("rank one including tangencies and shorter periods",count)


def cusp():
    # G457 and pullbacks z -> z^s. The second case descends by
    # (z,v) -> (-z,-v) for odd s. Original periods can be read by scaling.
    count = 0
    for s in range(1,19):
        for m in (1,2):
            if m==1:
                roots = [{Q(s,2):i} for i in (-1,1)]
                mu = 3*s
                # The first G457 example has U=v^2+z^s; J is z^(2s-1).
                e = 2*s
            else:
                roots = [{}]+[{Q(s,3):i+1} for i in range(3)]
                e = 3*s
                mu = 8*s
            for j in range(1,m+1):
                if gcd(j,e)>1:
                    continue
                c = cycles(2,e,m,j,roots,[3],2,[None,3])
                assert degree(c)*j==mu-e*m
                a,b = Q(5*m-1,e).as_integer_ratio()
                assert c=={(m*b//j,Q(a,j)):(mu-m*e)//(m*b)}
                count += 1
                for R,N in product(range(1,5),range(1,10)):
                    if 2*N==3*R:
                        continue
                    h=min(3,Q(2*N,R))
                    c = cycles(2,e,m,j,roots,[3],R,[h,h])
                    assert degree(c)*j==mu
                    count += 1
    print("G457 families including order two quotients",count)


def delayed():
    # G460, roots of z=v^3 +/- i*v^4. Higher terms are in powers of
    # z^(1/3) and cannot further reduce the prefix stabilizer.
    roots = [{Q(1,3):i,Q(2,3):a} for i,a in product(range(1,4),(-1,1))]
    def find(R,contacts,verbose=False):
        return cycles(6,6,1,1,roots,[9,13],R,contacts,verbose)
    c = find(6,[None,13,13,9,9,9],True)
    assert c == {(4,9):2,(1,3):10}
    print("G460 self (period,intersection) by count", sorted(c.items()),
          "ramification",ram(c))
    count = 0
    for R,N in product(range(1,12),range(1,31)):
        h = min(Q(6*N,R),9)
        c = find(R,[h]*6)
        assert degree(c)==24
        count += 1
        if 2*N>3*R:
            h2 = min(Q(6*N,R),13)
            if R%2==0:
                c = find(R,[9]*3+[h2]*3)
                assert degree(c)==24
                count += 1
            if R%6==0 and 6*N>13*R:
                c = find(R,[9]*3+[13]*2+[Q(6*N,R)])
                assert degree(c)==24
                count += 1
    print("G460 other arcs degree and intersection",count)


if __name__=="__main__":
    rank_one()
    cusp()
    delayed()
