"""Divided determinant. Check seven kernel directions independently of the sign test."""
from collections import defaultdict
from itertools import product
from math import comb
from six69 import h,w,Ps


def dixon(ps):
    """Rows use (x,y); columns use a second pair (X,Y)."""
    terms=[]
    for p in ps:
        d={}
        for (i,j,k,l),c in p.to_dict().items():
            t=(i,j)
            d[t]=d.get(t,0)+c*h.n**k*w.n**l
        terms.append(d)
    out=defaultdict(int)
    for (i,j),(u,v),(r,t) in product(*terms):
        c=terms[0][i,j]*terms[1][u,v]*terms[2][r,t]
        for i1,j1,u1,v1,r1,t1 in [(i,j,u,v,r,t),(u,v,r,t,i,j),(r,t,i,j,u,v)]:
            # row1 diff x, row3 diff y, denominator (x-X)(Y-y)
            for s in range(i1):
                for a in range(t1):
                    out[(s,j1+v1+a),(i1-1-s+u1+r1,t1-1-a)]+=c
            for s in range(u1):
                for a in range(t1):
                    out[(s,j1+v1+a),(u1-1-s+i1+r1,t1-1-a)]-=c
    out={k:v for k,v in out.items() if v}
    rows=sorted({k[0] for k in out})
    cols=sorted({k[1] for k in out})
    return rows,cols,[[out.get((i,j),0) for j in cols] for i in rows]


rows,cols,Q=dixon(Ps)
assert len(rows)==len(cols)==30
assert cols==[(0,0)]+[(i,j) for i in range(1,6) for j in range(5)]+[(6,2),(6,3),(6,4),(7,4)]
M=[row[:23] for row in Q[:23]]
assert max(v.total_degree() for row in M for v in row if v)==13


def jet(i,j):
    """Images of X^i Y^j modulo s^2, t^4, D*s*t+L*t^3 with s=X-1,t=Y+1."""
    D=2*h.n+4*w.n+3
    L=2*h.n+3
    e=(-1)**j
    return [e,e*i,-e*j,e*comb(j,2),e*(i*j*L-comb(j,3)*D)]


def det3(a,b,c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1])
            -a[1]*(b[0]*c[2]-b[2]*c[0])
            +a[2]*(b[0]*c[1]-b[1]*c[0]))


def high():
    block=[21,22,26,27,29]
    assert [cols[i] for i in block]==[(5,0),(5,1),(6,2),(6,3),(7,4)]
    vs=[[r[i] for r in Q] for i in block]
    base=[v[2:5] for v in vs]
    det=det3(*base[:3])
    assert det
    # Rank <= 3 over Q(h,w); the same upper bound specializes, even when det vanishes.
    for j in [3,4]:
        A=det3(base[j],base[1],base[2])
        B=det3(base[0],base[j],base[2])
        C=det3(base[0],base[1],base[j])
        for a,b,c,d in zip(*vs[:3],vs[j]):
            assert det*d==A*a+B*b+C*c
    print("Five high columns, a nonzero 3-by-3 polynomial minor of degree",det.total_degree())
    print("Two Cramer identities checked on every row")


def check():
    for v in zip(*(jet(*ij) for ij in cols)):
        assert all(not sum(a*b for a,b in zip(row,v)) for row in Q)
    # Include the five test monomials and the two separating polynomials.
    for i,j in [(0,0),(1,0),(1,1),(1,2),(1,3),(2,0),(1,4),(2,4),(3,4)]:
        assert (i,j) in cols
    print("Dixon support",len(rows),len(cols),"five jet identities checked")
    high()
    print("Top left minor",len(M),"entry degree at most 13")


if __name__=="__main__":
    check()
