"""Saturate the x=0 binary equations by the spurious common linear factor."""
from sympy import symbols, Poly, resultant, factor, primerange
from curved36 import pair

def check():
    if not __debug__:raise SystemExit("enable assertions")
    y,n=symbols("y n")
    R=[]
    for i,row,den in pair(5):
        assert not any(a>0 for a,j in den.roots())
        F=Poly(sum(sum(int(r)*n**j for j,r in enumerate(f.coeffs()))*y**b
                     for (a,b,c),f in row.items() if not a),y,n)
        assert F.degree(y)==i
        R.append(F)
    T=2*n*(3*n+5)*y-3*n-1
    H=(3*n+1)**4*(3*n**2+5*n-1)**3
    g=Poly(T*H,y,n)
    D,E=(f.exquo(g) for f in R)
    print("removed common factor",factor(g.as_expr()))
    print("degrees in y",D.degree(y),E.degree(y))
    h=Poly(resultant(D.as_expr(),E.as_expr(),y),n)
    print("resultant degree",h.degree())
    assert h.degree()==221
    # Each factor has its own modular test, so irreducibility of the returned
    # factors need not be trusted. Verify their product in Z[n].
    constant,factors=h.factor_list()
    t=Poly(constant,n)
    for f,k in factors:
        t*=f**k
        if f.degree()==1:
            r=-f.nth(0)/f.nth(1)
            assert not (r.is_integer and r>=1)
            print("linear root, multiplicity",r,k)
            continue
        coeff=[int(c) for c in f.all_coeffs()]
        for p in primerange(2,2000):
            def val(x):
                r=0
                for c in coeff:r=(r*x+c)%p
                return r
            if all(val(x) for x in range(p)):
                print("degree, multiplicity, no residue root modulo",f.degree(),k,p)
                break
        else:raise AssertionError("no short modular test")
    assert h==t and constant
    print("product verified, no positive integer root")

if __name__=="__main__":check()
