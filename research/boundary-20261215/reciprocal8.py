"""Independent reciprocal-series construction of the reduced equations.
All polynomial operations here use SymPy polynomial rings, no packed exponents.
"""
from sympy.polys.rings import ring
from sympy import GF, isprime
from residual8 import equations


def direct(l,s):
    N=2*l
    p=2*N-3
    assert isprime(p)
    R,*z=ring(",".join(["b"+str(i) for i in range(s,1,-1)]+["h","e"]),GF(p))
    h,e=z[-2:]
    b=[R.zero]*(N+1)
    b[l]=-h
    for i in range(2,s+1):
        b[l-i]=z[s-i]

    def coeff(x,y,d):
        return sum((x[i]*y[d-i] for i in range(max(0,d-len(y)+1),min(d+1,len(x)))),R.zero)
    square=[coeff(b,b,i) for i in range(N+1)]
    G=square[:]
    for i in range(l+1):
        G[l+i]+=h*b[i]
    G[N-1]-=2*pow(3,-1,p)*e
    L=[coeff(square,square,i) for i in range(2*N+1)]
    for i in range(3*l+1):
        L[i+l]+=2*h*coeff(square,b,i)
    for i in range(N+1):
        L[N-1+i]-=4*e*square[i]
    V=[R.one]+[R.zero]*N
    for i in range(1,N+1):
        V[i]=(6*coeff(G,V,i)-3*L[i]-i*coeff(V,V,i))*pow(2*i,-1,p)
    c=-h*V[N-2]*pow(12,-1,p)
    lam=e*V[N-2]*pow(12,-1,p)
    for i in range(l+1):
        L[3*l-2+i]+=8*c*b[i]
    L[2*N-3]-=16*lam
    def rhs(i):
        return 2*G[i]-2*i*pow(3,-1,p)*V[i]
    E={N-1:rhs(N-1),N:rhs(N)-h*h}
    V[N-1],V[N]=-4*e,-h*h
    H=[rhs(i) for i in range(N+1)]
    assert H[N-1]==0 and H[N]==h*h
    for t in range(N+1,2*N+1):
        g=L[t]-coeff(V,H,t)
        if t<=2*N-4:
            E[t]=g
        else:
            assert not g
    # Compare only after the entire independent reconstruction.
    _,weights,test=equations(l,s)
    assert E.keys()==test.keys()
    for i,f in E.items():
        actual={sum(a*128**r for r,a in enumerate(key)):int(v) for key,v in f.items()}
        assert actual==test[i]
    print("reciprocal match: l",l,"s",s,"p",p,"terms",sum(map(len,E.values())))


if __name__=="__main__":
    for l in [4,5,8,10]:
        for s in range(2,l):
            direct(l,s)
