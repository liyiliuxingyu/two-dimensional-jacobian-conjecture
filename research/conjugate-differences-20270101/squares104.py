"""Finite profiles from contact distances; assertions on exact rational data."""
from collections import Counter
from fractions import Fraction as Q
from random import Random
from math import gcd
from sympy import expand, symbols

k,z,t = symbols("k z t")
b = k-4
difference = z*(1+k*z)*(1+2*k*z)-(z-1)*(
    2*(2*k+1)**2-(2*k+1)+(3*k+2)*(3*k+2-k*z))
positive = (b**2*(2*t**3+((9*t-4)**2+2)/9)
          + b*(16*t**3+((77*t-37)**2+94)/77)
          + 8*(2*t-1)**2*(t+1)+((164*t-74)**2+592)/164)
assert expand(difference.subs(z,1+t)-positive)==0
assert expand(4*z**3-27*(z-1)**2-(z-3)**2*(4*z-3))==0

rng = Random(1046976)
cnt = Counter()


def test(u,v,B,delta,H):
    cnt["profiles"] += 1
    S = u+v
    K,k = S+1,S-1
    n = u*B
    assert delta[0]==0 and len(delta)==B
    # One distinguished source. A branch leaves the path at distance d.
    # Each off-path branch then has mass one. A(d) by direct summation.
    area = [sum(max(0,d-f) for f in delta[1:]) for d in delta]
    E = [max(0,H-Q(A,k)) for A in area]
    p = [max(h,H-d) for h,d in zip(E,delta)]
    h = max(r-s for r,s in zip(p,E))
    if not h:
        return
    cnt["rise"] += 1
    i = next(i for i in range(B) if p[i]-E[i]==h)
    a = E[i]
    D = delta.count(delta[i])
    # H and the distances are integral, so the denominator condition holds.
    assert D*(a+h)>=1 and D<=B-K
    L = H-a
    assert L>h
    z = Q(L,L-h)
    assert D<=B-1-k*z
    W = sum(max(0,e-a) for e in E)
    # Split the integral into intervals and solve A(sigma)=kL exactly.
    remaining = k*L
    area2 = length = Q(0)
    for j in range(1,i+1):
        slope = j-1
        width = delta[j]-delta[j-1]
        if slope:
            width = min(width,Q(remaining,slope))
        length += width
        remaining -= slope*width
        area2 += slope*slope*width
        if remaining==0:
            break
    assert remaining==0 and length<=L-h
    assert k*W == k*L+area2
    assert W>=L+k*L*z and W>(4*k+1)*h
    assert sum(p)<=sum(E)+(B-K)*h
    # Direct ordered pair sum using sorted heights and u repeated roots.
    def pair(T,low):
        order = sorted(T,reverse=low)
        return sum(u*(u*(2*i+1)-1)*x for i,x in enumerate(order))
    J = pair(E,True)
    maximum = pair(p,False)
    cost = u*(B-K)*(u*(B-K)-1)
    assert maximum+J<=2*(n-1)*u*sum(E)+cost*h
    assert J>=u*(K+D)*(u*(K+D)-1)*a + L*u*(1+k*z)*(u*(1+k*z)-1)
    if B<=3*S:
        assert maximum+n-u < 2*(n-1)*u*sum(E)
        cnt["triple"] += 1
        cnt["equality"] += B==3*S
    C = Q(27,4)*k*k+4*(2-Q(1,u))*k+1-Q(1,u)
    x = B-K
    P = (1+Q(1,u))*x*x+Q(k,u)*x-C
    Y = max(0,B-4*u*K+1,u*P/(4*k+1))
    assert maximum+n-u < (2*(n-1)+Y)*u*sum(E)
    if D>1:
        cnt["tied"] += 1


for u,v in [(2,3),(3,2),(5,2),(4,7),(7,9),(11,13)]:
    assert gcd(u,v)==1
    S = u+v
    for B in [S+2,2*S,3*S-1,3*S,3*S+1,4*S,8*S]:
        for _ in range(13):
            H = rng.randint(10,50)
            delta = sorted([0]+[rng.randrange(H+2) for j in range(B-1)])
            test(u,v,B,delta,H)
        for M in range(S+1,B,3):
            test(u,v,B,[0]*M+[S-1]*(B-M),M-1)
print("Cubic difference and square certificates identical.")
print("Counts",sorted(cnt.items()))
assert cnt["equality"] and cnt["tied"]
print("Tests concern abstract distances; no map is constructed.")
