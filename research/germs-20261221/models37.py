"""Check the polynomial models directly in Q[s,v], and lift from the axis."""
from math import comb
from sympy import symbols, Poly, QQ, diff, expand, binomial, Rational, resultant

s, v = symbols("s v")


def jac(a,b):
    return Poly(diff(a,s)*diff(b,v)-diff(a,v)*diff(b,s),s,v,domain=QQ)


for n in range(2,9):
    for e in range(2,10):
        if (e-1)%n == 0:
            continue
        a = v**n+s*v
        b = expand(sum((-1)**i*comb(e-1,i)*(v**(n-1)+s)**(e-1-i)
                       *v**((n-1)*i)/(n*i-e+1) for i in range(e)))
        assert expand(jac(a,b).as_expr()-s**(e-1)) == 0
        assert Poly(b.subs(s,0),v).monoms() == [((n-1)*(e-1),)]
        delta=(n-1)*e-n
        res=Poly(resultant(diff(a,v),diff(b,v),v),s)
        assert res.monoms() == [(delta,)]
    print("one step, N =",n,"checked through e = 9")


def fracpow(a,l,n,limit):
    # a(0,v)=v^n. Differentiate a^(l/n) with respect to s at fixed v.
    az=Poly(a,s)
    assert az.nth(0)==v**n
    b=[v**l]
    for i in range(1,limit+1):
        total=sum(((l+n)*j-i*n)*az.nth(j)*b[i-j]
                  for j in range(1,min(az.degree(),i)+1))
        b.append(expand(total/(i*n*v**n)))
    return b


def test(h,d):
    e=(d*(2*h+1)+1)//2
    a=(v**2+s)**2+s**h*v
    c=(-1)**((d-1)//2)*binomial(d-Rational(1,2),d)
    eta=-c/binomial(e-Rational(3,2),e-1)
    p,q=fracpow(a,4*d-2,4,e),fracpow(a,2*e-3,4,e)
    coeff=[expand(x+eta*y) for x,y in zip(p,q)]
    b=Poly(sum(s**i*coeff[i] for i in range(e)),s,v,domain=QQ).as_expr()
    expected=c*(Rational(1,2*e)-1)
    assert Poly(expand(v**3*coeff[e]),v).nth(0)==expected
    j=jac(a,b)
    assert min(i for i,k in j.monoms())==e-1
    assert j.coeff_monomial(s**(e-1))==4*e*expected
    n0=(2*d-1)*(2*h+1)
    for f,g,ord0 in [(a,b,n0),(diff(a,v),diff(b,v),n0-e)]:
        res=Poly(resultant(f,g,v),s)
        assert min(i for i, in res.monoms())==ord0
    print("two steps, h D e =",h,d,e,"eta =",eta,"K(0,0) =",4*e*expected,
          "I Delta =",n0,n0-e)


for h,d in [(2,1),(2,3),(3,3),(4,3),(2,5),(3,5),(5,5),(3,7)]:
    test(h,d)
