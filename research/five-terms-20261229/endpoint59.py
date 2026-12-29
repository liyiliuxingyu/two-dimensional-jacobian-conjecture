"""Exact probes for G3350--G3373. No sampled range is used as a proof."""
from itertools import combinations_with_replacement, product
from math import gcd
from fractions import Fraction as F
from collections import Counter
import sympy as s

if not __debug__:
    raise RuntimeError("Enable assertions")

# All integral supporting heights in a small box. Repeated intermediate powers
# are allowed, including ties which never give a change of slope.
def profiles(k,a):
    starts = min(a)-max(a)
    for t in range(starts,-starts+1):
        val = tuple(x+t*y for x,y in zip(a,k))
        base = min(val)
        gap = tuple(x-base for x in val)
        if len({slope for d,slope in zip(gap,k) if d==0})>1:
            yield t,gap

def test_profiles():
    stats = Counter()
    for n in range(2,7):
        for mids in combinations_with_replacement(range(1,n),3):
            k = (0,*mids,n)
            for rest in product(range(-2,3), repeat=4):
                a = (0,*rest)
                table = list(profiles(k,a))
                stats['all'] += 1
                if not table:
                    continue
                for t,gap in table:
                    if gap[0]+gap[-1]==0:
                        stats['shared'] += 1
                        assert len(table)==1
                if not all(any(gap[j]==0 for t,gap in table) for j in range(len(k))):
                    continue
                stats['covered'] += 1
                for t,gap in table:
                    cost = gap[0]+gap[-1]
                    if cost == 0:
                        assert max(gap)==0
                    if cost != 1:
                        continue
                    stats['one'] += 1
                    if gap[-1]==1:
                        assert gap==(0,0,0,0,1) and t==table[-1][0]
                    else:
                        assert gap==(1,0,0,0,0) and t==table[0][0]
    assert stats['one'] and stats['shared']
    print("Integral profiles:",sorted(stats.items()))

def first_case():
    # Includes nonprimitive radial relations. The proof only needs proportionality.
    count = possible = 0
    for k,r,delta in product(range(2,13),range(1,8),range(1,5)):
        n = k+r
        for sigma,alpha,beta in product(range(1,9),range(5),range(5)):
            if not alpha+beta:
                continue
            d = n*sigma-r*beta
            e = r*(alpha+k*delta)
            if d<=0:
                continue
            p,q = d//gcd(d,e),e//gcd(d,e)
            count += 1
            assert r*(alpha+k*delta)*p==(n*sigma-r*beta)*q
            assert sigma*q>=F(k*r,n)*p
            if 2*sigma*q<p+q:
                possible += 1
    assert possible==0
    print("First-chain integral data:",count,"surviving strict bound:",possible)

def identities():
    h,k,n,t,u,r,m = s.symbols("h k n t u r m")
    A,B,C = s.symbols("A B C")
    # Full logarithmic derivatives, with free exponent and coefficient symbols.
    a = s.symbols("a:6")
    l = s.symbols("l:6")
    z = s.symbols("z:6")
    F0 = sum(z)
    J = sum(li*zi for li,zi in zip(l,z))
    Pstar = sum(ai*zi for ai,zi in zip(a,z))
    J2 = sum(li**2*zi for li,zi in zip(l,z))
    mix = sum(ai*li*zi for ai,li,zi in zip(a,l,z))
    def deriv(f):
        return sum(s.diff(f,zi)*zi*(ai*J-li*Pstar)
                   for ai,li,zi in zip(a,l,z))
    assert s.expand(deriv(F0))==0
    assert s.expand(deriv(J)-J*mix+J2*Pstar)==0
    assert s.expand((n-k)*(C+k*t)-n*C+k*(C+(k-n)*u)
                    -(n-k)*k*(t-u))==0
    assert s.expand((n-k)*(C+m)-n*(C+r-k*t)+k*(C-n*t)
                    -((n-k)*m-n*r))==0
    V = s.Matrix([[1,1,1],[h,k,n],[h*h,k*k,n*n]])
    assert s.expand(V.det()-(k-h)*(n-h)*(n-k))==0
    alpha,beta,gamma = s.symbols("alpha beta gamma")
    # Jacobian of the composite after independent formal substitution.
    assert s.expand((alpha*A+beta*B)*C-(alpha*C+beta*gamma)*A
                    -beta*(B*C-gamma*A))==0
    print("Symbolic log derivatives, radial exponents, Vandermonde and chain rule: exact.")

identities()
test_profiles()
first_case()
