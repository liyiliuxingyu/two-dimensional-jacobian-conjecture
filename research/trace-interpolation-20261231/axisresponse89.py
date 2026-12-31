"""Linear response at the first new shift and an independent sparse recurrence."""
from fractions import Fraction as F
from math import comb
import sympy as s
h,d,n=s.symbols("h d n")
A=3*h/(8*d)-s.Rational(3,8)+6*h/(3*h-d)-9*h/(2*h-2*d)+6*h/(h-3*d)
L=6*h/(4*d+n)-s.Rational(3,2)+6*h*(3/(h-3*d-n)+1/(h-3*d))-9*h*(2/(2*h-2*d-n)+2/(2*h-2*d))+6*h*(1/(3*h-d-n)+3/(3*h-d))

K=s.factor(L-4*d*A/(h+d))
assert s.cancel(A-9*(d+h)**4/(8*d*(3*h-d)*(h-d)*(h-3*d)))==0
assert s.cancel(K-36*h*(d+h)**3/((4*d+n)*(3*h-d-n)*(2*h-2*d-n)*(h-3*d-n)))==0
assert s.cancel(A.subs(h,8*d))==s.Rational(59049,6440)
assert s.cancel(L.subs(n,0)-4*A)==0
print("axis term",s.factor(A))
print("response after reversion",K)
print("when h=8d",s.cancel(A.subs(h,8*d)))

def check(d0,h0,n0,epsilon):
    # F_t=R0=1, R=x^d(1+epsilon*x^n). Coefficients are exact.
    top=4*d0+n0
    assert top<h0
    def rpow(k):
        return {k*d0+j*n0:F(comb(k,j)*epsilon**j)
                for j in range(k+1) if k*d0+j*n0<=top}
    R=[rpow(k) for k in range(5)]
    C=[[F(0) for _ in range(top+1)] for k in range(4)]
    C[1][0],C[3][0]=F(3,2),F(1)
    def conv(j,k,i):
        return sum((value*C[j][i-p] for p,value in R[k].items() if i>=p),F(0))
    for i in range(1,top+1):
        C[3][i]=h0*conv(1,4,i)/i
        C[2][i]=-4*h0*conv(1,3,i)/(h0-i)
        C[1][i]=3*h0*(C[3][i]-2*conv(1,2,i))/(2*h0-i)
        C[0][i]=2*h0*(C[2][i]-2*conv(1,1,i))/(3*h0-i)
    # Divide by (1+R^2)^(3/2), using (1+R^2)*U'=-3/2*(R^2)'*U.
    U=[F(1)]
    for i in range(1,top+1):
        U.append(-sum(((i+F(p,2))*v*U[i-p] for p,v in R[2].items() if i>=p),F(0))/i)
    Q=[sum((-1)**k*conv(3-k,k,i) for k in range(4)) for i in range(top+1)]
    def coeff(k):
        return sum(U[j]*Q[k-j] for j in range(k+1))
    assert coeff(0)==1
    assert not any(coeff(i) for i in (1,d0,2*d0,3*d0,4*d0-1))
    const=coeff(4*d0)
    assert const==F(A.subs({h:h0,d:d0}))
    if n0<2*d0:
        assert coeff(top)==epsilon*F(L.subs({h:h0,d:d0,n:n0}))
    else:
        val=coeff(top)
        return val,const
    return coeff(top),const

for d0,h0,n0 in [(2,16,1),(5,48,3),(12,96,1),(172,1376,1),(12,96,31)]:
    r0,c0=check(d0,h0,n0,0)
    r1,c1=check(d0,h0,n0,1)
    assert c0==c1 and r1-r0==F(L.subs({h:h0,d:d0,n:n0}))
    assert r1-r0-4*d0*c0/(h0+d0)==F(K.subs({h:h0,d:d0,n:n0}))
    print("d h n",d0,h0,n0,"constant",c0,"increment",r1-r0)
