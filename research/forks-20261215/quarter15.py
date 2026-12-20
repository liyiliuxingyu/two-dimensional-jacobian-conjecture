"""G207i-k. Full rank after reduction implies full rank in characteristic zero.
The degree bounds in quarter15.md are essential. The code uses the chart
where the coefficient of z^5 is one. It does not search for finite-field roots.
"""
from sympy import symbols, diff, expand, factor, solve, groebner, Poly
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
J=solve(gb.polys[0].as_expr(),j)[0]
print(factor(g),Poly(g,i).is_irreducible)

assert Poly(g,i).degree()==6 and Poly(g,i).is_irreducible
from sympy import GF
prime=103
K=GF(prime)
root=K(39)
assert not Poly(g,i,modulus=prime).eval(int(root))
print('reduction',prime,int(root))
R,z=ring("z",K)
def scalar(q):
    a,b=q.as_numer_denom()
    return K(int(a))/K(int(b))
def val(Y):
    U=expand(Y.subs(vals).subs(j,J))
    total=R.zero
    for (h,r),cf in Poly(U,x,i).terms():
        total+=z**(Poly(Y,x).degree()-h)*(scalar(cf)*root**r)
    return total
A,B,D=map(val,(a,b,d))
delta=B**3-D*A**2
assert delta==z**9*(R.one-z)*delta[9,] and delta
A4,B3,D2=A[4,],B[3,],D[2,]
inv,_,one=A.gcdex(B)
assert one==R.one
def W(P,Q):
    Y=[R.zero for _ in range(5)]
    for r,X in P.items():
        for s,T in Q.items():
            k=r+s-1
            if k>=0:
                Y[k]+=r*X*(T.diff(z)*D-T*D.diff(z))-s*T*(X.diff(z)*D-X*D.diff(z))
    return Y

def vec(f,n):
    return [f.get((j,),K.zero) for j in range(n)]
def wval(f,k):
    return f.get((k,),K.zero)
def dim(rank):
    return 5 if rank==3 else 6
def lower(rank,xs,h):
    v=xs[4] if rank==3 else K.zero
    F=z**4*(A4*(h*h+2*v))+sum(z**j*xs[j] for j in range(4))
    H=z*D*(B3*v/D2) if rank==3 else z*xs[4]+z**2*xs[5]
    return F,H,v
def evaluate(rank,u,h,xs=None):
    M=z**5+z**6*u+z**7*(A4*B3*h)
    C=(-inv*M*K(3)**-1)%B+B*h
    E=(3*A*C+M).quo(2*B)
    assert 2*B*E-3*A*C==M
    solve=xs is None
    if solve:
        xs=[K.zero]*dim(rank)
    F,H,v=lower(rank,xs,h)
    Y=W({3:A,2:E,1:F},{2:B,1:C,0:H})
    mu=Y[4][8,]
    assert Y[4]==z**8*mu and Y[3][4,]
    t0=Y[3].quo(z**4)*(-K(1)/(2*mu))
    assert t0*(-2*mu)*z**4==Y[3]
    div=(B**2*F-A*B*H-(E*B-A*C)*C)%D
    rem=Y[2]-t0*t0*mu
    out=vec(div,2)+vec(rem,4)
    if not solve:
        return out
    data=matrices[rank]
    vs=[sum(-a*b for a,b in zip(row,out)) for row in data]
    F,H,v=lower(rank,vs,h)
    # H: z^3 numerator divisible by t^2+h t+v in rank three, or t+h in rank four.
    G4=2*A4*h*v
    G3=wval(A,3)*(h**3-2*h*v)-wval(E,3)*(h*h-v)+wval(F,3)*h
    G=z**4*G4+z**3*G3
    G+=z*((invB2z*((E*B-A*C)*H-B**2*G))%D)
    assert not ((B**2*G-(E*B-A*C)*H)%D)
    Y=W({3:A,2:E,1:F,0:G},{2:B,1:C,0:H})
    rem=Y[2]-t0*t0*mu
    left=vec((B**2*F-A*B*H-(E*B-A*C)*C)%D,2)+vec(rem,4)
    assert not any(left[idx] for idx in chosen[rank])
    return [val for idx,val in enumerate(left) if idx not in chosen[rank]]+vec(rem*t0+z**4*Y[1],8)[4:]


def inverse(rank):
    n=dim(rank)
    zero=[K.zero]*n
    base=evaluate(rank,K.zero,K.zero,zero)
    cols=[]
    for t in range(n):
        v=zero.copy()
        v[t]=K.one
        cols.append([x-y for x,y in zip(evaluate(rank,K.zero,K.zero,v),base)])
    data=[list(row)+[K(int(i==j)) for j in range(6)] for i,row in enumerate(zip(*cols))]
    ids=list(range(6))
    for i in range(n):
        ix=next(j for j in range(i,6) if data[j][i])
        data[ix],data[i]=data[i],data[ix]
        ids[ix],ids[i]=ids[i],ids[ix]
        data[i]=[x/data[i][i] for x in data[i]]
        for j in range(6):
            if i!=j:
                data[j]=[a-data[j][i]*b for a,b in zip(data[j],data[i])]
    return ids[:n],[row[n:] for row in data[:n]]


invB2z,_,one=(z*B**2).gcdex(D)
assert one==R.one
matrices={}
chosen={}
from sympy.polys.matrices import DomainMatrix
for rank in (3,4):
    chosen[rank],matrices[rank]=inverse(rank)
    print(rank,chosen[rank])
    # interpolation up to total degree 3
    def indices(L):
        return [(k,t-k) for t in range(L+1) for k in range(t+1)]
    pts=indices(3)
    inputs=[[K(u)**i*K(h)**j for i,j in pts] for u,h in pts]
    def matrix(rows):
        return DomainMatrix.from_list(rows,K)
    out=[evaluate(rank,K(u),K(h)) for u,h in pts]
    coeff=matrix(inputs).inv().matmul(matrix(out)).transpose().to_list()
    U,H=symbols("U H")
    eqs=[Poly(sum(int(c)*U**i*H**j for c,(i,j) in zip(r,pts)),U,H,modulus=prime) for r in coeff]
    print([f.as_expr() for f in eqs])
    for x0,y0 in [(7,9),(4,6),(10,0)]:
        assert [K(int(f.eval({U:x0,H:y0}))) for f in eqs]==evaluate(rank,K(x0),K(y0))
    for L in range(3,6):
        ex=indices(L)
        rows=[]
        for j,f in enumerate(eqs):
            deg=2 if rank==3 and j==0 else 3
            assert f.total_degree()<=deg
            for a0,b0 in indices(L-deg):
                rows.append([K(int(f.nth(i-a0,j-b0))) if i>=a0 and j>=b0 else K.zero for i,j in ex])
        r=matrix(rows).rank()
        print("level, shape and rank",L,len(rows),len(ex),r)
        if r==len(ex):
            break
    assert (L,len(rows),len(ex),r)=={3:(4,18,15,15),4:(5,24,21,21)}[rank]
