"""Check the rescaled octic parametrization and the polar resultant by interpolation over Q."""
from flint import fmpq as Q, fmpq_poly as Poly


def jets(U,l,bound):
    ans=[Q(1)]
    for j in range(1,l+bound+1):
        ans.append(sum((((8+l)*i)-8*j)*U[8-i]*ans[j-i]
                       for i in range(1,min(j,8)+1))/Q(8*j))
    return dict(zip(range(l,-bound-1,-1),ans))


def exact(x,y):
    q,r=divmod(x,y)
    assert not r
    return q


def data(z):
    X=Poly([0,1])
    a=6*(z**2-1)
    u=a*z
    sig=-6*z**2
    pi=-a*sig
    q=216*z**3*(z**2-1)
    assert pi**2==u*q
    A=X+3*sig/4
    T=A**2-sig*A+pi
    R=exact(T**2-Poly([pi**2]),A)
    W=exact(R**2-(1+A/6)*q**2,T)
    assert W[4]==1 and not W[3]
    U=W**2+R*q**2
    V=W**3+W*R*(Q(3,2)*q**2)+T*(Q(3,8)*q**4)
    s=jets(U,12,7)
    t=jets(U,-4,7)
    for j in range(-7,13):
        expect=V[j] if j>=0 else (-u*q**7/16 if j==-7 else Q(0))
        assert s[j]-Q(3,8)*q**6*t.get(j,0)==expect,(z,j)
    p,h=U.derivative(),V.derivative()
    return p.resultant(h)


constant=None
for i in range(155):
    z=Q(i)
    value=data(z)
    rhs=z**90*(z**2-1)**31*(19*z**2-5)
    if rhs and constant is None:
        constant=value/rhs
        assert constant
    assert value==(constant or Q(1))*rhs
assert constant==2**119*3**94
print("All 155 abscissas: exact division, coefficients through -7, resultant OK.")
print("Resultant multiplier",constant)
