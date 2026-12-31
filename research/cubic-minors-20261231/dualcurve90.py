"""Exact critical-value discriminants, with constant and multiple-root tests."""
from functools import lru_cache
from sympy import Poly, QQ, Matrix, discriminant, symbols
from sympy.polys.rings import ring
from hashlib import sha256
A,x,z,t=ring("x,z,t",QQ)
a,b=symbols("t b")
def run(P,Q,label):
    m,l=Q.degree(x),P.degree(x)
    assert m>3 and 3*l<2*m and Q.LC==1
    Fx=-3*P.diff(x)*z-Q.diff(x)
    Fxx=Fx.diff(x)
    Hess=6*z*Fxx-9*P.diff(x)**2
    value=-Q-2*P*z-t*x
    replaceX=(Fx-t+m*x**(m-1))/m
    @lru_cache(None)
    def mon(i,j):
        if j>=2:
            r=P
            j-=2
        elif i>=m-1:
            r=replaceX
            i-=m-1
        else:
            return x**i*z**j
        return sum((c*mon(i+u,j+v)*t**k for (u,v,k),c in r.terms()),A.zero)
    def reduce(poly):
        return sum((c*mon(i,j)*t**k for (i,j,k),c in poly.terms()),A.zero)
    def mat(poly):
        cs=[]
        for j in range(2):
            for i in range(m-1):
                col=reduce(x**i*z**j*poly)
                vec=[0]*(2*(m-1))
                for (u,v,k),c in col.terms():
                    vec[u+(m-1)*v]+=c*a**k
                cs.append(Matrix(vec))
        return Matrix.hstack(*cs)
    assert not reduce(Fx-t)
    char=mat(value).charpoly(b).as_expr()
    df=Poly(discriminant(char,b),a,domain=QQ)
    hf=Poly(mat(Hess).det(method="domain-ge"),a,domain=QQ)
    assert df.degree()==4*m*(m-2)+3*l
    assert hf.degree()==2*m+l-4
    quotient=df.monic().exquo(hf.monic()**3)
    assert quotient.degree()==2*(2*m-3)*(m-2)
    factors=quotient.sqf_list()[1]
    assert all(ex%2==0 for fac,ex in factors)
    candidates=[(fac.degree(),ex,str(fac.as_expr())) for fac,ex in factors
                if ex>=(m-1)*(m-2)]
    print(label,"degrees",df.degree(),hf.degree(),quotient.degree(),
          "possible slopes",candidates)
    print("quotient",sha256(str(quotient.as_expr()).encode()).hexdigest())
    if label in ("F6","F8"):
        base=Poly(char.subs(a,0),b,domain=QQ)
        assert quotient.nth(0)==0
        print("zero-slope check",base.sqf_list())
        number=27 if m==4 else 1660753125
        denominator=65536 if m==4 else 4
        assert base==Poly(b**2-QQ(number,denominator),b,domain=QQ)**(m-1)
        assert candidates==[(1,2*(m-1)*(m-2),"t")]

run(x**2+QQ(3,64),x**4+QQ(9,8)*x**2,"F6")
run(5*x**3-450*x**2+12825*x-111375,
    x**5-12150*x**3+850500*x**2-22416750*x+QQ(422364375,2),"F8")
run(A.one,x**4-2*x**2+x,"constant")
run(x**2,x**4+x,"repeated")
run((x-2)**3,x**5+x**2+1,"triple")
run((x-1)**2*(x+2)**2,x**7+3*x**4+x**2+1,"two double")
