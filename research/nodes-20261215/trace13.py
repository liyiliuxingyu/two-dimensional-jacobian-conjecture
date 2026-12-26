"""G183d, generate the high weight identity. This is optional for verification.
Requires numpy, AVX512F/BW/VNNI. Compile abel-20261215/mod41.c replacing every
41 by 107 (including function names). Pass the resulting library as argv[1].
Generator adapted from trace11.py, using the same block elimination.
"""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import hashlib
from odd13 import monomials, labels
import sympy as sp
from sympy.polys.rings import ring
from math import isqrt

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent / "abel-20261215"))
import native11
from native11 import lib,addr,pad,byte,multiply,unpack,pool,np

native11.neg=neg=np.array([(-i)%107 for i in range(107)],dtype=byte)
if not __debug__:
    raise RuntimeError("Enable assertions")


def equations(n,p,lam):
    assert n%2 and p>4*n and sp.isprime(p)
    assert isqrt(3*n)**2 != 3*n
    assert (16*(4*n-3)*lam**2 + 24*lam - 3) % p == 0
    assert (32*(4*n-3)*lam + 24) % p != 0
    R, eta, *v = ring(",".join(["e0"]+["e"+str(i) for i in range(3,n,2)]), sp.GF(p))
    E=[eta,R.zero,R.zero]
    for x in v:
        E.extend((x,R.zero))
    E.append(R.one)
    assert len(E)==n+1
    D=[R.zero]*(2*n+1)
    D[0]=-eta**2 / 4
    D[2*n]=R(lam)

    def product(a,b):
        out=[R.zero]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                out[i+j]+=x*y
        return out

    E2=product(E,E)
    E3=product(E2,E)
    E4=product(E2,E2)

    def at(a,i):
        return a[i] if 0<=i<len(a) else R.zero

    def residual(t):
        z=-3*E4[t]+6*eta*at(E3,t) -12*D[1]*at(E2,t-1)
        z-=8*eta*D[2]*at(E,t-2)
        if t==3:
            z-=16*D[1]*D[2]
        for i in range(max(0,t-2*n),min(t,2*n)+1):
            j=t-i
            z+=D[i]*(16*(t-3)*D[j]+24*(E2[j]-eta*at(E,j)))
        return z+16*D[1]*at(D,t-1)

    assert not residual(4*n)
    for i in range(2*n-1,0,-1):
        t=2*n+i
        y=(16*(4*n+2*i-6)*lam+24 if i>1 else 16*(4*n-3)*lam+12)%p
        a=residual(t)
        D[i]=R.one
        assert y and residual(t)-a==R(y)
        D[i]=-a*pow(y,-1,p)
        assert not residual(t)
    assert all(not residual(i) for i in range(4))
    w=tuple(range(len(v),0,-1))
    P=residual(2*n)
    b=int(P.coeff(eta**2))%p
    assert b
    T=-(P-b*eta**2)*pow(b,-1,p)
    assert all(m[0]==0 for m in T)
    print("n",n,"p",p,"lambda",lam,"eta**2 pivot",b,flush=True)
    out=[]
    for t in range(2*n-1,3,-1):
        P=residual(t)
        assert all(m[0] in (t%2,2+t%2) for m in P)
        lo,hi=({(0,)+m[1:]:a for m,a in P.items() if m[0]//2==j} for j in range(2))
        pol=R.from_dict(lo)+T*R.from_dict(hi)
        wt=(4*n-t-(t%2)*n)//2
        f={m[1:]: int(a)%p for m,a in pol.items() if a}
        assert all(sum(i*j for i,j in zip(m,w))==wt for m in f)
        out.append((wt,f))
    return w,out


def apply(vec, matrix):
    """Integer row times matrix, reduced mod 107, with explicit accumulation width."""
    assert len(vec) == len(matrix) < 1_000_000 and matrix.dtype == byte
    assert not len(vec) or 0 <= vec.min() <= vec.max() <= 106
    return np.einsum("i,ij->j", vec, matrix, dtype=np.int64) % 107


def dual(path, stage, target, constrained=None):
    """Match target on pivots, then transpose every recorded row operation."""
    m,n,count,rank = map(int, np.load(path / f"{stage}.npy"))
    assert len(target) == n
    rem = np.array(target, dtype=np.int64)
    y = np.zeros(m, dtype=np.int64)
    if constrained is not None:
        assert constrained.shape == (m-rank,)
        y[rank:] = constrained
    for j in range(count):
        with np.load(path / f"{stage}_{j}.npz") as data:
            start, b = int(data["start"]), int(data["base"])
            pc = data["pc"]
            coeff = y[b:b+len(pc)]
            coeff[:] = rem[pc]
            rem[start:] = (rem[start:] - apply(coeff, data["upper"])) % 107
            assert not rem[pc].any()
    if constrained is None:
        assert not rem.any()
    for j in reversed(range(count)):
        with np.load(path / f"{stage}_{j}.npz") as data:
            b = int(data["base"])
            take, back, displaced = data["take"], data["back"], data["displaced"]
            r = len(take)
            t = (y[b:b+r]+apply(y[b+r:], data["left"])) % 107
            z = apply(t, data["inv"])
            y[displaced] = y[back]
            y[take] = z
    return y


def factor(A, n, h, path, stage):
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
        np.savez(path / f"{stage}_{len(panels)}.npz",
                 start=start, base=base, pc=pc, upper=normalized[:,:n-start],
                 take=take, back=back, displaced=displaced,
                 left=left, inv=inv[:r,:r])
        multiply(lower[:,start:],left,normalized)
        assert not lower[:,start:start+k].any()
        panels.append((base,pc))
        base+=r
    np.save(path / f"{stage}.npy", [m,n,len(panels),base])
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
    return panels,free,base


def layers(path):
    D=46
    weights,eq=equations(23,107,92)
    plain=[[0]]+[[] for i in range(D)]
    for i,t in enumerate(weights[:-1]):
        for d in range(t,D+1):
            plain[d].extend(y+32**i for y in plain[d-t])
    for d,a in enumerate(plain):
        assert len(a)==len(monomials(weights[:-1],d))
        a.sort()
    counts=[len(monomials(weights,d)) for d in range(D+1)]
    plain=[np.array(a,dtype=np.uint64) for a in plain]
    fdata=[]
    for t,f in eq:
        fdata.append((t,np.array([labels(m) for m in f],dtype=np.uint64),
                      np.array(list(f.values()),dtype=byte)))
        assert len(f)*107**2<2**32 and f
    step=1
    keys=np.concatenate(plain)
    max_h=12000
    Z=np.zeros((len(keys),max_h),dtype=byte)
    length=np.zeros(len(keys),dtype=np.int32)
    height=old=0
    leftover=[]
    total_rows=0
    for d in range(0,D+1,step):
        n=len(plain[d])
        assert n+old==counts[d]
        row_count=sum(len(plain[d-t]) for t,_ in eq if d>=t)
        total_rows+=row_count
        assert total_rows==sum(counts[d-t] for t,_ in eq if d>=t)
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
        ps,free,r=factor(A,n,height,path,d)
        assert height+len(free)<=max_h
        here=Z[old:old+n]
        unpack(A,n,height,ps,free,here)
        assert d or height==0 and here[0,0]==1
        # Any remaining rows have no fresh coordinates. They need only
        # be imposed once all layer coordinates have been introduced.
        R=A[r:,pad(n):pad(n)+height]
        mask=np.any(R,axis=1)
        np.save(path / f"select{d}.npy",mask)
        if len(R):
            R=R[mask]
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
    print("D",D,"rows",total_rows,"columns",old,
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
    ps,free,rank=factor(C,height,0,path,"final")
    print("rank",rank,"nullity",height-rank,flush=True)
    del C
    return backward(path,D,keys,plain,fdata)


def backward(path,D,keys,plain,fdata):
    _,height,_,_ = map(int, np.load(path / "final.npy"))
    target = np.zeros(height,dtype=np.int64)
    target[0] = 1
    kept = dual(path,"final",target)
    print("constraint coefficients",len(kept),"nonzero",np.count_nonzero(kept),flush=True)
    step = 1
    old = len(keys)
    residual = np.zeros(old,dtype=np.int64)
    residual[0] = 1
    answer = []
    for d in reversed(range(0,D+1,step)):
        n = len(plain[d])
        old -= n
        mask = np.load(path / f"select{d}.npy")
        bottom = np.zeros(len(mask),dtype=np.int64)
        first = len(kept)-int(mask.sum())
        assert first >= 0
        bottom[mask] = kept[first:]
        kept = kept[:first]
        y = dual(path,d,residual[old:old+n],bottom)
        answer.append(y.astype(byte))
        order = keys[:n+old].argsort()
        index = keys[order]
        start = 0
        for t,codes,vals in fdata:
            if t>d:
                continue
            basis = plain[d-t]
            alpha = y[start:start+len(basis)]
            start += len(basis)
            # Each multiplier labels one original row, ordered by t then basis code.
            for j in range(0,len(basis),128):
                u = alpha[j:j+128]
                terms = basis[j:j+128,None]+codes
                ids = index.searchsorted(terms)
                assert np.array_equal(index[ids],terms)
                np.subtract.at(residual,order[ids],u[:,None]*vals)
        assert start == len(y)
        residual[:old+n] %= 107
        assert not residual[old:old+n].any(), d
        if d>=40 or d==0:
            print("reverse",d,"rows",len(y),"nonzero",np.count_nonzero(y),flush=True)
    assert not len(kept) and not old and not residual.any()
    vec=np.concatenate(answer[::-1])
    text = b"".join(vec[j:j+50].tobytes().hex().encode("ascii")+b"\n"
                  for j in range(0,len(vec),50))
    out = HERE / "odd23.rows"
    out.write_bytes(text)
    print(out.name,"rows",len(vec),"used",np.count_nonzero(vec),
          "sha256",hashlib.sha256(text).hexdigest(),flush=True)


if __name__=="__main__":
    with TemporaryDirectory() as name:
        layers(Path(name))
