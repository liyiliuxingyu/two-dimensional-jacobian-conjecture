"""Independent exact elimination via the small remainder polynomial and row membership."""
import sympy as s
from flint import fmpq_mat, fmpq
d=s.symbols("d1:4")
w,x,z=s.symbols("w x z")
R=s.QQ.poly_ring(*d)
W=R.poly_ring(w)
w0=W.gens[0]
E=W.one+sum(W.ring.ground_new(di)*w0**i for i,di in enumerate(R.gens,1))
def compute(C):
    h=C*E+3*w0*C.diff(w0)*E-w0*C*E.diff(w0)
    return h,h*h-E-w0*C**3
def get(G,i):
    return G.get((i,),R.zero)
C=W.one
for i in range(1,6):
    h,n=compute(C)
    C-=W.ring.ground_new(get(n,i))*w0**i*s.QQ(1,2*(3*i+1))
    assert get(compute(C)[1],i)==0
H,N=compute(C)
a,b,r=get(C,1),get(C,2),get(C,3)
C5=get(C,5)
targets=[(3086626816*a**2-805901184*a+52606827)*C5**2,
    (b+s.QQ(285741,499408)*a-s.QQ(28431,351232))*C5**2,
    (r+s.QQ(51882420708207,1017621699657472)*a-
          s.QQ(375415912593,55053075890176))*C5**2]
def check(height):
    cols=[(i,j,k) for i in range(height+1) for j in range(height//2+1)
          for k in range(height//3+1) if i+2*j+3*k<=height]
    pos={m:i for i,m in enumerate(cols)}
    base=[]
    def row(g):return {pos[m]:v for m,v in g.items()}
    for k in range(6,min(16,height)+1):
        for t in cols:
            if t[0]+2*t[1]+3*t[2]+k>height:continue
            base.append(row(get(N,k)*R.ring.term_new(t,s.QQ.one)))
    def rank(rows):
        mat=fmpq_mat(len(rows),len(cols))
        for i,row in enumerate(rows):
            for j,a in row.items():
                mat[i,j]=fmpq(int(a.numerator),int(a.denominator))
        return mat.rank()
    r0=rank(base)
    r1=rank(base+[row(f) for f in targets])
    print(height,len(cols),len(base),r0,r1)
    assert r0==r1
check(15)

for sign in (-1,1):
    unit=s.sqrt(-3)
    F=s.QQ.algebraic_field(unit)
    Q=F.poly_ring(w)
    X=Q.gens[0]
    p=s.Rational(6296103,48228544)+sign*s.Rational(6561,12057136)*unit
    assert s.expand(3086626816*p*p-805901184*p+52606827)==0
    vals=[p,-s.Rational(285741,499408)*p+s.Rational(28431,351232),
        -s.Rational(51882420708207,1017621699657472)*p+s.Rational(375415912593,55053075890176)]
    sol={}
    for var,value,target in zip(d,vals,[a,b,r]):
        linear=s.Poly(target.as_expr().subs(sol)-value,var,extension=unit)
        assert linear.degree()==1
        sol[var]=s.expand(-linear.nth(0)/linear.nth(1))
    def spec(f):
        return sum((Q.ring.ground_new(F.from_sympy(s.expand(v.as_expr().subs(sol))))*X**int(i)
                    for (i,),v in f.items()),Q.zero)
    U,V,small=map(spec,(C,H,E))
    assert U.degree()==5 and V.degree()==8 and small.degree()<=3
    assert V**2-X*U**3==small and U*V+3*X*U.diff(X)*V-2*X*U*V.diff(X)==Q.one
    G,r0=divmod(X**3*U.diff(X)**2,U)
    # F'/s = -(r0/U)' = delta/U^2, B^2/s = u2/U^2.
    delta=r0*U.diff(X)-U*r0.diff(X)
    u2=(X*U.diff(X))**2
    A=X*U
    h=X*V
    def coeff(Y,i):return Y.get((i,),F.zero)
    def const(v):return Q.ring.ground_new(v)
    def values(sq):
        q=Q.convert(-4)
        for i in (1,2):
            err=(A.diff(X)*q-2*A*q.diff(X)+4)*U**2+sq*(3*h*delta-6*X*u2)
            q+=const(coeff(err,i)/F.convert(2*i-1))*X**i
            err=(A.diff(X)*q-2*A*q.diff(X)+4)*U**2+sq*(3*h*delta-6*X*u2)
            assert not coeff(err,i)
        num=(q*delta+4*u2)*U**2-sq*X*u2**2
        num-=const(coeff(num,0))*U**4
        return [coeff(num,i) for i in (1,2)]
    y0,y1=values(0),values(1)
    assert y0[0]*y1[1]!=y1[0]*y0[1]
    print('quadratic field, sign',sign,'two rows independent')
