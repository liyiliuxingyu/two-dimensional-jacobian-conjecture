"""Exact symbolic identities for the three-sheeted model in G3129--3137."""
from itertools import product
import sympy as s

assert __debug__
u,v,z,a,b,c,h,L,N1,N2,C,C1,D,R=s.symbols('u v z a b c h L N1 N2 C C1 D R')
x,y=s.symbols('x y')
A=-C/N1
B=-(R-1)*A**2/L
expr=N1*B+N2*A**2/2+C1*A+D
cong=L*N2*C**2-2*L*C1*C*N1+2*L*D*N1**2-2*(R-1)*C**2*N1
assert s.cancel(2*L*N1**2*expr-cong)==0
# Taylor expansion of u^(R-1)(1-u/L) at u=L, retaining up to v^2.
first=s.expand((1+(R-1)*A*v/L)*(-A*v-B*v**2)/L)
assert first.coeff(v,2)==0 and s.cancel(first.coeff(v)+A/L)==0
# In the linear case N=a*u+b and C,D are constant.
assert s.cancel(cong.subs({N1:a,N2:0,C1:0,L:-b/a})+2*a*(b*D+(R-1)*C**2))==0
print('G3136 first and second jets, congruence and n=1 specialization: exact')
r,m,n,k,j=s.symbols('r m n k j')
M=2*n+3*k+3
R0=n+k+1
p=(r*M+1)/3
h=(r*n-1)/3
assert s.expand(r*R0-p-h)==0
assert s.expand(R0+M*h-p*n)==0
for e,t in [(M,0),(M-3,1)]:
    i=(e-n*j)/3
    assert s.expand(3*(i+R0*j+t)-M*(j+1))==0
    assert s.expand(3*(r*i+h*j+(j+1)/3)-r*e-1)==0
print('G3134-35 both gradings and extreme coefficients: exact')
for RR in range(2,26):
    X=v/u**RR
    Y=(1/u+b*X+a)/X**3
    Jac=s.diff(X,u)*s.diff(Y,v)-s.diff(X,v)*s.diff(Y,u)
    assert s.cancel(Jac-u**(2*RR-2)/v**3)==0
    # Substitute a root L and the coefficient of x from the original line.
    U=L/(1+a*L*x)
    V=x*U**RR
    A0=-a*L**(2-RR)
    B0=-(RR-1)*A0**2/L
    assert s.cancel(s.diff(U-A0*V-B0*V**2,x,1).subs(x,0))==0
    assert s.cancel(s.diff(U-A0*V-B0*V**2,x,2).subs(x,0))==0
print('G3135-37 monomial Jacobian and reverse substitution: R=2,...,25')
trials=0
for nn in range(1,101):
    if nn%3==0:
        continue
    values={3*i+nn*j for i,j in product(range(nn+1),range(3))}
    assert sum(e not in values for e in range(3*nn+1))==nn-1
    for e in range(1,3*nn+1):
        if (e+nn)%3==0:
            assert (e in values)==(e>=2*nn)
            trials+=1
print('G3131 finite check, n<=100, opposite congruence class:',trials)
print('All checks passed. These tests do not prove existence or nonexistence of a Keller pair.')
