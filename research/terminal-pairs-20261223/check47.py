"""Recompute coefficient identities in G1842-1857. Run with assertions enabled."""
from itertools import product
from math import gcd
import sympy as sp

p,q,h,L,x = sp.symbols("p q h L x")
P,Q,U,Z = [sp.Function(s)(x) for s in ("P","Q","U","Z")]
dif = lambda a: a.diff(x)
K = L*(p*dif(P)*Q-q*P*dif(Q))
D = dif(P)*U+q*L*P*Z
T = dif(Q)*U+p*L*Q*Z
raw = p*L*dif(D)*Q+(p*L-h)*dif(P)*T-(q*L-h)*D*dif(Q)-q*L*P*dif(T)
assert sp.expand(raw-K.diff(x)*U-K*(U.diff(x)+((p+q)*L-h)*Z))==0
print("two scales L and h in the linearized Jacobian: exact")

a,b,t,u = sp.symbols("a b t u")
num = (1-t*u)*(1-2*t*a+t*t)-(1-t*a)*(1-2*t*u+t*t)
assert sp.expand(num-(u-a)*t*(1-t*t))==0
assert sp.rem(a*(1-t*(a*a-b*b))-2*t*a*b*b-(1-t)*a, a*a+b*b-1,a)==0
print("strict real-part comparison and rotation: polynomial identities")

cases=large=0
for A,C in product(range(3,36),range(2,34)):
    c = A+C+1
    k = 2*c-1
    for L in sp.divisors(gcd(C,2*A*A-1)):
        L = int(L)
        for r in range(21):
            d,tau = 2*L+k*r,L+c*r
            if gcd(d,L)!=1:
                continue
            q,p = sorted([(A*d-tau)//L,C*d//L])
            if gcd(p,q)!=1:
                continue
            m,l = k*q//d,k*p//d
            assert {k*q%d,k*p%d}=={0,1}
            assert {m,l}=={k*C//L,(k*A-c)//L}
            D = m+l
            assert m<l and D*L==2*(c-1)**2-1 and D%m and gcd(D,30)==1
            assert D//gcd(m,D)>c
            assert d*(2*c-3)-r==2*(q+p)*L
            for ell in range(1,min(2*A-2,2*C-2),2):
                s0 = (c*(ell+1)-1)//L
                if min(A,C)<=ell+1:
                    assert 2*s0>=m
                i = ((ell+1)*tau+L-1)//L
                j = 0
                n = c*i+j
                b = 2*n+ell+1-i
                v = n*d-tau*b
                assert 0<=v<i*L
                assert (k*(p+q)-b)*L < k*((p+q)*L-v)
            large += (L>1)
            cases+=1
print("rotation and integer bounds in the stated box:",cases,"including L>1:",large)

# Exact polynomial divisibility for every subset of mu_D at the tested orders.
def rem(a,phi):
    work = a.copy()
    for j in range(len(work)-1,len(phi)-2,-1):
        lead=work[j]
        if lead:
            for i,v in enumerate(reversed(phi)):
                work[j-i] -= lead*v
    return work[:len(phi)-1]

cases=nontrivial=0
for D in range(1,14):
    phi = {d:list(reversed([int(v) for v in sp.cyclotomic_poly(d,x,polys=True).all_coeffs()]))
           for d in sp.divisors(D)}
    for i in range(1,1<<D):
        T = [(i>>j)&1 for j in range(D)]
        v = next(j for j in range(1,D+1) if any(rem(T,phi[D//gcd(j,D)])))
        assert D%v==0
        assert all(a%v==0 for a in rem(T,phi[D//v]))
        nontrivial += v>1
        cases += 1
print("first nonzero power sums in Z[X]/Phi, D<=13:",cases,"index >1:",nontrivial)
