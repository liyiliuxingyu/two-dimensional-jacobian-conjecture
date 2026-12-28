"""Separate d=1 resultant from three coefficients (G2212-2213)."""
import sympy as S
from math import comb
a,b,c,N,X,Y,T=S.symbols("a b c N X Y T")

def falling(n,k):
    return S.prod(n-i for i in range(k))/S.factorial(k)

def coeff(j):
    # [t^(N-j)] of (x-c/x)*(x+(a+b)+c/x)^(N-1), x=t-a
    return S.factor(sum(
        falling(N-1,k)*comb(k,i)*(a+b)**(k-i)*c**i*(-c)**e
        *falling(N-k-i-2*e,j-k-i-2*e)*(-a)**(j-k-i-2*e)
        for k in range(j+1) for i in range(k+1) for e in range(2) if k+i+2*e<=j))
D=[coeff(j) for j in range(5)]
for n in [7,8,10,13,35]:
    for av,bv,cv in [(1,1,2),(2,-1,3),(-5,0,7)]:
        num=((T-av)**2-cv)*((T-av)*(T+bv)+cv)**(n-1)
        exact=S.Poly(S.div(num,(T-av)**n,T)[0],T)
        for j in [2,3,4]:
            assert D[j].subs({N:n,a:av,b:bv,c:cv})==exact.nth(n-j)
assert S.expand(D[2]-((N-1)*(N-2)*b*b/2-(N-1)*a*b+(N-2)*c))==0
B=a+1
# Variables X,Y stand for rho^(N-2),rho^(N-3); T for rho^(N-4).
L=N-2+X
C=(N-1)*(a-(N-2)/2)
assert S.cancel((D[2]+X*c).subs({b:1,c:C/L}))==0
A3=S.cancel((D[3]+Y*B*c).subs({b:1,c:C/L})*L)
A4=S.cancel((D[4]+T*(B**2*c+c**2)).subs({b:1,c:C/L})*L**2)
assert S.degree(A3,a)==2 and S.degree(A4,a)==3
# The symbolic elimination only needs the unperturbed values.
p=S.Poly(A3.subs({X:0,Y:0}),a)
q=S.Poly(A4.subs({X:0,T:0}),a)
R=S.resultant(p.as_expr(),q.as_expr(),a)
H=4*N**4-47*N**3+129*N**2-128*N+40
expected=N**2*(N-3)*(N-1)**5*(2*N-1)*H*(N-2)**3/1728
assert S.cancel(R-expected)==0
print("d=1 symbolic resultant:",S.factor(R))
print("quartic shifted to 10:",S.expand(H.subs(N,N+10)))
assert all(i>0 for i in S.Poly(H.subs(N,N+10),N).all_coeffs())
for n,prime,w in ((7,7,2),(8,2,6),(9,3,2)):
    z=int(expected.subs(N,n))
    assert z%prime**w==0 and z%prime**(w+1)!=0
    print("N =",n,"prime =",prime,"valuation =",w)
assert 2**((10-3)*(10-4))>8*10**10
print("All independent checks passed.")
