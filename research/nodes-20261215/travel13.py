"""G183. Expand (160a) in new variables and check the error valuations.
Python 3 with SymPy, with assertions enabled. No sampling of valuations.
"""
import sympy as sp

if not __debug__:
    raise RuntimeError("Enable assertions")

a,b,k,z,d,r,c,h,T,U,V,w = variables = sp.symbols("a b k z d r c h T U V w")
# theta(a)=2V, theta(b)=3b+z, theta(c)=2T, theta(h)=h+2U.
x=k+a+b
tx=2*V+3*b+z
s=c+h+a*x+r*w**2
ts=2*T+h+2*U+2*V*x+a*tx+2*r*w**2
P=(-3*s**2 + s*(2*ts-2*x*tx+d*w+6*x**2-3*k*x)
   -x**2*ts+x**3*tx-2*d*w*x**2-r*d*w**3-3*x**4+3*k*x**3-k*r*w**2*x)
Q=P.subs({b:-b,z:-z,h:-h,U:-U,w:-w}, simultaneous=True)
f=sp.expand((P+Q)/2)
g=sp.expand((P-Q)/2)
M=k*g+b*f


def valuation(n):
    t=abs(int(n))
    assert t>0
    return (t & -t).bit_length()-1


def critical(F, target, strengthened=False):
    # k=1. a,V have valuation >1. Other weights affine in m in (0,1].
    terms=sp.Poly(F.subs(k,1), *variables, domain=sp.ZZ).terms()
    for mon,coef in terms:
        A,B,K,Z,D,R,C,H,t,u,v,W=mon
        vals=[]
        for m in (0,1):
            value=valuation(coef)+A+v+Z*(2*m if strengthened else 1)
            value+=m*(D+R+C+H+t+u-target)
            vals.append(value)
        assert min(vals)>=0 and (vals[1]>0 or A+v), (mon,coef,vals)
    return len(terms)


def lower(F,target):
    # The closed lower boundary has vertices (p,y)=(0,1),(1/2,1/2).
    # Evaluate twice the weight. All growth coefficients of p,y are nonnegative.
    terms=sp.Poly(F, *variables, domain=sp.ZZ).terms()
    for mon,coef in terms:
        A,B,K,Z,D,R,C,H,t,u,v,W=mon
        for P,Y in ((0,2),(1,1)):
            vals=[2*(valuation(coef)+Z+m*(C+H+t+u-target))
                  +Y*(A+v)+P*K+(2+5*sp.Rational(P,3))*D+(2+4*sp.Rational(P,3))*R for m in (0,1)]
            assert min(vals)>=0, (mon,coef,vals)
            # Equality at m=1 requires one strict valuation margin,
            # or the vertex p=0 with a positive k power.
            assert vals[1]>0 or A+v+D+R or (P==0 and K), (mon,coef,vals)
    return len(terms)


def pure(F):
    # A=0. Every term in the error either beats nu(H) or beats 1+p.
    terms=sp.Poly(F.subs({a:0,V:0}),*variables,domain=sp.ZZ).terms()
    for mon,coef in terms:
        A,B,K,Z,D,R,C,H,t,u,v,W=mon
        # u denotes (theta(H)-H)/2, whose valuation is at least nu(H).
        const=valuation(coef)+2*Z+D+R+C+t
        if H+u:
            assert const+H+u-1>0 or K, (mon,coef)
        else:
            assert const>=1 and 3*K+5*D+4*R>=3 and (
                const>1 or D+R or K>1), (mon,coef)
    return len(terms)


def main():
    u=h+2*U
    m0=((1+6*b**2+b**4)*z-3*b*(c**2+h**2)+b*r**2*w**4
        +(1+b**2)*(3*h-u)-2*b**2*u+6*b*c-(3+b**2)*b*2*T
        -2*d*w*(1+3*b**2)+d*w*(c+b*h)-2*b*(1+b**2)*r*w**2)
    m1=(b**4+6*b**2*k**2+k**4-a**2*b**2-a**2*k**2)*z-3*b*(c**2+h**2)-2*b**3*T
    print("G183a error terms",critical(M-m0,2),critical(f-c-b*h,1,True))
    print("G183b error terms",lower(g+b**2*h,1),lower(M-m1,2))
    print("G183c error terms",pure(g+b**2*u-3*b*c*k))
    u,P0,P1=sp.symbols("u P0 P1")
    G=u*P1/(P0+u*P1)
    numer=sp.cancel(G+u*sp.diff(G,u)-G**2).as_numer_denom()[0]
    assert sp.Poly(numer,u,P0,P1,modulus=2).is_zero
    print("G183c rational identity mod 2 passed")


if __name__=="__main__":
    main()
