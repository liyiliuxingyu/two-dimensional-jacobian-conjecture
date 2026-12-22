"""Exact certificate for the normalized degree-24 cover and its trace in G1492."""
import sympy as s

x, A, B = s.symbols("x A B")
h = (1,0,80724,5243216,2185050686,387524187936,23859648960004,
     6021520774789904,229237494370279657)
d = (1,0,121086,7864824,5721212595,898726308192,145511553522036,
     34680420440110608,3012103250577095799,522721905965329938400,
     51564964599330654570222,2389026348685639440092856,229794672679280140586703733)

def poly(a):
    return s.Poly.from_list(a, gens=x).as_expr()

H, D = poly(h), poly(d)
c = s.expand(2*D.diff(x)*H-3*D*H.diff(x))
assert c == -3055831358108445939130132710946309366874112
assert s.degree(D**2-H**3,x) == 5
print("Wronskian",c)
print("H high to low mod 23", [e%23 for e in h])
F = A*H/2-(A*x+B)*H.diff(x)
E = s.div(s.expand(F*F)/4,H,x)[0]
R = s.Poly(s.expand(F**3-2*F*E*H),A,B)
cols = [H*(x**j).diff(x)-3*x**j*H.diff(x) for j in range(19)]
cols += [R.coeff_monomial(A**(3-j)*B**j) for j in range(4)] + [H**3,x*H**3]
assert max(s.degree(g,x) for g in cols) == 25

def column(g):
    G = s.Poly(g,x)
    return [G.nth(i) for i in range(26)]

M = s.Matrix([column(g) for g in cols]).T
assert M.shape == (26,25)
assert all(s.denom(e) in (1,2,4,8,16) for e in M)
# Modular check and an independent determinant in characteristic zero.
to23 = lambda v: int(s.numer(v))*pow(int(s.denom(v)),-1,23)%23
N = M[:25,:]
value = int(N.applyfunc(to23).det(method="domain-ge"))%23
assert value == 18
print("First 25 rows, determinant mod 23", value)
d0 = N.det(method="domain-ge")
assert d0 != 0 and to23(d0) == value
print("Exact determinant, numerator digits",len(str(abs(s.numer(d0)))))
print("All exact checks passed.")
