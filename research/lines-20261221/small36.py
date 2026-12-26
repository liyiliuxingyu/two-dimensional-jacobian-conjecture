"""Rational row-span check in degree 14 for n=1."""
from sympy import symbols, Rational as Q, Poly, expand
from flint import fmpq_mat
from curved36 import pair

def check():
    if not __debug__:raise SystemExit("enable assertions")
    x,y,l=symbols("x y l")
    s=[1]
    L,d,xi=4,2,-Q(2,7)
    def D1(v):return (2*v*(v+L-1)+3)*x+2*(v+Q(2,3))*y-Q(4,3)*l
    def D0(v):return v*(v+1)*x*x
    for i in range(1,6):
        v=d-i
        s.append(expand((D1(v+1)*s[-1]+(D0(v+2)*s[-2] if i>1 else 0))/(i*(v-xi))))
    A=[expand(sum(s[j]*s[i-j] for j in range(i+1))) for i in range(6)]
    B=[1]
    for i in range(1,10):
        B.append(expand(sum((Q(5,2)*j-i)*A[j]*B[i-j] for j in range(1,min(5,i)+1))/i))
    eq=[sum(int(f(1))*x**a*y**b*l**c for (a,b,c),f in row.items()) for i,row,D in pair(5)]
    def mons(d):
        return [x**i*y**j*l**(d-i-j) for i in range(d+1) for j in range(d-i+1)]
    m=mons(14)
    def row(f):
        D=Poly(f,x,y,l,domain="QQ")
        assert D.is_homogeneous and D.total_degree()==14
        return [str(D.coeff_monomial(w)) for w in m]
    rows=[row(f*w) for i,f in zip([4,5,9],eq+[B[9]]) for w in mons(14-i)]
    extra=[row(A[-1]*w**9) for w in (x,y,l)]
    ranks=fmpq_mat(rows).rank(),fmpq_mat(rows+extra).rank()
    print("n=1, degree 14, rows, columns",len(rows),len(m))
    print("rank before and after adjoining A5 times x^9,y^9,l^9",*ranks)
    assert len(rows)==142 and len(m)==120 and ranks==(115,115)

if __name__=="__main__":check()
