"""Relative exponents, two torus charts and a nontrivial choice of the old base."""
from sympy import symbols, Matrix, expand, cancel, Poly
from math import gcd
from itertools import product


def check():
    a,f,c,k,D,L,i,j,v,t=symbols("a f c k D L i j v t")
    # Compare the second component of the leading exponent.
    assert expand((-L*j+k*(i-1))-(i*(-L+k-1-v)+i-1)
                  -(i*v-(j-i)*L-k+1))==0
    count=0
    for K,l,n,r in product(range(-12,13),range(-12,13),range(1,10),range(1,10)):
        if l==0 or (K*K-1)%l or n*l!=(K+1)*r:
            continue
        z=(K*K-1)//l
        M=Matrix([[-K,-l],[z,K]])
        assert M*M==Matrix.eye(2)
        assert Matrix([[n,r]])*M==-Matrix([[n,r]])
        for h,b in product(range(5),repeat=2):
            if h+b==0:
                continue
            u=-K*h-z*b
            v0=-l*h-K*b
            if K<=-2:
                assert min(u,v0)>0
            if K>=1:
                assert u<=0 and v0<0
                if u==0:
                    assert h==0 and z*b==0
            count+=1
    print("Norm exponents on both sides",count)
    s,t,y,w,g0,g1,g2=symbols("s t y w g0 g1 g2")
    for K in (0,1,2):
        j=3-K
        g=sum(d*a**i for i,d in enumerate((g0,g1,g2)[:j]))
        f=a**j*w+g
        T=a**K*f/c
        W=c*s**3*t-s**j*g.subs(a,1/s)
        assert cancel(W.subs({s:1/a,t:T})-w)==0
        assert cancel(T.subs({a:1/s,w:W})-t)==0
        assert cancel(Matrix([1/s,W]).jacobian([s,t]).det()+c*s)==0
        assert T.subs(a,0)==(g0/c if K==0 else 0)
        for h in range(1,10):
            x=a+w**h+2*w+1
            value=Poly(cancel(s*x.subs({a:1/s,w:W})),s,t)
            assert value.total_degree()==4*h+1
            lead=next(v for v in value.terms() if sum(v[0])==4*h+1)
            assert lead[0]==(3*h+1,h)
            assert value.coeff_monomial(1)==1
            assert sum(sum(term)==4*h+1 for term,coeff in value.terms())==1
        print("K",K,"j",j,"powers",9,"checked inverse, wedge, omitted line and top")
    forced=[]
    for d,j in product(range(2,21),range(1,41)):
        if gcd(j,d)==1 and (2*j)%d==0:
            assert d==2 and j%2==1
            for l in range(1,21):
                if (l*j)%d==0:
                    assert l%2==0
                    e=(l//2)*(j-2)
                    if e>=l:
                        assert j-2>2
                        forced.append((d,j,l))
    print("Square exponent inequalities",len(forced))


if __name__=="__main__":
    check()
