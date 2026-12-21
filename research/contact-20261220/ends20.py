"""Symbolic branch totals, divisor balances and exact root-of-unity tests."""
from math import comb
import sympy as sy

if not __debug__:
    raise RuntimeError("Enable assertions")


def balances():
    d,i,j,r=sy.symbols("d i j r")
    n=i+j-1
    N=d*(n+1)+2
    m=N-d
    a,b=m*i,m*j-1
    p,q=a*r+i,b*r+j
    M=a*q
    e=n+1
    K=N*n+1
    D=(p-1)*(q-1)
    ov=N*D-1
    sb=N*ov-N+2
    for tag,sigma,u,A,V,H in (("B",N,n*(N-1),ov,N*i*q-e,sb),
                                ("E",1,n,D,i*q,ov)):
        v=M-K
        z=N if tag=="E" else 1
        assert not sy.expand(z*u+v-M+(1 if tag=="E" else e))
        assert not sy.expand(A+u-sigma*r*v-V)
        assert not sy.expand(d*V+sigma*(N*r+1)*v-H)
        print("G325-326",tag,"all symbolic balances OK")


def cyclotomic(N,n):
    u=sy.symbols("u")
    J=sum((-1)**h*comb(n,h)*u**(N*h+1)/(N*h+1) for h in range(n+1))
    B=sy.Poly(J-J.subs(u,1),u).exquo(sy.Poly((u-1)**(n+1),u))
    E=sy.Poly(sy.cancel(J/u),u)
    assert B.degree()==n*(N-1) and E.degree()==N*n
    assert B.sqf_part().degree()==B.degree() and E.sqf_part().degree()==E.degree()
    assert B.eval(1) and B.eval(0) and E.eval(0)
    for l in range(1,N+1):
        assert B.gcd(sy.Poly(u**l-1,u)).degree()==0
    print("G327",N,n,"near degrees",B.degree(),E.degree(),"all gcds one, l=1..",N)


if __name__=='__main__':
    balances()
    for N,n in ((4,1),(5,2),(6,1),(6,3)):
        cyclotomic(N,n)
    for N,a,b in ((4,3,2),(5,7,4),(5,8,3),(6,4,3),
                  (6,14,5),(6,10,9),(6,15,4)):
        bound=min(a,b,max(a,b)//2)
        assert bound<=N
        print("G327",N,a,b,"lambda <=",bound)
