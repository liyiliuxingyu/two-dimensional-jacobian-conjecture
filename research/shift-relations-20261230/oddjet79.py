"""Check the universal first two odd terms, in local rational test charts only."""
from sympy import symbols, expand, diff, cancel, integrate, Poly
from math import gcd
T,X,c=symbols("T X c")

# In s=1/b, T= -c s^-4 + s^-2 + P(2s).
# Local parameter t at infinity is chosen by T=-c t^-4.
t,z=symbols("t z")
Q=-c*(2+t**2*z)**5/5+16*c*(2+t**2*z)-4*t**2*(2+t**2*z)**3/3
assert Poly(expand(Q-128*c/5+32*t*t/3),t).rem(Poly(t**4,t)).is_zero

count=0
for N in [1,2,3,4,6,9,15]:
    assert gcd(4*N,4*N-3)==gcd(N,3)
    assert gcd(4*N-3,4*N-1)==1
    for P in [0*X, 2*X+3, X**3-X+2, X**4+5]:
        F=T*X**5/5-4*X**3/3+16*c*X-integrate(P*X**4,X)
        assert expand(diff(F,X)-((T-P)*X**4-4*X**2+16*c))==0
        # At fixed T=w+P(X), V=T^N and U=F/(N*T^(N-1)).
        Vw=N*T**(N-1)
        Vx=Vw*diff(P,X)
        U=F/Vw
        assert cancel(Vw*(diff(U,X)+diff(P,X)*diff(U,T))-Vx*diff(U,T)-
                      ((T-P)*X**4-4*X**2+16*c))==0
        # Match T=-c t^-4 through the first correction of s=t+O(t^3).
        s0=t-t**3/(4*c)
        rel=expand(-c+s0**2+P.subs(X,2*s0)*s0**4+c*(1-t**2/(4*c))**4)
        assert Poly(rel,t).rem(Poly(t**4,t)).is_zero
        y=expand(F.subs({T:-c/t**4,X:2*s0}))
        assert Poly(y-128*c*t/5+32*t**3/3,t).rem(Poly(t**5,t)).is_zero
        count+=1
print("local rational charts",count,"orders 4N-3 and 4N-1 confirmed")
print("N=3,6,9,15 also test the possible cubic ambiguity after only one term")

# Poles and Riemann-Hurwitz identities, including a cancellation at an A-root.
j,z=symbols("j z")
N=2*(j+z)
d=6*j-2+3*(2*z+1-j/2)
n=2*j+(2*z+1-j/2)
# n=deg(discriminant), add 1 for infinity when n odd; no +1 when even.
for parity in [0,1]:
    twice_g_minus_two=n+parity-4
    pole_count=2*j+2-parity
    assert expand(twice_g_minus_two+2*d-(4*N+d-pole_count))==0
q=symbols('q')
assert expand((2*q-2)+2*(6*q+3)-(4*(2*q+1)+6*q))==0
print("two parity cases and scalar Riemann-Hurwitz counts: exact")
