"""Enumerate plane bicolored trees with a root edge by subtree totals."""
from functools import lru_cache
from math import comb


def totals(r,k,D):
    # univariate vertex count suffices, since kb=rw for every complete tree
    maxedge=min(k,r)

    @lru_cache(None)
    def ordered(black,weight,n):
        if not weight:
            return int(not n)
        if n<=0 or weight>maxedge*n:
            return 0
        result=0
        for a in range(1,min(weight,maxedge)+1):
            for j in range(1,n+1):
                count=ordered(not black,(k if black else r)-a,j-1)
                if count:
                    result+=count*ordered(black,weight-a,n-j)
        return result

    def root(n):
        return sum(ordered(False,k-a,j-1)*ordered(True,r-a,n-j-1)
                   for a in range(1,maxedge+1) for j in range(1,n))
    ans=[root(n) for n in range(1,(r+k)*D+1)]
    assert all(c==0 for n,c in enumerate(ans,1) if n%(r+k))
    return ans[r+k-1::r+k]


def cat(n):
    return comb(2*n,n)//(n+1)


for r,k,D in [(2,1,8),(2,3,26),(2,5,14),(3,4,12),(3,5,9),(4,5,6),(3,7,8)]:
    values=totals(r,k,D)
    N=comb(r+k,r)//(r+k)
    assert values[0]==N
    if (r,k)==(2,3):
        assert values==[cat(d)+cat(d-1) for d in range(1,D+1)]
    if r==2 and k>1:
        j=(k+1)//2
        assert values[1]==(4*j+1)*j*(j-1)//6
        assert values[1]-3*comb(j,2)==4*comb(j,3)
    for d,z in enumerate(values,1):
        assert d*z>=N*comb((d+1)*(N-1),d-1)
        assert z*(d*(r+k))<=comb(d*(r+k),r*d)
    print(r,k,values)


for D in range(2,31):
    k=2*D-1
    z=totals(2,k,2)
    assert z==[D,(4*D+1)*D*(D-1)//6]
print("d=2,r=2 checked k=3 through 59, odd")
