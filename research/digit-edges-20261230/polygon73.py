"""Check all lower faces, minimal indices and reduced coefficients by exact ratios."""
from math import factorial as fac,gcd
from fractions import Fraction as Q
from collections import Counter


def unit(x,p):
    v=0
    assert x>0
    while x%p==0:
        x//=p
        v+=1
    return v,x%p


def predicted(n,p):
    out=[]
    P=1
    while P<=n:
        D=(P-1)//(p-1)
        d=n//P%p
        c,low=divmod(d,2)
        if c:
            out.append((Q(D,P),P,c,d))
        if n//(p*P)%2:
            h=(p-1)//2+low
            out.append((Q(h*D+1,h*P),h*P,1,-1))
        P*=p
    out.sort()
    assert len(set(a[0] for a in out))==len(out)
    return out


def check(n,p,u):
    m=n//2
    hull=[0]
    val=[0]
    res=[1]
    for k in range(1,m+1):
        a,x=unit((n-2*k+2)*(n-2*k+1),p)
        b,y=unit(k*4*(u+p*(m-k)),p)
        val.append(val[-1]+a-b)
        res.append(res[-1]*x*pow(y,-1,p)%p)
        while len(hull)>1:
            i,j=hull[-2:]
            if (val[k]-val[j])*(j-i)>(val[j]-val[i])*(k-j):
                break
            hull.pop()
        hull.append(k)
    target=predicted(n,p)
    assert len(hull)==len(target)+1
    cnt=Counter()
    for (s,step,size,d),i,j in zip(target,hull,hull[1:]):
        assert s==Q(val[j]-val[i],j-i) and s.denominator==step and step*size==j-i
        assert all(val[k]==val[i]+(k-i)*s.numerator//step for k in range(i,j+1,step))
        if d>=0:
            D=(step-1)//(p-1)
            z=pow(-1,D,p)*pow(4*u,-1,p)%p
            for l in range(size+1):
                c=fac(d)//(fac(l)*fac(d-2*l))
                assert res[i+l*step]==res[i]*c*pow(z,l,p)%p
            cnt["front"]+=1
        else:
            cnt["back"]+=1
        cnt["slots"]+=size+1
        if step%p==0:
            assert (s.numerator*p*(p-1) <= (p+1)*step)
            assert all(k%p==n%p//2 for k in range(i,j+1,step))
        else:
            cnt["short"]+=j-i
    assert hull[-1]==m and cnt["short"]==m%p
    return cnt


def main():
    if not __debug__:
        raise RuntimeError("Python assertions required")
    for p in [5,7,11,13,17,19]:
        counts=Counter()
        cases=list(range(2,1201))+[2*p**j+v for j in (2,3) for v in (-2,-1,0,1,2)]
        for n in cases:
            counts.update(check(n,p,1+n%(p-1)))
        print("p",p,"cases",len(cases),"first",counts["front"],
              "second",counts["back"],"minimal indices with repeats",counts["slots"])
    for n in [26,30,130,190,930]:
        print("p 5 n",n," ".join(f"{s}:{a*b}" for s,a,b,d in predicted(n,5)))


if __name__=="__main__":
    main()
