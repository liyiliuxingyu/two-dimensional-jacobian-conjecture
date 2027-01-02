"""Three low-degree exceptions checked with Python integers. Low coefficients first."""
from math import isqrt,comb

def trim(f):
    while f and not f[-1]:f.pop()
    return f

def sub(f,g,p):
    a=f+[0]*max(0,len(g)-len(f))
    for i,y in enumerate(g):a[i]=(a[i]-y)%p
    return trim(a)

def mul(f,g,p):
    h=[0]*(len(f)+len(g))
    for i,x in enumerate(f):
        for j,y in enumerate(g):h[i+j]+=x*y
    return trim([z%p for z in h])

def division(f,g,p):
    r=f[:]
    q=[0]*max(0,len(f)-len(g)+1)
    inv=pow(g[-1],-1,p)
    while len(r)>=len(g):
        k=len(r)-len(g)
        q[k]=v=r[-1]*inv%p
        for i,y in enumerate(g):
            r[i+k]=(r[i+k]-v*y)%p
        trim(r)
    return trim(q),r

def gcd_degree(f,g,p):
    while g:f,g=g,division(f,g,p)[1]
    return len(f)-1

def power(f,t,g,p):
    a=[1]
    for bit in bin(t)[2:]:
        a=division(mul(a,a,p),g,p)[1]
        if bit=="1":a=division(mul(a,f,p),g,p)[1]
    return a

def check(j,z,p):
    s=j+z
    mu=5*j-2
    n=4*s-mu
    assert p>4*s and all(p%i for i in range(2,isqrt(p)+1))
    h=[0]*(4*s+1)
    for i in range(5):
        h[s*i]=n*(-1)**i*comb(4,i)*pow(s*i-mu,-1,p)%p
    assert h[mu]==0
    h[mu]=-sum(h)%p
    g=[(-1)**(5-i)*comb(5,i)%p for i in range(6)]
    L,r=division(h,g,p)
    d=4*s-5
    assert not r and mul(g,L,p)==h and len(L)==d+1 and L[d]==1
    w=[0,1]
    v=w
    print("parameters, n, prime, degree",j,z,n,p,d)
    print("monic ascending coefficients",L)
    tests=[]
    for i in range(1,d+1):
        v=power(v,p,L,p)
        if i<=d//2:
            tests.append(gcd_degree(L,sub(v,w,p),p))
    assert v==w and tests==[0]*(d//2)
    print("gcd degrees",tests,"final residue",v)
if __name__=="__main__":
    for case in [(4,1,41),(6,3,53),(14,5,439)]:check(*case)
