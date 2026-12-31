"""Reproduce the weighted search from G5904 over the rationals."""
from itertools import product
from flint import fmpq_mat
from parabolaint91 import rows, disc, ms

def weight(ex):
    assert ex[4]==0
    return sum(ex)+ex[3]

def exponents(d):
    for t in range(d+1):
        for m in product(range(t+1),repeat=4):
            if sum(m)+m[3]==t:
                yield m+(0,)

def solve(d):
    cols=[]
    data={}
    for i,f in enumerate(rows):
        top=max(map(weight,f.t))
        for m in exponents(d-top):
            for n,q in f.t.items():
                key=tuple(a+b for a,b in zip(m,n))
                data.setdefault(key,{})[len(cols)]=q
            cols.append((i,m))
    last=len(cols)
    for m,q in disc.t.items():
        data.setdefault(m,{})[last]=1669248*q
    mat=fmpq_mat(len(data),last+1)
    for i,row in enumerate(data.values()):
        for j,q in row.items():
            mat[i,j]=q
    rr,rank=mat.rref()
    piv=[]
    j=0
    for i in range(rank):
        while rr[i,j]==0:
            j+=1
        assert rr[i,j]==1
        piv.append(j)
        j+=1
    possible=last not in piv
    print("weight",d,"matrix",len(data),last+1,"rank",rank,"solution",possible)
    if not possible:
        return False
    assert (len(data),last+1,rank)==(408,327,284)
    found=[{} for f in rows]
    for i,j in enumerate(piv):
        if rr[i,last]!=0:
            r,m=cols[j]
            assert rr[i,last].denominator==1
            found[r][m]=int(rr[i,last])
    assert found==[f.t for f in ms]
    return True

for d in range(6,10):
    assert solve(d)==(d==9)
print("All five multiplier tables reconstructed.")
