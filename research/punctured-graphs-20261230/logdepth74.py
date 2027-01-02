"""Direct weighted division and a check of the edge poles. See G4596-4598."""
from collections import Counter
from fractions import Fraction as Q
from math import prod
from pathlib import Path
import sys
from flint import fmpz_poly as Poly, nmod_poly as NP

if not __debug__:
    raise RuntimeError("Enable assertions")
if __file__=="<stdin>":
    sys.path.insert(0,"research/digit-edges-20261230")
else:
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"digit-edges-20261230"))
from polygon73 import predicted
from wronskian73 import polynomial,theta,order,z


def low(f,p,s):
    a,b=s.numerator,s.denominator
    val=10**12
    coeff={}
    for i,x in enumerate(f):
        if not x:
            continue
        v=order(x,p)
        w=v*b+i*a
        if w<=val:
            if w<val:
                coeff={}
                val=w
            coeff[i]=int((x//p**v)%p)
    assert coeff
    return val,coeff


def residue(d,p,e,shift):
    f=NP([],p)
    for j,x in d.items():
        a,b=divmod(j-shift,e)
        assert a>=0 and not b
        f[a]=x
    return f


def data(n,p,u,s):
    ell=order(s.denominator,p)
    P=p**ell
    S=0
    gamma=1
    budget=Q(0)
    for i in range(ell):
        c,d=divmod((n//(p**i))%p,2)
        h=p//2+d
        b=pow(4*u,-1,p)*(-1)**i
        beta=pow(b,h,p)*prod(d-j for j in range(2*h) if j!=d)
        beta*=pow(prod(range(c+1,c+h+1)),-1,p)
        gamma=gamma*(-2*h*beta)%p
        S+=h*p**i
        budget+=1-h*(p**i*s-(p**i-1)//(p-1))
    assert gamma and 0<S<P and budget>0
    return P,S,gamma,budget


def test(n,p,u,f,s):
    # Divide z^S theta(F) by F in order of increasing weight. Do not
    # use a block expansion to construct the quotient or the remainder.
    P,S,gamma,budget=data(n,p,u,s)
    a,e=s.numerator,s.denominator
    B=P*a//e+3
    r=(p**B)*z**S*theta(f)
    val,h=low(f,p,s)
    base=min(h)
    target=val+S*a+B*e+int(budget*e)
    count=0
    while True:
        t,g=low(r,p,s)
        if t>=target:
            break
        j=min(g)-base
        q,b=divmod(t-val-j*a,e)
        assert 0<j<P and q>=0 and b==0
        unit=g[min(g)]*pow(h[base],-1,p)%p
        assert g=={m+j:x*unit%p for m,x in h.items()}
        r-=unit*p**q*z**j*f
        count+=1
    assert t==target
    # Compare the entire pole part modulo the reduced edge polynomial.
    assert (min(g)-base)%e==0
    shift=min(base,min(g))
    d=residue(h,p,e,base)
    aux=residue(g,p,e,shift)
    x=NP([0,1],p)
    rhs=gamma*(e//P)*x**(1+(base-shift)//e)*d.derivative()
    assert (aux-rhs)%d==0 and d.gcd(aux).degree()==0
    return count


def example():
    n,p=71,11
    s=Q(1,p)
    f,g=[polynomial(n,x,p) for x in (1,-1)]
    w=2*(1+p*z)*(theta(f)*g-f*theta(g))+2*z*f*g
    h=[]
    for poly in f,g,w:
        val,d=low(poly,p,s)
        h.append(residue(d,p,p,min(d)))
    b=h[0].gcd(h[1])
    assert b==NP([3,0,1],p)
    assert h[2]%(b**3)==0 and h[2].degree()==6
    assert f.gcd(g).degree()==0
    print("n=71 p=11: reduced gcd x^2+3; its cube divides reduced W; rational gcd degree 0")


def main():
    for p in [5,7,11,13]:
        totals=Counter()
        for n in list(range(2,95))+[2*p**2-1,2*p**2,2*p**2+1,p**2+p//2]:
            for u in (1,-1):
                f=polynomial(n,u,p)
                for s,e,_,digit in predicted(n,p):
                    if e%p:
                        continue
                    totals["terms"]+=test(n,p,u,f,s)
                    totals["first" if digit>=0 else "second"]+=1
        print("p",p,"first",totals["first"],"second",totals["second"],
              "quotient terms",totals["terms"])
    for n in [251,252,312,627,637,1252,1277]:
        for s,e,d,j in predicted(n,5):
            if e%125==0:
                print("depth",order(e,5),n,str(s),"quotient terms",test(n,5,2,polynomial(n,2,25),s))
    example()


if __name__=="__main__":
    main()
