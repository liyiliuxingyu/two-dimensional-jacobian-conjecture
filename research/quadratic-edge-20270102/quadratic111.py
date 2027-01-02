"""Exact obstruction at horizontal degrees 4, 3 and 2. Arithmetic in Q[w]/(w^2+3).
All lower coefficients of the hypothetical pair may be arbitrary complex numbers.
"""
import sympy as S
if not __debug__: raise RuntimeError("Enable assertions")
w,q,t,P,z=S.symbols("w q t P z")
d,B,b,h=S.symbols("d B b h")
def red(F):
    f=S.expand(F)
    if not f.has(w):return f
    C=S.Poly(f,w).all_coeffs()[::-1]
    return S.expand(sum(c*(-3)**(i//2)*w**(i%2) for i,c in enumerate(C)))
def conj(a):
    return S.sympify(a).xreplace({w:-w})
def inv(a):
    return S.expand(conj(a)/red(a*conj(a)))
def p(f,x=q):return S.Poly(f,x)
def grad(x):return red(x.diff(q))
def co(f,i,x=q):return S.expand(f).coeff(x,i)
def lin(eqs,unk):
    rows=[]
    n=len(unk)
    for eq in eqs:
        e=red(eq)
        row=[e.coeff(u) for u in unk]
        assert not any(set(unk)&j.free_symbols for j in row)
        row.append(S.expand(-e+sum(c*x for c,x in zip(row,unk))))
        rows.append(row)
    piv={}
    for j in range(n):
        i=len(piv)
        if not any(r[j]!=0 for r in rows[i:]):continue
        k=next(k for k in range(i,len(rows)) if rows[k][j]!=0)
        rows[i],rows[k]=rows[k],rows[i]
        assert rows[i][j].free_symbols <= {w}
        a=inv(rows[i][j])
        assert red(a*rows[i][j])==1
        rows[i]=[red(e*a) for e in rows[i]]
        for k in range(len(rows)):
            if k==i or rows[k][j]==0:continue
            a=rows[k][j]
            rows[k]=[red(e-a*b) for e,b in zip(rows[k],rows[i])]
        piv[j]=i
    subs={unk[j]:red(rows[i][-1]-sum(e*r for e,r in zip(rows[i][:-1],unk) if r!=unk[j])) for j,i in piv.items()}
    fail=[r[-1] for r in rows[len(piv):] if r[-1]!=0]
    print('system',len(eqs),'by',n,'rank',len(piv),'residual constraints',len(fail))
    return subs,fail
e=(6314517+14545737*w)/72313663744
g=[1,1,(60236288*e+177957)/478872,(28274176*e+20007)/319248,(30908416*e+7371)/1702656,e]
g=list(map(S.expand,g))
f=[S.Integer(1)]
for j in range(1,13):
    f.append(red(sum(S.Rational(5*i-2*j,2*j)*g[i]*f[j-i] for i in range(1,min(j,5)+1))))
assert f[9:]==[0]*4
f=f[:9]
assert red(4628074479616*e**2-808258176*e+597051)==0
assert f[1]==S.Rational(3,2) and f[2]==(36453+1458*w)/38416
assert f[8]==(-168638321223+123761448639*w)/544488334452342784
assert f[8] and g[5]
for i in range(13):
    assert red(sum(f[j]*g[l]*(3*l-2*j) for j in range(9) for l in range(6) if j+l==i+1)
               + (f[8]*g[5] if i==12 else 0))==0
print("normalized edge with w^2=-3; g5 =",e)
print("g =",g)
print("f =",f)
A=-sum(c*q**(9-i) for i,c in enumerate(f))
D=sum(c*q**(6-i) for i,c in enumerate(g))
C=red(f[8]*g[5])
assert red(3*A*grad(D)-2*D*grad(A)+C*q)==0

def first():
    r=S.symbols("m1:6")
    s=S.symbols("u1:4")
    M=3*q**9+3*(f[1]-d)*q**8+3*(f[2]-d*f[1]+B)*q**7+sum(c*q**(i+1) for i,c in enumerate(r))-b*f[8]
    U=-2*q**6-2*(g[1]-d)*q**5-2*(g[2]-d*g[1]+B)*q**4+sum(c*q**(i+1) for i,c in enumerate(s))+b*g[5]
    expr=red(3*A*grad(U)+2*M*grad(D)-grad(A)*U-2*D*grad(M)+C*b)
    assert S.degree(expr,q)==10 and not expr.coeff(q,0)
    E=[expr.coeff(q,i) for i in range(10,0,-1)]
    sol,fail=lin(E,[*r,*s,B,d])
    assert not fail and len(sol)==10
    assert red(expr.subs(sol))==0
    assert sol[d]==3*b+S.Rational(1,5)
    assert sol[B]==b/2-243*w/24010+S.Rational(451,9604)
    print("first layer",sol[d],sol[B])
    for u in [*r,*s]:print(u,sol[u])
    return red(M.subs(sol)),red(U.subs(sol)),sol
def part(f,l):
    return S.expand(sum(x for x in S.Add.make_args(red(f)) if x.as_powers_dict()[q]>=l))
def second():
    M,U,T=first()
    z0=(1-d/q+B/q**2).subs(T)
    y=S.symbols("N0:4")
    N=-part(2*M*z0+3*A*z0**2,4)+sum(c*q**j for j,c in enumerate(y))
    V=-part(U*z0+D*z0**2,1)
    assert part(N+2*M*z0+3*A*z0**2,4)==part(V+U*z0+D*z0**2,1)==0
    J=red(3*A*grad(V)+2*M*grad(U)+N*grad(D)-2*D*grad(N)-U*grad(M))
    L=A*z**3+M*z**2+N*z
    H=D*z**2+U*z+V
    j=red(L.diff(z)*H.diff(q)-L.diff(q)*H.diff(z))
    assert red(co(j,4,z)+C*q)==red(co(j,3,z)+C*b)==0
    assert red(co(j,2,z)-J)==0
    assert S.degree(J,q)==7
    rows=[J.coeff(q,i) for i in range(7,-1,-1)]
    T2,bad=lin(rows,y)
    assert len(T2)==4 and len(bad)==4
    for r in bad:assert S.degree(r,b)<=2
    x,y=S.symbols("x y")
    eq=[r.subs({b**2:x,b:y},simultaneous=True) for r in bad]
    sol,fail=lin(eq[:2],[x,y])
    assert not fail and len(sol)==2
    assert all(not red(u.subs(sol)) for u in eq[:2])
    diff=red(sol[x]-sol[y]**2)
    print("implied b^2",sol[x])
    print("implied b",sol[y])
    print("difference",diff)
    assert diff==(16339698*w-43548882)/20823933025
    re=red(S.resultant(bad[0],bad[1],b))
    assert re and red(re*conj(re))>0
    print("first two residual quadratics: resultant nonzero")
    sol2,fail2=lin(eq,[x,y])
    assert len(fail2)==2
    print("even independent x,y are inconsistent")
    print("PASS - no such extension of the normalized leading forms")
if __name__=="__main__":second()
