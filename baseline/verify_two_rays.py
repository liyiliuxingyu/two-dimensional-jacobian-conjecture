"""Existence, cusp checks and marked magnified height disks for double-cusp solutions."""
from fractions import Fraction as F
from functools import cache
from math import comb
import sympy as sp
from verify_seven_orbits import A,C,U,V,W,series_data
from verify_fifth_non_even import height
from ray_certificate import Ball,GRID,flip_t,verify_ray

R,S,t=sp.symbols('R S t')
variables=(A,C,U,V,W,R,S)
x,y,jets=series_data()
g=t*t-R*t+S
dx,dy=[sum(i*p[i]*t**(i-1) for i in range(1,len(p))) for p in (x,y)]
P=t**3+A*t+C
other=sp.expand(dy-sp.Rational(3,2)*P*dx)
def rems(f):
    h=sp.rem(f,g,t)
    return [h.coeff(t,i) for i in range(2)]
equations=rems(dx)+rems(other)+jets[:3]
jac=sp.Matrix(equations).jacobian(variables)

@cache
def terms(e):
    return [(m,F(int(v.p),int(v.q))) for m,v in sp.Poly(e,*variables,domain=sp.QQ).terms()]
def value(e,z):
    result=Ball()
    for m,c in terms(e):
        a=Ball(c)
        for v,n in zip(z,m):
            if n:a=a*(v**n)
        result+=a
    return result

def certify(center):
    # The interval calculation is independent of the accuracy of this proposed inverse.
    pt=[sp.Rational(r)+sp.I*sp.Rational(i) for r,i in center]
    J=jac.subs(dict(zip(variables,pt))).evalf(64)
    def number(z):
        r,i=z.as_real_imag()
        return Ball(str(r.evalf(58)),str(i.evalf(58)))
    inv=J.inv()
    Q=[[number(inv[i,j]) for j in range(7)] for i in range(7)]
    c=[Ball(r,i) for r,i in center]
    assert all(not v.rad for v in c)
    radius=F(1,10**45)
    z=[v+Ball(rad=radius) for v in c]
    fc=[value(e,c) for e in equations]
    Jz=[[value(jac[i,j],z) for j in range(7)] for i in range(7)]
    step=max(sum(a*f for a,f in zip(row,fc)).upper() for row in Q)
    bound=max(sum((int(i==j)-sum(Q[i][k]*Jz[k][j] for k in range(7))).upper()
                   for j in range(7)) for i in range(7))
    assert 4*step<radius and 4*bound<1
    assert all(value(e,z).lower()>0 for e in (R**2-4*S,V,U-1,jets[3]))
    # Each marked root is an ordinary cusp. The remaining quotients are coprime.
    qx=sp.quo(dx,g,t)
    qy=sp.quo(other,g,t)
    d=sp.rem(dx.diff(t)*dy.diff(t,2)-dy.diff(t)*dx.diff(t,2),g,t)
    rho=sp.resultant(qx,qy,t)
    theta=sp.resultant(g,d,t)
    assert value(rho,z).lower()>0 and value(theta,z).lower()>0
    print("Two ordinary cusps, no other common derivative roots, c4 != 0, V != 0, U != 1.")
    return z

def curves(z):
    xp=[value(e,z) for e in x];yp=[value(e,z) for e in y]
    xb=list(map(Ball,[0,0,1,0,0,0,1]))
    yb=list(map(Ball,[0]*5+[F(3,5),0,0,0,1]))
    B=height(xb,yb,xp,yp)
    D=height(xp,yp,xp,yp)
    assert all(v.lower_int()==0 for v in D[0]+B[0][34:])
    assert B[0][33].lower_int()>0
    return B,D

def check(z,t0):
    B,D=curves(z)
    return verify_ray([flip_t(p,t0) for p in B],[flip_t(p,t0) for p in D])


def check_u_one():
    # Retain only the first three contact equations throughout.
    p,X,h=sp.symbols("p X h")
    c1,c2,c3=[sp.expand(k.subs(U,1)) for k in jets[:3]]
    assert sp.expand(72*c1-(4*A**3-36*C**2+27*V**2))==0
    assert sp.expand(24*c2-(4*A**2*C-12*A*V+18*V*W))==0
    assert c3.subs({A:0,C:0,V:0})==3*W**2/8
    assert sp.rem(c3.subs({A:0,C:p*V,W:0}),4*p**2-3,p)==-p*V**2/2
    W0=2*A/3-2*A**2*p/9
    V2=4*A**3/(9*(4*p**2-3))
    c=sp.Poly(sp.expand(c3.subs({C:p*V,W:W0})),V)
    assert all(j%2==0 for (j,),_ in c.terms())
    val=sp.factor(sum(k*V2**(j//2) for (j,),k in c.terms()))
    target=A**3*(A*(4*p**4-3*p**2-6)-12*p)
    ratio=sp.cancel(val.as_numer_denom()[0]/target)
    assert ratio.is_Rational and ratio!=0
    E=4*X**2-3*X-6
    a=12/E
    w=2*a/3-2*X*a**2/9
    beta=4*X*a**3/(9*(4*X-3))
    pi=beta*h**3+a*h+1
    f=2*X*(3*beta*h**2+a)*pi+2*h+1
    k=9*beta**2*h**3+(9*beta*w-6*a*beta)*h**2+(3*a*beta-6*beta)*h+3*a*w-a**2
    # Check both derivative substitutions with V^2 = p beta and X = p^2.
    def scaled(expr):
        z=sp.cancel(expr.subs({U:1,t:h*V,C:p*V,A:p*a,W:p*w}))
        num,den=z.as_numer_denom()
        assert not den.has(V)
        z=sp.rem(num,V**2-p*beta,V)/den
        return sp.cancel(z.subs(X,p**2))
    assert sp.cancel(scaled(dx/V)-f.subs(X,p**2))==0
    assert sp.cancel(scaled(2*other/p**2)-k.subs(X,p**2))==0
    def primitive_num(H):
        return sp.Poly(sp.cancel(H).as_numer_denom()[0],h,X).primitive()[1].as_expr()
    f0,k0=map(primitive_num,(f,k))
    seq=sp.subresultants(f0,k0,h)
    assert [sp.degree(v,h) for v in seq]==[5,3,2,1,0]
    common=sp.gcd(seq[-1],sp.Poly(seq[-2],h).LC())
    ratio=sp.cancel(common/(X**8*(4*X-3)**3*E**9))
    assert ratio.is_Rational and ratio!=0
    print("U=1, contact at least 4: only B has a common quadratic factor.")

if __name__=="__main__":
    check_u_one()
    data=["0.102413333431653227629667383264789684018428842119742347090931719",
          "0.405085683468679310658850787851048624059265662418038235853359896",
          "-0.382379809486533376315681427502904809867429914336061888876405127",
          "0.351460118156747978944576850452371557898973038079574750892341900",
          "-0.0369120373015431027117814391962903595803913077847237129273903573",
          "0.427986523746907083454113925798774329567431408347672363063163210",
          "0.441525380734504849080866695149467747734391217387784773043453936"]
    z=certify([(c,"0") for c in data])
    from verify_fifth_projection import K8
    assert value(K8,z).lower()>0
    assert value(rems(sum(v*t**i for i,v in enumerate(x)))[1],z).lower()>0
    assert value(4*S-R**2,z).re>value(4*S-R**2,z).rad
    assert z[2].re+z[2].rad<0
    leaves,depth=check(z,Ball("1.1461062385503635"))
    print("Paired ray certified:",leaves,"Bernstein intervals, depth",depth)
