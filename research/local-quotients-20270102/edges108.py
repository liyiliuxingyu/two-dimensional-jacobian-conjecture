"""Exact finite checks for G7248--7267."""
from fractions import Fraction as Q
from itertools import product
from math import gcd

def divisions():
    checked = splits = 0
    for D,l,J in product(range(2,29),range(2,43),range(1,53)):
        rwidth=Q(l*J,D*(l-1))
        rheight=Q(J,l-1)
        f=rwidth.denominator
        if (l-1)%f or f>D or l%D==0 or f*rheight%1:
            continue
        assert l*J%D==0 and J%((l-1)//f)==0 and gcd(D,J)>1
        checked+=1
        for e in {1,f}:
            for m in range(1,min(D-1,D//e)+1):
                if e==1 and f>1 and (D-m)%f:
                    continue
                k=e*(m*rwidth-rheight)
                if k.denominator!=1:
                    continue
                assert (J-k)==(D-e*m)*rwidth+(e-1)*rheight>0
                assert (k>0)==(m*l>D)
                splits+=1
    print("pre-split divisibilities =",checked,"strict drops =",splits)

def first():
    n=0
    for D,d0,f,alpha in product(range(3,18),range(2,27),range(1,7),range(4,76)):
        if alpha<=D or gcd(d0,f)!=1 or d0<=f:
            continue
        d=Q(d0,f)
        E=D*d-alpha
        if E<d: continue
        l=D*(d-1)/E
        if l<2 or l%1 or (l-1)%f: continue
        for b in range(1,int(E/d)+1):
            y=gcd(D,alpha)
            assert l%(D//y)==0 and y>b
            n+=1
    print("first edge gcd bounds =",n)

def small():
    rows=[]
    for D in (3,4):
        for l in range(2,D):
            for M in range(1,D):
                if l*M<=D: continue
                for f in range(1,D//M+1):
                    if f*M>D-1 or (l-1)%f: continue
                    assert f==1
                    # All non-affine units at d, or the one spare unit below d.
                    for below in range(D-M):
                        if below:
                            assert D==4 and M==2 and l==3
                            # Substituting 3*d'=2*d+4 forces d'>1.
                            assert all(Q(2*d+4,3)>1 for d in range(2,50))
                            continue
                        d=Q(D,D-l)
                        if d%1: continue
                        J=M*(d-1)-d
                        if J<=2:
                            assert M>=2
                            continue
                        rows.append((D,l,M,int(d),int(J)))
    assert rows==[(4,3,3,4,5)]
    print("small branches retained by stated tests =",rows)
    assert gcd(3,5)==1

def ends():
    p=[]
    for u,v in product(range(3,76),range(2,75)):
        if v>=u or gcd(u,v)>1: continue
        for s in range(1,u+1):
            if u%s and v%s: continue
            for g,Z in product(range(1,5),range(1,5)):
                if (3*(u+v)*g-1)*Z!=5*s: continue
                k=v//2
                assert (u,v,g,Z,s)==(3*k+1,2*k+1,1,1,u)
                p.append(k)
    assert p==list(range(1,25))
    print("last equation, u<=75: k from",p[0],"through",p[-1])

if __name__=="__main__":
    divisions()
    first()
    small()
    ends()
    print("PASS - necessary arithmetic only")
