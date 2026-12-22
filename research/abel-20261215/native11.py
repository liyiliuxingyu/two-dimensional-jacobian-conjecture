"""Block arithmetic for trace11.py, adapted from volume eight."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
import sys
import ctypes as ct
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import hashlib
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"boundary-20261215"))
from residual8 import weight, equations

if not __debug__:
    raise RuntimeError("Enable assertions")

threads = 10
pool = ThreadPoolExecutor(max_workers=threads)
lib = ct.CDLL(str(Path(sys.argv[1]).resolve()))
i32, ptr = ct.c_int, ct.c_void_p
lib.update.argtypes = [ptr, i32, ptr, i32, ptr, i32, i32, i32, i32]
lib.update.restype = None
lib.panel.argtypes = [ptr, i32, i32, i32, ptr, ptr, ptr, ptr, ptr]
lib.panel.restype = i32
lib.expand.argtypes = [ptr, i32, i32, ptr, i32, ptr, ptr, ptr, i32, i32, ptr]
lib.expand.restype = None
byte = np.uint8
neg = np.array([(-i)%41 for i in range(41)], dtype=byte)


def addr(x):
    assert x.strides[-1] == x.itemsize
    return x.ctypes.data


def pad(n, d=32):
    return (n+d-1)//d*d


def multiply(out, a, b, add=True):
    m,n = out.shape
    k = a.shape[1]
    assert b.shape == (k,n) and len(a) == m and k<=1024 and n%32==0
    assert out.dtype == a.dtype == b.dtype == byte
    if not m or not n or not k:
        if not add:
            out.fill(0)
        return
    if k%4:
        a = np.pad(a,((0,0),(0,4-k%4)))
        b = np.pad(b,((0,4-k%4),(0,0)))
        k += 4-k%4
    a=np.ascontiguousarray(a)
    packed = np.ascontiguousarray(b.reshape(k//4,4,n//32,32).transpose(2,0,3,1))
    # Each worker owns a disjoint set of rows.
    def process(i):
        length=min(step,m-i)
        lib.update(addr(out[i]),out.strides[0],addr(a[i]),a.strides[0],addr(packed),
                   length,n,k,int(add))
    step=pad((m+threads-1)//threads,10)
    list(pool.map(process,range(0,m,step)))


def factor(A, n, h, target=None):
    """A[:, :n] are fresh columns, A[:, pad(n):pad(n)+h] are old.
    Return row echelon data with identity diagonal blocks. The nonpivot
    rows become constraints on old coordinates. All omitted slots zero.
    """
    m,width=A.shape
    assert A.dtype==byte and width%32==0 and pad(n)+h <= width
    panels,free=[],[]
    base=0
    for start in range(0,n,1024):
        k=min(n-start,1024)
        if base==m:
            free.extend(range(start,n))
            break
        ri=np.empty(k,dtype=np.int32)
        ci=np.empty_like(ri)
        inv=np.zeros((k,k),dtype=byte)
        tmp=np.empty(2*k*k,dtype=byte)
        buf=np.empty(2*k,dtype=np.uint32)
        r=lib.panel(addr(A[base:,start:]),A.strides[0],m-base,k,
                    addr(ri),addr(ci),addr(inv),addr(tmp),addr(buf))
        local=ci[:r]
        assert len(set(local))==r
        take=ri[:r]+base
        pc=local+start
        fc=np.ones(k,dtype=bool)
        fc[local]=False
        free.extend((np.flatnonzero(fc)+start).tolist())
        if not r:
            continue
        panel=A[take,start:]
        normalized=np.empty_like(panel)
        multiply(normalized,inv[:r,:r],panel,False)
        assert np.array_equal(normalized[:,local],np.eye(r,dtype=byte))
        back=take[take>=base+r]
        displaced=np.setdiff1d(np.arange(base,base+r),take,assume_unique=True)
        A[back,start:]=A[displaced,start:]
        A[base:base+r,start:]=normalized
        lower=A[base+r:]
        left=neg[lower[:,pc]]
        multiply(lower[:,start:],left,normalized)
        assert not lower[:,start:start+k].any()
        panels.append((base,pc))
        base+=r
    assert base + len(free) == n
    if base<m:
        assert not A[base:,:pad(n)].any()
    size=pad(h+len(free))
    off=pad(n)
    if off+size>width:
        raise ArithmeticError(("Not enough columns",off,size,width))
    work=A[:base,off:off+size]
    if free and base:
        work[:,h:h+len(free)]=A[:base,free]
    for b,pc in reversed(panels):
        if not b:
            continue
        sol=work[b:b+len(pc)]
        multiply(work[:b],neg[A[:b,pc]],sol)
    if target is not None:
        for b,pc in panels:
            for i in np.flatnonzero(pc==target):
                return not work[b+i].any(),base
        return False,base
    return panels,free,base


def unpack(A,n,h,panels,free,Z):
    size = h+len(free)
    off=pad(n)
    for b,pc in panels:
        Z[pc,:size]=neg[A[b:b+len(pc),off:off+size]]
    if free:
        Z[free,h+np.arange(len(free))]=1


def test():
    import time
    gen=np.random.default_rng(8)
    def mat(m,n):
        return gen.integers(0,41,(m,n),dtype=byte)
    for m,n,k in [(47,64,19),(31,64,1024),(2111,320,1024)]:
        a,b,d=mat(m,k),mat(k,n),mat(m,n)
        v=a.astype(np.int32)@b.astype(np.int32)
        out=d.copy()
        multiply(out,a,b)
        assert np.array_equal(out,(v+d)%41)
        a[:]=b[:]=40
        multiply(out,a,b,False)
        assert (out==k%41).all()
    for m,n,h in [(5,4,2),(66,150,151),(33,1055,87),(1200,1515,32)]:
        a=mat(m,n)
        a[:,1::4]=0
        a[1::3]=a[0]
        x=mat(n,h)
        y=(-a.astype(np.int32)@x.astype(np.int32))%41
        A=np.zeros((m,pad(n)+pad(n+h)),dtype=byte)
        A[:,:n]=a
        A[:,pad(n):pad(n)+h]=y
        ps,f,r=factor(A,n,h)
        assert not A[r:].any()
        Z=np.zeros((n,h+len(f)),dtype=byte)
        unpack(A,n,h,ps,f,Z)
        p=a.astype(np.int32) @ Z.astype(np.int32)
        p[:,:h]+=y
        assert not (p%41).any()
    print("F41 update, panel and free-coordinate tests passed.",flush=True)

if __name__ == "__main__":
    test()
