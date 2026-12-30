"""Independent norm and chart tests in characteristic zero."""
import sympy as s
from itertools import product

x,a,v,S,T,C,c,b,w,p,r,D = s.symbols("x a v S T C c b w p r D")
checked = 0
for d in range(1,6):
    for j in range(1,6):
        # All chosen terms respect the degree bound at a=0.
        f = 1 + a**(j+2) + a**j*x**d
        for i in range(1,d):
            f += (d+1-i)*x**i*a**((j*i+d-1)//d)
        z = f.diff(x)
        # Product of f_x at the roots, by resultant.
        N = s.cancel(s.resultant(f-v,z,x)/a**(j*(d-1)))
        B = s.Poly(s.cancel(N/a**j),v,a)
        assert B.degree(v)==d-1 and B.coeff_monomial(v**(d-1))!=0
        assert B.coeff_monomial(v**(d-1))==B.as_expr().coeff(v,d-1)
        assert B.as_expr().subs(v,0)!=0
        checked+=1
print("Norm with leading coefficient and lower bound at a=0",checked)
tested = 0
for K,L,h,b0 in product(range(-18,19),range(-18,19),range(7),range(7)):
    if not L or (K+1)*L<=0 or (K*K-1)%L or not h+b0:
        continue
    d0 = (K*K-1)//L
    r0,r1 = -K*h-d0*b0,-L*h-K*b0
    if K<=-2:
        assert r0>0 and r1>0
    if K>=1:
        assert r0<=0 and r1<0
        if r0==0: assert h==0 and d0*b0==0
    tested+=1
print("Nonconstant transformed support vectors",tested)
for K in range(3):
    j = 3-K
    g = sum((i+1)*a**i for i in range(j))
    w = C*S**3*T-S**j*g.subs(a,1/S)
    f = (a**j*x+g).subs({a:1/S,x:w})
    assert s.cancel(f-C*S**K*T)==0
    jac=s.diff(1/S,S)*w.diff(T)
    assert s.cancel(jac+C*S)==0
    H=s.expand(S*(w+c/S+b))
    assert s.Poly(H,S,T).total_degree()==5 and H.coeff(S,4).coeff(T)==C
    assert s.limit(-H.subs({S:2*S,T:S},simultaneous=True)/H.subs(T,2*S),S,s.oo)==-8
A=c*(S**3*T+S*T**3)+D*S**2*T**2
B=S**2*T-S*T**2
J=A.diff(S)*B.diff(T)-A.diff(T)*B.diff(S)
assert s.expand(J-c*(S**4*T+S*T**4)+(5*c+2*D)*(S**3*T**2+S**2*T**3))==0
assert s.expand(2*A.subs(D,-5*c/2)-c*S*T*(S-2*T)*(2*S-T))==0
print("Three third charts, top bracket, factorization, slope 2 and ratio -8 checked")
