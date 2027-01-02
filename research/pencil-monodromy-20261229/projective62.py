"""G3639-41. Tangent test in Q(U,V)[Z], with squarefree input checks."""
import sympy as s
from sympy.polys.matrices import DomainMatrix

U,V,Z=s.symbols("U V Z")
F=s.QQ.frac_field(U,V)

def as_poly(P):
    return s.Poly(P,Z,domain=F)

def tangent(P):
    f=as_poly(P)
    n=f.degree()
    if n<1:
        raise ValueError("nonconstant univariate polynomial required")
    if f.gcd(f.diff()).degree()!=0:
        raise ValueError("pass the squarefree part first")
    dz=f.diff().as_expr()
    data=[dz,Z*dz,Z**2*dz,s.diff(P,U),s.diff(P,V)]
    rows=[]
    for expr in data:
        rem=as_poly(expr).rem(f)
        rows.append([F.from_sympy(rem.nth(i)) for i in range(n)])
    return DomainMatrix(rows,(5,n),F)

def test(label,P,want):
    T=tangent(P)
    rank=T.rank()
    print(label,"degree",T.shape[1],"rank",rank)
    assert rank==want
    if T.shape==(5,5) and rank==5:
        print(" determinant",s.factor(F.to_sympy(T.det())))
    return T

def moved(P):
    # Simultaneous parameter-dependent fractional linear coordinate change.
    assert as_poly(P).degree()==5
    return s.expand(sum(a*(Z-U)**j*(1+V*Z)**(5-j)
                        for (j,),a in as_poly(P).terms()))

constant=Z**5-1
one=Z**5+U*Z+V
two=Z**5+Z**3+U*Z+V
for label,f,rank in [("constant",constant,3),("one",one,4),("two",two,5)]:
    test(label,f,rank)
    test(label+" moved",moved(f),rank)
T=tangent(one).to_Matrix()
assert (s.Matrix([[0,1,0,4*U,5*V]])*T).is_zero_matrix
assert s.factor(F.to_sympy(tangent(two).det())).subs(U,s.Rational(3,10))==0
test("mixed",(Z**2-U)*two,5)
try:
    tangent(two**2)
except ValueError as ex:
    print("repeated input rejected:",ex)
else:
    raise AssertionError("repeated factor accepted")
