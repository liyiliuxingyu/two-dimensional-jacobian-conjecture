"""Integer checks G747-754, G773-787. Only necessary conditions.
The shape search assumes h_chi=1 and a single nonterminal node.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm


def partitions(n, lo, slots):
    if n == 0:
        yield ()
    elif slots:
        for k in range(lo, n+1):
            for rest in partitions(n-k, k, slots-1):
                yield (k, *rest)


def orbits(ks, d):
    # Each entry retains the multiplicity and the orbit length.
    mult = Counter(ks)
    ex = [k for k in mult if mult[k] % d]
    if len(ex) > 1 or (ex and mult[ex[0]] % d != 1):
        return []
    return [(k, 1) for k in ex] + [(k, d) for k, a in mult.items()
                                    for _ in range(a//d)]


def direct(B):
    # D=(a_0-B)/B. A light orbit meeting an ordinary line has
    # I=k or 2<=I<k. No such bound is imposed on the other orbits.
    for ell in range(2, B):
        for D in range(2, B-1):
            rho, s = F(B*D, ell-1), -F(ell*D, ell-1)
            d = s.denominator
            assert (ell-1) % d == 0 and rho+B*s == -B*D
            for ks in partitions(B, 1, ell):
                if len(ks)<2 or ell*ks[0]>=B or ell*ks[-1]<=B:
                    continue
                if any(ell*k == B for k in ks):
                    continue
                h = lcm(*(F(ell*k, B).denominator for k in ks))
                tot = sum(max(0, ell*k-B) for k in ks)
                if h == 1 or h*tot < B*(ell-1):
                    continue
                ops = orbits(ks, d)
                if not ops:
                    continue
                signs = [(-f*(rho+k*s), k, f) for k, f in ops]
                if any(j.denominator != 1 for j, k, f in signs):
                    continue
                light = tuple((k, f, -int(j)) for j, k, f in signs if j<0)
                heavy = tuple((k, f, int(j)) for j, k, f in signs if j>0)
                if not any(I==k or 2<=I<k for k, f, I in light):
                    continue
                if any(j<=k for k, f, j in heavy):
                    continue
                assert sum(j for k, f, j in heavy) < B*D
                assert sum(k*f for k, f, _ in light+heavy) == B
                yield (ell, D, light, heavy)


def terminal(n, J):
    # h=(Sn-1)/d must be prime to n and divide J.
    for h in range(n+1, J+1):
        if J%h or gcd(h,n) != 1:
            continue
        for a in range(1, (h-1)//n+1):
            yield ("p" if h<2*a*n else "q", a, h, J//h)


def lines(n, J):
    # A p - B q = b with positive A,B and gcd(A,B,b)=1.
    for mode, a, h, _ in terminal(n, J):
        x, y, g = h-a*n, a*n, gcd(h,a)
        yield (x//g,y//g,-a//g) if mode=="p" else (y//g,x//g,a//g)

def orbit_test():
    import sympy as sp
    z = sp.symbols("z")
    G, L = z*(z*z-1)**3, z*(z*z-1)*(49*z*z-56)/16
    assert sp.expand(7*G*(L.diff(z)-1)-5*G.diff(z)*L) == 0
    assert (5, 2, ((1, 1, 1),), ((3, 2, 8),)) in set(direct(7))
    print("G776b zero at centre: rs=-5/2, I=1, d=2, J'=8. ODE checked.")
    count = zeros = 0
    for n in range(2, 33):
        for ell in range(2, n):
            for d in range(1, min(n,ell)+1):
                for di in {d,1}:
                    # Solve (748b) for I=1; check actual denominator.
                    J = F(n*(ell-1), di*(n-ell))
                    if J.denominator>1:
                        continue
                    rho = J/(ell-1)
                    s = -ell*rho/n
                    if s.denominator!=d or (ell-1)%d:
                        continue
                    assert di*(rho+s) == 1
                    alpha, beta = (-di*s).as_integer_ratio()
                    assert beta == d//di and n%(alpha+beta)==0
                    assert J*d == (alpha+beta)*(ell-1)
                    for k in range(2,n):
                        if ell*k<=n:
                            continue
                        for f in {1,d}:
                            j = -f*(rho+k*s)
                            assert d*j == f*(alpha*(k-1)-beta)
                            if j.denominator==1 and gcd(k,alpha+beta)==1:
                                assert gcd(k,int(j))==1
                            count += 1
                            zeros += int(beta>1)
    print("G776 arithmetic", count, "including fractional centre", zeros)


def degree_test():
    assert list(direct(3)) == []
    assert list(direct(4)) == [(3,2,((1,1,1),),((3,1,5),))]
    assert set(lines(3,5)) == {(2,3,-1)}
    rows = list(direct(5))
    assert len(rows)==4
    assert {(ell,D) for ell,D,_,_ in rows}=={(4,3)}
    assert {tuple(sorted([k for k,f,j in l+h])) for _,_,l,h in rows} == {
        (1,4),(1,1,3),(1,2,2),(1,1,1,2)}
    allowed = {2:{(1,2,-1)},3:{(1,6,-2),(3,4,1)},4:{(3,8,-2),(4,7,1)}}
    for ell,D,l,h in rows:
        for k,f,j in h:
            assert j == 4*k-5 and f == 1
            assert set(lines(k,j)) == allowed[k]
    print("B=3,4,5 direct branch and line tables checked")
    for B in (3,4,5,6,7,8,9,10,11,13,17,19):
        rows = list(direct(B))
        counts = sorted(Counter(row[0] for row in rows).items())
        passing = [u for u in rows if all(list(terminal(k,j)) for k,f,j in u[3])]
        print("B",B,"before terminal divisibility",len(rows),"by ell",counts,
              "each terminal has some line",len(passing))


def terminal_test():
    checked=0
    for p in range(3,72):
        for q in range(2,p):
            if gcd(p,q)>1:
                continue
            for n in range(1,16):
                N=(p+q)*n-1
                for J in range(1,112):
                    h=gcd(J,N)
                    d=N//h
                    if not (p%d==0 or q%d==0):
                        continue
                    assert J>n and gcd(n,d)==gcd(n,h)==1
                    a,mode=(p//d,"p") if p%d==0 else (q//d,"q")
                    assert (mode,a,h,J//h) in set(terminal(n,J))
                    assert any(x*p-y*q==z for x,y,z in lines(n,J))
                    if d>1:
                        u,v=(1+(q*n-1)//d,p*n//d) if mode=="p" else (q*n//d,1+(p*n-1)//d)
                        assert u==(q*n+d-1)//d and v==(p*n+d-1)//d
                    checked += 1
    print("G749 G783 terminal tuples", checked)


if __name__ == "__main__":
    orbit_test()
    degree_test()
    terminal_test()
