"""Local tests on homogeneous vector fields for X^2+Y^s, using exact rational elimination."""
from fractions import Fraction as Q
from math import comb


def solve(s,H,target):
    # Output weight H, input weight H-s+2. Basis indexed by powers of X.
    weight=H-s+2
    basis={}
    for i in range(weight//s+1):
        j,r=divmod(weight-s*i,2)
        if r:
            continue
        f={i:Q(1)}
        v={}
        if j:v[i+1]=Q(2*j)
        if i:v[i-1]=Q(-s*i)
        while v and max(v) in basis:
            k=max(v)
            A,B=basis[k]
            c=v[k]/A[k]
            for x,a in A.items():v[x]=v.get(x,0)-c*a
            v={x:a for x,a in v.items() if a}
            for x,a in B.items():f[x]=f.get(x,0)-c*a
        if v:basis[max(v)]=v,f
    ans={}
    rhs={i:Q(c) for i,c in target.items() if c}
    while rhs:
        k=max(rhs)
        if k not in basis:return
        a,b=basis[k]
        c=rhs[k]/a[k]
        for x,y in a.items():rhs[x]=rhs.get(x,0)-c*y
        rhs={x:y for x,y in rhs.items() if y}
        for x,y in b.items():ans[x]=ans.get(x,0)+c*y
    return {x:y for x,y in ans.items() if y}


def cases():
    counts=[0]*4
    for s in range(3,24):
        for nu in range(1,(s+1)//2):
            for m in range(1,25):
                N=nu*m
                sol=solve(s,2*N,{0:1})
                assert (sol is not None)==((N+1)%s==0)
                counts[0]+=1
                if sol is None:continue
                i=2*((N+1)//s)-1
                assert max(sol)==i and sol[i]
                weights={x:x*nu+(2*N+2-s-s*x)//2 for x in sol}
                assert [x for x in sol if weights[x]==min(weights.values())]==[i]
                assert weights[i]==nu*i
                counts[1]+=1
        for m in range(1,41):
            sol=solve(s,s*m,{m:1})
            assert (sol is not None)==(m%2==1)
            counts[2]+=1
            if not sol:continue
            z=(m-1)//2
            assert sol[0]==sum((-1)**i*Q(comb(z,i),2*(s*i+1)) for i in range(z+1))
            assert sol[0]>0 and (s*(m-1)+2)//2==s*z+1
            counts[3]+=1
    print("Y power tests",counts[0],"admissible leading equations",counts[1])
    print("X power tests",counts[2],"admissible leading equations",counts[3])


if __name__=="__main__":
    cases()
