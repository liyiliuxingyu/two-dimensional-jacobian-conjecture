"""Exact three-copy test in degree seven, both fields and both roots."""
from octsmall82 import system, kernel, residue, mac, mons, np, isqrt

def arr(M):
    return np.array(M.tolist(),dtype=np.int64)
def mm(a,b,p):
    return arr(residue(a,p)*residue(b,p))
def prod7(d,p,x,a):
    wt,S=system(d,x,7,p,a)
    assert wt==(1,)*8+(2,)*5
    A=mac(wt,S,7,p)
    s=A.nrows(),A.ncols()
    _,N=kernel(A,p)
    print("case",d,p,x,a,s,N.shape,flush=True)
    del A
    idx={m:i for i,m in enumerate(mons(wt,7))}
    free,_=kernel(mac(wt,S,6,p),p)
    print("free degree 6",len(free),flush=True)
    L=[mons(wt,6)[k] for k in free]
    def shifts(j):
        return [idx[tuple(x+int(i==j) for i,x in enumerate(m))] for m in L]
    F=[N[shifts(j)] for j in (0,1,7)]
    h,n=F[0].shape
    E,r=residue(F[0].T,p).rref(inplace=True)
    print("F0 rank",r,n,flush=True)
    assert s==(12707,9472) and h==1333 and r==n==970
    piv=[]
    j=0
    for i in range(r):
        while E[i,j]==0:j+=1
        piv.append(j)
        j+=1
    free=sorted(set(range(h))-set(piv))
    inv=arr(residue(F[0][piv],p).inv())
    B=[None]+[mm(inv,f[piv],p) for f in F[1:]]
    sets=[(F[i][free]-mm(F[0][free],B[i],p))%p for i in (1,2)]
    sets.append((mm(F[1],B[2],p)-mm(F[2],B[1],p))%p)
    J=np.concatenate(sets)
    rank=residue(J,p).rank()
    print("joined",J.shape,rank,flush=True)
    assert J.shape==(2059,970) and rank==970

if __name__=="__main__":
    for d,p,x,a in [(2,10099,9202,814),(3,10139,7738,4859)]:
        assert all(p%i for i in range(2,isqrt(p)+1))
        for v in (a,p-a):
            prod7(d,p,x,v)
