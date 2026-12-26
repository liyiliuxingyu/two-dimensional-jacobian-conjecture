"""Row 9. Direct differentiation for all six reduced leading pairs.

Over Q(i), q1=0 gives either a=0 or b=(27a^2+88)/216.
In the respective cases q0=0 gives 27b^2-14b+3=0 or
729a^4-10368a^2+4096=0. These have unit leading coefficients at 73.
Take a prime over 73 with i=27 in the field containing the roots.
Both polynomials split simply modulo 73 and all six residue pairs
are checked below. No unknown solution of the linear systems is reduced.
"""
from sympy import GF, Matrix, QQ
from sympy.polys.rings import ring

if not __debug__:
    raise RuntimeError("Run without -O")

def rational_conditions():
    S,t,a,b=ring("t,a,b",QQ)
    D=t*t+1
    n=t*t+a*t+b
    P=(3*D*n.diff(t)+D.diff(t)*n)/8
    T=t**2+7*a*t/4+27*a**2/64+5*b/2-S.one/2
    residual=2*T*P.diff(t)+T.diff(t)*P-8*n**2
    q0=residual.coeff_wrt(t,0)
    assert residual==q0+t*5*a*(27*a**2-216*b+88)/128
    assert q0.compose(a,S.zero)==-(27*b**2-14*b+3)/4
    f=729*a**4-10368*a**2+4096
    _,r=q0.compose(b,(27*a**2+88)/216).div(f)
    assert not r and q0.compose(b,(27*a**2+88)/216).degree(a)==4

rational_conditions()

p0=73
F=GF(p0)
R,t,U=ring("t,U",F)
I=F(27)
assert I**2==-F.one
pairs=[(0,b) for b in range(p0) if not (27*b*b-14*b+3)%p0]
pairs+=[(a,int(F(27*a*a+88)/F(216))) for a in range(p0)
        if not (729*a**4-10368*a*a+4096)%p0]
assert len(pairs)==6

def check(a,b):
    n=t**2+a*t+b
    D=t**2+1
    P=(3*D*n.diff(t)+D.diff(t)*n)/8
    T=t**2+7*a*t/4+R.one*(F(27*a*a)/F(64)+F(5*b)/F(2)-F(1)/F(2))
    assert 8*n**2==2*T*P.diff(t)+T.diff(t)*P
    C=D*n**3-T*P**2
    assert C and C==R.one*C.const()
    dx,dy=T*D**2,T*D
    def jac(v,m,h,k):
        X=P*U**3+v*U**2+h*U
        Y=n*U**2+m*U+k
        # Compute the quotient rule before cancellation, without using M3 or M4.
        W=(X.diff(t)*dx-X*dx.diff(t))*Y.diff(U)*dy
        W-=(Y.diff(t)*dy-Y*dy.diff(t))*X.diff(U)*dx
        return W.exquo(T*D**2)
    z=R.zero
    assert jac(z,z,z,z)==8*C*U**4
    def column(v,m):
        c=jac(v,m,z,z).coeff_wrt(U,3)
        assert c.degree(t)<=8
        out=[int(c.coeff(t**j)) for j in range(8,2,-1)]
        for r,d in [(I,1),(-I,2)]:
            out.append(int((n*v-d*P*m).compose(t,r).const()))
        return out
    A=[column(t**j,z) for j in range(4)]+[column(z,t**j) for j in range(4)]
    def column2(h,k):
        c=jac(z,z,h,k).coeff_wrt(U,2)
        assert c.degree(t)<=9
        return [int(c.coeff(t**j)) for j in range(9,5,-1)]
    H=T*(t-I)
    B=[column2(H*t**j,z) for j in range(3)]+[column2(z,H)]
    d6,d8,d4=[int(x.det())%p0 for x in (Matrix(A)[:6,:6],Matrix(A),Matrix(B))]
    assert d6*d8*d4
    return d6,d8,d4
for a,b in pairs:
    print(a,b,check(a,b))
