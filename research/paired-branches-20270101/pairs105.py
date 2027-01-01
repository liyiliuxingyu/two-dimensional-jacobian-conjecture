"""G7008--7027. Exact identities, repeated directions and finite profiles."""
from itertools import product
from math import gcd
import sympy as sp

if not __debug__:
    raise RuntimeError("Enable assertions")

E,S,w,s,Y,X=sp.symbols("E S w s Y X")
x=E*(2*E+7)/(S*(E+4)-1)
assert sp.cancel((2*E-S*x)*(E+4)-(E-x))==0
St=2*E-41+825/(E+20)
assert sp.cancel(x.subs(S,St)-(E+20)/E)==0
rows=[]
for div in sp.divisors(825):
    if div<27 or div%3:
        continue
    e=div-20
    q=e-41+825//div
    rows.append((e,e+q,q,4*q%e))
assert rows==[(13,10,-3,1),(55,80,25,45),(145,254,109,1),(805,1570,765,645)]
print("c=5 possible arithmetic rows",rows)
e,p,q=145,145,109
assert gcd(p,q)==1 and (4*q-1)%e==0
xx=x.subs({E:e,S:p+q})
assert p*xx==165 and e*(2*e-(p+q)*xx)==140
A,B,C,D,f,u,g=sp.symbols("A B C D f u g")
T=s**2+A*s+C
area=e*g*s*((u*(s+A)+f*B)*(2*s+A)-f*(B*s+D))
rem=sp.rem(area,T,s)
assert sp.expand(rem+e*g*((2*C*u+D*f)*s+C*(A*u+B*f)))==0
assert 3+5+145+20-1==172<2*e-1
print("Central weights 165, 125 and area remainder verified. Degree gap",289-172)
for j in range(1,8):
    assert sp.expand((T-C)*sum(T**r*C**(j-1-r) for r in range(j))-(T**j-C**j))==0

# X is the inverse base parameter. In normalized coordinates the h centers
# are (1+i X^sigma)^(1/e) and their rotations. Their product is explicit.
cases=diffs=0
for e,h in product(range(2,8),range(2,6)):
    for sigma in range(1,e):
        N=e*h
        r=N-(h-1)*sigma
        if 2*r<N:
            continue
        assert r>sigma and (h-1)*sigma<N
        for j in range(1,h):
            assert j*sigma < (j+1)*e
        c=list(range(1,h+1))
        for target in c:
            # normalized elementary factors Z^e-1-i X^sigma on a disk
            # Z^e=1+target X^sigma + X^r Y
            leading=sp.prod((target-i)+X**(r-sigma)*Y for i in c if i!=target)*Y
            assert leading.subs(X,0).coeff(Y)!=0
            assert r+(h-1)*sigma==N
        cases+=1
        for j in range(h):
            for a in [0,j,j+1,j+4]:
                # Exact constant after division by X^(j*sigma).
                t=sum(sp.Rational(i**j,sp.prod(i-m for m in c[:j+1] if m!=i))
                      for i in c[:j+1])
                assert t==1
                for k in range(j):
                    assert sum(sp.Rational(i**k,sp.prod(i-m for m in c[:j+1] if m!=i))
                               for i in c[:j+1])==0
                assert t*sp.binomial(a,j)==sp.diff(Y**a,Y,j).subs(Y,1)/sp.factorial(j)
                diffs+=1
print("Equal distance cluster profiles",cases,"divided differences",diffs)
mean=0
for p in range(2,9):
    eps=[2*i-p+1 for i in range(p)]
    for j in range(1,16):
        pol=sp.Poly(sum((1+a*X)**j for a in eps)-p,X)
        assert pol.nth(0)==pol.nth(1)==0
        if j>=2:
            assert pol.nth(2)>0
        mean+=1
print("First-order cancellation samples",mean)
print("Identities and model profiles only. No Keller pair constructed.")
