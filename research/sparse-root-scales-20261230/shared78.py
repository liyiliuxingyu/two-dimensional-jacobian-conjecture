"""Two exact tests for shared zeros in the linear and quadratic cases."""
from math import comb,factorial
from sympy import symbols,Poly,QQ,Matrix,expand,resultant,cancel
x,u,t,d=symbols("x u t d")
def M(n):
    return sum((-1)**k*comb(n,k)*factorial(n+k)//factorial(n)*t**(n-k)
               for k in range(n+1))
A,B=M(4),M(3)
assert A==t**4-20*t**3+180*t**2-840*t+1680
assert B==t**3-12*t**2+60*t-120

def check(f,g,y,c):
    r=Poly(resultant(f,g,y)/c,d,domain=QQ)
    assert r.degree()==12 and r.LC()>0
    h=Poly(cancel(r.as_expr().subs(d,1/(1+x))*(1+x)**12),x,domain=QQ)
    assert len(h.all_coeffs())==13 and all(a>0 for a in h.all_coeffs())
    print("shifted descending",*h.all_coeffs())
    # Independently evaluate the norm via multiplication modulo f
    # at thirteen rational points.
    F=Poly(f,y,domain=QQ)
    for i in range(13):
        D=QQ.to_sympy(QQ(i,12))
        G=Poly(g.subs(d,D),y,domain=QQ)
        cols=[(G*Poly(y**k,y,domain=QQ)).rem(F) for k in range(4)]
        N=Matrix(4,4,lambda a,b:cols[b].nth(a))
        assert expand(N.det()*F.LC()**3-c*r.eval(D))==0
    print("independent multiplication determinant points",13)
check(A,B.subs(t,(1-d/4)*t),t,QQ(675,4096))
v=(4-d)*u
q=v**3-3*v**2+6*v-6
check(32*u**4-32*u**3+24*u**2-12*u+3,q,u,27)
