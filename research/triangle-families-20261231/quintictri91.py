"""Two-parameter coefficient map for the (3,5) case."""
import sympy as sp
from sympy import symbols, Rational as rat, expand, factor, discriminant, Poly
x,u,X,b,c,l,p,r,s,z=symbols("x u X b c l p r s z")
T=s**3-3*l*s+3*z**2
K=z*(s**2-l)-p*z**2
V=-12*z*(s**3-l*s)-3*p*(s**4-2*l*s**2)-8*z**3
U=(s*(s**2-5*l)**2+(p**2/16)*(10*l*s**2-5*s**4)
   +10*z**2*(s**2-3*l)-5*p*s*(s**2-l)*z/4-15*p*z**3/2)

# Verify first in arbitrary original variables, then transform.
a,g,d,w,A,B=symbols("a g d w A B")
L=w*x+B
H=x+g
W=x-A
P=a*L**2+W*L*H+a**2*H**2
Q=W*L**3+6*a**2*L**2*H+3*a*W*L*H**2+(W**2-2*a**3)*H**3
Y=L*u+H*(u**2-2*a)
assert sp.rem(Y**3-3*P*Y-Q,u**3-3*a*u-W,u)==0
assert expand(P).coeff(x,3)==w and expand(Q).coeff(x,5)==1
A0=(w**3+3*a*w+3*g)/2
B0=d-a*w**2-a**2+w*(A0-g)
P,Q=(expand(f.subs({A:A0,B:B0})) for f in (P,Q))
assert P.coeff(x,2)==d and Q.coeff(x,4)==0
def center(f):
    f=f.subs(g,2*z-(a*w+w**3)/5)
    f=f.subs({a:s+4*w**2/25,d:5*l-91*w**4/125}).subs(w,5*p/4)
    return expand(f-f.subs({z:0,s:0}))
t,k,v,q=[center(f.coeff(x,i)) for f,i in [(Q,3),(P,1),(Q,2),(P,0)]]
assert expand(t+5*T)==0
assert expand(k-p*t/4-5*K)==0
assert expand(v+rat(109,64)*p**3*t-rat(315,16)*p**2*K-5*V/4)==0
assert expand(q+rat(41,256)*p**4*t+rat(145,64)*p**3*K-U)==0
print("Coefficient change and direct reduction in the cubic algebra passed.")
def eqs(Xs,Zs,den):
    out=[]
    for f in (K,V,U):
        g=sp.rem(expand(f.subs({s:Xs,z:Zs})),den,X)
        out.extend([g.coeff(X,i) for i in (2,1)])
    return out
line=expand(T.subs({s:X,z:b*X+c})+r)
e=eqs(X,b*X+c,line)
print("line K",list(map(factor,e[:2])))
print("line b=0", [factor(f.subs({b:0,c:0})) for f in e])
sub={b:1,c:p+3,l:(p+3)**2}
assert all(expand(f.subs(sub))==0 for f in e[:2])
print("line b=1", [factor(f.subs(sub)) for f in e[2:]])
for p0,r0 in [(-2,-2),(-4,6)]:
    h=[factor(f.subs(sub).subs({p:p0,r:r0})) for f in e]
    d0=factor(line.subs(sub).subs({p:p0,r:r0}))
    print((p0,r0),h,d0)
    assert h[4]==0 and (h[5]!=0 or discriminant(d0,X)==0)

# Quadratic interpolation. Translate the fourth root of T-t0 to zero.
xs=X-r
zs=X**2+b*X+c
tt=expand(T.subs({s:xs,z:zs}))
D=expand((tt-tt.subs(X,0))/(3*X))
assert D==X**3+2*b*X**2+X**2/3+b**2*X+2*c*X-r*X+2*b*c-l+r**2
e=eqs(xs,zs,D)
ll=expand(l+e[0])
assert not ll.has(l)
print("quadratic lambda",ll)
D0=D.subs(l,ll)
def prim(f):
    return Poly(f,c,b,p,r).clear_denoms()[1].primitive()[1].as_expr()
conditions=[prim(f.subs(l,ll)) for f in e[1:]]
disc=prim(discriminant(D0,X))
basis=sp.groebner(conditions,c,b,p,r,order="grevlex",domain=sp.QQ)
print("basis size",len(basis),"finite",basis.is_zero_dimensional)
rem=basis.reduce(disc)[1]
assert rem==0
print("cubic discriminant remainder over QQ",rem)
