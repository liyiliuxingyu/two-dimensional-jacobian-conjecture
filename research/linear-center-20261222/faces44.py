"""G1660-G1670: monic primitive and compatibility at two or three distinct roots."""
import sympy as s

if not __debug__:
    raise RuntimeError("Enable assertions")

a,b,c,d,t=s.symbols("a b c d t")

def primitive(factors,k,L,M):
    T=s.prod(u for u,r in factors)
    V=sum((L-r*M)*s.diff(u,t)*s.cancel(T/u) for u,r in factors)
    def op(i):
        lead=L*T*i*t**(i-1) if i else 0
        return s.Poly(s.expand(lead+V*t**i),t)
    P=op(k)
    for i in reversed(range(k)):
        H=op(i)
        assert H.LC()==L*(i-k)
        P=s.Poly((P.as_expr()-H.as_expr()*P.nth(H.degree())/H.LC()).expand(),t)
    assert P.degree()<=s.degree(T,t)-2
    return [s.factor(P.nth(i)) for i in range(1,s.degree(T,t)-1)],s.factor(P.nth(0))

G=t*t-1
eq,C=primitive([(G,4),(t-a,1)],3,3,2)
assert s.gcd(eq[0],2*a**2-5)==1
assert s.expand(eq[0]-20*(7*a**4-18*a**2+27)/81)==0
print("4+4+1:",eq,C,"gcd 1")
eq,C=primitive([(t,7),(t*t+a*t+1,1)],3,3,2)
assert s.expand(eq[0]-4*(35*a**4-126*a**2+54)/81)==0
print("7+1+1:",eq,C)

# Wronskian at a triple terminal, in terms of sigma.
h,w=s.symbols("h w")
A=3*h**2/2
U=w**3+h*w
R=A*(w**2+h/2)
H=U**2+R
D=U**3+3*U*R/2+3*A**2*w/8
J=s.expand(2*H*D.diff(w)-3*D*H.diff(w))
assert s.expand(J**2-49*A**7/96)==0
print("Triple Wronskian",J)

for j in range(2):
    D=t+a if j else s.S.One
    E=t*t+b*t+c if j else t**4+a*t**3+b*t*t+c*t+d
    var=(a,b,c) if j else (a,b,c,d)
    eq,C=primitive([(G,3),(D,2),(E,1)],2+j,5,4)
    R=D**2*E
    u,v=R.subs(t,1),R.subs(t,-1)
    for f in [u-v,u*u+u*v+v*v]:
        I=s.groebner(eq+[f],*var,order='grevlex',domain=s.QQ)
        assert I.reduce(s.expand(C))[1]==0
        print("Two triples, doubles",j,"condition degree",s.Poly(f,*var).total_degree(),
              "basis length",len(I),"remainder 0")

G=(t*t-1)*(t-a)
eq,C=primitive([(G,3),(t-b,1)],4,5,4)
I=s.groebner(eq,a,b,domain=s.QQ,order="lex")
assert len(I)==2 and I[0].diff(a)==1 and not I[1].has(a)
F=s.Poly(I[1],b,domain=s.QQ)
assert F.degree()==30
print("Three triples, eliminant",F.clear_denoms()[1].as_expr())
def red(expr):
    return s.Poly(I.reduce(s.expand(expr))[1],b,domain=s.QQ)
J=(t-b)*G.diff(t)**3
A,B,C=[red(J.subs(t,u)**3) for u in (1,-1,a)]
X,Y,Z,r=s.symbols("X Y Z r")
R=s.Poly(s.resultant(X*r**7-Z,Y*(r+1)**7+Z,r),X,Y,Z)
assert R.is_homogeneous and R.total_degree()==14
powers=[]
for value in (A,B,C):
    row=[s.Poly(1,b,domain=s.QQ)]
    for _ in range(7):
        row.append((row[-1]*value)%F)
    powers.append(row)
obs=sum(n*powers[0][i]*powers[1][j]*powers[2][k] for (i,j,k),n in R.terms())%F
assert obs.gcd(F).is_one
print("Resultant terms",len(R.terms()),"reduced degree",obs.degree(),"gcd 1")
