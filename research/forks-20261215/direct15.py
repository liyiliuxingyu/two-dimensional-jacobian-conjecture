"""G207k, second certificate over Q(i). No modular arithmetic or interpolation.
Run separately with Python -B from the repository root. Geometry is an input.
"""
from sympy import Poly, QQ, symbols
from sympy.polys.rings import ring

x=symbols("x")
g=Poly(59049*x**6 + 610173*x**5 + 2762910*x**4 + 7024752*x**3
       + 10524600*x**2 + 8730000*x + 3100000,x)
assert g.is_irreducible
K=QQ.alg_field_from_poly(g,alias="i")
i=K.unit
j=(19683*i**5+167670*i**4+616680*i**3+1222839*i**2+
   1287120*i+K(566000))/2988
k=(135*i**3-594*i**2-972*i*j-4680*i-3888*j-K(4000))/2187
r,Z=ring("Z",K)
b=1+Z*i+Z**2*j+Z**3*k
a=(3*(1-Z)*(3*b-Z*b.diff(Z))-Z*b).quo(9*r.one)
d=1+Z*((15*i+K(20))/9)+Z**2*((9*i**2+102*i+63*j+K(100))/27)
w=b**3-d*a**2
assert w and w==Z**9*(1-Z)*w[9,]
inv,_,unit=a.gcdex(b)
assert unit==r.one
ig,_,unit=(Z*b*b).gcdex(d)
assert unit==r.one
R,z,t,u,h=ring("z t u h",K)
def lift(P):
    return sum(z**n*c for (n,),c in P.items())

A,B,D=map(lift,(a,b,d))
a4,b3,d2=a[4,],b[3,],d[2,]
rhs=z**5*(1+z*u+z**2*h*(a4*b3))
C=(-lift(inv)*rhs*K(QQ(1,3)))%B+B*h
E=(rhs+3*A*C).quo(2*B)
assert 2*B*E-3*A*C==rhs and C.degree(z)==3 and E.degree(z)==4


def take(P,X,n):
    j=R.gens.index(X)
    return R.from_dict({m[:j]+(0,)+m[j+1:]:y for m,y in P.items() if m[j]==n})


def jac(F,G,H):
    P=A*t**3+E*t**2+F*t+G
    Q=B*t**2+C*t+H
    return (P.diff(t)*Q.diff(z)-Q.diff(t)*P.diff(z))*D+(P*Q.diff(t)-Q*P.diff(t))*D.diff(z)


M=jac(0,0,0)
mu=take(M,t,4)[8,0,0,0]
assert take(M,t,4)==z**8*mu
mid=take(M,t,3).quo(z**4*(-2*mu))
assert mid*z**4*(-2*mu)==take(M,t,3) and mid.get((0,0,0,0),K.zero)


def equations(rank,X,final=False):
    v=X[4] if rank==3 else R.zero
    F=z**4*(h*h+2*v)*a4+sum(z**i*X[i] for i in range(4))
    H=z*D*v*(b3/d2) if rank==3 else z*X[4]+z**2*X[5]
    S=(B*(B*F-A*H)-C*(B*E-A*C))%D
    err=take(jac(F,0,H),t,2)-mid**2*mu
    eq=[take(S,z,i) for i in range(2)]+[take(err,z,i) for i in range(4)]
    if not final:
        return eq
    n=len(X)
    assert not any(eq[:n])
    # Evaluate the subleading numerator at the regular H center, or
    # take its linear remainder modulo the two H centers.
    part=take(A*t**3+E*t**2+F*t,z,3)
    if rank==4:
        g3=-(part%(t+h))
    else:
        g3=-take((part*t)%(t*t+h*t+v),t,1)
    G=2*h*v*z**4*a4+z**3*g3
    G+=z*((lift(ig)*(H*(E*B-A*C)-G*B*B))%D)
    assert not ((B**2*G-(E*B-A*C)*H)%D)
    high=mid*err+z**4*take(jac(F,G,H),t,1)
    # In rank three the z^3 condition is a separate residual equation.
    assert not high%z**(n-2)
    return eq[n:]+[take(high,z,i) for i in range(4,8)]


def solve(rank):
    n=rank+2
    zeros=[R.zero]*n
    b=equations(rank,zeros)[:n]
    M=[]
    for j in range(n):
        e=zeros.copy()
        e[j]=R.one
        row=[p-q for p,q in zip(equations(rank,e),b)]
        assert all(a.is_ground for a in row)
        M.append([a.get((0,0,0,0),K.zero) for a in row])
    A=list(map(list,zip(*M)))
    for j in range(n):
        p=next(i for i in range(j,n) if A[i][j])
        b[j],b[p]=b[p],b[j]
        A[j],A[p]=A[p],A[j]
        inv=K.one/A[j][j]
        b[j]*=inv
        A[j]=[v*inv for v in A[j]]
        for i in range(n):
            if i!=j:
                k=A[i][j]
                b[i]-=b[j]*k
                A[i]=[x-k*y for x,y in zip(A[i],A[j])]
    return equations(rank,[-y for y in b],True)


for rank,L in [(3,4),(4,5)]:
    eqs=solve(rank)
    mons=[(0,0,i,d-i) for d in range(L+1) for i in range(d+1)]
    rows=[]
    for p in eqs:
        d=max(sum(x) for x in p)
        assert d<=3 and p.degree(t)<=0 and p.degree(z)<=0
        for e in range(L-d+1):
            for l in range(e+1):
                r0=p*u**l*h**(e-l)
                rows.append([r0.get(m,K.zero) for m in mons])
    print("rank, shape",rank,len(rows),len(mons),flush=True)
    # Full column rank by elimination in the sextic field.
    for col in range(len(mons)):
        p=next(i for i in range(col,len(rows)) if rows[i][col])
        rows[col],rows[p]=rows[p],rows[col]
        piv=rows[col]
        inv=K.one/piv[col]
        for row in rows[col+1:]:
            if row[col]:
                k=row[col]*inv
                for j in range(col,len(piv)):
                    row[j]-=k*piv[j]
    print("full column rank over QQ(i)",len(mons),flush=True)
