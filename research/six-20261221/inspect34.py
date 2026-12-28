"""Check all f coefficients of G847 by direct univariate differentiation.
The samples check implementation only. Rank is a separate computation.
"""
from math import prod
from random import Random
from flint import nmod_poly
from triple34 import assemble, reductions


def ev(a,x,p):
    return sum(c*prod(pow(u,i,p) for u,i in zip(x,m)) for m,c in a.items())%p


def test(r,p,t,rng):
    w,e,G,z=assemble(r,t,p)
    T=nmod_poly([0,1],p)
    for k in range(12):
        x=[rng.randrange(p) for _ in w] if k else [0]*len(w)
        def get(i,h):
            return nmod_poly([ev(z.get((i,j),{}),x,p) for j in range(h*r+1,-1,-1)],p)
        U=[get(3-i,3-i) for i in range(4)]
        V=[get(8-i,4-i) for i in range(5)]
        assert U[-1]==T and V[-1]==T
        assert U[2][0]==V[3][0] and U[1][0]==V[2][0]
        assert U[2][1]==V[3][1]==U[0][0]==V[0][0]==0
        # Evaluate the Jacobian as a polynomial of f using 7 distinct values.
        def value(L,a):return sum(a**i*P for i,P in enumerate(L))
        def deriv(L,a):return sum(i*a**(i-1)*P for i,P in enumerate(L) if i)
        J=[]
        for f in range(7):
            J.append(value(U,f).derivative()*deriv(V,f)-deriv(U,f)*value(V,f).derivative())
        residual=[]
        for h in range(1,7):
            j0=6-h
            P=sum(J[i]*q for i,q in enumerate(interpolate(p,j0)))
            assert int(P[0])==ev(G[h-1],x,p) and P.degree()<=r*h
            for d in range(1,r*h+1):
                if P[d]:residual.append((r*h+1-d,int(P[d])))
        assert sorted(residual)==sorted((j,a) for j,v in e if (a:=ev(v,x,p)))
        assert sum(J[i]*q for i,q in enumerate(interpolate(p,6)))==T


def interpolate(p,k):
    Z=nmod_poly([0,1],p)
    for i in range(7):
        P=prod(Z-j for j in range(7) if i!=j)
        yield int(P[k])*pow(int(P(i)),-1,p)%p


if __name__=='__main__':
    assert __debug__
    rng=Random(847)
    for r in range(1,8):
        for d,p,b,c,t in reductions(r):
            test(r,p,t,rng)
            print("r",r,"degree",d,"p",p,"twelve Jacobians checked",flush=True)
