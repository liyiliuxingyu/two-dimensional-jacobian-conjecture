"""G496--497, G508. Finite exact Laurent calculations, including non-Keller data."""
from math import gcd
from fractions import Fraction as F
from collections import defaultdict
from sympy import Matrix


def power(small,exponent,imax,jmax):
    # Coefficients in a rectangle, with no missing low terms.
    out=defaultdict(F)
    term={(0,0):F(1)}
    scale=F(1)
    for level in range(imax+1):
        if not term or not scale:
            break
        nxt=defaultdict(F)
        for (i,j),z in term.items():
            out[i,j]+=z*scale
            for (u,v),d in small.items():
                assert u>0 and v>=0
                if i+u<=imax and j+v<=jmax:
                    nxt[i+u,j+v]+=d*z
        term=nxt
        scale*=(exponent-level)/(level+1)
    return out


def systems(a,b,small):
    g=gcd(a,b)
    A,B=a//g,b//g
    U={(a,b):F(1)}
    U.update({(a-i,b-j):F(z) for (i,j),z in small.items()})
    assert all(0<=j<=b and i<=a and j<i for i,j in small)
    mon=[(i,h) for h in range(b) for i in range(a-b+h)]
    col=[(j*A-1,j*B-1) for j in range(1,g)]
    rows=[]
    cases=0
    for t in list(range(-g+1,0))+list(range(1,g+2)):
        p=power(small,F(t,g),t*A+2*a,t*B+2*b)
        if t<0:
            row=[p.get((i+t*A+1,h+t*B+1),0) for i,h in mon]
            rows.insert(0,row)
        # D(x^u y^v) Z^t is a divergence, with no (-1,-1) coefficient.
        for u in range(a):
            for v in range(b+1):
                s=sum(z*(i*v-j*u)*p.get((i+u+t*A,j+v+t*B),0)
                      for (i,j),z in U.items())
                assert not s
                cases+=1
    indexes=[mon.index(w) for w in col]
    diag=Matrix([[row[i] for i in indexes] for row in rows])
    assert diag.is_upper and diag.det()==1
    # Derivative residues at the finite roots are encoded separately elsewhere.
    print("corner",a,b,"size",len(mon),"pivot rank",diag.rank(),"identities",cases)
    return cases


def recover():
    # U=T^q+y, V=T^p+(T+1)y with T=xy+1.
    # Compute the two sides of (508a) independently for a Laurent series in 1/x.
    from sympy.polys.rings import ring
    from sympy.polys.domains import QQ
    R,x,y=ring("x,y",QQ)
    def choose(c,i):
        z=QQ.one
        for h in range(i):
            z*= (c-h)/QQ(h+1)
        return z
    total=0
    for p,q in ((3,2),(5,2),(4,3),(5,3)):
        t=x*y+1
        U=t**q+y
        V=t**p+(t+1)*y
        for d in range(1,9):
            N=1
            while N*p<=d or (N*p-d)%q:
                N+=1
            M=(N*p-d)//q
            direct=sum(choose(QQ(d,q),j)*t**(d-q*j)*y**j for j in range(d//q+1))
            # Use t as a monic variable first. Then return to x after division.
            # t=xy+1, so negative powers of t cannot contribute to polynomial part in x.
            D=x**q+y
            E=x**p+(x+1)*y
            rhs=R.zero
            from math import comb
            cache={}
            for j in range(d//min(q,p-1)+1):
                for l in range(j+1):
                    if l not in cache:
                        cache[l]=(E**(N+l*q))//(D**(M+l*p))
                    rhs+=choose(QQ(-N,q),j)*comb(j,l)*(-1)**(j-l)*cache[l]
            assert direct==rhs.compose(x,t)
            total+=1
    print("binomial power projections",total)


if __name__=="__main__":
    n=0
    for a,b in ((6,2),(8,4),(9,3),(12,6),(15,5),(14,4)):
        n+=systems(a,b,{(1,0):2,(2,1):-3,(a-1,b):1,(a,b):-1})
    print("Divergence identities checked",n)
    recover()
