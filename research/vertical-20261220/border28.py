"""Independent graded propagation of relations in the residual field (G563).
Every entry uses integer arithmetic. Only an upper bound on the dimension
of the quotient is required; missed relations would weaken the test.
"""
import argparse
from rank28 import split,obstruction,witness,mons
from flint import nmod_mat
import numpy as np
def less(m,i):return m[:i]+(m[i]-1,)+m[i+1:]
def more(m,i):return m[:i]+(m[i]+1,)+m[i+1:]
def lcm(m,n):return tuple(max(a,b) for a,b in zip(m,n))
def dimension(w,e,p,limit,trace=False):
    # Order of cols: high powers of x_1 first, hence pivots replaced by later cols.
    t=len(w)
    unit=(0,)*t
    red={0:({unit:0},[unit],{unit},np.ones((1,1),dtype=np.int64))}
    new_leads=[]
    pairs={}
    peaks=[0,0]
    for k in range(1,limit+1):
        M=mons(w,k)
        idx={m:r for r,m in enumerate(M)}
        sub={}
        move={}
        for i,d in enumerate(w):
            if k<d:continue
            inds,bas,st,T=red[k-d]
            move[i]=np.array([idx[more(m,i)] for m in bas],dtype=np.intp)
            for m in inds:
                mm=more(m,i)
                if m not in st and mm not in sub: sub[mm]=i
        cand=[m for m in M if m not in sub]
        ci={m:i for i,m in enumerate(cand)}
        B=np.zeros((len(M),len(cand)),dtype=np.int64)
        assert len(M)*p*p < 2**52
        def route(m,i):
            inds,bas,st,T=red[k-w[i]]
            v=T[inds[less(m,i)]]
            nz=np.flatnonzero(v)
            if nz.size: assert move[i][nz[0]]>idx[m]
            return v[nz]@B[move[i][nz]]
        for m in reversed(M):
            if m in sub: B[idx[m]]=route(m,sub[m])%p
            else:B[idx[m],ci[m]]=1
        rows=[]
        for m,i,j in pairs.pop(k,[]):
            diff=(route(m,i)-route(m,j))%p
            if np.any(diff):rows.append(diff)
        for d,poly in e:
            if d==k:
                a=np.zeros(len(cand),dtype=np.int64)
                for m,c in poly.items():a+=c*B[idx[m]]
                rows.append(a%p)
        peaks=[max(peaks[0],len(cand)),max(peaks[1],len(rows))]
        if rows and cand:
            # Avoid a large list of Python integers.
            K=nmod_mat(len(rows),len(cand),p)
            for a,row in enumerate(rows):
                for b in np.flatnonzero(row):
                    K[a,int(b)]=int(row[b])
            R,r=K.rref()
            del K
            piv={}; j=0
            for i in range(r):
                while not R[i,j]:j+=1
                assert int(R[i,j])==1
                piv[j]=i
                j+=1
            rest=[i for i in range(len(cand)) if i not in piv]
            basis=[cand[i] for i in rest]
            if r:
                E=np.zeros((len(cand),len(rest)),dtype=np.int64)
                for i,j in enumerate(rest):E[j,i]=1
                for u,i in piv.items():
                    E[u]=[(-int(R[i,j]))%p for j in rest]
                    a=cand[u]
                    for b in new_leads:
                        mm=lcm(a,b)
                        deg=sum(i*j for i,j in zip(mm,w))
                        if deg<=limit:
                            assert deg>k
                            i0=next(i for i in range(t) if a[i]>b[i])
                            j0=next(i for i in range(t) if b[i]>a[i])
                            pairs.setdefault(deg,[]).append((mm,i0,j0))
                    new_leads.append(a)
                assert len(cand)*p*p<2**52
                B=(B@E)%p
        else:basis=cand
        red[k]=(idx,basis,set(basis),B)
        if trace and rows:print(k,len(M),len(cand),len(rows),len(basis),flush=True)
        if k>=max(w):del red[k-max(w)]
    return len(basis),peaks


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--large",action="store_true")
    args=parser.parse_args()
    tests=[(7,47)] if args.large else [(3,14),(4,19),(5,27),(6,36)]
    for N,K in tests:
        p,L=split(N)
        for a in (L if N==3 else L[:1]):
            w,e,_,_=obstruction(N,a,p)
            assert witness(w,N,K)
            dim,peak=dimension(w,e,p,K)
            print("N, root, degree, maximum candidates, maximum rows, dimension bound",N,a,K,*peak,dim,flush=True)
            assert dim==0
