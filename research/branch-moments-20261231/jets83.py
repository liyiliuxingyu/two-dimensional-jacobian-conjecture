"""Exact minor tests for orders zero through three in the root parameter."""
from flint import nmod_poly as Poly,nmod_mat
from math import gcd,comb
def jets(s,n,p=1000003,m=None,ell=3):
    assert gcd(s,n)==1 and 0<n<4*s<p and 1<=ell<=3
    m=m or s-1
    assert 1<=m<s
    w=Poly([0,1],p)
    v=w**s
    mu=4*s-n
    b=sum((-1)**i*comb(4,i)*pow(i*s-mu,-1,p)*v**i for i in range(5))
    p0=int(b(1))
    F=b-p0*w**mu
    d,r=divmod(F,(w-1)**5)
    assert not r and d.gcd(d.derivative())==1
    assert d.degree()==4*s-5 and p0 and d(1)
    g,u,_=(v-1).xgcd(d)
    assert g==1 and (u*(v-1))%d==1
    base=[Poly([1],p)]+[pow(w,i*mu,d)*pow(u,5*i-1,d)%d for i in range(1,ell+1)]
    rows=[]
    for k in range(1,m+1):
        pol=Poly([1],p)
        q=k//n
        x=n*pow(n*p0,q,p) if k%n==0 else 0
        for i in range(ell+1):
            z=(w**k*pol*base[i])%d
            rows.append([int(c) for c in z.coeffs()]+[0]*(d.degree()-len(z))+[x%p])
            x=x*(q-i)*pow(p0,-1,p)%p
            if i:pol=((k+i*mu)*(v-1)-s*(5*i-1)*v)*pol+w*(v-1)*pol.derivative()
            else:pol=Poly([k],p)
    return nmod_mat(rows,p)

from math import isqrt
from collections import Counter
def run():
    p=1000003
    assert not any(p%i==0 for i in range(2,isqrt(p)+1))
    ct=Counter()
    for s in range(3,40,2):
        for n in range(2,4*s,2):
            if gcd(s,n)!=1:continue
            M=jets(s,n,p)
            assert M.nrows()==M.ncols()==4*s-4
            if n>s:assert not any(M[i,M.ncols()-1] for i in range(M.nrows()))
            r=M.rank()
            assert r==4*s-4-(n>s),(s,n,r)
            ct[n>s]+=1
    print("all m=s-1, odd s from 3 through 39",sorted(ct.items()))
    ct=Counter()
    exceptions=[]
    for j in range(4,61,2):
        for z in range(1,j-1,2):
            s=j+z
            n=4*z+2-j
            if gcd(s,n)!=1 or 5*j>12*z+10:continue
            m=min(3*z,s-1)
            M=jets(s,n,p,m)
            r=M.rank()
            assert r==min(4*m,4*s-4-(n>m))
            ct[("short" if m<s-1 else ("total free" if n>s else "full"))]+=1
            if m<s-1:exceptions.append((j,z,4*s-4-r))
    print("model j through 60",sorted(ct.items()))
    print("short samples j z nullity",exceptions[:12])
if __name__=="__main__":run()
