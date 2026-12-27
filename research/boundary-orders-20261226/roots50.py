"""Exact arithmetic tests for G2177-2195. No complex root approximations."""
from math import comb, factorial, prod
from fractions import Fraction as Q
from flint import fmpz_poly
from sympy import symbols, Poly, resultant
x,z=symbols('x z')

def coeff(N,n):
    a=[Q(1)]
    for i in range(n):
        a.append(a[-1]*Q(1+N*i,N*(i+1)))
    return a

def poly(N,n):
    d=prod(1+N*j for j in range(n+1))
    c=[0]*(N*n+2)
    for j in range(n+1):
        c[1+j*N]=(-1)**j*comb(n,j)*(d//(1+N*j))
    c[0]=-sum(c)
    g=fmpz_poly(c)
    q,r=divmod(g,fmpz_poly([-1,1])**(n+1))
    assert not r and q(1) and q[0] and q.gcd(q.derivative()).degree()==0
    return q//int(q.content())

cases=0
for N in range(2,41):
    a=coeff(N,20)
    last=None
    for n in range(1,21):
        I=prod(Q(N*i,N*i+1) for i in range(1,n+1))
        assert I==sum((-1)**j*Q(comb(n,j),N*j+1) for j in range(n+1))
        for i in range(n+1):
            # coefficients of x^(Ni+1) in x P(1-x^N) and J/I
            assert I*sum(a[k]*comb(k,i) for k in range(i,n+1))==Q(comb(n,i),N*i+1)
        B=a[n]*N**(n+1)-1-sum((a[j-1]-a[j])*N**j for j in range(1,n+1))
        if n>=2:
            assert B-last==N**n*a[n-1]*((N+1)*Q(N*(n-1)+1,N*n)-2)>0
            if n==2:
                assert B==Q((N-1)**2,2)
            if n==3 and N<=3:
                assert B=={2:Q(2),3:Q(26,3)}[N]
            if n>=3 or N>=4:
                assert B**N>(1+N)**(N-1)
        last=B
        cases+=1
print("G2177, G2180 coefficients and radical-free estimates:",cases)
assert poly(2,2)==fmpz_poly([8,9,3])
assert poly(3,2)==fmpz_poly([9,13,12,6,2])
pairs=irred=0
for n in range(1,11):
    rows=[poly(N,n) for N in range(2,21)]
    rev=[fmpz_poly(list(reversed(list(p)))) for p in rows]
    for i,p in enumerate(rows):
        for g in rev[:i+1]:
            assert p.gcd(g).degree()==0
            pairs+=1
        if i+2 in (4,5,7,8,9,11,13,16,17,19) and i+2>=n+3:
            f=p.factor()[1]
            assert len(f)==1 and f[0][1]==1
            irred+=1
print("G2177 reciprocal gcd pairs:",pairs,"G2191 prime-power factorizations:",irred)
count=0
for N,n in [(5,2),(6,2),(6,3),(7,3),(8,3),(8,4),(9,4),(10,4)]:
    g=poly(N,n)
    F=sum(int(u)*x**i for i,u in enumerate(g))
    for ell in (1,2,N,N+1):
        R=Poly(resultant(F,x**(N+ell)-1-z*(x**ell-1),x),z)
        assert R.degree()==g.degree() and R.sqf_part().degree()==R.degree()
        count+=1
print("G2192 injective quotient tests via square-free resultants:",count)

# Rouché certificate: rational complex center (a+ib)/q and radius r/q.
def mul(v,w):
    a,b=v; c,d=w
    return a*c-b*d,a*d+b*c
def plus(v,w):
    return v[0]+w[0],v[1]+w[1]
def times(v,k):
    return v[0]*k,v[1]*k
def cert(N,n,a,b,q,r):
    g=poly(N,n)
    D=g.degree()
    powz=[(1,0)]
    for j in range(D):
        powz.append(mul(powz[-1],(a,b)))
    t=[]
    for j in range(D+1):
        u=(0,0)
        for k in range(j,D+1):
            u=plus(u,times(powz[k-j],int(g[k])*comb(k,j)*q**(D-k)*r**j))
        t.append(u)
    # q^D g((a+ib+r v)/q) has coefficients t in Z[i].
    lin=max(map(abs,t[1]))
    other=sum(abs(i)+abs(j) for k,(i,j) in enumerate(t) if k!=1)
    assert a*a+b*b<(q-r)**2 and 0<r<q
    assert lin>other>0
    print("N,n =",N,n,"center numerators",a,b,"q,r =",q,r,
          "linear lower bound / remainder upper bound >", (lin-1)//other)
cert(2,6,-717712524,-684206350,10**9,10)
cert(9,6,589081399,-784035238,10**9,10)
print("Both rational disks are strictly inside |x|<1, with one root each.")
