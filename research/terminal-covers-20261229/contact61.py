"""G3553-57. Test the inequalities with exact degrees, no Keller-pair assertion."""
from collections import Counter
from math import gcd
from itertools import product

def ceil_ratio(n,d):
    assert d>0
    return -((-n)//d)

counts=Counter()
strict=None
for R,h,L,a in product(range(2,15),range(11),range(1,5),range(5)):
    H=R+h
    l=R*L
    C=l+a
    # The enumeration samples integral scales p=12D, q=12C.
    for D in range(H,4*H+3):
        if gcd(C,D)!=1:
            continue
        p,q=12*D,12*C
        for w in range(-1,D//H+1):
            B=D+w
            t=w*q
            assert H*B<=(H+1)*D and H*t<=C*p
            E=C*p//H if D%H==0 else max(w,0)*q
            if E<=0:
                continue
            m=(a+L)*p
            if h<R:
                # Single R-root. Every other contact is integral and >L.
                nmax=min(h+1,R-1)
                n=max(j for j in range(1,nmax+1) if l%j==0)
                m+=(l//n-L)*max(1,p-E//L)
            if a==0 and 0<h<R:
                assert h*p<=H*(m-L*p)
                assert L*R*(2*h+1)*p<=(h+1)*H*m
            if a==h==0 and w==1:
                assert D>R
                assert 2*q<=L*p or ((R+1)*q<=L*R*p and L*R*p-(R-1)*q<=m)
            for beta in range(3):
                A=l+beta
                eps=B*q-A*p
                if eps<=0 or H*A>(H+1)*C:
                    continue
                delta=ceil_ratio(min(m,eps),h+2)
                g=delta+beta*p
                assert min(m,a*p+t)<=(h+2)*g
                assert 2*m-eps+delta==2*m-a*p+g-t>=p+q
                counts["tests"]+=1
                counts["contact needed"]+=2*m-eps<p+q
                counts["equality"]+=2*m-eps+delta==p+q
                counts["zero order admissible"]+=D==B
                counts["narrow interval"]+=a==h==0 and R<D<2*R and w==1
                if 2*m-eps<=p+q-2 and strict is None:
                    strict=(R,h,L,a,D,w,beta,m,eps,delta,p+q)
for name in sorted(counts):
    print(name,counts[name])
print("arithmetic example only (R,h,L,alpha,D,w,beta,m,eps,delta,p+q)",strict)
