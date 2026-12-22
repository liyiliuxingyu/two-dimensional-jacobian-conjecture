"""Check both moment formulas on a sample in the intersection ring.
Exponents are allowed to be negative during a coordinate substitution.
No floating point or numerical contour integration is used.
"""
from fractions import Fraction as Fr
from math import comb, factorial as fac, prod
from random import Random

def add(p,q):
    a = p.copy()
    for t,v in q.items():
        a[t] = a.get(t,0)+v
        if not a[t]: del a[t]
    return a


def mul(p,q):
    a = {}
    for (i,j),u in p.items():
        for (l,m),v in q.items():
            t = i+l,j+m
            a[t] = a.get(t,0)+u*v
    return {t:v for t,v in a.items() if v}


def power(p,n):
    assert n>=0
    a = {(0,0):1}
    for _ in range(n): a=mul(a,p)
    return a


def substitute(p,x,y):
    a = {}
    for (i,j),v in p.items():
        a=add(a,mul({(0,0):v},mul(power(x,i),power(y,j))))
    return a


def first(p,g,k):
    # G871b in (X,w)
    powers = {j:power(g,j+k-1) for _,j in set((0,j) for i,j in p)}
    return sum((Fr(v*(-1)**(j+k-1),j+k-1) *
                powers[j].get((k*(j+k-1)-i-1,0),0)
                for (i,j),v in p.items()),Fr(0))


def second(p,D,k):
    # G871b in (T,f)
    powers={i:power(D,i+k-1) for i in {i for i,j in p}}
    return sum((Fr(v*(-1)**i*fac(i)*fac(k-2),fac(i+k-1)) *
                powers[i].get((0,k+(k+1)*i-j),0)
                for (i,j),v in p.items()),Fr(0))


def tests(k,s,rng):
    m=k+1-s
    gs={i:rng.choice([-3,-1,1,2]) for i in range(m,k+2)}
    a=gs[m]
    g={(i,0):v for i,v in gs.items()}
    D={(0,k+1-i):-v for i,v in gs.items()}
    # paired elements in the two charts
    T=add({(k,1):1},g)
    W={(0,1):1,(1,0):gs[k+1],(0,0):gs[k]}
    R=mul({(-m,0):1},T)
    Wp=add({(1,k):1},{(0,k-i):-v for i,v in gs.items() if i<k})
    Rp={(1,m):1}
    assert substitute(Wp,T,{(-1,0):1})==W
    assert substitute(Rp,T,{(-1,0):1})==R

    H={}
    Hp={}
    for i in range(4):
        for j in range(3):
            c=rng.choice([-2,-1,1,3])
            h=rng.randint(0,m*j)
            H=add(H,mul({(h,0):c},mul(power(W,i),power(R,j))))
            Hp=add(Hp,mul({(0,m*j-h):c},mul(power(Wp,i),{(j,0):1})))
    assert substitute(Hp,T,{(-1,0):1})==H
    value=first(H,g,k)
    assert value==second(Hp,D,k)
    e=(s-1)*(k-1)-1
    low=min(i-(s-1)*j for i,j in H)
    h0={j:v for (i,j),v in H.items() if i-(s-1)*j==low}
    i0=min(h0)
    delta=max(h0)-i0
    j=max(0,(low-e+s-2)//(s-1))
    t=e-low+(s-1)*j
    ell=i0+j+k-2
    found=[]
    n0=(t+m-1)//m
    for N in range(n0,n0+delta+1):
        assert 0<=t<=m*N
        gN=mul({(t,0):1},mul(power(W,j),power(R,N)))
        actual=first(mul(H,gN),g,k)
        factor=Fr((-a)**(ell+1)*a**N*fac(ell)*fac(N),fac(N+ell+1))
        normalized=sum(v*(-a)**(r-i0)*prod(Fr(ell+i,N+ell+1+i)
                      for i in range(1,r-i0+1)) for r,v in h0.items())
        assert actual==factor*normalized
        if actual:found.append(N)
    assert found
    return int(bool(value)),delta+1


def binomial_tests():
    roots = 0
    for n in range(2,81):
        coeff=[]
        for j in range(n):
            b=comb(n,j)*comb(n,j+1)
            c=comb(n-1,j)**2-(comb(n-1,j-1)*comb(n-1,j+1) if j else 0)
            assert b==n*c
            coeff.append(c)
        assert coeff[0]==coeff[-1]==1
        for i in range(1,n):
            x=Fr(-(n-i+1),i+1)
            v=Fr(0)
            for c in reversed(coeff): v=v*x+c
            assert (v==0)==(n==2*i)
            roots+=int(v==0)
    return roots


if __name__=="__main__":
    rng=Random(871874)
    for k in range(3,10):
        rows=[tests(k,s,rng) for s in range(2,k+1) for _ in range(3)]
        print("k",k,"two-chart tests",len(rows),"nonzero",sum(i for i,j in rows),
              "normalized tests",sum(j for i,j in rows))
    print("G877 n=2..80, balanced roots",binomial_tests())
    print("OK")
