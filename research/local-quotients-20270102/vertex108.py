"""Exact local tests accompanying G7268--7287."""
from fractions import Fraction as Q
from itertools import product, combinations_with_replacement
from math import gcd
from sympy import symbols, expand, diff, cancel

def basis():
    cases=branches=0
    for p,f,n,alpha in product(range(2,14),range(1,7),range(4,22),range(5,47)):
        if gcd(p,f)!=1 or p<=f or alpha<=n: continue
        H=n*p-f*alpha
        if H<p: continue
        A=pow(f,-1,p)
        B=(f*A-1)//p
        assert f*A-p*B==1
        M=A*n-B*alpha
        assert gcd(H,M)==gcd(n,alpha)
        assert (f*M-B*H,p*M-A*H)==(n,alpha)
        cases+=1
        for mu in range(1,(n-1)//f+1):
            m=n-f*mu
            i0=Q(m+B*H,f)
            assert i0%1==0 and i0+mu==M
            for t in (-4,-1,0,1,3):
                assert gcd(H,M+t*H)==gcd(n,alpha)
                assert gcd(H,-mu+t*H)==gcd(H,mu)
                assert (m+(B+t*f)*H)//f==i0+t*H
            branches+=1
    print("integral bases",cases,"origin and orbit checks",branches)

def candidates():
    pairs=[]
    for n in range(6,1000,3):
        options=[]
        for p,f in [(2,1),(3,1),(3,2)]:
            a=Q(n*p-3,f)
            if a.denominator==1 and gcd(n,int(a))==3:
                options.append((p,f,int(a)))
        for i,j in combinations_with_replacement(options,2):
            if (i[2]+j[2])%n: continue
            pairs.append((n,i,j))
    assert {n for n,i,j in pairs}=={6,9}
    print("two roots n<1000",pairs)
    possible=[]
    for n in (6,9):
        for p,f in ([(2,1),(3,1)] if n==6 else [(3,2)]):
            for m in range(1,(n-1)//f+1):
                for e in {1,f}:
                    if p==3 and e!=f: continue
                    J=Q(e*(m*(p-f)-3),f)
                    if J<2: continue
                    if J==2 and m>=2: continue
                    if m==3 and p==3 and n==6:
                        assert J==m and m%3==0
                        continue
                    if m==4 and p==3 and n==6:
                        assert sum(3-gcd(x,3) for x in (1,4,1))>2*(3-1)
                        continue
                    possible.append((n,p,f,m,J))
    assert possible==[(6,3,1,5,7)]
    print("remaining slopes after the local tests",possible)

def endpoint():
    rows=[]
    for u in range(3,90):
        for v in range(2,u):
            if gcd(u,v)!=1: continue
            for s in range(1,u+1):
                if u%s and v%s: continue
                for g,Z in product(range(1,6),repeat=2):
                    if (5*g*(u+v)-1)*Z==7*s:
                        assert g==Z==1 and s==u and 2*u==5*v-1
                        rows.append((u,v))
    assert rows and rows[0]==(7,3)
    print("arithmetic endpoints u<90",rows)

def residue():
    t,d,r,s,x,y,z,w,h=symbols('t d r s x y z w h')
    # h_local=t*(d+t) at one simple root, d is the root difference.
    a=1/d**2
    b=-2/d**3
    assert cancel(((d+t)**2*(a+b*t)-1)/t**2-(a+2*d*b+b*t))==0
    assert cancel(d**3*b)==-2
    assert expand((x+h*y)*w-(x*w-y*z)-y*(z+h*w))==0
    P=(r+s*t)/(t*(d+t))
    assert cancel(diff(P,t)*t**2*(d+t)**2-(s*t*(d+t)-(r+s*t)*(d+2*t)))==0
    print("inverse square residue",b,"and pulled-back determinant checked")

if __name__=="__main__":
    basis()
    candidates()
    endpoint()
    residue()
    print("PASS - exact identities and finite necessary tests, not existence")
