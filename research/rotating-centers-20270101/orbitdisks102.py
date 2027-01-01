"""Exact checks for G6809--6827. All displayed ranges are finite."""
from fractions import Fraction as F
from math import gcd
import sympy as sp

B,C,S,L,D,R,U,T = sp.symbols("B C S L D R U T")
def num(l):
    return D*(l-C)-(B-l)*C
assert sp.expand((S*B-1)*(L-C)+(B-L)*(S*C-1)-(B-C)*(S*L-1))==0
assert sp.expand(num(R)*(S*L-1)-num(L)*(S*R-1)
                 -(R-L)*(D*(S*C-1)+C*(S*B-1)))==0
assert sp.expand((L-C)*(D-(S*B-1)*T-(B-L)*U)
                 +(B-L)*((L-C)*U-C-(S*C-1)*T)
                 -num(L)+(B-C)*(S*L-1)*T)==0
print("Orbit elimination and comparison: 3 polynomial identities")

cases=0
for e in range(2,64):
    for c in range(1,9):
        for b in range((e+1)*c+1,(e+1)*c+25):
            l=b-e*c
            assert (b-c)<e*l and l<b-c
            for m in range(1+((b-c)//e)):
                assert m<l
            cases+=1
print("Outer orbit strict bound",cases)

data=[]
for e in range(3,30,2):
    for p in range(e,221,e):
        for q in range(2,221):
            if (2*q-1)%e or gcd(p,q)!=1:
                continue
            k=F(e*p,2*(p+q)-1)
            if k.denominator!=1:
                continue
            a=k/p
            t=e+2
            width=t-1-(p+q)*a
            lam=e-(p+q)*a
            assert t==a+2*width
            admissible=[r for r in range(2,3*t+4)
                        if (r-1)*t%r==0 and (r-1)*t//r>=e+1]
            assert admissible==[t]
            assert k<lam and 2*lam==e-a and e*lam>2
            data.append((e,p,q,int(k)))
print("Minimal candidate arithmetic before the obstruction",len(data),data[:6])

codes=0
for e in range(2,20):
    for d in range(1,e+2):
        seen=set()
        for b in range(6):
            for i in range(e):
                for j in range(max(0,d*b-i+1)):
                    code=(i+e*b,d*b-i-j)
                    assert code not in seen
                    seen.add(code)
                    if b==0:
                        assert (i,j)==(0,0)
                    if i+j>=d*b and b>0:
                        assert i+e*b>=e
                    codes+=1
print("Distinct leading monomials",codes)

w,z=sp.symbols("w z")
def moment(poly,e):
    p=sp.Poly(poly,z)
    assert p.LC()==1
    c=[p.nth(p.degree()-i) for i in range(e+1)]
    s=[0]
    for j in range(1,e+1):
        s.append(sp.expand(-j*c[j]-sum(c[i]*s[j-i] for i in range(1,j))))
    return s[e]
def weight(poly,lam):
    return max(i-lam*j for (i,j),a in sp.Poly(poly,w,z).terms() if a)
tests=0
for e in range(3,12):
    for d in range(1,e):
        for m in (2,3,4):
            if (m-1)*e*e<m*d*d:
                continue
            a=w**e+w+3
            h=z**d*(z**e-a)
            lam=F((m-1)*e,m*d)
            assert e*lam>=d
            f=h**m+h+1
            assert moment(f,e)==m*e*a
            assert weight(f,lam)==e
            loose=lam+F(1,2*m*d)
            assert weight(f,loose)<e and f.subs(z,0)==1
            g=f+(a-z**e)
            assert weight(g,lam)==e and g.subs(z,0)==1+a
            assert moment(g,e)==m*e*a
            tests+=1
print("Newton sums and strict versus boundary weights",tests)
print("Only scalar constraints and auxiliary models checked. No Keller pair inferred.")
