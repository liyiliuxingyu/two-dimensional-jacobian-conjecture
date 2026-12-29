"""Exact terminal models. These check the leading system, not a Keller pair."""
from math import gcd
from sympy import Rational as Q, Poly, binomial, diff, expand, symbols, factor
w,z=symbols("w z")
p,q,m,alpha,beta,h=7,2,1,4,1,2
A=sum(binomial(Q(p,2),j)*z**(3-j) for j in range(4))
C=z+1
H=w*A.subs(z,w*w)
K=C.subs(z,w*w)
jac=expand(p*H*diff(K,w)-q*diff(H,w)*K)
assert jac==Q(-35,8)
assert q*alpha-p*beta==1 and gcd(p*m-1,q)==h
residual=Poly(z*A*A-C**p,z)
assert residual.degree()==3 and residual.is_sqf
assert Poly(A,z).is_sqf and Poly(A*z,z).gcd(Poly(C,z)).degree()==0
print("leading Jacobian",jac,"residual",factor(residual.as_expr()))
for g,L in [(1,3),(2,3),(1,4),(2,1)]:
    assert gcd(g,(p+q)*L)==1
    k=1
    d=-Q(k*g,L)/jac
    assert expand(p*d*H*diff(K,w)-q*d*diff(H,w)*K)==-Q(k*g,L)
    Bnum=d**2*z*A**2
    Bden=C**(h*alpha)
    assert expand((d*H)**(h*beta)*Bden.subs(z,w*w)
                  -K**(h*alpha)*Bnum.subs(z,w*w))==0
    assert Poly(Bden,z).degree()-Poly(Bnum,z).degree()==m
    n,u,e=p*q*m//h,((p+q)*m-1)//h,h*L//g
    assert (n,u,n-u)==(7,4,3) and n*e==p*q*m*L//g
    # length of label cycle, complete return in Z/e
    zero=[(1,beta)]+[(q,h*beta)]*3
    pole=[(p,-h*alpha)]
    third=[(u,m)]+[(1,0)]*3
    assert sum(v for r,v in zero+pole+third)==0
    def induced(cycles):
        out=[]
        for r,v in cycles:
            mult=gcd(e,v)
            out.extend([r*e//mult]*mult)
        assert sum(out)==n*e
        return sorted(out)
    assert induced(third).count(1)==3*e
    assert e//gcd(h,e)==L
    print("g L e",g,L,e,"base order",L,"cycle types",*[induced(c) for c in (zero,pole,third)])
