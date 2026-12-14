"""Exact axis enumeration and a good-reduction certificate for G120m-o."""
import sympy as s
from fractions import Fraction
def two():
    out=[]
    for j in range(1,3):
        k=4-j
        for d in range(14):
            if j==1 and d:continue
            for f in range(14):
                I=13-d-f
                if I<0:continue
                x=Fraction(8*j-2+2*d-I,2)
                y=Fraction(8*k-2+2*f-I,2)
                if x%1:continue
                a=Fraction(12*j*j,7)-x
                b=Fraction(12*k*k,7)-y
                c=Fraction(12*j*k,7)-I
                if a>0 and a*b>c*c:out.append((j,d,f,I))
    print("two axes",out)
    assert len(out)==8
    assert all((I-1!=f) if j==1 else
               (I>2*(2*min(d,f)+1) or (I==8 and sorted([d,f])==[2,3]))
               for j,d,f,I in out)

def leading():
    import sympy as s
    r,p,q,a,c,z,v,u=s.symbols('r p q a c z v u')
    x=(v**4+q*v**2+r)/(v**2-1)
    y=v*(v**2+p)/(v**2-1)
    # a=(q+r+1)/(p+1)
    D=s.factor((4*x*s.diff(y,v)-3*y*s.diff(x,v))*(v**2-1)**3)
    assert s.Poly(D,v).nth(8)==-2
    P=s.Poly(D,v)
    eq=[P.nth(2*k)-P.nth(8)*s.binomial(4,k)*(-c)**(4-k) for k in range(4)]

    G=s.groebner(eq+[u*c*(c-1)*(p+1)*(c+p)*(c**2+q*c+r)-1],u,p,q,r,c)
    pol=25*c**5-500*c**4+3310*c**3-8100*c**2+3105*c-6912
    assert s.Poly(pol,c).is_irreducible
    assert G.polys[-1].as_expr()==pol and all(g.total_degree()<=5 for g in G.polys)
    assert pol.subs(c,25)%97==0
    print(G)
    return G
if not __debug__: raise RuntimeError('Enable assertions')
two()
G0=leading()
v,u,h,l,a,b,d,e,f,g,r,k,y,t,j=s.symbols('v u h l a b d e f g r k y t j')
m=97
p=q=R=0
c=25
p=(125*c**4-1435*c**3+2795*c**2+4011*c-2304)*pow(5880,-1,m)%m
q=(125*c**4-1435*c**3+2795*c**2+8715*c-2304)*pow(2352,-1,m)%m
R=(1555*c**4-12005*c**3+7285*c**2-14091*c+2304)*pow(11760,-1,m)%m
A=(q+R+1)*pow(p+1,-1,m)%m
print('reduced coefficients',p,q,R,A)
cv={'p':p,'q':q,'r':R,'c':c}
for pol in G0.polys[1:]:
    assert int(pol.as_expr().subs(cv))%m==0
assert all(s.Poly(pol.as_expr(),s.Symbol(name)).degree()==1 and
           int(pol.as_expr().coeff(s.Symbol(name)))%m
           for pol,name in zip(G0.polys[1:4],['p','q','r']))
D=v*v-1
X=[v**4+q*v*v+R, d*v*D+A*v, f*D+(l-2*h)*D**2+A*b, g*v*D+A*r*v, (l-h)**2*D**2+A*k,A*y*v,(l-h)**2*l*D**2,(s.Integer(0))]
Y=[v*(v*v+p),e*D+1,-h*v*D+b*v,r,k*v,y,0,0]
def jac(n):
 return s.expand(sum((4-i)*X[i]*(D*s.diff(Y[n-i],v)-2*v*Y[n-i])-(3-n+i)*Y[n-i]*(D*s.diff(X[i],v)-2*v*X[i]) for i in range(n+1)))
def red(expr):
 return s.Poly(s.expand(expr),v,h,l,b,f,d,e,g,r,k,y,modulus=m).as_expr()
def odd():
 assert red(jac(0)+2*(v*v-c)**4)==0
 for n,cols in [(1,[d,e,'constant']),(3,[g,r]),(5,[y])]:
  L=[s.diff(jac(n),w) if w!='constant' else jac(n).subs({d:0,e:0}) for w in cols]
  M=s.Matrix([[s.diff(poly,v,j).subs(v,5) for poly in L] for j in range(len(cols))])
  print('odd rank',n,M.det()%m)
  assert M.det()%m
odd()
def lift(single):
 subs={l:h} if single else {k:-l*b-l*l*(p+1),y:-l*r-l*l}
 sub=lambda expr:red(expr.subs(subs,simultaneous=True).subs(subs,simultaneous=True).subs(subs,simultaneous=True))
 M=[D]
 out=[]
 for n in range(1,6):
  val=sub(jac(n))
  val=red(val+2*sum(M[j]*M[n-j] for j in range(1,n)))
  vr=s.Poly(val,v)
  num=s.expand(sum(co*(u+c)**(i//2) for (i,),co in vr.terms()))
  U=s.Poly(num,u)
  residual=[red(U.nth(i)) for i in [0,1]]
  print(n,residual)
  vars={1:[d,e],2:[b,f],3:[g,r],4:[k] if single else []}.get(n,[])
  for var in vars:
   z=next(idx for idx,w in enumerate(residual) if w.coeff(var))
   expr=residual.pop(z)
   coeff=expr.coeff(var)
   print(var,coeff)
   subs[var]=red(-expr.subs(var,0)*pow(int(coeff),-1,m))
   residual=[sub(w) for w in residual]
  if residual:
   out.extend(residual)
  M.append(sub(sum(co*(v*v-c)**(i-2) for (i,),co in U.terms() if i>=2)*v**(n%2)*pow(-4,-1,m)))
  if n>=5:
   print("final equations")
   print('out',out)
 return out
X1=lift(True)
X2=lift(False)

# Two homogenized quadratics, one variable and the homogenizer.
assert len(X1)==3
elim=red(X1[1]*X1[2].coeff(y)-X1[2]*X1[1].coeff(y))
rows=[X1[0],elim]
mat=s.Matrix([[s.expand(Z).coeff(h,i) for i in range(4)] for P in rows for Z in [P,h*P]])
assert mat.det()%m
print('binary resultant',mat.det()%m)
# Three variables after homogenizing.  Degree three multiples span the full space.
assert len(X2)==4
mat=s.Matrix([[s.Poly(Z,h,l).nth(i,j) for i in range(4) for j in range(4-i)]
               for P in X2 for Z in [P,h*P,l*P]])
from itertools import combinations
idx=next(sel for sel in combinations(range(mat.rows),10) if mat[list(sel),:].det()%m)
print('ternary degree-three minor',idx,mat[list(idx),:].det()%m)
