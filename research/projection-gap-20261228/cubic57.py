"""Polynomial identities for G3090, G3100-3101. Exact in Q[r,T,Y]."""
from sympy import symbols, factor, cancel, prod, factorial, discriminant, resultant
r, T, Y, h = symbols("r T Y h")

def binom(a, n):
    return prod(a-j for j in range(n))/factorial(n)

def coefficient(n):
    return sum(binom(r,n-j)*binom(n-j,j)*T**j for j in range(n//2+1))

def verify(label, expr, expected):
    assert cancel(expr-expected)==0, label
    print(label,factor(expr))

f=cancel(coefficient(6)/binom(r,3))
v=cancel(coefficient(5)/binom(r,3))
verify("P6",f,T**3+3*(r-3)*T**2/2+(r-3)*(r-4)*T/4+(r-3)*(r-4)*(r-5)/120)
verify("P5",v,3*T**2+(r-3)*T+(r-3)*(r-4)/20)
q=2*h-1
rho=(5*h-3)/q
verify("G290",960*q**3*f.subs({T:(Y+q)/(4*q),r:rho}),
       15*Y**3-45*Y**2-15*(4*h-3)*Y-(8*h-5)*(4*h-3))
verify("disc f",discriminant(f,T),(r-4)*(r-3)**2*(2*r-5)**2*(2*r-3)/400)
verify("norm Tv",resultant(f,T*v,T),
       (r-5)*(r-4)**2*(r-3)**3*(2*r-3)**2*(2*r-1)/720000)
K=resultant(f,Y-T*v,T)
disc=discriminant(K,Y)
verify("disc K",disc,
       7**6*(r-4)**3*(r-3)**8*(2*r-5)**2*(2*r-3)**3*(4*r-11)**2/3600000000)
verify("disc K(h)",disc.subs(r,rho),
       -7**6*h**8*(2*h+1)**2*(3*h-1)**3*(4*h-3)**3/(3600000000*(2*h-1)**18))
