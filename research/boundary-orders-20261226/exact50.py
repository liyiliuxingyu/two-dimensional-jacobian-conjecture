"""Finite, exact stress tests; the inequalities for unbounded parameters are proved in the notes."""
from fractions import Fraction as Q
from math import prod, comb, factorial
from itertools import product
from flint import fmpz_poly as Pol
from random import Random
rnd=Random(2203)
X=Pol([0,1])
def val(a,p):
    if not a:
        return float("inf")
    a=abs(int(a))
    i=0
    while not a%p:
        a//=p
        i+=1
    return i

# G2193 scaled integrality by dividing by a monic polynomial
jets=0
for p in (2,3,5,7):
    for n in range(2,22):
        N=(n+3)*p
        num=[factorial(n)//factorial(i)*prod(1+N*j for j in range(i)) for i in range(n+1)]
        for ell in (1,2,5):
            F=((Pol(num)**ell)-factorial(n)**ell)//X
            for k in (1,n-1,n*ell-1):
                points=[1+i*p**10 for i in range(k)]
                B=prod(X-i for i in points)
                D=F%B
                assert D.degree()<k
                assert val(D(0),p)>=0 and (F-D)%B==0
                assert k*val(N,p)+ell*val(factorial(n),p)<ell*(n*val(N,p)+val(factorial(n),p))
                jets+=1
print("G2193 monic remainders with p-adically close nodes:",jets)

# G2200 common-denominator check, including repeated poles and cancellations
balls=nonzero=strong=0
for p in (2,3,5,7):
    for m in range(2,11):
        for i in range(22):
            centers=[rnd.randrange(4) for _ in range(2)]
            nodes=[centers[j%2]+p**rnd.randrange(3,22)*rnd.randrange(-15,16) for j in range(m)]
            if i%5==0: nodes[0]=nodes[1]
            if i%3==0: nodes[-1]=0
            weights=[rnd.randrange(-30,31) for j in range(m-1)]
            weights.append(-sum(weights) if i%2 else rnd.randrange(2,38))
            B=prod(X-z for z in nodes)
            E=sum(w*(B//(X-z)) for z,w in zip(nodes,weights))
            M0=min((val(i,p) for i in list(E)),default=float("inf"))
            for center in set(centers+[0,1,2,3]):
                dist=[val(z-center,p) for z in nodes]
                for k in (1,3,5,7,9,13,21,43):
                    total=sum(w for d,w in zip(dist,weights) if d>Q(k,2))
                    assert 2*val(total,p)>=2*M0-(m-1)*k
                    balls+=1
                    nonzero+=bool(total)
                    strong+=bool(2*M0>(m-1)*k and total)
print("G2200 disk sums:",balls,"nonzero:",nonzero,"nonzero with positive lower bound:",strong)

# G2197,G2203 evaluate the full y^(N*n+2) coefficient divided by rho.
# The formal data meet the isolated valuation and integrality hypotheses of G2203.
# They are NOT solutions of the full two-chart equations.
checks=0
for N,n,p in ((7,4,7),(8,5,2),(11,8,11),(20,8,2),(20,8,5),(22,9,11)):
    J=6 if N==n+3 else 9
    j=N*n+2
    w=n*val(N,p)+val(factorial(n),p)
    for L in (1,4,19,48):
        a=1
        lam=a+p**L
        mu=p**(1+L//J) if L!=4 else 0
        f=[1]
        for i in range(1,j+1):
            f.append(lam*f[-1]+(mu-a)*mu**(i-1))
        f=Pol(f)
        assert all(val(f[k],p)==L for k in range(J,j+1))
        # Kronecker substitution: encode z^s y^h by X^(s*(j+1)+h).
        R=[1]+[rnd.randrange(-7,7) for i in range(N-1)]
        integrand=[0]*((N+1)*(j+1))
        for i,v in enumerate(R):
            integrand[i*(j+1)+i]+=v
            integrand[N*(j+1)+i]-=v
        C=Pol(integrand)**n
        power=Pol([1])
        mod=X**(j+1)
        result=Q(0)
        for s in range(N*n+1):
            power=(power*f)%mod
            coeff=sum(int(C[s*(j+1)+i])*int(power[j-i]) for i in range(n*(N-1)+1))
            term=Q(coeff*p**(s*w),s+1)
            if s:
                assert val(term.numerator,p)-val(term.denominator,p)>L
            result+=term
        assert val(result.numerator,p)-val(result.denominator,p)==L
        checks+=1
print("G2203 full rational coefficients:",checks)

def check_bounds():
    count=0
    for d,n,r in product(range(1,10),range(1,71),range(1,8)):
        N=d*(n+1)+2
        m=N-d
        K=N*n+1
        H=(N+1)*(N*r+1)
        assert H+1>K+n
        if n>=4:
            for u in range(1,15):
                A=u+1
                f=(u-1)*(d*u-2)+2*A*(d*u-1)-m*A*(A-1)
                assert f==(3*d-m)*u*u+(d-m-4)*u<0
                H2=(u*N+1)*(N*r+1)
                assert d*r*u<3 or H2+1>3*K
                assert d*r*u<2 or H2+1>2*K
                if H+1<=3*(n*(N-1)+1) and d<=2:
                    J=3*d+3
                    assert J<=n+2 and J<N
                    assert (1<<((N-J)*n))>2*N*(1 if d==1 else (N-2)**9)
        for k in range(1,m):
            B=n*(N-k)+1
            if d==1:
                assert k%2 or B%2==1
                assert 2*((2*N+1)*(N+1)+1)>4*B
        count+=1
    return count
print("G2187-2206 parameter checks:",check_bounds())
