"""Exact audits for G243–246, including rational test families, not Keller examples."""
from math import gcd
from itertools import product
import sympy as S

if not __debug__:
    raise RuntimeError("Assertions required")

t,y,u,v,w,z,Y=S.symbols("t y u v w z Y")


def bracket(a,b):
    return S.cancel(S.diff(a,t)*S.diff(b,y)-S.diff(a,y)*S.diff(b,t))


def monic():
    count=0
    # Over t!=0 only. The source excludes a fiber. The implicit norm is monic.
    for n,ell,c in product((2,3,4,5,7),(2,3,5), (0,1)):
        lam=t**ell
        tau=c+t**(1-ell)/(1-ell)
        a=lam*y
        f=a**n+tau
        g=f**2+a
        assert bracket(f,g)==1
        p=lam**n
        R=S.cancel(lam*tau)
        assert S.cancel(R.diff(t)-p.diff(t)*R/(n*p))==1
        # Reduction of v-g modulo f-u before taking the resultant.
        H=S.cancel(S.resultant((f-u)/p, v-u**2-a, y))
        assert S.cancel(H-((v-u**2)**n+tau-u))==0
        J=S.cancel(H.subs({v:Y**(2*n)+Y+w*Y**(1-n),u:Y**n}, simultaneous=True))
        assert S.cancel(S.limit(J,Y,S.oo)-n*w-tau)==0
        assert S.cancel(S.limit(H,t,S.oo)-((v-u**2)**n+c-u))==0
        assert S.cancel((H-S.limit(H,t,S.oo))*t**(ell-1))==1/S.Integer(1-ell)
        assert S.degree(R,t)==(ell if c else 1)
        count+=1
    print("G245–246 Jacobian, ODE, norm, first coefficient and specialization",count)


def profiles():
    num=0
    for h in range(1,13):
        for j in range(2,10):
            # R has j+1 distinct roots, derivative 1 at zero and -j elsewhere.
            # Use h a multiple of j, P0 = (t^j - 1)^((j+1)*h/j).
            if h%j:
                continue
            R=t*(1-t**j)
            P0=(t**j-1)**((j+1)*h//j)
            assert S.cancel(R.diff(t)-R*P0.diff(t)/(h*P0))==1
            W=S.cancel(R**h/P0)
            assert S.cancel(W.diff(t)*R-h*W)==0
            assert S.limit(W,t,S.oo)!=0
            assert S.degree(S.denom(W),t)==h
            assert S.degree(S.numer(S.cancel(W-S.limit(W,t,S.oo))),t)==h-j
            num+=1
    print("G245 multiple high roots, ODE and local order at infinity",num)


def initial():
    # Arbitrary finite Laurent initial data. Compute the actual norm via resultant.
    # For n=6, some exponents are negative. Clear the denominator before elimination.
    count=0
    for n,j in [(2,2),(3,3),(4,2),(6,2),(6,3),(6,-2),(8,4),(9,3),(10,2)]:
        h=gcd(n,abs(j))
        J=1-n
        A=S.Symbol("A")
        # z^n=Y^n. The product of the n roots z is (-1)^(n+1)*Y^n.
        expr=(Y**j+w*Y**J)*z**(-J)-z**(j-J)-A
        res=S.resultant(z**n-Y**n,expr,z)
        norm=S.expand(res/(((-1)**(n+1)*Y**n)**(-J)))
        powers=[s.as_powers_dict().get(Y,0) for s in S.Add.make_args(norm)]
        high=max(powers)
        assert high==h*J+(n-h)*j
        f=S.expand(norm).coeff(Y,high)
        c=f.coeff(w,h)
        assert c and S.expand(f-c*(w**h-A**h))==0
        if h>1:
            assert S.gcd(S.Poly(f.subs(A,1),w),S.Poly(f.subs(A,1).diff(w),w)).degree()==0
            assert S.gcd(S.Poly(f.subs(A,0),w),S.Poly(f.subs(A,0).diff(w),w)).degree()==h-1
        count+=1
    print("G246 direct conjugate norms, incl. negative exponents and collisions",count)


if __name__=="__main__":
    monic()
    profiles()
    initial()
