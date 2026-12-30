"""Verify the cubic restriction, branch equations and the four coefficient rows."""
import sympy as s

b,w,x,m,n,g,f,t,S,T,C,c = s.symbols("b w x m n g f t S T C c")
F=b**2*(x+n*b)+m*b-1
base=s.Poly(F,b)
pos=neg=s.Poly(1,b,domain=base.domain.frac_field())
base=base.set_domain(pos.domain)
B=s.Poly(b,b,domain=base.domain)
Y=s.Poly(b*(x+n*b)+m,b,domain=base.domain)
assert s.rem(Y*B,base).as_expr()==1
for i in range(1,22):
    pos=(pos*B).rem(base)
    neg=(neg*Y).rem(base)
    if i>=2:
        assert s.cancel(s.Poly(pos.nth(2),x).LC()-(-1/n)**(i-2))==0
        assert s.degree(pos.nth(2),x)==i-2
    u=s.Poly(neg.nth(2),x)
    l=i//2
    assert u.degree()==(i-1)//2
    assert s.expand(u.LC()-(n if i%2 else l*n*m))==0
    if i%2==0 and l>=2:
        spec=s.Poly(u.as_expr().subs(m,0),x)
        assert spec.degree()==l-2 and s.expand(spec.LC()-(l-1)*n**2)==0
print("Positive and inverse powers checked through 21")
f0=b**2*w+m*b-1
g0=(1+m*b)*w+m**2
H=g*b**2-m*f*b-(f+1)
assert s.expand(H.subs({f:f0,g:g0}))==0
assert s.expand((1+m*b)*(f+1-m*b)-b**2*(g-m**2)+H)==0
assert s.discriminant(H,b)==m**2*f**2+4*f*g+4*g
print("Finite quadratic cover and discriminant verified")
a=C*S**3*T-c*S
P=s.symbols('p0:3')
L=s.expand(S*(1/S+sum(r*a**i for i,r in enumerate(P))))
assert s.Poly(L,S,T).total_degree()==9
assert s.expand(L.subs({S:x,T:t*x}).coeff(x,9))==C**2*P[2]*t**2
for d in range(4,8):
    e=11-d
    A=sum(z*(t**i+(t**(d-i) if 2*i!=d else 0))
          for i,z in enumerate(s.symbols("a1:"+str(d//2+1)),1))
    Q=sum(z*(t**i-t**(e-i))
          for i,z in enumerate(s.symbols("b1:"+str((e-1)//2+1)),1))
    h=s.expand(S**d*A.subs(t,T/S))
    k=s.expand(S**e*Q.subs(t,T/S))
    J=h.diff(S)*k.diff(T)-h.diff(T)*k.diff(S)
    rows=[s.expand(J.subs({S:1,T:t})).coeff(t,i) for i in range(1,5)]
    assert s.expand(J.subs({S:1,T:t})-d*A*Q.diff(t)+e*Q*A.diff(t))==0
    print(d,rows)
