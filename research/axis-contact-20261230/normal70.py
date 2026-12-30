"""Two exact normal forms for the terminal polynomial bracket, plus residue tests."""
from fractions import Fraction as F
from math import comb
from random import Random
from sympy import symbols, diff, Poly

w,q=symbols("w q")


def add(d,k,v):
    if v:d[k]=d.get(k,0)+v
    if k in d and not d[k]:del d[k]


def reduce(J,D,beta):
    # D=C'. Eliminate by degree in q; do not discard a zero-multiplier row.
    a=dict(J)
    u={}
    rest={}
    while a:
        i,n=max(a,key=lambda k:k[1])
        t=a.pop((i,n))
        if n==0 or n==2*i+1:
            add(rest,(i,n),t)
            continue
        v=t*F(1,n-1-2*i)
        add(u,(i,n-1),v)
        for k,h in D.items():
            add(a,(i+k,n-2),v*(n-1)*h)
        add(a,(i-1,n-1),-v*beta*i)
    return u,rest


def shift(J,beta):
    a={}
    for (i,j),v in J.items():
        for k in range(j+1):
            add(a,(i-j+k,k),v*comb(j,k)*F(beta,2)**(j-k))
    return a


def read(p):
    return {ij:F(int(x.p),int(x.q)) for ij,x in Poly(p,w,q).terms() if x}


def polynomial(d):
    return sum(v*w**i*q**j for (i,j),v in d.items())


def conditions(J,C,beta):
    H=shift(J,beta)
    even={k:v for k,v in H.items() if k[1]%2==0}
    D={j-1:j*t for j,t in C.items() if j}
    if beta:D[-2]=-F(beta**2,4)
    _,e=reduce(even,D,0)
    if beta:return not e
    residue={}
    powers=[{(0,0):1}]
    for (i,n),v in J.items():
        if n%2==0:continue
        r=n//2
        while len(powers)<=r:
            p={}
            for (j,m),u in powers[-1].items():
                for k,h in C.items():add(p,(j+k,m),h*u)
                add(p,(j,m+1),u)
            powers.append(p)
        for (j,m),c in powers[r].items():
            if j+i==r:add(residue,m,v*c)
    return not e and not residue


def trial():
    rng=Random(7107)
    tests=good=0
    for beta in [0,1,-2]:
        for n in [3,5,7]:
            C={j:rng.randint(-3,3) for j in range(3,n)}|{n:1}
            D={j-1:j*t for j,t in C.items() if j}
            V=w*q**2-beta*q-sum(t*w**j for j,t in C.items())
            def L(u):
                return read(diff(V,w)*diff(u,q)-diff(V,q)*diff(u,w))
            for i in range(8):
                U=sum(rng.randint(-3,3)*w**rng.randrange(5)*q**rng.randrange(8) for l in range(4))
                J=L(U)
                for delta in [{},{(0,0):1},{(i,2*i+1):1},{(i%3,8-i):1}]:
                    f=J.copy()
                    for k,v in delta.items():add(f,k,v)
                    u,rest=reduce(f,D,beta)
                    rem=f.copy()
                    for k,v in rest.items():add(rem,k,-v)
                    assert rem==L(polynomial(u))
                    assert all(i>=0 and j>=0 for i,j in u)
                    assert conditions(f,C,beta)==(not rest)
                    if not delta:assert not rest
                    for k in range(min(D)):
                        assert not J.get((k,2*k+1)) or beta
                    good+=int(not rest)
                    tests+=1
    print("Polynomial normal form and centered criterion",tests,"tests",good,"solvable")


if __name__=="__main__":
    trial()
