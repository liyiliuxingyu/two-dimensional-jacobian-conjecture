"""Exact block elimination over small prime fields. Optional low-memory G315 check."""
import os
for key in ("MKL_NUM_THREADS","OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","BLIS_NUM_THREADS"):
    os.environ[key]="3"
import sys
import numpy as np
import fixed20 as base

if not __debug__:
    raise RuntimeError("Assertions required")

reference=base.rank_at


def pivots(P,p):
    # Find a row basis of this tall panel by accumulating independent rows.
    width=P.shape[1]
    available=np.flatnonzero(P.any(axis=1))
    if len(available)<width:
        return None
    ids=[]
    size=width+32
    for start in range(0,len(available),size):
        tested=ids+available[start:start+size].tolist()
        T=base.NM(P[tested].T.tolist(),p)
        R,rank=T.rref(inplace=True)
        ids=[]
        col=0
        for row in range(rank):
            while not R[row,col]:
                col+=1
            ids.append(tested[col])
            col+=1
        if rank==width:
            return ids
    return None


def reduced_product(A,B,p):
    # All entries are nonnegative integers < p. Ordinary binary64 dot
    # products (including FMA) compute *integers* exactly: every partial
    # sum is <= k*(p-1)^2 < 2**31. No approximate linear algebra.
    assert A.shape[1]==B.shape[0] and A.shape[1]*(p-1)**2<2**31
    assert A.dtype==B.dtype==np.float64
    return (A@B).astype(np.int32)


def full(A,p,width=640,trace=False):
    assert A.dtype==np.uint16 and base.prime(p) and 1<p<1200
    rows,cols=A.shape
    assert rows>=cols and cols and 0<width<=1024 and A.max()<p
    for k in range(0,cols,width):
        end=min(k+width,cols)
        step=end-k
        P=A[k:,k:end]
        sel=pivots(P,p)
        if sel is None:
            return False
        B=base.NM(P[sel].tolist(),p)
        inv=B.inv()
        assert inv*B==base.NM(np.eye(step,dtype=np.uint16).tolist(),p)
        if end==cols:
            return True
        top=A[np.array(sel)+k,end:]
        # Remove pivot rows, retaining each unselected row exactly once.
        tail=[i+k for i in sel if i>=step]
        src=sorted(set(range(k,end)).difference(i+k for i in sel))
        if tail:
            assert len(tail)==len(src)
            A[tail,k:]=A[src,k:]
        left=A[end:,k:end].astype(np.float64)
        right=np.array([[int(x) for x in row] for row in inv.tolist()],dtype=np.float64)
        for j in range(end,cols,8192):
            v=min(cols,j+8192)
            r=top[:,j-end:v-end].astype(np.float64)
            r=(reduced_product(right,r,p)%p).astype(np.float64)
            for i in range(end,rows,768):
                u=min(rows,i+768)
                V=A[i:u,j:v]
                C=reduced_product(left[i-end:u-end],r,p)
                np.subtract(V,C,out=C)
                np.remainder(C,p,out=C)
                V[:]=C
        if trace:
            print("panel",p,end,cols,file=sys.stderr,flush=True)
    raise AssertionError("empty matrix")


def rank_at(data,active,d,p):
    rows=sum(len(base.mons(active,d-j)) for j,f in data if j<=d)
    cols=len(base.mons(active,d))
    if rows<cols or not cols:
        return False
    if cols<=1000:
        return reference(data,active,d,p)
    pos={m:i for i,m in enumerate(base.mons(active,d))}
    A=np.zeros((rows,cols),dtype=np.uint16)
    # Add exponents by packed keys. No carries as all sums are <= d.
    def code(m):
        v=0
        for e in m:
            assert 0<=e<=d
            v=v*(d+1)+e
        return v
    lookup={code(m):i for m,i in pos.items()}
    assert len(lookup)==len(pos)
    row=0
    for j,ts in data:
        if j>d:
            continue
        keys=[code(m) for m,x in ts]
        vals=np.array([x for m,x in ts],dtype=np.uint16)
        assert len(set(keys))==len(keys) and vals.max()<p
        for n in base.mons(active,d-j):
            offset=code(n)
            A[row,[lookup[e+offset] for e in keys]]=vals
            row+=1
    assert row==rows
    if full(A,p,trace="--progress" in sys.argv):
        print(active,"weight",d,"matrix",rows,cols,"rank",cols,flush=True)
        return True
    return False


def check():
    rng=np.random.default_rng(34252)
    count=0
    for p in (2,7,1013,1021):
        for rows,cols in ((1,1),(41,37),(96,96),(382,169),(673,644)):
            for case in range(4):
                A=rng.integers(p,size=(rows,cols),dtype=np.uint16)
                if case==1:
                    A[:,cols//2]=0
                if case==2:
                    A[:rows-cols+1,:]=0
                if case==3:
                    A[:]=np.flipud(np.eye(rows,cols,dtype=np.uint16))
                expected=base.NM(A.tolist(),p).rank()==cols
                assert full(A.copy(),p,31)==expected
                assert full(A,p)==expected
                count+=1
    print("FLINT comparisons",count,"matrices at two widths",flush=True)


if __name__=="__main__":
    base.rank_at=rank_at
    if "--test" in sys.argv:
        check()
        base.run(6,6)
    else:
        base.run(8,8)
