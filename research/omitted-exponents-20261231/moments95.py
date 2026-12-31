"""Local first forms and the two degrees. No Keller map is asserted."""
import sympy as sp

x, y, e, s, b = sp.symbols("x y e s b", nonzero=True)
L = b*(e+s*(e-1))
nu = 1/(b*e)
F = e*x*(y-1)/(s*(e-1))
dF = sp.diff(F,x) + sp.diff(F,y)*s*y/x    # y=x**s
dlogH = L/x+b*s*y/(x*(y-1))
assert sp.cancel(dF-nu*dlogH*F-1) == 0
J0 = sp.expand(e*L-b*e**2)
assert sp.expand(J0-s*b*e*(e-1)) == 0
print("symbolic differential residual = 0; J0 =", J0)
for e0,s0 in [(2,3),(3,2),(3,5),(4,3),(5,4)]:
    v = 1-(1-x**s0)**(e0-1)
    assert sp.Poly(v,x).terms()[-1][0] == (s0,)
    z = sp.symbols('z')
    den = z**(s0*(e0-1))
    num = (z**s0-1)**(e0-1)
    assert sp.degree(num-den,z) == s0*(e0-2)
    print("e s D k_N deg(Q) nonconstant-difference =",e0,s0,e0,
          s0*(e0-1),sp.degree(den,z),bool(sp.degree(num-den,z) > 0))
