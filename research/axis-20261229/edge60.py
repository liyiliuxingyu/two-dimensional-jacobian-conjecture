"""Exact identities and bounded arithmetic stress tests for G3456–3467."""
from math import lcm
import sympy as sp

if not __debug__:
    raise RuntimeError("Enable assertions")


def formal():
    s, x, y, df = sp.symbols("s x y df")
    a,b,c,d,e,h,g,k,j = sp.symbols("a b c d e h g k j")
    mat = sp.Matrix([[a,b,c],[d,e,h],[g,k,j]])
    det = mat.det()
    row = sp.Matrix([[s*df,x,y]])*mat
    u,v,J = row
    # Remove the last coordinate using the differential row, keeping J as a factor.
    reduced = sp.Matrix([[a*J-c*u,b*J-c*v],[g*J-j*u,k*J-j*v]])
    assert (reduced.det()+J*x*det).expand()==0
    f = sp.Symbol("f")
    xp = (j*f-c*s*df)/(h-j)
    yp = (c*s*df-h*f)/(h-j)
    assert sp.cancel(f+xp+yp)==sp.cancel(c*s*df+h*xp+j*yp)==0
    print("critical equations, signed row elimination: exact")


def check_differentials():
    # F(S,X,Y)=0 is parametrized by S and Y. Recover log P, log Q, log W
    # by matrix inversion, then use ordinary rational derivatives in S and Y.
    t, y = sp.symbols("t y")
    f = (t-1)**4*(t+2)**3*(t+1)
    x = -f-y
    def logrow(g):
        return sp.Matrix([[sp.diff(g, t)/g, sp.diff(g, y)/g]])
    rows = sp.Matrix.vstack(logrow(t), logrow(x), logrow(y))
    count = 0
    for mat in (sp.Matrix([[1,0,2],[0,1,-3],[2,1,5]]),
                sp.Matrix([[2,-1,3],[-2,-1,1],[3,0,2]])):
        assert mat.det()!=0
        c,h,j=mat[:,2]
        J=c*t*sp.diff(f,t)+h*x+j*y
        pair=(mat.inv()*rows)[:2,:].det()
        left=sp.Matrix.vstack(logrow(t), logrow(J)).det()
        assert sp.cancel(left+(j-h)*mat.det()*x*y*pair/J**2)==0
        count += 1
    print("ordinary derivatives in independent S,Y parameters:", count)


def multiplicities():
    t = sp.Symbol("t")
    count=0
    for r in range(2, 9):
        for n in range(1, r):
            f = (t-1)**r*(t+2)**n
            df = sp.diff(f,t)
            x = sp.Poly(-3*f-2*t*df,t)
            y = sp.Poly(2*t*df-5*f,t)
            common = sp.gcd(x,y)
            assert common == sp.Poly((t-1)**(r-1)*(t+2)**(n-1), t)
            assert (x//common).degree()==(y//common).degree()==2
            for root,k in ((1,r),(-2,n)):
                shift = sp.Poly(f.subs(t,t+root),t)
                polar = sp.Poly((2*t*df-5*f).subs(t,t+root),t)
                assert min(i for i, in shift.monoms())==k
                assert min(i for i, in polar.monoms())==k-1
            count+=1
    print("multiple roots and adjusted critical degrees:", count)


def integer_bounds():
    count=equal=0
    # Choose M as a common multiple. The lower bound scales with M.
    for r in range(2, 23):
        for a in range(r+1, 40):
            for b in range(r+1, 40):
                for c in range(r+1, 40):
                    m=lcm(a,b,c)
                    u,v,t=m//a,m//b,m//c
                    ell=r*((a-1)//r)  # largest multiple of r below a
                    j=ell*(r-1)//r*u
                    gap=m-ell*u
                    bound=2*(m-j)-gap
                    assert bound>=u+v+t
                    equal+=int(bound==u+v+t)
                    count+=1
    assert equal>0
    print("integer configurations",count,"attaining the weak lower bound",equal)


formal()
check_differentials()
multiplicities()
integer_bounds()
