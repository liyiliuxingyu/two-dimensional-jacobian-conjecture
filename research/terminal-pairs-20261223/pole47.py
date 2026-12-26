"""Vanishing test from G1890-1893. No primitive roots or floating point."""
from bisect import bisect_right
from collections import Counter
from math import isqrt, comb
from hashlib import sha256

def sieve(n):
    a=bytearray(b'\x01')*(n+1)
    a[0]=a[1]=0
    for i in range(2,isqrt(n)+1):
        if a[i]:
            a[i*i::i]=b'\0'*((n-i*i)//i+1)
    return [j for j in range(2,n+1) if a[j]]

def lead(c,p):
    # Return the coefficients in F_p, through the first qualifying multiple.
    w=p-c+1
    b=2*w+1
    t=c//w+1
    if not (c<p<2*c-3 and c+1<t*w<p):
        return None
    inv=pow(c,-1,p)
    if (w*inv)%p<b:
        return None
    assert b<p and c%w!=0
    a=[1]
    def power(z,k):
        # y(f^z)' f = z f^z y f'
        r=[1]
        for j in range(1,k+1):
            tmp=sum(((z+1)*i-j)*a[i]*r[j-i] for i in range(1,min(len(a),j+1)))
            r.append(tmp*pow(j,-1,p)%p)
        return r[k]
    for r in range(1,t+1):
        u=w*r*inv%p
        assert u not in (0,1)
        rhs=u*power(u-1,r)+comb(u,b)*power(u-b,r-1)
        a.append(-rhs*pow(u*(u-1),-1,p)%p)
    if a[-1]:
        return a

def check(N):
    pr=sieve(2*N)
    short=0
    exceptions=[]
    fallback=Counter()
    largest=0
    sequence=sha256()
    for c in range(4,N+1):
        i=bisect_right(pr,3*c//2)
        tries=0
        while pr[i]<2*c-3:
            P=pr[i]
            i+=1
            w=P-c+1
            b=2*w+1
            U=pow(c,-1,P)-1
            tries+=1
            if U>=b and 2*U%P<b:
                assert 3*c<2*P and c+1<2*w<P and w%P==c*U%P
                sequence.update(f"{c} {P} fast\n".encode())
                short+=1
                largest=max(tries,largest)
                break
        else:
            assert c<1200
            for P in reversed(pr[bisect_right(pr,c):bisect_right(pr,2*c-4)]):
                a=lead(c,P)
                if a:
                    sequence.update(f"{c} {P} {a}\n".encode())
                    fallback[len(a)-1]+=1
                    if len(a)>=5:
                        print("longer case c P leading coefficients",c,P,a)
                    break
            else:
                exceptions.append(c)
                sequence.update(f"{c} G1330\n".encode())
    assert short+sum(fallback.values())+len(exceptions)==N-3
    assert all(4<=c<=96 for c in exceptions)
    print("inclusive 4..",N,"G1892b",short,"max primes tried in fast success",largest)
    print("other G1892a cases by t",dict(sorted(fallback.items())))
    print("remaining, all covered by G1330",exceptions)
    print("ordered decision transcript",sequence.hexdigest())

if __name__=="__main__":
    check(2_000_000)
