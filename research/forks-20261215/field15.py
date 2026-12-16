"""G207f–g. Exact leading map and the slope 1/2 systems in a sextic field."""
from sympy import symbols, diff, expand, factor, solve, groebner, Poly, QQ
x=symbols("x")
i,j,k,l,m=symbols("i j k l m")
b=x**3+i*x**2+j*x+k
a=expand((3*x*(x-1)*diff(b,x)-b)/9)
d=x**2+l*x+m
R=expand((x-1)*(diff(d,x)*a+2*d*diff(a,x))-d*a-9*b**2)

vals={}
for deg,v in zip((5,4,3),(l,m,k)):
    eq=expand(R.coeff(x,deg).subs(vals))

    assert eq.coeff(v).is_Rational and eq.coeff(v)!=0 and eq.diff(v,2)==0
    vals[v]=solve(eq,v)[0]

eqs=[factor(R.coeff(x,h).subs(vals)) for h in range(3)]

gb=groebner(eqs,j,i,order="lex")


from sympy.polys.rings import ring
g=expand(59049*gb.polys[1].as_expr())
assert len(gb.polys)==2 and gb.polys[0].degree(j)==1
J=solve(gb.polys[0].as_expr(),j)[0]
print(factor(g),Poly(g,i).is_irreducible)

assert Poly(g,i).degree()==6 and Poly(g,i).is_irreducible
K=QQ.alg_field_from_poly(Poly(g,i),alias="I")
R,z=ring("z",K)
def val(Y):
    U=expand(Y.subs(vals).subs(j,J))
    total=R.zero
    for (h,r),cf in Poly(U,x,i).terms():
        total+=z**(Poly(Y,x).degree()-h)*(K.convert(cf)*K.unit**r)
    return total
A,B,D=map(val,(a,b,d))
assert (A.degree(),B.degree(),D.degree())==(4,3,2)
delta=B**3-D*A**2
assert delta==z**9*(R.one-z)*delta[9,] and delta
assert D.gcd(A*B)==R.one and D.gcd(D.diff(z))==R.one
print("leading map degrees",A.degree(),B.degree(),D.degree())
A4=A[4,]
B3=B[3,]
u,v,w=A.gcdex(B)
assert w==R.one
C=(-u*z**7*(A4*B3/K.convert(3)))%B
C+=B
E=(3*A*C+z**7*(A4*B3)).quo(2*B)
assert 2*B*E-3*A*C==z**7*(A4*B3)
assert E[4,]==2*A4 and C[3,]==B3
def W(P,Q):
    Y=[R.zero for _ in range(5)]
    for r,X in P.items():
        for s,T in Q.items():
            k=r+s-1
            if k>=0:
                Y[k]+=r*X*(T.diff(z)*D-T*D.diff(z))-s*T*(X.diff(z)*D-X*D.diff(z))
    return Y
W0=W({3:A,2:E},{2:B,1:C})
mu=W0[4].get((8,),K.zero)
assert mu and W0[4]==z**8*mu
rho=-W0[3].get((6,),K.zero)/(4*mu)
assert rho and all(t>=6 for t, in W0[3])
print("nonzero leading coefficients")

def coeff(f,n):
    return [f.get((j,),K.zero) for j in range(n)]


def system(rank,xs):
    v=xs[0] if rank==3 else K.zero
    F=z**4*(A4*(1+2*v))+sum(z**j*xs[j+1] for j in range(4))
    H=z**3*(B3*v)+z*xs[5]+z**2*xs[6]
    Y=W({3:A,2:E,1:F},{2:B,1:C,0:H})
    div=(B**2*F-A*B*H-(E*B-A*C)*C)%D
    out=coeff(div,2)+coeff(Y[2]-6*z**4*(mu*rho**2),5)
    if rank==3:
        out+=coeff(H%D,2)
    return out


def gaussian(rows):
    pivot=0
    indices=[]
    for c in range(len(rows[0])):
        sel=next((j for j in range(pivot,len(rows)) if rows[j][c]),None)
        if sel is None:
            continue
        rows[pivot],rows[sel]=rows[sel],rows[pivot]
        L=[y/rows[pivot][c] for y in rows[pivot]]
        for j,line in enumerate(rows):
            if j!=pivot and line[c]:
                rows[j]=[y-line[c]*a for y,a in zip(line,L)]
        rows[pivot]=L
        indices.append(c)
        pivot+=1
    return indices


for rank in [3,4]:
    zero=[K.zero]*7
    T=system(rank,zero)
    cols=[]
    for h in range(rank-3,7):
        vec=zero.copy()
        vec[h]=K.one
        cols.append([u-v for u,v in zip(system(rank,vec),T)])
    data=list(map(list,zip(*cols,T)))
    pivots=gaussian(data)
    assert pivots==list(range(len(cols)+1))
    print("rank, rows, unknowns, augmented pivots",rank,len(data),len(cols),pivots)
