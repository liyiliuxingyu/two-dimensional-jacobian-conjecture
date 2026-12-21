"""G495. Independent sparse constant-matrix checks on x+x^a y^b."""
from fractions import Fraction as Q


def add(f,multiple,g):
    for t,c in g.items():
        a=f.get(t,0)+multiple*c
        if a:
            f[t]=a
        elif t in f:
            del f[t]


def reduce_column(w,pivots):
    w=dict(w)
    out={}
    while w and max(w) in pivots:
        i=max(w)
        col,back=pivots[i]
        a=w[i]
        add(w,-a,col)
        add(out,a,back)
    return w,out


def system(a,b,s):
    # f -> Df, w' -> (U-s)w', in separate blocks.
    c=a-b
    rows={}
    n=0
    for block in (0,1):
        for h in range(b+1-block):
            for i in range(c+h):
                if block==0 and i+h==0:
                    continue
                tag=(block,i,h)
                if block==0:
                    col={}
                    if h:
                        col[i,h-1]=h
                    if a*h!=b*i:
                        col[a+i-1,b+h-1]=a*h-b*i
                else:
                    col={(a+i,b+h):1,(i+1,h):1,(i,h):-s}
                col,bk=reduce_column(col,rows)
                assert col
                diag=col[max(col)]
                inv=Q(1)/diag
                mapping={tag:1}
                add(mapping,-1,bk)
                rows[max(col)]=({t:d*inv for t,d in col.items()},
                                {t:d*inv for t,d in mapping.items()})
                n+=1
    assert n==(b+1)*(2*a-b)//2-1+b*(2*a-b-1)//2
    return rows


def advance(w,rows):
    rest,solution=reduce_column(w,rows)
    if rest:
        return None,None
    return tuple({(i,h):d for (t,i,h),d in solution.items() if t==block}
                 for block in (0,1))


def trial(A,B,q,k,r,s):
    a,b=q*A,q*B
    assert k+1<(q-r)*(A-B)
    rows=system(a,b,s)
    # General right hand side of G516. Use only the vector, not the solution.
    d=q*k+r
    v=Q(1)
    for l in range(k):
        v*=Q(d-q*l,q*(l+1))
    w={(k+r*A,r*B-1):r*B*v}
    for j in range(k+1):
        f,w=advance(w,rows)
        assert f and w is not None
        if j==k:
            assert f=={(r*A,r*B):1} and not w
        else:
            assert w
    f,w=advance({(0,0):1},rows)
    assert f is None and w is None
    print((a,b,s),"rank",len(rows),"nonconstant length",k+1,"one stops immediately")


if __name__=="__main__":
    for s in (1,2,-1):
        for A,B,q,k,r in ((4,1,2,1,1),(6,1,2,3,1),(8,2,2,4,1),
                           (6,3,3,3,1),(5,2,4,1,3)):
            trial(A,B,q,k,r,s)
