"""Weighted row reduction by multiplication of already proved relations."""
from functools import lru_cache
import numpy as np
from flint import nmod_mat


def lower(m,i):
    return m[:i]+(m[i]-1,)+m[i+1:]


def upper(m,i):
    return m[:i]+(m[i]+1,)+m[i+1:]


@lru_cache(None)
def monomials(weights,d):
    if d<0: return ()
    if not weights: return ((),) if d==0 else ()
    a=weights[-1]
    return tuple(m+(i,) for i in range(d//a+1)
                 for m in monomials(weights[:-1],d-i*a))


def prod(A,B,p):
    # uint32 sum is exact because all three matrices have nonnegative
    # representatives. Each factor is strictly less than p.
    assert A.shape[1]*p*p < 2**32
    return (A.astype(np.uint32) @ B.T.astype(np.uint32,order="C").T)%p


def graded(w,e,p,target,trace=False):
    from sympy import isprime
    assert 2<=p<=255 and isprime(p)
    assert all(d>0 and all(sum(i*t for i,t in zip(m,w))==d and
                          len(m)==len(w) and 0<v<p for m,v in q.items()) for d,q in e)
    o=(0,)*len(w)
    red={0:({o:0},[o],{o},np.ones((1,1),dtype=np.uint8))}
    peaks=[0,0]
    for k in range(1,target+1):
        M=monomials(w,k)
        idx={m:a for a,m in enumerate(M)}
        sub=[[] for _ in M]
        step={}
        for i,d in enumerate(w):
            if k<d:continue
            inds,bas,st,T=red[k-d]
            step[i]=np.array([idx[upper(t,i)] for t in bas],dtype=np.intp)
            for m,j in inds.items():
                if m not in st:sub[idx[upper(m,i)]].append((i,j))
        assert all(np.all(s[1:]>s[:-1]) for s in step.values())
        cand=[m for m,lst in zip(M,sub) if not lst]
        ci={m:a for a,m in enumerate(cand)}
        assert len(M)*p*p<2**32
        B=np.zeros((len(M),len(cand)),dtype=np.uint8)
        pairs=[]
        for a in reversed(range(len(M))):
            opts=sub[a]
            if not opts:
                B[a,ci[M[a]]]=1
                continue
            # Use the image with fewest nonzero entries.
            def size(ij):
                i,j=ij
                return np.count_nonzero(red[k-w[i]][3][j])
            i,j=min(opts,key=size)
            v=red[k-w[i]][3][j]
            nz=np.flatnonzero(v)
            if nz.size:
                assert step[i][nz[0]]>a  # step[i] is increasing
                B[a]=prod(v[None,nz],B[step[i][nz]],p)[0]
            # Keep only selected overlaps. Other overlaps are not needed
            # for the upper bound on the dimension.
            if len(opts)>1:
                prev=[]
                for h,u in [(i,j)]+[q for q in opts if q!=(i,j)]:
                    if prev and not any(lower(lower(M[a],h),t) not in red[k-w[h]-w[t]][2]
                                        for t in prev if k-w[h]-w[t] in red):
                        pairs.append((a,h,u))
                    prev.append(h)
        rows=len(pairs)+sum(d==k for d,_ in e)
        R=np.zeros((rows,len(cand)),dtype=np.uint8)
        for i in step:
            ids=[(a,u,j) for j,(a,h,u) in enumerate(pairs) if h==i]
            if ids:
                a,u,j=map(list,zip(*ids))
                v=red[k-w[i]][3][u]
                R[j]=(prod(v,B[step[i]],p)+p-B[a].astype(np.uint32))%p
        pos=len(pairs)
        for d,q in e:
            if d==k:
                R[pos]=prod(np.array([list(q.values())]),B[[idx[m] for m in q]],p)[0]
                pos+=1
        peaks=[max(peaks[0],len(cand)),max(peaks[1],rows)]
        if rows and cand:
            K=nmod_mat(rows,len(cand),p)
            for a,row in enumerate(R):
                for b in np.flatnonzero(row):K[a,int(b)]=int(row[b])
            A,r=K.rref()
            del K
            piv={}
            j=0
            for i in range(r):
                while not A[i,j]:j+=1
                assert int(A[i,j])==1
                piv[j]=i
                j+=1
            rest=[i for i in range(len(cand)) if i not in piv]
            basis=[cand[i] for i in rest]
            if r:
                L=np.zeros((r,len(rest)),dtype=np.uint8)
                for i in range(r):
                    L[i]=[(-int(A[i,j]))%p for j in rest]
                B=((prod(B[:,list(piv)],L,p)+B[:,rest])%p).astype(np.uint8)
            del A
        else:basis=cand
        red[k]=(idx,basis,set(basis),B)
        if trace and rows:print(k,len(M),len(cand),rows,len(basis),flush=True)
        if k>=max(w)*2: del red[k-2*max(w)]
    return len(basis),peaks


if __name__=='__main__':
    import argparse
    from solve34 import instance
    assert __debug__
    parser=argparse.ArgumentParser()
    parser.add_argument("--large",action="store_true")
    args=parser.parse_args()
    print('n p r h cols peaks upper')
    for n in ([8] if args.large else range(2,8)):
        p,r,h,w,e=instance(n,True)
        upper_bound,peaks=graded(w,e,p,h,trace=args.large)
        print(n,p,r,h,len(monomials(w,h)),*peaks,upper_bound,flush=True)
        assert upper_bound==0
