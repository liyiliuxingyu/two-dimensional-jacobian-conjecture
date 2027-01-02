"""Weighted coefficient certificates and quartic obstruction, G7308--7327."""
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial, prod
from itertools import product
import sympy as sy
from sympy.polys.matrices import DomainMatrix

@lru_cache(None)
def vectors(n,first,k):
    if n<0:
        return ()
    if first==k:
        return ((n//k,),) if n%k==0 else ()
    return tuple((j,)+v for j in range(n//first+1)
                 for v in vectors(n-j*first,first+1,k))

def add(m,v):
    return tuple(x+y for x,y in zip(m,v))

def formula(k,i,w,p):
    beta=(2+i*pow(k,-1,p))%p
    out={}
    for v in vectors(w,2,k):
        num=prod(beta-z for z in range(sum(v)))
        den=prod(factorial(z) for z in v)
        out[v]=num*pow(den,-1,p)%p
    return out

def recurrence(k,i,limit):
    # H Y' = a H' Y where H=1+a2 t^2+... and Y=H^a.
    beta=2+Q(i,k)
    out=[{(0,)*(k-1):Q(1)}]
    for n in range(1,limit+1):
        row={}
        for j in range(2,min(n,k)+1):
            factor=((beta+1)*j-n)/n
            for v,b in out[n-j].items():
                key=list(v)
                key[j-2]+=1
                key=tuple(key)
                row[key]=row.get(key,Q(0))+factor*b
        out.append(row)
    return out

def inputs(k,p):
    blocks=[]
    for i in [-1,1,2]:
        beta=2+Q(i,k)
        assert beta.denominator!=1
        # R=k, D=1. Inverse series coefficients -1,1,2 are nonzero.
        rows=recurrence(k,i,3*k)
        for j in range(1,k-1-(i+1)):
            w=2*k+i+j
            row=rows[w]
            direct=formula(k,i,w,p)
            residue={v:b.numerator*pow(b.denominator,-1,p)%p for v,b in row.items()}
            assert direct==residue
            blocks.append((w,i,row,direct))
    return blocks

def modrank(rows,p):
    piv={}
    for r in rows:
        c=[x%p for x in r]
        for i,b in enumerate(c):
            if b:
                if i not in piv:
                    piv[i]=[(x*pow(b,-1,p))%p for x in c]
                    break
                for j in range(i,len(c)):
                    c[j]=(c[j]-b*piv[i][j])%p
    return len(piv)

def checkmatrix(k,w,blocks,p):
    cols={v:i for i,v in enumerate(vectors(w,2,k))}
    modrows=[]
    rational=[]
    for u,i,poly,fp in blocks:
        for m in vectors(w-u,2,k):
            r=[0]*len(cols)
            a=[0]*len(cols)
            for v,b in poly.items():
                idx=cols[add(m,v)]
                a[idx]=sy.Rational(b.numerator,b.denominator)
                r[idx]=fp[v]
            rational.append(a)
            modrows.append(r)
    r1=modrank(modrows,p)
    r2=DomainMatrix.from_Matrix(sy.Matrix(rational)).to_field().rank()
    rownum={(5,30):95,(5,32):119,(6,30):175,(6,32):236}
    assert len(rational)==rownum[k,w] and r1==r2==len(cols)
    print("k, weight, rows, columns, rank mod 1009, rank Q =",k,w,len(rational),len(cols),r1,r2)

def quartic(p):
    t,x,a,b,c=sy.symbols("t x a b c")
    def trunc(j,degree,A):
        v=A*t**2+b*t**3+c*t**4
        return sy.expand(sum(sy.binomial(Q(j,4),i)*v**i for i in range(degree//2+1)))
    gap=trunc(7,9,a)
    assert sy.expand(gap.coeff(t,8)*2048/7-(5*a**4-48*a*a*c-48*a*b*b+192*c*c))==0
    assert sy.expand(gap.coeff(t,9)*512/7-b*(5*a**3-24*a*c-4*b*b))==0
    phi=8*b**4-80*b**2+5
    H=x**4+x**2+b*x+c
    c0=(5-4*b**2)/24
    assert sy.expand(3*gap.coeff(t,8).subs({a:1,c:c0})*1024/7-phi)==0
    def operator(j):
        f=trunc(j,j,1)
        Y=sum(f.coeff(t,l)*x**(j-l) for l in range(j+1))
        return sy.expand(H*Y.diff(x)-sy.Rational(j,4)*H.diff(x)*Y)
    L,M,Z=operator(9),operator(10),H.diff(x)
    def reduced(y):
        return sy.rem(sy.cancel(y.subs(c,c0)),phi,b,domain=sy.QQ)
    def column(f):
        poly=sy.Poly(sy.rem(f,H,x),x)
        return [reduced(poly.nth(i)) for i in range(4)]
    mat=sy.Matrix([column(y) for y in [L**3,M**2,M*Z,Z**2]]).T
    det=reduced(mat.det(method="domain-ge"))
    assert sy.gcd(det,phi,b,domain=sy.QQ)==1
    coeff=[sy.Rational(det.coeff(b,j)) for j in range(4)]
    mod=[int(r.p)*pow(int(r.q),-1,p)%p for r in coeff]
    assert mod==[507,0,134,0]
    assert sy.gcd(507+134*b**2,phi,b,modulus=p)==1
    print("quartic determinant remainder =",det)
    print("mod 1009 low to high",mod,"gcd over Q and mod 1009 = 1")

def powers():
    y,u,v=sy.symbols("y u v")
    assert sy.expand(3*y**4*u-2*y**3*v-y*(3*y**3*u-2*y**2*v))==0
    rows=0
    for q,a in product([1,2],range(100)):
        beta=Q(1+3*a,4+11*a)
        assert (4*q+1)*beta>q
        for j in range(4*q,4*q+3):
            assert (j+7-4*q)%2!=(j%2)
            rows+=1
    print("critical derivative multiplier = lambda; jet tests =",rows)

if __name__=="__main__":
    p=1009
    assert sy.isprime(p)
    for k in [5,6]:
        eq=inputs(k,p)
        print("gap weights and indices",[(w,i) for w,i,_,_ in eq])
        for w in (30,32):
            checkmatrix(k,w,eq,p)
        assert all(30%d==0 or 32%d==0 for d in range(2,k+1))
    quartic(p)
    powers()
    print("PASS - weighted ideal and quartic certificates for the specified families")
