"""One-centre test from the expansion at infinity, independently of shape41."""
from sympy import symbols, QQ, Poly, Rational as R, groebner, expand
x,y,z=symbols('x y z')
b=[1,1,R(7,10),x,y,z]
a=[1]
for n in range(1,13):
    a.append(expand(sum((5*j-2*n)*b[j]*a[n-j] for j in range(1,min(5,n)+1))/(2*n)))
for i in range(9,13):
    print(i,len(Poly(a[i],x,y,z).terms()))
print('equations from the terms -1 to -4 of the expansion')
g=groebner(a[9:],x,y,z,domain=QQ, order='grevlex')
assert list(g)==[1]
print('Groebner basis over QQ',list(g))
