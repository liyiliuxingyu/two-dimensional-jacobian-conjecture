"""A67. Layered elimination over F_37. Native AVX512-VNNI kernels.
Compile fast8.c, then run python -B lift8.py <path to library> test/6/7/8/9.
The simulation and the row operations use only exact integers.
"""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
import sys
import ctypes as ct
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import hashlib
import numpy as np
from residual8 import weight, equations

if not __debug__:
    raise RuntimeError("Enable assertions")

threads = 16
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
neg = np.array([(-i)%37 for i in range(37)], dtype=byte)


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
        return gen.integers(0,37,(m,n),dtype=byte)
    for m,n,k in [(47,64,19),(31,64,1024),(2111,320,1024)]:
        a,b,d=mat(m,k),mat(k,n),mat(m,n)
        v=a.astype(np.int32)@b.astype(np.int32)
        out=d.copy()
        multiply(out,a,b)
        assert np.array_equal(out,(v+d)%37)
        a[:]=b[:]=36
        multiply(out,a,b,False)
        assert (out==k%37).all()
    for m,n,h in [(5,4,2),(66,150,151),(33,1055,87),(1200,1515,32)]:
        a=mat(m,n)
        a[:,1::4]=0
        a[1::3]=a[0]
        x=mat(n,h)
        y=(-a.astype(np.int32)@x.astype(np.int32))%37
        A=np.zeros((m,pad(n)+pad(n+h)),dtype=byte)
        A[:,:n]=a
        A[:,pad(n):pad(n)+h]=y
        ps,f,r=factor(A,n,h)
        assert not A[r:].any()
        Z=np.zeros((n,h+len(f)),dtype=byte)
        unpack(A,n,h,ps,f,Z)
        p=a.astype(np.int32) @ Z.astype(np.int32)
        p[:,:h]+=y
        assert not (p%37).any()
    print("F37 update, panel and free-coordinate tests passed.",flush=True)
    a,b=mat(10000,1024),mat(1024,16384)
    d=mat(len(a),b.shape[1])
    t=time.perf_counter()
    multiply(d,a,b)
    print("Gop/s",round(2*a.size*b.shape[1]/(time.perf_counter()-t)/1e9),flush=True)


def layers(s,D):
    p,weights,eq=equations(10,s)
    assert p==37 and D<128 and D%weights[0]==0
    # 'plain' monomials omit the first variable, so the codes fit in 64 bits.
    plain=[[0]]+[[] for i in range(D)]
    for i,t in enumerate(weights[1:]):
        for d in range(t,D+1):
            plain[d].extend(y+128**i for y in plain[d-t])
    for d,a in enumerate(plain):
        assert all(0<=i<2**64 and weight(i,weights[1:])==d for i in a)
        a.sort()
    counts=[1]+[0]*D
    for t in weights:
        for i in range(t,D+1):
            counts[i]+=counts[i-t]
    plain=[np.array(a,dtype=np.uint64) for a in plain]
    fdata=[]
    for t,f in eq.items():
        fdata.append((t,np.array([x//128 for x in f],dtype=np.uint64),
                      np.array(list(f.values()),dtype=byte)))
        assert len(f)*37**2<2**32
    step=weights[0]
    assert sum(len(plain[d]) for d in range(0,D+1,step))==counts[D]
    keys=np.concatenate(plain[::step])
    max_h={6:256,7:1024,8:5504,9:50048}[s]
    Z=np.zeros((len(keys),max_h),dtype=byte)
    length=np.zeros(len(keys),dtype=np.int32)
    height=old=0
    leftover=[]
    total_rows=0
    for d in range(0,D+1,step):
        n=len(plain[d])
        assert n+old==counts[d]
        row_count=sum(len(plain[d-t]) for t in eq if d>=t)
        total_rows+=row_count
        assert total_rows==sum(counts[d-t] for t in eq if d>=t)
        size=pad(n)+pad(height+min(n,3072))
        A=np.zeros((row_count,size),dtype=byte)
        order=keys[:n+old].argsort()
        sorted_keys=keys[order]
        assert (sorted_keys[1:]>sorted_keys[:-1]).all()
        locations=np.where(order<old,-1-order,order-old).astype(np.int32)
        tasks=[]
        offset=0
        for t,codes,vals in fdata:
            if d<t:
                continue
            multipliers=plain[d-t]
            for a in range(0,len(multipliers),48):
                chunk=multipliers[a:a+48]
                tasks.append((offset,chunk,codes,vals))
                offset+=len(chunk)
        assert offset==row_count

        def fill(task):
            off,mult,codes,vals=task
            idx=mult[:,None]+codes
            loc=sorted_keys.searchsorted(idx)
            assert np.array_equal(sorted_keys[loc],idx)
            ids=locations[loc]
            buf=np.empty(height+1,dtype=np.uint32)
            lib.expand(addr(A[off]),size,pad(n),addr(Z),max_h,addr(length),
                       addr(ids),addr(vals),len(mult),len(vals),addr(buf))

        list(pool.map(fill,tasks))
        ps,free,r=factor(A,n,height)
        assert height+len(free)<=max_h
        here=Z[old:old+n]
        unpack(A,n,height,ps,free,here)
        assert d or height==0 and here[0,0]==1
        # Any remaining rows have no fresh coordinates. They need only
        # be imposed once all layer coordinates have been introduced.
        R=A[r:,pad(n):pad(n)+height]
        if len(R):
            R=R[np.any(R,axis=1)]
            if len(R):
                leftover.append(R)
        height+=len(free)
        length[old:old+n]=height
        old+=n
        if d>=40 or d==D:
            print("layer",d,"new",n,"rank",r,"basis",height,"constraints",
                  sum(map(len,leftover)),flush=True)
        del A,R,here
    assert Z[0,0]==1 and not Z[0,1:].any()
    del Z
    constraints=sum(map(len,leftover))
    print("s",s,"D",D,"rows",total_rows,"columns",old,
          "constraints",constraints,"temporary basis",height,flush=True)
    C=np.zeros((constraints,pad(height)+2048),dtype=byte)
    a=0
    for i,R in enumerate(leftover):
        C[a:a+len(R),:R.shape[1]]=R
        a+=len(R)
        leftover[i]=None
    digest=hashlib.sha256()
    for a in range(0,len(C),512):
        digest.update(C[a:a+512,:height].tobytes())
    print("constraints sha256",digest.hexdigest(),flush=True)
    vanish,rank=factor(C,height,0,0)
    print("rank",rank,"nullity",height-rank,"power",D//step,
          "vanishes",vanish,flush=True)
    assert vanish


if __name__ == "__main__":
    for item in sys.argv[2:]:
        if item=="test":
            test()
        else:
            s=int(item)
            layers(s,{6:44,7:54,8:64,9:75}[s])
