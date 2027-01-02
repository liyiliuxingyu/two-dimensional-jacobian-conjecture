"""Exact elimination for G7348--7367. No enumeration of Keller degrees."""
from sympy import Matrix, Poly, symbols, Rational as Q, expand, factor, groebner, binomial, resultant, gcd
x,p,q=symbols('x p q')
h=x**3+x+Q(1,3)
H=h.diff(x)
assert Poly(h,x).discriminant()==-7

def rem(t):
    return Poly(t,x).rem(Poly(h,x)).as_expr().expand()
def vec(t):
    w=rem(t)
    return Matrix([w.coeff(x,i) for i in range(3)])

# Images, with the possible top cancellation listed first.
def weights(j):
    b=2+Q(j-1,3)
    def L(t):
        return expand(h*t.diff(x)-b*H*t)
    P=sum(binomial(b,i)*binomial(i,s)*x**(3*b-2*i-s)/3**s for i in range(int(3*b/2)+1) for s in range(i+1) if 2*i+s<=3*b)
    return ([L(P)] if b.q!=1 else [])+[L(x**r) for r in range(j-1)]

L=x**2+p*x+q
def value(j):
    return -9**j*binomial(Q(j-1,9),j)/(j-1)*rem(L**j)
def lift(j):
    a=weights(j)
    M=Matrix.hstack(*map(vec,a))
    y=vec(value(j))
    if j==2:
        return value(j),factor(M.row_join(y).det())
    return expand((Matrix([a])*M.inv()*y)[0])
a2,E2=lift(2)
r=symbols('r')
M=Matrix.hstack(*map(vec,weights(3)))
E3=factor(M[:,1:].row_join(vec(value(3))).det())
a3=expand(value(3)+h*r)
a4=lift(4)
P=[1,0,2*a2,3*a3,expand(4*a4+6*a2**2)]
def T(j):
    return rem(sum(binomial(j,i)*(-L)**(j-i)*P[i].diff(x) for i in range(2,j+1)))


def extra(j):
    a=weights(j)[1:4]
    M=Matrix.hstack(*map(vec,a))
    return expand((Matrix([a])*M.inv()*vec(value(j)))[0])

# Use a particular lift for a5. Its full ambiguity is checked below.
P.append(expand(5*extra(5)+Q(10,3)*P[2]*P[3]))
E5=rem(T(5)+Q(45,4)*L*T(4))
W=Matrix.hstack(*[vec(H*w) for w in weights(2)])
F5=expand(W.row_join(vec(E5)).det())
e=expand(E2*Q(729,392))
f=expand(-E3*Q(81,3584))
g=expand(F5.subs(r,0)*Q(2187,392))

def phi(j,t):
    row={2:[-12,-15,4],3:[-6,3,2],5:[-3,-6,5]}[j]
    return expand((Matrix([row])*vec(t))[0])

assert weights(0)==[-Q(35,81)]
assert [value(i).coeff(q,i) for i in range(2,6)]==[4,-Q(56,3),90,-Q(1288,3)]
assert [rem(P[i]-Q(8+(-8)**i,9)*L**i) for i in range(2,6)]==[0]*4
for j in (2,3,4,5):
    U=weights(j)
    R=Matrix.hstack(*map(vec,U))
    J=Matrix([[w.coeff(x,i) for w in U] for i in range(j+1)])
    print("j, image rank, value rank:",j,J.rank(),R.rank())
    assert J.rank()==len(U)
    if j<=3:
        assert R.rank()==2 and all(phi(j,t)==0 for t in U)
    else:
        d=R[:,j-4:j-1].det()
        print("three lifts determinant",d)
        assert d=={4:-189,5:-Q(7000,27)}[j]
    if j==5:
        for w in weights(2):
            assert J.row_join(Matrix([expand(h*w).coeff(x,i) for i in range(6)])).rank()==5
assert all(phi(5,H*x**i)==-phi(2,x**i) for i in range(3))
assert phi(2,L**2)==e and -3*phi(3,L**3)==f
assert expand(-Q(21,4)*phi(5,E5)-g+Q(525,4)*r*e)==0

# Independent computation with derivatives of the normalized moments.
C=rem(L**2)
D=rem(L**3)
A=Poly(expand(a4-90*C**2),x).exquo(Poly(h,x)).as_expr()
B=Poly(expand(extra(5)+Q(1288,3)*C*D),x).exquo(Poly(h,x)).as_expr()
check=rem(5*H*(B+5*L*A)+2520*D*C.diff(x)-1680*C*D.diff(x))
assert check==rem(E5.subs(r,0))
assert rem(E5-check+25*r*H*L**2)==0
print("e =",e)
print("f =",f)
print("g =",g)

def primitive(t):
    return Poly(t,q).clear_denoms(convert=True)[1].primitive()[1].as_expr()

A=primitive(resultant(e,f,p))
B=primitive(resultant(e,g,p))
if Poly(A,q).LC()<0:A=-A
if Poly(B,q).LC()<0:B=-B
assert gcd(A,B)==1
assert list(groebner([e,f,g],p,q))==[1]
print("primitive resultants with positive leading coefficient",A,B)
a,b=(Poly(v,q,modulus=11) for v in (A,B))
assert a.degree()==6 and b.degree()==10 and a.gcd(b).degree()==0
print("degrees and resultant mod 11",a.degree(),b.degree(),int(resultant(a,b,q))%11)
print("residues low to high mod 11",[[int(v.nth(i))%11 for i in range(v.degree()+1)] for v in (a,b)])

# Build the full integer identity in CubicObstruction.lean by exact linear algebra.
from sympy import lcm
V=[(i,j) for j in range(9) for i in range(9-j)]
mult=[(a,i,j) for a,d in enumerate([2,3,5]) for i,j in V if i+j<=8-d]
def col(w):
    d=Poly(w,p,q).as_dict()
    return [d.get(t,0) for t in V]
M=Matrix([col([e,f,g][a]*p**i*q**j) for a,i,j in mult]).T
S=M[:,M.rref()[1]]
b=S.inv(method='DM')*Matrix(col(1))
den=lcm([a.q for a in b])
co=[0,0,0]
for n,c in zip(M.rref()[1],b*den):
    a,i,j=mult[n]
    co[a]+=c*p**i*q**j
assert expand(sum(c*w for c,w in zip(co,(e,f,g))))==den
assert den==120239279996826294459537774663306
print("matrix",M.shape,"rank",S.cols)
print("constant",den)
for i,v in enumerate(co):
    print("multiplier",i+1,v)
print("PASS - polynomial obstruction, conditional on the geometric reduction")
