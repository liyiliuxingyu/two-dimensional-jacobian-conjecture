"""Exact tests for projection of the formal root and for the two-sheet calculation.

Synthetic Laurent series are only regression tests, not polynomial Keller maps.
"""
from fractions import Fraction as Q
from math import lcm
from itertools import product
from collections import Counter
import sympy as S

if not __debug__:
    raise RuntimeError("Assertions required")


def plus(a,b,t=1):
    c=Counter(a)
    for i,v in b.items():
        c[i]+=t*v
    return {i:v for i,v in c.items() if v}


def mul(a,b):
    c=Counter()
    for i,ai in a.items():
        for j,bj in b.items():
            c[i+j]+=ai*bj
    return {i:v for i,v in c.items() if v}


def series_product(a,b):
    c=[{} for _ in range(6)]
    for i,u in enumerate(a):
        for j,v in enumerate(b):
            if i+j<=5:
                c[i+j]=plus(c[i+j],mul(u,v))
    return c


def root_at_infinity(roots,q):
    one=[{0:1}]+[{} for _ in range(5)]
    coeff=one
    for r in roots:
        coeff=series_product(coeff,[{0:1},plus({},r,-1)])
    out=[{0:1}]
    for k in range(1,6):
        power=one
        for _ in range(q):
            power=series_product(power,out)
        out.append(plus({},plus(coeff[k],power[k],-1),Q(1,q)))
    power=one
    for _ in range(q):
        power=series_product(power,out)
    assert power==coeff
    return out


def projection(ms,q,s):
    # z = h**N. Use the exact variable h to clear all Laurent exponents.
    ds=[Q(4) if m==1 else Q(5-m,m)-Q(1,m*s) for m in ms]
    N=lcm(*(d.denominator for d in ds))
    assert sum(ms)==5 and all((1+d)*(1+m)>5 for m,d in zip(ms,ds))
    centers=[]
    roots=[]
    for i,(m,d) in enumerate(zip(ms,ds)):
        E=int(d*N)
        a={N:i,0:2*i-3}
        for j in range(1,int(d)+1):
            if j<d:
                a[-j*N]=i+j+1
        centers.append(a)
        roots.extend(plus(a,{-E:k+1,-E-1:1-k*k}) for k in range(q*m))
    # Independent computation in t. Truncate the whole root only once.
    coeff=root_at_infinity(roots,q)
    assert len(coeff)==6
    for i,c in enumerate(coeff):
        assert max(c,default=-1)<=i*N
    tests=0
    for d,a,m in zip(ds,centers,ms):
        for xi in (-3,0,1,7,11):
            t=plus(a,{-int(d*N):xi})
            val={}
            for c in coeff:
                val=plus(mul(val,t),c)
            assert max(val,default=0)<= (0 if m==1 else Q(N,s))
            tests+=1
    return tests


def formal_tests():
    n=0
    for ms,s,q in [
            ([1,1,1,2],3,2),([1,2,2],3,2),([1,2,2],7,4),
            ([1,1,3],2,2),([1,1,3],5,5),([1,1,3],8,3),
            ([1,4],5,5),([1,4],9,7)]:
        n+=projection(ms,q,s)
    print("G259 simultaneous exact Laurent evaluations",n)


def two_sheet():
    L,X=S.symbols("L X")
    E,F=S.Function("E")(L),S.Function("F")(L)
    W=(X**2+E*X+F)/L**5
    A,C=S.Function("A")(L,W),S.Function("C")(L,W)
    c=S.symbols("c")
    det=(A+c*X).diff(L)*C.diff(X)-(A+c*X).diff(X)*C.diff(L)
    X0=-E/2
    assert S.simplify(det.subs(X,X0)+c*S.diff(C.subs(X,X0),L))==0
    assert S.cancel(W.subs(X,-X-E)-W)==0
    assert S.expand(X**2+(-X-E)**2).coeff(X,2)==2
    print("G260 involution and derivative on the quadratic critical locus OK")
    # Differential test using t=T+a(z) and (T,z)=(1/L,X/L).
    K,J=S.symbols("K J")
    T=1/L
    z=X/L
    t=T+K*z+J
    assert S.cancel(z**2*(t.diff(L)*z.diff(X)-t.diff(X)*z.diff(L))+X**2/L**5)==0
    count=0
    for s in range(2,300,3):
        p=(4*s+1)//3
        r=(2*s-1)//3
        assert s+r>p or (s,p,r)==(2,3,1)
        vec=[(i,k) for i in range(6) for k in range(6-i) if s*k-r*i<=1]
        assert [(i,k) for i,k in vec if k>=2]==[(3,2)]
        assert 5*s+1>5
        count+=1
    print("G260 weighted monomials and pole bounds",count)


def further_checks():
    n=0
    for q,b in product(range(2,250),range(3)):
        p=2*q-1
        assert 6*q-b>2*p+4-b
        n+=1
    print("G259 double-cover inequalities",n)
    # A rank-zero example, independent of the preceding branches.
    x,t=S.symbols("x t")
    for k in range(3,27):
        f=x*t+t**k
        g=x**2+S.Rational(2*k,k-2)*x*t**(k-1)+S.Rational(k*k,(k-2)*(k-1))*t**(2*k-2)
        assert S.expand(f.diff(x)*g.diff(t)-f.diff(t)*g.diff(x))==-2*x**2
        assert S.expand(g.subs(x,-t**(k-1)))!=0
    print("local corank-two warning examples",24)


if __name__=="__main__":
    formal_tests()
    two_sheet()
    further_checks()
