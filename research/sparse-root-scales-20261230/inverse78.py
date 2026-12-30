"""Exact checks on the inverse fourth-power equation and polynomial parts."""
from flint import fmpq, fmpq_poly as Poly
x=Poly([0,1])
def inv(A,a,b):
    # Coefficient recurrence, starting at the top
    A=A*b
    v=[fmpq(0)]*(A.degree()+2)
    for k in reversed(range(A.degree()+1)):
        v[k]=(A[k]-(k+1)*v[k+1])/a
    R=Poly(v)
    assert R.derivative()+a*R==A
    return R

def by_series(A,a,b):
    # Iterated differentiation with exact signed powers
    B=Poly([])
    unit=fmpq(b,a)
    while A:
        B+=unit*A
        unit=-unit/a
        A=A.derivative()
    return B

def root_method(P):
    R=inv(P**4,4,4)
    assert R==by_series(P**4,4,4)
    assert R.degree()==4*P.degree()
    # Polynomial part of the square root at infinity
    d=R.degree()//2
    U=x**d*P.leading_coefficient()**2
    for k in reversed(range(d)):
        U+=x**k*(R-U**2)[d+k]/(2*U[d])
    T=R-U**2
    assert 0<=T.degree()<d
    m=d-T.degree()
    assert 1<=m<=2*P.degree()
    return R,m,T.leading_coefficient()/(2*U[d])

cases=0
for r in range(1,14):
    for idx,P in enumerate([x**r,x*(x+3)**(r-1),(x+1)**r-1,
              x**(r%2)*(x*x+x+1)**(r//2)]):
        R,m,c=root_method(P)
        cases+=1
        if idx==0 and r<=4:
            print("monomial",r,"first negative power",m,"coefficient",c)
        for a,b in [(1,-5),(-2,7)]:
            assert inv(P**4,a,b)==by_series(P**4,a,b)
print("polynomials",cases,"inverse comparisons",3*cases)
# P(u)=u(u+a); solve R(0)=0 over a finite algebra.
from math import factorial,comb
M=Poly([fmpq((-1)**(8-k)*factorial(8-k)*comb(4,k),4**(8-k))
        for k in range(5)])
M=M/M.leading_coefficient()
assert M[0]!=0 and M[3]<0 and M.gcd(M.derivative()).degree()==0
# Values of R^{(j)}(0) as polynomials in a
def jet(j):
    return Poly([fmpq((-1)**(8-k-j)*factorial(8-k)*comb(4,k),4**(8-k-j))
                 if 8-k>=j else 0 for k in range(5)])
for j in range(5):assert jet(j)%M==0
assert jet(5).gcd(M).degree()==0 and (jet(5)-96*x**4)%M==0
print("a equation",M)
print("a!=0; exact multiplicity at 0 is five")
P=x
R,m,c=root_method(P)
assert m==1 and c==-fmpq(1,16)
print("linear input inverse",R)
