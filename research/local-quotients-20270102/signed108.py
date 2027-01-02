"""Signed contact tree checks for G7288--7307, without geometric realizability."""
from fractions import Fraction as Q
from math import gcd
from itertools import product,combinations_with_replacement

def vertices():
    count=omitted=equal=0
    for f in range(1,6):
        for w in range(-6,8):
            if gcd(f,w)!=1: continue
            B=next(b for b in range(f) if (1+w*b)%f==0)
            A=(1+w*B)//f
            for t in (1,2,3):
                for roots in combinations_with_replacement(range(1,5),t):
                    for m in range(6):
                        if not m and f*t<2: continue
                        D=m+f*sum(roots)
                        for H in range(1,21):
                            if (D*w-H)%f: continue
                            J=(D*w-H)//f
                            J0=J-w*sum(roots)
                            assert f*J0==m*w-H
                            M=A*D-B*J
                            R=A*m-B*J0
                            assert M==R+sum(roots)
                            G,G0=gcd(D,J),gcd(m,J0)
                            gs=[gcd(mu,H) for mu in roots]
                            js=[mu*w-H for mu in roots]
                            assert gcd(H,M)==G and gcd(H,R)==G0
                            eta=gcd(G,*roots)
                            assert eta==gcd(G,G0,*gs)
                            q2=2*eta+t*H-G-G0-sum(gs)
                            assert q2>=0 and q2%(2*eta)==0
                            if m==0:
                                assert J0+G0==0
                                omitted+=1
                            assert (J+G-J0-G0-sum(js)-sum(gs))==q2+2*(G-eta)
                            proper=[g for g in [G,G0]+gs if g<H]
                            assert (q2==0)==(proper in [[],[eta,eta]])
                            if q2==0 and eta<G:
                                assert H==G
                                equal+=1
                            count+=1
    print("signed vertices",count,"virtual directions",omitted,"two inner residues",equal)

def subtrees():
    n=eq=0
    for h in range(1,19):
        options=[(w,b) for w in range(h,41,h) for b in range(1,w+1) if w%b==0]
        for children in combinations_with_replacement(options,2):
            base=gcd(h,*(b for w,b in children))
            t=sum(w-b for w,b in children)
            assert t>=h-base
            dec=[w for w,b in children if b<w]
            if t==h-base:
                assert dec in [[],[h]]
                eq+=1
            if len(dec)>1: assert t>h-base
            n+=1
    print("two child costs",n,"equality",eq)

def triple():
    count=0
    for k,a in product(range(2,61),range(35)):
        m=3*k-1
        u,v=k+a*m,k-1+a*(m-3)
        if v<2: continue
        assert u>v and gcd(u,v)==1
        assert (2*m-3)*u==(u+v)*m-1
        assert u%m==k and m//u==(2 if a==0 else 0)
        assert gcd(3*k,3*m)==3 and gcd(3*k,2*k)==k
        count+=1
    print("terminal arithmetic",count)
    rows=0
    for k in range(3,81):
        B=3*k
        for r in range(2,k):
            mass=B-3*r
            rho=Q(1)-Q(k-1,r)
            assert mass>0 and 3*rho+Q(B-3,r)==3
            e=r*(1-rho)
            low=3+3*(e-1)
            assert e==k-1 and low==B-3
            assert (B+1)+low-2*B==-2
            rows+=1
    print("low orbit signed sums",rows)

if __name__=="__main__":
    vertices()
    subtrees()
    triple()
    print("PASS - independent integer samples and local identities")
