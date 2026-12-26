"""Produce certificates A69 for the system l=10. Run with Python -B.
Forward elimination adapted from lift8.py. Use verify_rows9.py to verify
the answer without this script, its tapes, or any native elimination library.
Usage: python -B trace9.py fast8.dll 6 7 8 [9]
Set JC_TAPE to a fresh directory with space for checkpoints.
"""
from pathlib import Path
import sys
import os
from tempfile import TemporaryDirectory
import hashlib

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "boundary-20261215"))
from lift8 import (lib, addr, pad, byte, neg, multiply, unpack, pool,
                   equations, weight, np)
if not __debug__:
    raise RuntimeError("Enable assertions")


def apply(vec, matrix):
    """Integer row times matrix, reduced mod 37, with explicit accumulation width."""
    assert len(vec) == len(matrix) < 1_000_000 and matrix.dtype == byte
    assert not len(vec) or 0 <= vec.min() <= vec.max() <= 36
    return np.einsum("i,ij->j", vec, matrix, dtype=np.int64) % 37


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
            rem[start:] = (rem[start:] - apply(coeff, data["upper"])) % 37
            assert not rem[pc].any()
    if constrained is None:
        assert not rem.any()
    for j in reversed(range(count)):
        with np.load(path / f"{stage}_{j}.npz") as data:
            b = int(data["base"])
            take, back, displaced = data["take"], data["back"], data["displaced"]
            r = len(take)
            t = (y[b:b+r]+apply(y[b+r:], data["left"])) % 37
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


def layers(s,D,path,restore):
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
    if restore:
        return backward(path,s,D,weights,keys,plain,fdata)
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
    ps,free,rank=factor(C,height,0,path,"final")
    print("rank",rank,"nullity",height-rank,flush=True)
    del C
    return backward(path,s,D,weights,keys,plain,fdata)


def backward(path,s,D,weights,keys,plain,fdata):
    _,height,_,_ = map(int, np.load(path / "final.npy"))
    target = np.zeros(height,dtype=np.int64)
    target[0] = 1
    kept = dual(path,"final",target)
    print("constraint coefficients",len(kept),"nonzero",np.count_nonzero(kept),flush=True)
    step = weights[0]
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
        residual[:old+n] %= 37
        assert not residual[old:old+n].any(), d
        if d>=40 or d==0:
            print("reverse",d,"rows",len(y),"nonzero",np.count_nonzero(y),flush=True)
    assert not len(kept) and not old and not residual.any()
    vec=np.concatenate(answer[::-1])
    alphabet=np.frombuffer(b"0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ_",dtype=byte)
    raw=alphabet[vec].tobytes()
    text = b"".join(raw[j:j+100]+b"\n" for j in range(0,len(raw),100))
    out = HERE / f"power{s}.rows"
    out.write_bytes(text)
    print(out.name,"rows",len(vec),"used",np.count_nonzero(vec),
          "sha256",hashlib.sha256(text).hexdigest(),flush=True)


if __name__=="__main__":
    for item in sys.argv[2:]:
        s=int(item)
        D={6:44,7:54,8:64,9:75}[s]
        if os.getenv("JC_TAPE"):
            path=Path(os.environ["JC_TAPE"]) / f"layer{s}"
            resume=os.getenv("JC_REVERSE")=="1"
            path.mkdir(parents=True,exist_ok=resume)
            layers(s,D,path,resume)
        else:
            with TemporaryDirectory() as name:
                layers(s,D,Path(name),False)
