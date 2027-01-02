"""Compute the original minors over Z[t], without the two column operations."""
from functools import lru_cache
from itertools import permutations
from hashlib import sha256
from sympy.polys.rings import ring
from sympy import ZZ

S,x,z,t = ring("x,z,t",ZZ)
A,T = ring("T",ZZ)
perms = list(permutations(range(4)))
data = []

def det(columns,rows):
    assert len(set(rows)) == 4
    out = A.zero
    for p in perms:
        term = A.one
        for i,r in enumerate(rows):
            term *= columns[p[i]].get(r, A.zero)
        if sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2:
            out -= term
        else:
            out += term
    return out

def run(m,l,q,d):
    assert 3*l<2*m and 1<=q<=m-2 and d>0
    P=2*x**l-1
    Q=x**m+3*x**q+1
    U=Q.diff(x)+3*P.diff(x)*z
    R=(t+1)**d-2
    F=R-x
    px = P.terms()
    xrule = (-t-Q+x**m-2*P*z).terms()
    @lru_cache(None)
    def mon(i,j):
        if j>=2:
            rule,di,dj=px,i,j-2
        elif i>=m:
            rule,di,dj=xrule,i-m,j
        else:
            return {(i,j):A.one}
        out={}
        for (u,v,n),c in rule:
            for row,y in mon(di+u,dj+v).items():
                out[row]=out.get(row,A.zero)+c*T**n*y
        return out
    def normal(poly):
        out={}
        for (i,j,n),c in poly.terms():
            for row,y in mon(i,j).items():
                out[row]=out.get(row,A.zero)+c*T**n*y
        return {row:y for row,y in out.items() if y}
    assert not normal(t+Q+2*P*z) and not normal(z**2-P)
    for add in range(m):
        for flag in (0,1):
            # actual regular multiplier Z=(R-x)*x^add*z^flag
            Z=F*x**add*z**flag
            K=x**add*z**flag*(R.diff(t)*U+1)**2
            cols=[normal(c) for c in (Z*U**2,x*Z*U**2,Z*U,K)]
            a=m*d+add
            if 2*q>3*l:
                expo=a+m-1+q
                wc=3*(q-m)
                third=flag
            else:
                expo=a+m-1+l+flag*l
                wc=2**(flag+1)*(3*l-2*m)
                third=1-flag
            powers=[a+2*m-2, a+2*m-1, expo, a]
            rows=[(e%m,third if i==2 else flag) for i,e in enumerate(powers)]
            total=sum(e//m for e in powers)
            # Z has leading scalar (-1)^d in each of the four columns
            deg=total-1-d
            lc=(-1)**total*m**4*wc*(1-m*d)**2
            D=det(cols,rows)
            assert D.degree()==deg and D.LC==lc,(m,l,q,d,add,flag,D,lc)
            data.append((m,l,q,d,add,flag,deg,int(lc),str(D)))
    print(m,l,q,d,2*m,"minors matched")

for args in [(3,1,1,1),(4,2,2,4),(5,3,2,2),(5,2,3,5),(6,1,4,7),
             (7,3,5,6),(8,4,6,3),(9,5,7,4),(11,7,9,7)]:
    run(*args)
print("Total",len(data))
print("SHA-256",sha256(repr(data).encode()).hexdigest())
