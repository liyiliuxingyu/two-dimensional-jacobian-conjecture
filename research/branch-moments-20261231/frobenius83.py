"""Check the no-outer moment test by finite-field ranks, without factoring."""
from collections import Counter
from hashlib import sha256
from math import comb, gcd, isqrt, prod
from flint import nmod_poly as Poly, nmod_mat

def rank(s,n,z,p,depth=6):
    mu=4*s-n
    assert p>4*s and not any(p%i==0 for i in range(2,isqrt(p)+1))
    w=Poly([0,1],p)
    den=[i*s-mu for i in range(5)]
    h=sum((-1)**i*comb(4,i)*pow(den[i],-1,p)*w**(s*i) for i in range(5))
    h-=((24*s**4*pow(prod(den),-1,p))%p)*w**mu
    assert w*h.derivative()-mu*h==(w**s-1)**4
    d=4*s-5
    f,r=divmod(h,(w-1)**5)
    assert not r and f(1) and f.degree()==d and f.gcd(f.derivative())==1
    u=w
    rows=[]
    top=min(3*z,2*s-1)
    assert n<=top and n!=s
    for _ in range(depth):
        v=u
        for k in range(1,top+1):
            if k!=s:
                rows.append([int(c) for c in v.coeffs()]+[0]*(d-len(v))+[5])
            v=v*u%f
        u=pow(u,p,f)
    return nmod_mat(rows,p).rank()

def run():
    counts=Counter()
    used=Counter()
    digest=sha256()
    for z in range(1,99,2):
        for j in range(z+3,101,2):
            s=j+z
            mu=5*j-2
            n=4*s-mu
            if 5*j>12*z+10 or gcd(s,mu)!=1:continue
            assert 2+3*z!=2*j and n>0
            counts[gcd(n//2,8)]+=1
            for p,t in [(1009,6),(1013,7),(1019,8),(1021,9),(1031,10),(1033,11),(1039,12),(1049,13),(1051,14)]:
                a=rank(s,n,z,p,t)
                if a==4*s-4:break
            else:raise ArithmeticError((j,z,s,n,a))
            used[p]+=1
            digest.update((str((j,z,p,t,a))+"\n").encode())
            if j<10:print("sample",j,z,p,t,a)
    print("admissible",sum(counts.values()),"cycles",sorted(counts.items()))
    print("full ranks",sorted(used.items()),digest.hexdigest())
if __name__=="__main__":run()
