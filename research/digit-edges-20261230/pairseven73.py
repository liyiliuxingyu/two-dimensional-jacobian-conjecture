"""Check the two graph identities and the ramified quadratic projection."""
from fractions import Fraction
import sympy as s


def check():
    one=[(h,a,v) for h in range(2,5) for a in range(1,h)
         for v in range(1,5) if h-a>=2+5-h and v-Fraction(3,4)<1]
    assert one==[(4,1,1)]
    assert [(h,t) for h in range(2,6) for t in range(2,6) if h*t<=5]==[(2,2)]
    print("One-match (h,a,last)",one,"; repeated (h,t)",(2,2))
    b,w,d,k,T,q,r,u=s.symbols("b w d k T q r u",nonzero=True)
    for L in range(2,13):
        # d != 0. Choose D as the truncation of k/(b-d).
        D=-sum(k*b**i/d**(i+1) for i in range(L))
        f=b**L*w-D
        g=(b-d)*w+k/d**L
        assert s.expand(b**L*g-(b-d)*f-k)==0
        jac=s.diff(f,b)*s.diff(g,w)-s.diff(g,b)*s.diff(f,w)
        assert s.expand(jac-L*b**(L-1)*g+f)==0
        F=L*k/(L*d-(L-1)*b)
        G=F/(L*b**(L-1))
        W=(F+D)/b**L
        assert s.cancel(g.subs(w,W)-G)==0
        assert s.cancel(jac.subs(w,W))==0
        # d = 0. The old missing differential gave exactly k as error.
        g=b*w+q
        f=b**(L-1)*g-k
        jac=s.diff(f,b)*s.diff(g,w)-s.diff(g,b)*s.diff(f,w)
        assert s.expand(jac-(L-1)*b**(L-1)*g)==0
        assert s.expand(L*b**(L-1)*g-f-jac)==k
        assert f.subs(b,0)==-k and g.subs(b,0)==q
    print("11 nonzero shifts and 11 contractions, including the lost k")
    for l in range(2,12):
        P=1+sum(i*b**i for i in range(1,l+1))
        D=(P**2-4*b**(2*l+1))/4
        x=T-P.subs(b,T**2)/(2*T**(2*l))
        assert s.expand((b**(2*l)*x**2+b**l*P*x+D).subs(b,T**2))==0
        g=(T**2+q*x**2+r*x+u)**2-(x**2+1)
        poly=s.Poly(s.expand(g)*T**(8*l),T)
        assert poly.nth(0)==q**2/16
        assert poly.nth(1+2*l)==-q**2/2
        assert all(poly.nth(i)==0 for i in range(1,1+2*l,2))
    print("10 quadratic covers; leading even and first odd coefficients")
    print("Exact local checks only.")


if __name__=="__main__":
    check()
