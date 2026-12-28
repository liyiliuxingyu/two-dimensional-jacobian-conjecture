"""G1288 and G1293–1298. Genus bookkeeping and change of charts."""
import sympy as s

w,v,z,p,q,r,t=s.symbols('w v z p q r t')
D=s.discriminant(w**4+t*(p*w**2+q*w+r),w)
assert D.coeff(t,3)==256*r**3 and all(D.coeff(t,j)==0 for j in range(3))
print("lowest quartic discriminant",D.coeff(t,3))
A,a,b=[s.Function(k)(z) for k in ['A','a','b']]
def J(X,Y):
    return s.cancel(X.diff(v)*Y.diff(z)-X.diff(z)*Y.diff(v))
for i in [1,2,3]:
    T=v**i*(v-1)**(4-i)
    X=(a*v+b)*v*(v-1)/T
    D=J(X,A*T)
    expected=A.diff(z)*(a*v*(v-1)-(a*v+b)*(2*v-i+1))-A*(a.diff(z)*v+b.diff(z))*(4*v-i)
    assert s.simplify(D-expected)==0
    assert s.simplify(J(A*T,z*A*T)-A**2*T.diff(v)*T)==0
    print("two positive parts",i,4-i,"degree",s.degree(D,v))
H=v*(v-1)
assert s.residue(H*(a*v+b)*(1/H**2).diff(v),v,0)==2*a
H=v**2-1
T=H**2
D=J((a*v+b)/H,A*T)
assert s.simplify(D+A.diff(z)*(a*(v**2+1)+2*b*v)+4*A*v*(a.diff(z)*v+b.diff(z)))==0
for sign in [1,-1]:
    G=A*(a*sign+b)**2
    assert s.simplify(G.diff(z)+(a*sign+b)*D.subs(v,sign)/(2*sign))==0
    D0=J(a/(v+sign),A*T)
    assert s.simplify(D0.subs(v,sign))==0
    assert s.simplify(D0.diff(v).subs(v,sign)+4*sign*A*a.diff(z))==0
print("residue and double-zero tests at both endpoints")
