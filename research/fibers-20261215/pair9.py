"""Finite checks in G121i-l; k denotes K_M^2."""
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("enable assertions")

for first in (1,3,4):
    p=F(first,6)-1
    q=F(7-first,6)-1
    det=p*q-1
    assert det<0
    assert 0<p/det<1
    print("G121i", first,7-first,"projection of K",p/det)
    if first==3:
        assert (p+q-2)/det==F(17,5)
rows=[]
for k in (-1,0):
    for i in range(2,15,2):
        d=14+k-i
        a,b=5-i//2,11+d-i//2
        if i<=2*d+1 and 17>5*a and (17-5*a)*(68-5*b)>(34-5*i)**2:
            rows.append((k,i,d,a,b))
assert rows==[(-1,8,5,1,12)]
print("G121j",rows)
for a in (1,3,5):
    b=15-2*a
    x,y,z,u=17-5*(5-a),17-5*a,17-5*(5-(a+b)//2),17-5*b
    det=(z-u)*(x*(z+u)-2*y*y)
    print("G121j",a,a,b,"leading entry",x,"determinant",det)
    assert (x>0 and det>0)==(a==5)
    if a==3:
        assert det==-2500

def basis(n,m,p,d,q=0):
    deg=[m*i + p*j + q*k for i in range(3)
         for j in range(d) for k in range(n//(3*d))]
    assert len({v%n for v in deg})==n
    return deg
assert 2 not in basis(6,4,9,2)
assert 6 not in basis(12,8,18,2,3)
print("G121k restrictions:",basis(6,4,9,2),basis(12,8,18,2,3))
print("G121l approximate root degrees:",[(6*36-3*9-3*(4*r-3))//3 for r in (13,14)])
