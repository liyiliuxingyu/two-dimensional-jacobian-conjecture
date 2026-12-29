"""G1324ff. Test the last forced zero modulo split primes."""
from math import comb
from sympy import divisors, isprime, primitive_root
import numpy as np

def split(c,start=8):
    s=2*c-3
    p=start*s+1
    while not isprime(p) or any((2*c+2*i*(2*c-1))%p==0 for i in range(2*c)):
        p+=2*s
    assert 4*c+1<p<500000
    w=pow(int(primitive_root(p)),(p-1)//s,p)
    orders=[int(k) for k in divisors(s) if k>1]
    points=[pow(w,s//k,p) for k in orders]
    for d,z in zip(orders,points):
        assert pow(z,d,p)==1 and all(pow(z,int(i),p)!=1 for i in divisors(d) if i<d)
    return p,orders,points

def moments(c,p,points):
    n=2*c-1
    s=n-2
    base=[(-1)**j*comb(s,j)%p for j in range(s+1)]
    # M_i = CT_r (r-1/r)^s (r+z/r)^(2*i+1)
    result=[]
    poly=[1]
    for i in range(n+1):
        m=2*i+1
        poly=[1]+[(a+b)%p for a,b in zip(poly,poly[1:])]+[1]
        terms=[(poly[d]*base[c-1+i-d])%p if 0<=c-1+i-d<=s else 0 for d in range(m+1)]
        values=[]
        for z in points:
            v=0
            for coeff in reversed(terms):
                v=(v*z+coeff)%p
            values.append(v)
        result.append(values)
        poly=[1]+[(a+b)%p for a,b in zip(poly,poly[1:])]+[1]
    assert all(result[0])
    return np.array(result,dtype=np.int64)

def calc(c,p,points):
    N=2*c-1
    k=N
    B=2*c
    invc=pow(c,-1,p)
    inv=[0]+[pow(i,-1,p) for i in range(1,2*N+4)]
    M=moments(c,p,points)
    # At i with B+2*i*k divisible by p the coefficient can have
    # a denominator. Use a prime avoiding all of them.
    den=[pow(B+2*i*k,-1,p) for i in range(N+1)]
    m=len(points)
    assert 4*(N+1)*p*p<2**63
    # H[i,n] = [t^n] G^(1+i*k/c).
    H=np.zeros((N+1,N+1,m),dtype=np.int64)
    H[:,0,:]=1
    G=H[0]
    for j in range(1,N+1):
        # weights binom(2i+1-j/c, 2i+1)/(B+2ik)
        w=1
        weights=[]
        for a in range(1,2*j+2):
            w=w*((a-j*invc)%p)%p*inv[a]%p
            if a%2:
                weights.append(w*den[a//2]%p)
        # new H[i,j-i], i=1..j-1
        if j>=2:
            ii=np.arange(1,j,dtype=np.int64)
            nn=j-ii
            a=H[ii[:,None],np.arange(j)[None,:],:]
            # sum_l H[i,n-l]*G_l * ((2+i*k/c)*l-n)/n
            ll=nn[:,None]-np.arange(j)[None,:]
            tmp=a*G[ll]%p
            tmp[ll<=0]=0
            sum0=tmp.sum(axis=1)%p
            sum1=(tmp*ll[:,:,None]).sum(axis=1)%p
            scale=(2+k*invc*ii)%p*np.array(inv[j-1:0:-1],dtype=np.int64)%p
            H[ii,nn]=(scale[:,None]*sum1-sum0)%p
        idx=np.arange(1,j+1,dtype=np.int64)
        rest=((M[1:j+1]*np.array(weights[1:])[:,None]%p)*H[idx,j-idx]).sum(axis=0)%p
        if j==c:
            assert not rest.any()
            G[j]=0
        else:
            G[j]=[(-int(v)*pow(int(w0)*weights[0],-1,p))%p for v,w0 in zip(rest,M[0])]
    exponent=(N*invc-1)%p
    W=np.zeros_like(G)
    W[0]=1
    for n in range(1,N+1):
        a=np.arange(1,n+1,dtype=np.int64)
        coeff=(((exponent+1)*a-n)%p*inv[n])%p
        W[n]=((G[1:n+1]*W[n-1::-1]%p)*coeff[:,None]).sum(axis=0)%p
    return list(map(int,(-c*pow(N-c,-1,p)%p)*W[N]%p))

def check(c):
    start=8
    for attempt in range(12):
        p,orders,points=split(c,start)
        values=calc(c,p,points)
        if all(values):
            print(c,p," ".join(f"{h}/{z}/{v}" for h,z,v in zip(orders,points,values)), flush=True)
            return len(orders)
        start=(p-1)//(2*c-3)+2
    raise AssertionError((c,p,orders,values))

if __name__=="__main__":
    print("c prime order/root/residue")
    print("orders",sum(check(c) for c in range(4,97)))
