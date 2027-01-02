"""Independent rank check via exact differential primitives, without the quotient algebra."""
from flint import nmod_poly, nmod_mat
from math import gcd,isqrt
from collections import Counter

def check(s,n,m,p):
    mu=4*s-n
    size=12*s+m+6
    assert size<p and gcd(s,n)==1 and 1<=m<s
    w=nmod_poly([0,1],p)
    R=(w**s-1)**4
    # coefficient integration of W H' - mu H = R
    assert not R[mu]
    h=nmod_poly([int(R[i])*pow(i-mu,-1,p)%p if i!=mu else 0 for i in range(4*s+1)],p)
    h-=int(h(1))*w**mu
    assert w*h.derivative()==mu*h+R and int(h(1))==0
    g=h**2*(w-1)**4
    left=w*(w-1)*h
    right=4*w*h+2*(w-1)*(mu*h+R)
    assert left*g.derivative()==right*g
    cols=[]
    def add(q):
        assert len(q)<=size
        cols.append([int(e) for e in q.coeffs()]+[0]*(size-len(q)))
    for i in range(8*s+m+5):
        b=w**i
        add(left*b.derivative()-right*b)
    terms=[R*h**2,w**mu*h**2,w**(2*mu)*h,w**(3*mu)]
    for term in terms:
        c=(w-1)**5*term
        for i in range(1,m+1):
            c*=w
            add(c)
    r=nmod_mat(cols,p).rank()
    loss=len(cols)-r-1
    assert loss==max(0,4*m-(4*s-4-int(n>m)))
    return loss

def run():
    p=65537
    assert not any(p%i==0 for i in range(2,isqrt(p)+1))
    counter=Counter()
    for s in range(3,24,2):
        for n in range(2,4*s,2):
            if gcd(s,n)!=1:continue
            for m in [s-2,s-1]:
                loss=check(s,n,m,p)
                counter[(s-m,loss)]+=1
    print("odd s through 23, gap and excess nullity",sorted(counter.items()))
    for j,z in [(4,1),(6,3),(8,3),(8,5),(14,5),(22,9),(38,15)]:
        s,n=j+z,4*z+2-j
        m=min(s-1,3*z)
        print("sample",j,z,s,n,m,check(s,n,m,p))
if __name__=="__main__":run()
