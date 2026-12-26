"""Independent check using d, exact number field arithmetic, and Euler derivatives."""
from functools import cache
import sympy as s
from flint import fmpq, fmpq_poly as poly

if not __debug__:
    raise RuntimeError("Enable assertions")

# Direct Wronskian in reversed coordinates.
a,b,c,d=s.symbols("a b c d")
A=[1,a,b,c,d]
B=[s.S.One]
E=[]
for i in range(1,11):
    R=s.expand(sum((8*j-3*i)*A[j]*B[i-j] for j in range(1,min(i,4)+1)))
    if i<=7:
        B.append(R/(3*i))
    else:
        E.append(R)
        B.append(s.S.Zero)
assert list(s.groebner([f.subs({a:0,d:1})for f in E],b,c,domain=s.QQ))==[1]
eq=[f.subs(a,1) for f in E]
def solve_base(conditions):
    return s.groebner(conditions,b,c,d,domain=s.QQ,order="grevlex").fglm("lex")
J=solve_base(eq)
F=s.cancel(J[-1]/d**3).expand()
assert s.Poly(F,d,domain=s.QQ).is_irreducible and s.degree(F,d)==9
I=solve_base(eq+[F])
assert len(I)==3 and I[0].diff(b)==1 and I[1].diff(c)==1
assert not I[0].has(c) and not I[1].has(b)
def cv(v):
    f=s.Poly(v,d,domain=s.QQ)
    return poly([fmpq(int(q.p),int(q.q)) for q in f.all_coeffs()[::-1]])
mod=cv(F)
print("minimal polynomial of d",mod)
def inv(v):
    g,u,_=v.xgcd(mod)
    assert g==1
    return u%mod
def evaluate(v):
    return cv(I.reduce(s.expand(v.subs(a,1)))[1])
H=[{21-5*i:evaluate(s.sympify(u)) for i,u in enumerate(A)}]
D=[{35-5*i:evaluate(u) for i,u in enumerate(B[:8])}]
one=poly([1])
zero=poly()
def jac(r):
    out={}
    for i in range(r+1):
        j=r-i
        for u,v in D[i].items():
            for x,y in H[j].items():
                k=u+x-1
                out[k]=(out.get(k,zero)+v*y*((5-i)*x-(3-j)*u))%mod
    return {j:t for j,t in out.items() if t!=0}
assert list(jac(0))==[0]

# Use 3z*d/dz + x*d/dx; for nonconstant x^j z^i in x^21 Q, 3i+j>0.
def expansion():
    terms=[(i,21-j,h) for i,hrow in enumerate(H) for j,h in hrow.items()
           if (i,j)!=(0,21) and h!=0]
    assert all(3*i+j>0 for i,j,h in terms)
    @cache
    def coeff(l,r,n):
        if r<0 or n<-(r//2):return zero
        if r==0 and n==0:return one
        w=3*r+n
        val=zero
        for i,j,h in terms:
            if r>=i:
                val+=h*coeff(l,r-i,n-j)*((3+l)*(3*i+j)-3*w)
        return (val%mod)/(3*w)
    return coeff
def moment(l,r,k):
    return expansion()(l,r,7*l+k)

def system(stop,conditions):
    start=len(H)
    for r in range(start,stop+1):
        D.append({})
        H.append({})
    assert 2*start>stop
    unknown=[(s,r,j) for r in range(start,stop+1) for s,n in [(0,35),(1,21)]
                   for j in range(n+r//2,-1,-1) if (2*(j-n)-r)%5==0]
    rows=[]
    for r in range(start,stop+1):
        rhs=jac(r)
        for k in range(59,-1,-1):
            L=[]
            for side,i,u in unknown:
                if i>r:
                    L.append(zero)
                    continue
                x=k+1-u
                j=r-i
                if side==0:
                    L.append(H[j].get(x,zero)*((5-i)*x-(3-j)*u))
                else:
                    L.append(D[j].get(x,zero)*((5-j)*u-(3-i)*x))
            rows.append(L+[-rhs.get(k,zero)])
    for key in ((0,2,21),(1,3,0),(0,5,0)):
        if key in unknown:
            rows.append([one if u==key else zero for u in unknown]+[zero])
    coeff=expansion()
    for l,r,k,f,g in conditions:
        M=7*l+k
        rows.append([zero if side==0 else (f*coeff(l-3,r-i,M+j-21)*l/3)%mod
                     for side,i,j in unknown]+[(g-f*coeff(l,r,M))%mod])
    n=len(unknown)
    rows=[R for R in rows if any(e!=0 for e in R)]
    # Gaussian elimination over Q[d]/(F), with a different column ordering.
    for i in range(n):
        j=next(j for j in range(i,len(rows)) if rows[j][i]!=0)
        rows[i],rows[j]=rows[j],rows[i]
        z=inv(rows[i][i])
        rows[i]=[(e*z)%mod for e in rows[i]]
        for j in range(len(rows)):
            if i!=j and rows[j][i]!=0:
                rows[j]=[(u-rows[j][i]*v)%mod for u,v in zip(rows[j],rows[i])]
    assert all(all(e==0 for e in row) for row in rows[n:])
    for (side,i,j),row in zip(unknown,rows):
        (D,H)[side][i][j]=row[-1]
    for r in range(start,stop+1):
        assert not jac(r)
    assert all((moment(l,r,k)*f-g)%mod==0 for l,r,k,f,g in conditions)
    print("layer",start,stop,"rank",n,"over Q(d)")

system(1,[(1,1,5,one,one)])
system(2,[(1,2,2,one,zero)])
L=H[2][22]/3
S=moment(1,0,3)
T=moment(2,1,3)
R=(S*moment(2,2,5)-T*moment(1,1,5))%mod
assert R!=0 and L!=0
print("fractional obstruction constant",R[0])
system(3,[(2,3,2,one,zero)])
system(5,[(2,4,4,S,(T*moment(1,3,4))%mod),(4,5,2,one,zero),(1,5,3,one,zero)])
M=(H[4][23]/3-L**2)%mod
Z=(35*L**4-126*L**2*M+54*M**2)%mod
assert Z!=0
print("edge obstruction constant",Z[0])
print("Both obstructions nonzero in the degree-nine field.")
