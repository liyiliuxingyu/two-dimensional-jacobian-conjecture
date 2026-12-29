"""Exact local lengths of quartic moment ideals via truncated Taylor quotients.
Rows have the lowest total degree first. Stop at equality of consecutive
lengths. Then Nakayama's lemma on the corresponding power of the maximal
ideal proves that this is the full local length.
"""
from fractions import Fraction as Q
from math import comb
from sympy import symbols, Poly, QQ, Rational, expand

a,b,c=symbols("a b c")


def quartic(l):
    # [v^(-i-1)](v^4+a v^2+b v+c)^(l/4), i=0,1,2
    data=[1,0]
    for d in range(2,l+4):
        data.append(expand(sum(Rational((4+l)*j-4*d,4*d)*x*data[d-j]
                               for j,x in enumerate((a,b,c),2) if j<=d)))
    return data[-3:]


def sparse(f):
    return {(sum(e),)+e: Q(int(x.p),int(x.q)) for e,x in Poly(f,a,b,c,domain=QQ).terms()}


def plus(u,v):
    return tuple(i+j for i,j in zip(u,v))


def local_length(fs,k):
    # Dimension of Q[a,b,c]/(fs,(a,b,c)^(k+1)).
    pivots={}
    for f in fs:
        low=min(f)[0]
        for r in range(k-low+1):
            for i in range(r+1):
                for j in range(r-i+1):
                    add=(r,i,j,r-i-j)
                    row={plus(e,add):v for e,v in f.items() if e[0]+r<=k}
                    while row:
                        p=min(row)
                        val=row[p]
                        if p not in pivots:
                            pivots[p]={u:y/val for u,y in row.items()}
                            break
                        for u,y in pivots[p].items():
                            z=row.get(u,0)-val*y
                            if z:
                                row[u]=z
                            else:
                                row.pop(u,None)
    return comb(k+3,3)-len(pivots)


def check(d,f,extra=()):
    m=4*d-2
    exps=[m,f,*extra]
    fs=[sparse(sum((i+1)*F for i,F in enumerate(col))) for col in zip(*(quartic(l) for l in exps))]
    one=(4*d+1)*d*(d-1)//6
    two=(f+3)*d*d//2
    assert m<f and f%2==1
    # The trial formula only sets the upper limit for the computation.
    k=3
    while k<=one+two+5:
        length=local_length(fs,k)
        prev=local_length(fs,k-1)
        if length==prev:
            assert length==one+two
            print("exponents",exps,"through degree",k,"one two length",one,two,length,flush=True)
            return
        k+=2
    raise AssertionError(exps)


for d,f in [(1,3),(1,5),(2,7),(2,9),(2,11)]:
    check(d,f)
