"""Recompute degree seven by the original profiles and a two-orbit filter."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys
from sympy import Poly, symbols, expand, gcd as pgcd
if not __debug__:
    raise RuntimeError("Enable assertions")
root=Path("research") if __file__=="<stdin>" else Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/"quartic-support-20261230"))
from profiles71 import profiles
allrows=profiles(7)
found=set()
for a,t,roots,bounds in allrows:
    h=a.denominator
    if t==1:
        if a<0 and h+a.numerator>=2+7-h:
            assert h in (5,6) and a.numerator==-1
            if len(set(roots))==2: assert max(bounds)==1
        continue
    if len(set(roots))!=2: continue
    v,=set(roots)-{a}
    d=roots.count(a)
    # A repeated exponent need not match the leading coefficient.
    # Since a different exponent occurs, every hole has that other exponent.
    if d!=h*t: continue
    m=7-d
    # Every hole has W <= (m-1)*v + d*max(v,a) and W >= 2 + 2/d_o.
    if m*((m-1)*v+d*max(v,a)-2)<2: continue
    assert (m*v).denominator==1
    assert all(j*v%1 for j in range(1,m))
    found.add((a,t,d,m,v))
expected={(F(-1,2),2,4,3,F(2,3)),
          (F(-1,2),3,6,1,F(3)),(F(-1,2),3,6,1,F(4)),
          (F(-1,3),2,6,1,F(2)),(F(-1,3),2,6,1,F(3)),
          (F(-2,3),2,6,1,F(4)),(F(1,2),3,6,1,F(1))}
assert found==expected
print("original profiles",len(allrows),"two exponents after first filters",len(found))
for row in sorted(found): print(*row)

# Same leading coefficient on three sixth roots.
W=1+F(3,2)
assert (F(1,6)-W)*3==-7
T,c,u,h,k=symbols("T c u h k")
b=c*T**3+u+h*T**(-3)+k*T**(-6)
Y=expand(T**6*c**2-(b-u)**2+2*h*c)
assert max(x.as_powers_dict().get(T,0) for x in Y.as_ordered_terms())<=-3
for d,m,q in [(4,3,2),(6,1,3),(6,1,2)]:
    assert d%q==0 and gcd(q,m)==1 and gcd(q,7)==1
    H=d//q
    S=symbols("S")
    x=S**m+(1+2*S**q+S**(2*q))/S**d
    assert expand((S**d*x-1-2*S**q-S**(2*q))**q-(S**q)**7)==0
print("star cancellation at order -7 and three cyclic substitutions checked")

# Recover the cleared difference quotient without division of rational functions.
t=symbols("t")
for q in range(1,10):
    U=sum(t**j for j in range(q))
    V=U+t**q
    assert pgcd(t*U,V)==1 and Poly(V,t).degree()==q
    for d in range(1,10):
        D=t**d*U**(d+1)
        A=sum((-1)**j*(j+1)*t**(d-j)*U**(d-j)*V**(j-1)*
              sum(t**k for k in range(j)) for j in range(1,d+1))
        # 1-t^(-j) contributes a minus and S^(-j-1) gives (-1)^(j+1).
        P=D+V**2*A
        assert P.subs(t,0)==(-1)**d*(d+1)
        assert pgcd(D,V)==1
print("81 cleared quotients: value at zero, degree and coprimality checked")
