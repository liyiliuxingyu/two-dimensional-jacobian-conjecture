"""Verify the block identities via term ratios, and run separate exact Q[X] gcd tests."""
from math import factorial as fac,gcd,prod
from flint import fmpz_poly


def split(x,p):
    assert x>0
    v=0
    while x%p==0:
        v+=1
        x//=p
    return v,x%p


def odd_even(j,l):
    return fac(j)//(fac(j-2*l)*fac(l))


def run(p,b,c,e,s,u,d):
    P=p**b
    D=(P-1)//(p-1)
    M=c*P
    n=2*M+e
    g=(p-1)//2
    assert gcd(P,D)==1
    z=pow(-1,D)*pow(4*u,-1,p)%p
    u1=u+p**d
    prec=p**(d+b+2)
    ratio=1
    val=0
    res=1
    data={}
    weights=[]
    lifts=[]
    for k in range(M+1):
        l,t=divmod(k,P)
        if k:
            j=M-k
            a,x=split((n-2*k+2)*(n-2*k+1),p)
            v,y=split(k*4*(u+p**s*j),p)
            val+=a-v
            res=res*x*pow(y,-1,p)%p
            ratio=ratio*(u+p**s*j)*pow(u1+p**s*j,-1,prec)%prec
            vk=split(k,p)[0]
            assert (ratio-1)%p**(d+vk)==0
            if vk==0:
                assert ((ratio-1)//p**d*u+k)%p==0
        h=P*val-k*D
        if t==0:
            assert h==0 and res==odd_even(2*c,l)*pow(z,l,p)%p
            continue
        suffix=[t%p**j for j in range(1,b+1)]
        J=sum(r>=(p**j+1)//2+e for j,r in enumerate(suffix,1))
        S=sum((t//(p**j))%p for j in range(b))
        vt=split(t,p)[0]
        assert (h-P*(b-vt+J))*(p-1)==t-P*S
        assert h>0 and (not J or h>P)
        if l==0:
            data[t]=(h,res)
            weights.append((h,t))
            lifts.append((h+P*vt,t))
        if J==0:
            assert res==data[t][1]*odd_even(2*c-1,l)*pow(z,l,p)%p
    assert len({h%P for h,t in weights})==P-1
    first,tt=min(lifts)
    assert first<b*P and tt==(P-1)//2+e
    rho=min(weights)[0]
    cap=min(P,2*rho)
    if (b,e)==(1,1):
        assert rho==g and all(data[t][0]<cap for t in [g,g+1])
    else:
        assert 2*rho>P and data[P//p][0]==P-P//p<cap
    return M+1


def poly(p,b,c,e,s,u):
    M=c*p**b
    n=2*M+e
    a=[4**M*prod(u+p**s*j for j in range(M))]
    for k in range(1,M+1):
        q,r=divmod(a[-1]*(n-2*k+2)*(n-2*k+1),4*k*(u+p**s*(M-k)))
        assert r==0
        a.append(q)
    return fmpz_poly(a)


def main():
    if not __debug__:
        raise RuntimeError("Python assertions required")
    roots=[x for x in range(5) if (1+12*x+12*x*x)%5==0]
    assert roots==[1,3]
    print("E4 roots mod 5",roots)
    for p in [5,7,11,13]:
        cases=terms=0
        for b in (1,2,3):
            for c in range(1,(p+1)//2):
                for e in (0,1):
                    for s,u,d in [(1,1,3),(2,3,1)]:
                        terms+=run(p,b,c,e,s,u,d)
                        cases+=1
        print("p",p,"block tests",cases,"coefficients",terms)
    for p in (5,7,11,13):
        cases=0
        for b in (1,2):
            for c in range(2,(p+1)//2):
                if c*p**b>160:
                    continue
                for e in (0,1):
                    for s in (1,2):
                        a=poly(p,b,c,e,s,1)
                        for other in (3,1+p,1+p**3):
                            bpoly=poly(p,b,c,e,s,other)
                            assert a.gcd(bpoly).degree()==0
                            cases+=1
        print("p",p,"exact gcd tests",cases)


if __name__=="__main__":
    main()
