"""Exact elimination and normalization of the cubic pencil. SymPy over QQ."""
import sympy as s

z,a,b,c,k,t,u,v=s.symbols('z a b c k t u v')
R=z**3+a*z**2+b*z+c
D=z**4
for i in range(8,4,-1):
    D+=s.expand(R**3+k*R-z*D**2).coeff(z,i)*z**(i-5)/2
L=s.expand(z*D**2-R**3-k*R)
assert s.degree(L,z)<=4
assert s.factor(L.coeff(z,4)-3*(a*a-4*b)*(a**3-4*a*b+16*c)/128)==0
for case,sub in enumerate(({b:a**2/4},{c:a*(4*b-a*a)/16}),1):
    K=s.solve(L.coeff(z,3).subs(sub),k)[0]
    T=s.Poly(s.expand(L.subs(sub).subs(k,K)),z)
    print("case",case,"k",s.factor(K))
    print("coefficients z^2,z",s.factor(T.nth(2)),s.factor(T.nth(1)))
    if case==1:
        assert T.nth(2)==T.nth(1)==0
    else:
        assert s.expand(T.nth(2)-a*(a*a-4*b)**3/2048)==0
        assert s.expand(T.nth(1)-(a*a-4*b)**3*(9*a*a-4*b)/16384)==0
sub={a:0,c:0,k:b**3/8}
assert s.expand(L.subs(sub)-b**4*z/64)==0
lam=b**4/64
h=s.Symbol('h')
assert s.cancel(R.subs(sub).subs(z,h/lam) - (64*h**3/(b**3/8)**4 + 8*h/(b**3/8)))==0

K=u**2-v**3+27*v
graph=v-64*K**3/27**4+8*K/27
Z=t**2
V=Z**3-6*Z
D0=2*Z**4-18*Z**2+27
U=t*D0/2
assert s.expand(K.subs({u:U,v:V})-81*Z/4)==0
assert s.expand(graph.subs({u:U,v:V}))==0
assert s.Poly(D0,t).is_sqf and D0.subs(t,0)!=0
print("D in z with b=-6:",D.subs({a:0,c:0,b:-6}))
for sign in (1,-1):
    # U=t(t^2 +/- 9), V=t^2 +/- 6
    x=t*(t*t+sign*9)
    y=t*t+sign*6
    level=s.expand(K.subs({u:x,v:y}))
    assert level == -sign*54
    J=s.expand(graph.subs({u:x,v:y}))
    assert s.degree(J,t)==2
    assert s.Poly(J,t).is_sqf
    assert s.gcd(J,t*t+sign*9)==1
    assert s.gcd(D0,81*Z/4-level)==1
    print("pencil level",level,"graph on normalization",J)
assert s.expand(s.diff(K,u)*s.diff(graph,v)-s.diff(K,v)*s.diff(graph,u)-2*u)==0
print("Jacobian of the two defining equations: 2*u")
print("Only polynomial plane curves are constructed.")
