"""Local tests of the companion trace obstruction, not tests of existence."""
from sympy import symbols, gcd, Poly, expand, together, cancel, diff, factor, rem
from sympy import Rational as R, invert, binomial
x,c,t,w,h,q,r=symbols("x c t w h q r")
C=x**3+2*x**2+3*x+4
assert expand((x-1)**2*C-(x**5-5*x+4))==0
d=rem((x-1)**2*(x+2)*invert(3*(1-x**4),C),C)
assert gcd(d,C)==1
eq=c*((x-1)-(x**5-1)/5)+t*((x**5-1)/5-(x**3-1)/3)
assert expand(eq).diff(x).subs(x,1)==0 and eq.subs(x,1)==0
assert cancel(rem(expand(diff(eq,t)+diff(eq,x).subs(t,0)*d/c),C,x))==0
tr=3*d.coeff(x,0)-2*d.coeff(x,1)-2*d.coeff(x,2)
assert tr==0
print("c times the close correction modulo C:",d,"trace",tr)

u,v=symbols("u v")
c2=h*v+binomial(h,2).expand(func=True)*u**2
c3=h*(h-1)*u*v+h*(h-1)*(h-2)*u**3/6
assert expand(6*(h-1)*u*c2-6*c3-h*(h-1)*(2*h-1)*u**3)==0

N,M=2*q+1,3*q+1
rho=(4*q+1)*r**2+6*r-3
i=N/2-3/(2*r)
assert cancel(4*r**2*((i-q+1)**2-3*(q+1))+3*rho)==0
print("middle slots: factor 2h-1; high cubic exception:",factor((i-q+1)**2-3*(q+1)))

# Normalized B_q=1. Compute in QQ[r] modulo the top coefficient equation.
def work(k):
    n,m=2*k+1,3*k+1
    mod=Poly(rho.subs(q,k),r,domain='QQ')
    def red(e):
        a,b=together(e).as_numer_denom()
        return (Poly(a,r,domain='QQ')*invert(Poly(b,r,domain='QQ'),mod)).rem(mod).as_expr()
    f=red(1/(n*r))
    v=R(-2,k)
    e=red((n*f*v-2)/m)
    P=x*x-2*x+1+f
    Q=(x-1)**3+v*(x-1)**2+r*(x-1)+e
    J=Poly(expand(n*P*diff(Q,x)-m*diff(P,x)*Q-x**4),x)
    assert all(red(a)==0 for a in J.all_coeffs())
    a=1+f
    l=Q.subs(x,0)
    # Keep the projected leading polynomial sparse, for large degrees too.
    F=(a+(r-f)*w**n)**2*(a-f*w**n)-w*(l-v*a*w**k-(e-v*f)*w**m)**2
    D={j:red(vv) for (j,),vv in Poly(expand(F),w).terms()}
    assert set(D)<={0,1,k+1,n,m+1,2*n,3*n}
    assert all(Poly(D[j],r,domain='QQ').gcd(mod).degree()==0 for j in [0,3*n])
    derivatives=[red(sum(t*binomial(j,i) for j,t in D.items())) for i in range(7)]
    assert derivatives[:5]==[0]*5
    # The other solution at w=1 occurs exactly when r=-1 (k=2).
    overlap=Poly(derivatives[5],r,domain='QQ').gcd(mod)
    assert overlap==Poly(r+1,r,domain='QQ').gcd(mod)
    assert Poly(derivatives[6],r,domain='QQ').gcd(overlap).degree()==0
    if overlap.degree():print("extra projected root at one:",k,overlap.as_expr())
    for j in range(1,3*k+1):
        if j==n:continue
        # Numerator after removing the known factors h(h-1)u/a.
        if j>2*k:
            assert Poly(red(3*a+2*(R(j,n)-2)),r,domain='QQ').gcd(mod).degree()==0
        if j>k:assert 4*(j-3*k)-3>-8*k-5
        else:assert 4*(j-k)-1>-8*k-5
    return n,m
test=[2,3,4,5,6,8,11,20,41,123]
for k in test:work(k)
print("leading systems, both roots (including split quadratics):",test)
print("projected constant and degree, multiplicity at least five, all required slots: verified")
