"""Two independent lattice counts, with and without taking invariants."""
from math import gcd, comb
from fractions import Fraction as F
import sympy as sp

def weights(p,s,j):
    out=[0]*j
    for q in range((p+1)//2):
        pole=(p-2*q)*(2*p-1)-p
        assert pole>0
        full,tail=divmod(pole,j)
        for h in range(s):
            for l in range(j):
                out[l]+=full
            for d in range(tail):
                out[(h+s*(q-d))%j]+=1
    return out

def components(p,s,j):
    k=p//j
    g=gcd(2*p-1,s)
    R=(p-1)*(k*s-g)
    local=extra=0
    for i in range(s):
        for b in range(p):
            if (i-s*b)%j:
                continue
            d=((2*p-1)*i+s*b)//(p*s)
            local+=(p-1)*d
            extra+=comb(p-1,2)-max(0,2*b-p-1)
    return R,local,extra

def direct(p,s,j):
    # Reduce all columns of v^b z^i (sqrt(X)-v^p) modulo regular terms.
    X=[{} for _ in range(j)]
    highest=p*(2*p-1)-p
    c=F(1)
    series=[]
    for q in range(1,p+1):
        c*=F(3-2*q,2*q)
        series.append(c)
    for h in range(s):
        for i in range(p):
            for b in range(highest):
                l=(h+s*(i-b))%j
                col={}
                for q in range(1,p-i+1):
                    d=p+b-(2*p-1)*q
                    if d<0:
                        power=h+s*(q+i)
                        assert (power-s*d)%j==l
                        col[(power,d)]=series[q-1]
                basis=X[l]
                while col:
                    r=max(col)
                    a=col[r]
                    if r not in basis:
                        basis[r]={u:x/a for u,x in col.items()}
                        break
                    for key,x in basis[r].items():
                        col[key]=col.get(key,0)-x*a
                        if not col[key]:
                            del col[key]
    return list(map(len,X))

def residual(p):
    a=sp.Symbol("a")
    n=2*p-1
    G=sp.Poly(sum(sp.binomial(sp.Rational(n,2),i)*a**(n-2*i+1)*(1-a*a)**i
                  for i in range(p+1))-a,a,domain=sp.QQ)
    H=G.exquo(sp.Poly((a-1)**(p+1),a,domain=sp.QQ))
    assert H.degree()==p-1 and H.gcd(H.diff()).degree()==0
    assert all(H.eval(u)!=0 for u in (-1,0,1))
    # Multiplication by a removes the only possible negative power
    # through cost p-2. Check the ranks in Q[a]/H.
    for b in range(p):
        cols=[]
        score=0
        for d in range(p-1):
            for L in range(d+1):
                u=(b+L)//p
                r=d-2*L+u
                if r<0:continue
                assert u<=1
                P=sp.Poly(a**(1+r-u)*(1-a*a)**L,a,domain=sp.QQ).rem(H)
                cols.append([P.nth(i) for i in range(p-1)])
            rank=sp.Matrix(cols).rank()
            score+=p-1-rank
        assert rank==p-1 and score==comb(p-1,2)-max(0,2*b-p-1)
    return H

def jac(p,s):
    v,z=sp.symbols("v z")
    X=v**(2*p)+v*z**s
    n=2*p-1
    Y=sum(sp.binomial(sp.Rational(n,2),i)*v**((p-i)*n)*z**(i*s)
          for i in range(p+1))
    J=sp.expand(X.diff(z)*Y.diff(v)-X.diff(v)*Y.diff(z))
    c=-p*s*sp.binomial(sp.Rational(n,2),p)
    assert J==c*z**((p+1)*s-1)

for p in range(2,11):
    H=residual(p)
    for s in (1,2,5):
        jac(p,s)
    if p<=4:
        print("p",p,"residual monic",H.monic().as_expr())
print("Jacobians 27, residual polynomials 9, filtered rank profiles 54")
count=checked=diff=0
for p in range(2,31):
    for s in range(1,36):
        for j in range(1,p+1):
            if p%j or gcd(s,j)!=1:continue
            k=p//j
            e=(p+1)*s
            c=(e-1)%j
            B=weights(p,s,j)
            if p<=6 and s<=5:
                assert direct(p,s,j)==B
                checked+=1
            tau=[B[l]+B[(c-l)%j]-e*k+sum(i%j==l for i in range(e))
                 for l in range(j)]
            assert min(tau)>=0 and sum(tau)==2*sum(B)-e*(p-1)
            R,d,glue=components(p,s,j)
            D=R+2*(d+glue)
            assert D==2*k*(e-1)*(p-1)+k-1-2*B[c]
            if B[c]!=B[0]:diff+=1
            if (p,s,j) in [(3,2,3),(5,4,5),(6,5,3),(8,7,4)]:
                print((p,s,j),"weight",c,"lambda",B,"tau",tau,
                      "ram/individual/glue/D",(R,d,glue,D))
            count+=1
print("independent negative-power reductions",checked)
print("exact arithmetic comparisons",count,"wrong with invariant length",diff)
