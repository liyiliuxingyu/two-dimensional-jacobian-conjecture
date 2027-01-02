import sympy as s
z,a,b,c,k=s.symbols('z a b c k')
R=z**3+a*z**2+b*z+c
P=R**5-5*R**3+5*R
D=z**7
for i in range(14,7,-1):
    D+=s.expand(P-z*D**2).coeff(z,i)*z**(i-8)/2
L=s.expand(z*D**2-P)
polys=[s.Poly(L.coeff(z,i),a,b,c).clear_denoms()[1].as_expr() for i in range(7,1,-1)]
D=s.expand(D)
gb=s.groebner(polys,a,b,c,domain=s.QQ,order='grevlex')
assert [p.as_expr() for p in gb.polys]==[a*a-4*b,c*c-4]
for i in (1,0):
    if i==1:
        assert gb.reduce(L.coeff(z,i))[1]==0
print('Eliminating the coefficients of degrees 2 through 7, for m=5,d=3')
print('R=z^3+a z^2+b z+c, D monic of degree 7')
print('Groebner basis over QQ:',[p.as_expr() for p in gb.polys])
print('Linear coefficient modulo the ideal: 0')
print('Nonconstant linear residual excluded in this degree only.')
