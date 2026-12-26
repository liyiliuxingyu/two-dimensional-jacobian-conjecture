"""Quartic local lengths, directly by truncated Q-linear algebra.
Weight gaps of length four certify stabilization for weights 2,3,4.
"""
from flint import fmpq as Q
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
    return {(2*e[0]+3*e[1]+4*e[2],)+e: Q(int(x.p),int(x.q)) for e,x in Poly(f,a,b,c,domain=QQ).terms()}


def plus(u,v):
    return tuple(i+j for i,j in zip(u,v))


def monomials(k):
    for i in range(k//2+1):
        for j in range((k-2*i)//3+1):
            for p in range((k-2*i-3*j)//4+1):
                yield (2*i+3*j+4*p,i,j,p)


def local_length(fs,k):
    # Rows are monomial multiples. Retain pivots of smallest WEIGHT first.
    pivots={}
    count=[0]*(k+1)
    mm=sorted(monomials(k))
    for m in mm:
        count[m[0]]+=1
    todo=sorted((min(f)[0]+m[0],m,i) for i,f in enumerate(fs) for m in mm if m[0]+min(f)[0]<=k)
    for _,add,i in todo:
        row={plus(e,add):v for e,v in fs[i].items() if e[0]+add[0]<=k}
        while row:
            p=min(row)
            val=row[p]
            if p not in pivots:
                pivots[p]={u:y/val for u,y in row.items()}
                count[p[0]]-=1
                break
            for u,y in pivots[p].items():
                z=row.get(u,0)-val*y
                if z:
                    row[u]=z
                else:
                    row.pop(u,None)
    assert min(count)>=0
    return count


def check(d,f,extra=()):
    m=4*d-2
    exps=[m,f,*extra]
    fs=[sparse(sum((i+1)*F for i,F in enumerate(col))) for col in zip(*(quartic(l) for l in exps))]
    one=(4*d+1)*d*(d-1)//6
    two=(f+3)*d*d//2
    assert m<f and f%2==1
    k=2*m+f+2
    count=local_length(fs,k)
    assert not any(count[-4:])
    assert sum(count)==one+two
    last=max(i for i,x in enumerate(count) if x)
    print("exponents",exps,"cutoff",k,"last",last,
          "one two length",one,two,sum(count),flush=True)


for d,f in [(1,3),(1,5),(2,7),(2,9),(2,11),(3,11),(3,13),(4,15)]:
    check(d,f)
check(2,13,(10,15))
