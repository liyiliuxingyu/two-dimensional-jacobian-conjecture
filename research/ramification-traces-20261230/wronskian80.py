"""Compute the alternating determinant without adjoining any roots."""
from itertools import permutations
from sympy import symbols, Poly, Matrix, expand, diff, discriminant, degree, cancel, Rational

t,w,c=symbols("t w c")
rel=c*t**4-t**2+w
assert expand(discriminant(rel,t)-16*c*w*(4*c*w-1)**2)==0
D=2*w*(1-4*c*w)
E=t*(1-c*t**2-2*c*w)
assert Poly((2*t-4*c*t**3)*E-D,t,domain="QQ(c,w)").rem(
    Poly(rel,t,domain="QQ(c,w)")).is_zero

def calculate(q,p,C):
    # These inputs are chosen just for the Wronskian, not the scalar ODE.
    B=w**p if q==p else w**p*(1+2*w**(q-p))
    G=3-4*C*w+5*w**2-2*w**(2*q+1)
    N=2*q+1
    f=G+4*(1-C*t**2)-4*t*(1-C*t**2)*B
    h=rel.subs(c,C)
    den=D.subs(c,C)
    num=E.subs(c,C)
    A=[]
    for a in range(4):
        f=expand(den*diff(f,w)+num*diff(f,t)-a*diff(den,w)*f)
        f=Poly(f,t,domain="QQ[w]").rem(Poly(h,t,domain="QQ[w]")).as_expr()
        A.append([f.coeff(t,i) for i in range(4)])
    det=Matrix(A).det(method="domain-ge")
    # Omega = det * Vandermonde(t_i) / D^10.  The missing factor is
    # proportional to sqrt(w)*(1-4*C*w), since c is a constant.
    assert det!=0
    numerator=cancel(det*(1-4*C*w)*w**(4-p)*(1-4*C*w)**5/den**10)
    poly=Poly(numerator,w,domain="QQ")
    assert poly.degree()==4*q+1-p
    print("q,ord B,c",q,p,C,"degree",poly.degree(),
          "extra orders at 0 and w*",min(i for i, in poly.monoms()),
          min(i for i, in poly.shift(Rational(1,4*C)).monoms()))
for q,p,C in [(2,1,1),(3,2,-2),(4,3,2),(5,5,1),(11,6,-1),(17,1,1)]:
    calculate(q,p,C)

def base(u):
    # Twice the least order for one pair at a simple branch of w.
    return (2*((u+1)//2), 2*(u//2)+1)
def local(u,v):
    A=base(u)+base(v)
    # If both odd columns start at order 1/2, cancel one.
    if A[1]==A[3]==1:
        A=(A[0],A[1],A[2],3)
    return min(sum(max(0,a-2*d) if i%2==0 else a-2*d
                   for i,(a,d) in enumerate(zip(A,T)))
               for T in permutations(range(1,5)))
for u in range(1,45):
    for v in range(1,45):
        assert local(u,v)>=2*(-5+max(0,u-4)+max(0,v-4))
print("ramified columns",44**2,"allocations",44**2*24)
