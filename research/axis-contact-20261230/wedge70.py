"""Compare Dixon's expansion with the six-variable determinant, then check rank by rows."""
from itertools import combinations, permutations
from pathlib import Path
import sys
from flint import fmpz_mpoly_ctx

path=Path(__file__).resolve().parent.parent if __file__!="<stdin>" else Path("research")
sys.path.insert(0,str(path/"mixed-cubic-20261230"))
from six69 import Ps
from dixon69 import Q,rows,cols

C=fmpz_mpoly_ctx.get(["x","y","X","Y","h","w"])
x,y,X,Y,h,w=C.gens()


def lift(p,a,b):
    d={}
    for (i,j,k,l),c in p.to_dict().items():
        z=[0,0,0,0,k,l]
        z[a],z[b]=i,j
        d[tuple(z)]=c
    return C.from_dict(d)


def det(m):
    n=len(m)
    def term(p):
        s=1
        for i in range(n):
            s*=m[i][p[i]]
            for j in range(i):
                if p[j]>p[i]:
                    s=-s
        return s
    return sum(term(p) for p in permutations(range(n)))


def direct():
    top=det([[lift(f,a,b) for f in Ps] for a,b in [(0,1),(2,1),(2,3)]])
    check={}
    for (i,j),vec in zip(rows,Q):
        for (r,s),p in zip(cols,vec):
            if p:
                for (u,v,k,l),c in p.to_dict().items():
                    assert u==v==0
                    check[i,j,r,s,k,l]=c
    B=C.from_dict(check)
    assert top==(x-X)*(Y-y)*B
    print("Six-variable identity",len(B.coeffs()),"terms after division")


def high():
    # A different pivot block, selected from the bottom of the matrix.
    inds=[cols.index(ij) for ij in [(5,0),(5,1),(6,2),(6,3),(7,4)]]
    mat=[[row[i] for i in inds] for row in Q]
    pivot=[]
    for i in range(len(mat)-1,-1,-1):
        a=pivot+[i]
        for c in combinations(range(5),len(a)):
            if det([[mat[r][s] for s in c] for r in a]):
                pivot=a
                break
        if len(pivot)==3:
            break
    assert len(pivot)==3
    print("Independent row indices (zero based)",pivot)
    tests=0
    for i in range(30):
        if i in pivot:
            continue
        for c in combinations(range(5),4):
            d=det([[mat[r][s] for s in c] for r in pivot+[i]])
            assert not d
            tests+=1
    print("Four-row minors with this pivot",tests,"identically zero")


if __name__=="__main__":
    direct()
    high()
