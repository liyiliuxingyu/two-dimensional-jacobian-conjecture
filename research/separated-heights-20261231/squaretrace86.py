"""G5537--5543. Truncated power series by integer-degree convolution."""
import sympy as s

N, a, c, h = s.symbols("N a c h")
x, z, T, t, X, Y = s.symbols("x z T t X Y")
def square_root(coeff):
    v=[s.S.One]
    for k in range(1,6):
        v.append(s.expand((coeff.get(k,0)-sum(v[j]*v[k-j] for j in range(1,k)))/2))
    power=sum(v[i]*x**i for i in range(6))
    assert all(s.expand(power**2).coeff(x,i)==coeff.get(i,0) for i in range(1,6))
    return power

S=square_root({2:-4})
D=square_root({1:-a*c,2:a*a+c*c-4})
R=s.expand((S*N-1)*D)
assert s.expand(R.coeff(x,3)+a*c*((N-1)*(a*a-4)*(c*c-4)-16*N)/16)==0
assert s.expand(R.coeff(x,4).subs(c,0)+((N-1)*a**4+8*a*a-16)/8)==0
print("m>=5, degree 3:",s.factor(R.coeff(x,3)))
print("m>=5, degree 4 with c=0:",s.factor(R.coeff(x,4).subs(c,0)))
H=N+h*(x**3+3*x**5)
R=s.expand((S*H-1)*D.subs(a,-1))
h0=s.solve(R.coeff(x,3),h)[0]
assert s.expand(h0-3*c**3*(N-1)/16-c*(N+3)/4)==0
L1=15*c*c*(N-1)+4*N-36
L2=11*c*c*(N-1)+20*N+44
assert s.expand(128*R.coeff(x,4).subs(h,h0)-(c*c-4)*L1)==0
assert s.expand(256*R.coeff(x,5).subs(h,h0)-3*c*(c*c-4)*L2)==0
assert s.expand(15*L2-11*L1)==256*N+1056
print("m=3, h:",s.factor(h0))
print("degree 4:",s.factor(R.coeff(x,4).subs(h,h0)))
print("degree 5:",s.factor(R.coeff(x,5).subs(h,h0)))
def C(m,u):
    return s.expand(2*s.chebyshevt(m,s.sympify(u)/2))
def graph(m,R,c):
    a=s.Poly(s.expand(C(m,R)-T),T,domain=s.QQ)
    b=s.Poly(R.subs(T,C(m,z))-z,z,domain=s.QQ)
    for p,variable,point in [(a,T,C(m,c)),(b,z,c)]:
        q,r=s.div(p,s.Poly(variable-point,variable,domain=s.QQ))
        assert r.is_zero and all(e%2==0 for f,e in q.factor_list()[1])
    print("m,d:",m,s.degree(R,T),"pair of odd roots:",C(m,c),c)
for c0 in (0,1,-1,3):
    alpha=s.Rational(3*(c0**2-4),4)
    graph(3,c0+(T-C(3,c0))/alpha,c0)
graph(3,8*T/3-64*T**3/81,0)
graph(5,-4*T/5,0)
print("All exact identities checked, without asserting a Keller map.")
