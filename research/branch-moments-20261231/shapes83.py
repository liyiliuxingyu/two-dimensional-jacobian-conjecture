"""Eliminate all possible rational factor degrees by intersecting finite-field degree sums."""
from math import gcd,comb,isqrt
def needed(bound):
    for j in range(4,bound+1,2):
        for z in range(1,j-1):
            s=j+z
            n=4*z+2-j
            if gcd(s,n)!=1 or n<=0 or 9*j>28*z+18 or 2+3*z==2*j:
                continue
            assert n<2*s and n<=3*z and n%2==0 and s%2==1
            yield j,z,s,n
from flint import nmod_poly as Poly
def fib(s,n,p):
    assert gcd(s,n)==1 and 0<n<4*s
    w=Poly([0,1],p)
    mu=4*s-n
    f=sum((-1)**i*comb(4,i)*pow(i*s-mu,-1,p)*w**(s*i) for i in range(5))
    f=f-int(f(1))*w**mu
    h,r=divmod(f,(w-1)**5)
    assert not r and h.gcd(h.derivative())==1 and h(1)
    return h,w

def primes(u):
    while True:
        if all(u%i for i in range(2,isqrt(u)+1)):yield u
        u+=1
def shape(s,n,maxp=100):
    d=4*s-5
    seed=(1<<(d//2+1))-2
    valid=seed
    cert=[]
    for i,p in enumerate(primes(4*s+1)):
        if i==maxp:break
        h,w=fib(s,n,p)
        assert h.degree()==d
        fac=h.factor()[1]
        mask=1
        sizes=[]
        for q,e in fac:
            assert e==1
            mask|=mask<<q.degree()
            sizes.append(q.degree())
        assert sum(sizes)==d
        if (valid&mask)!=valid:
            valid &= mask
            cert.append((p,sorted(sizes)))
            if not valid:return cert,i+1
    return None,valid

from hashlib import sha256
def run(bound):
    total=0
    hard=(0,0,0)
    steps=used=0
    dig=sha256()
    for j,z,s,n in needed(bound):
        cert,count=shape(s,n)
        assert cert is not None,(j,z,s,n,count)
        total+=1
        steps+=count
        used+=len(cert)
        hard=max(hard,(count,j,z))
        if j<=8:print("sample",j,z,cert)
        line=str((j,z,s,n,cert))
        dig.update((line+"\n").encode())
        if j%20==0 and z==j-3:print("through",j,total,steps)
    print("bound, pairs, tested primes, used, longest, digest",bound,total,steps,used,hard,dig.hexdigest())
if __name__=="__main__":
    run(100)
