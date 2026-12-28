"""G2941--47. Work in Q, then check selected unmixed first forms in SymPy."""
from collections import Counter
from fractions import Fraction as F
from math import comb, gcd
from sympy import Poly, QQ, symbols

def primitive(k,s,e,a):
    r = F(a,e)
    c = [1/(k*(r-s))]
    c.append(r*c[0]/(s-r-1))
    for i in range(2,s+1):
        c.append((s-i+1)*c[-1]/(s-r-i))
    assert all(c) and sum(c)==0
    assert (1-r)*sum(i*v for i,v in enumerate(c))==F(1,k)
    # Substitute t = 1/(1-X^e) and collect powers before differentiating.
    b = [sum((-1)**j*comb(s-i,j)*c[i] for i in range(s+1-j))
         for j in range(s+1)]
    assert not b[0] and all(b[1:])
    assert sum(b)==c[-1]
    for i in range(1,s+1):
        assert (e*i-a)*b[i]==F(e,k)*(-1)**(i-1)*comb(s-1,i-1)
    return c

cases = Counter()
for k in range(1,6):
    for s in range(1,10):
        for e in range(2,14):
            for a in range(1,e*s+e):
                if gcd(e,a)!=1 or k*(a-e*s)>=e:
                    continue
                c = primitive(k,s,e,a)
                n = max(0,e*s-a)+max(0,a-e)
                poles = [i for i in (e*s-a,a-e) if i>0]
                assert all(gcd(i,e)==1 for i in poles)
                assert n>=s
                if s==1:
                    assert n==abs(e-a)
                    cases["power"] += 1
                elif len(poles)==1:
                    f = max(e-a,a-e*s)
                    assert 1<=f<e and n==e*(s-1)+f
                    assert e*(s-2)+max(f-2,0)<n-2
                    cases["one"] += 1
                else:
                    assert n==e*(s-1)
                    assert (e*(s-2)<n-2)==(e>=3)
                    if a-e==e*s-a:
                        assert e==2 and a==s+1 and s%2==0
                        cases["equal"] += 1
                    else:
                        cases["unequal"] += 1
print("Q coefficient checks",sum(cases.values()),sorted(cases.items()))

z = symbols("z")
tests = [(1,1,3,2),(2,1,5,6),(2,3,5,3),(1,3,2,3),
         (1,4,2,3),(1,4,2,5),(1,4,2,7),(3,5,4,9),(2,5,7,36)]
for k,s,e,a in tests:
    c = primitive(k,s,e,a)
    L = e*(1+k*s)-k*a
    H = Poly(z**L*(z**k-1)**a,z,domain=QQ)
    G = Poly(sum(v*z**(1+k*i) for i,v in enumerate(c)),z,domain=QQ)
    assert (e*H*(G.diff()-1)-G*H.diff()).is_zero
    assert G.gcd(G.diff()).degree()==0
print("SymPy differential identities",len(tests))
