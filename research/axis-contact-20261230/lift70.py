"""Exact image classes for X^2+Y^s and graph perturbations at three kinds of contact."""
from fractions import Fraction as Q
from math import comb
from functools import cache
from flint import fmpq_poly


@cache
def coefficient(s,i,j):
    if i%2:return Q(0)
    v=Q(1)
    while i:
        v*=Q(s*(i-1),s*(i-1)+2*(j+1))
        i-=2
    while j>=s-1:
        j-=s
        v*=Q(2*(j+1),2*(j+1)+s)
    return v


def obstruction(nu,m,d):
    # Class of Y^d times the leading power. Keep the coefficient even if the
    # class is zero, so special layers are not silently discarded.
    a=[Q(comb(m,i)*(-1)**i)*coefficient(2*nu,m-i,d+nu*i) for i in range(m+1)]
    from flint import fmpq
    return fmpq_poly([fmpq(x.numerator,x.denominator) for x in a])


def derivatives():
    checks=free=0
    for nu in range(2,11):
        for m in range(2,19):
            f=obstruction(nu,m,0)
            if m%2:f=f.right_shift(1)
            assert f.degree()==2*(m//2) and f[0]
            for d in range(1,6*nu+1):
                g=obstruction(nu,m,d)
                if (d+nu*(m%2)+1)%(2*nu)==0:
                    assert not g
                    free+=1
                else:
                    assert f.gcd(g.derivative()).degree()==0
                    checks+=1
    print("Derivative coprimality tests",checks,"free layers",free)


def multiply(f,g,s,bound):
    p={}
    for (i,j),a in f.items():
        for (k,l),b in g.items():
            if s*(i+k)+2*(j+l)<=bound:
                x=i+k,j+l
                p[x]=p.get(x,0)+a*b
    return {x:a for x,a in p.items() if a}


def classes(s,m,E,phi,bound):
    g={(1,0):Q(1),**{(0,j):-v for j,v in phi.items()}}
    f=E
    for i in range(m):f=multiply(f,g,s,bound)
    data={}
    for (i,j),v in f.items():
        w=s*i+2*j
        data[w]=data.get(w,0)+v*coefficient(s,i,j)
    return {w:v for w,v in data.items() if v}


def reconstruct(s,m,nu,c,n):
    E={(0,0):Q(3),(0,1):Q(2),(1,0):Q(-2),(2,1):Q(1)}
    low=2*nu<s
    if low:
        assert (nu*m+1)%s==0
        phi={nu:c}
        start=nu+1
    else:
        assert m%2 and 2*nu>s
        phi={}
        start=s//2+1
    counts=[0,0]
    for j in range(start,n+1):
        w=(m-1)*min(2*nu,s)+2*j
        old=classes(s,m,E,phi,w)
        assert set(old)<={w}
        b=old.get(w,Q(0))
        tmp=classes(s,m,E,dict(phi)|{j:Q(1)},w)
        v=tmp.get(w,Q(0))-b
        free=(j-nu)%s==0 if low else (j+1)%s==0
        assert bool(v)!=free
        phi[j]=Q(1) if free else -b/v
        counts[free]+=1
        assert not classes(s,m,E,phi,w)
    print("s,m",s,m,"determined/free",*counts,"first terms",
          [(j,str(t)) for j,t in phi.items() if t][:5])


def second():
    E={(0,0):Q(3),(0,1):Q(2),(1,0):Q(-2),(2,1):Q(1)}
    a=b=0
    for s in range(3,15):
        for m in range(1,20,2):
            for A in (-1,0,2):
                p=Q(-s-2*A,3)
                if s==3:
                    p-=Q((s+1)*(m-1)*A**3,3*s)
                assert not classes(s,m,E,{s-1:Q(A),s:p},(m+1)*s)
                a+=1
        for nu in range(1,(s+1)//2):
            for m in range(2,21):
                if (m*nu+1)%s:continue
                for c in (-2,1,3):
                    p=Q(-2*c,3*m)
                    if s==2*nu+1:
                        p-=Q(s*(m-1),4*c*(nu*(m-2)+1))
                    assert not classes(s,m,E,{nu:Q(c),nu+1:p},2*(nu*m+1))
                    b+=1
    print("Second coefficients, high",a,"low",b)


if __name__=="__main__":
    derivatives()
    second()
    reconstruct(5,2,2,Q(2),19)
    reconstruct(7,3,2,Q(-1),20)
    reconstruct(5,3,3,Q(0),20)
    reconstruct(6,5,4,Q(0),21)
