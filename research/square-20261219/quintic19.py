"""Weighted rank checks for G288–291. All lists in solve are in descending w-order."""
from flint import nmod_mpoly_ctx, ctx
from itertools import islice
import sympy as sy
import fixed19 as fx

if not __debug__:
    raise RuntimeError("Run with assertions")


def fields(n):
    d=4*n-3
    for l in sy.primerange(1009,2000):
        roots=[g for g in range(l) if (15*g**3-45*g*g-15*d*g-(8*n-5)*d)%l==0]
        for g in roots:
            def coeff(i):
                e=2*i-3
                return (45*g*g+15*(e+d)*g+e*(4*n+2*i-5)+(8*n-5)*(e+d))%l
            if ((3*g*g-6*g-d)%l and all(coeff(i) for i in range(2*n))):
                yield l,g
                break


def solve(n,l,g):
    ctx=nmod_mpoly_ctx.get(tuple(f'f{i}' for i in range(1,n+1)),l)
    f=ctx.gens()
    zero,one=ctx.constant(0),ctx.constant(1)
    E=[one]+list(f)
    E[n-1]=zero
    k=E[n]
    def inv(i):
        return pow(int(i),-1,l)
    def conv(A,B,i):
        return sum((A[j]*B[i-j] for j in range(max(i+1-len(B),0),min(i+1,len(A)))),zero)
    def mult(A,B):
        return [conv(A,B,j) for j in range(len(A)+len(B)-1)]
    def get(A,i):
        return A[i] if 0<=i<len(A) else zero
    EE=mult(E,E)
    KE=[zero]*n+[k*v for v in E]
    A0=[15*x-20*y for x,y in zip(EE,KE)]
    A0[-1]+=4*k*k
    D=[3*x-4*y for x,y in zip(EE,KE)]
    F=[-x for x in mult(E,EE)]
    for j,c in enumerate(EE):
        F[j+n]+=2*k*c
    H=[-3*x for x in E]
    H[n]+=2*k
    G=[zero]*(2*n+1)
    A=[zero]*(2*n+1)
    C=[zero]*(4*n+1)
    G[0]=ctx.constant(g)
    u=zero
    sigma=zero
    deta=2*n-1
    db=3*n-2
    d=4*n-3
    def update(j):
        if j<=2*n:
            A[j]=(A0[j]-5*G[j])*inv(3-2*(2*n-j))
        if j<=4*n:
            t=conv(D,D,j)+2*conv(H,F,j)+24*sigma*(get(EE,j-deta)-get(KE,j-deta))
            if j==2*deta:
                t+=16*k*u
            C[j]=(t-3*conv(A,G,j))*inv(5-2*(4*n-j))
        return (conv(C,G,j)-conv(F,F,j)+4*sigma*conv(F,E,j-deta)
                -16*k*u*get(EE,j-2*deta))
    assert not update(0)
    for j in range(1,2*n-1):
        i=2*n-j
        e=2*i-3
        h=4*n+2*i-5
        a=(5*g-15)*inv(d)%l
        pivot=inv(g)+3*g*(a+5*g*inv(e))*inv(h)
        G[j]=-update(j)*inv(pivot)
        assert not update(j)
    u=k*(G[2*n-2]-2*k*E[n-2])*inv(4)
    F[db]-=8*u
    sigma=-update(deta)*inv((12*g*g-24*g-4*d)*inv(d))
    A0[deta]+=4*sigma
    assert not update(deta)
    G[-1]=k*k
    res=[(j,update(j)) for j in range(2*n,6*n+1)]
    assert all(not x for j,x in res if j>=6*n-4)
    return res,E,G,u,sigma,A,C


def direct(n,l,data):
    # Verify the original, unshifted determinant including the residual.
    res,e,b,uu,ss,_,_=data
    ring=nmod_mpoly_ctx.get(("L","w")+tuple(f'f{i}' for i in range(1,n+1)),l)
    L,w=ring.gens()[:2]

    def lift(f,j):
        return ring.from_dict({(0,j)+m:int(v) for m,v in f.to_dict().items()})

    def lower(f,r):
        return ring.from_dict({(0,m[1]-r)+m[2:]:int(v) for m,v in f.to_dict().items()
                               if m[1]>=r})

    def inverse(f,k):
        t={}
        for m,v in f.to_dict().items():
            assert k!=2*m[1]
            t[m]=int(v)*pow(k-2*m[1],-1,l)%l
        return ring.from_dict(t)

    def dw(f):
        return f.derivative(1)

    zero=ring.constant(0)
    u,s,k=lift(uu,0),lift(ss,0),lift(e[n],0)
    E=sum((lift(v,n-i) for i,v in enumerate(e)),zero)
    G=sum((lift(v,2*n-i) for i,v in enumerate(b)),zero)
    t=G-E**2+2*w*E*dw(E)
    qp=pow(4,-1,l)*lower(t,2)
    assert 4*w**2*qp==t
    assert k*(lower(qp,0)-w*lower(qp,1))==k*k*lift(e[n-2],0)+u
    J=[u*u,-s*u,-k*u,k*s-2*u*w,k*k+w*s,2*k*w,w*w]
    X=[zero]*7
    X[5]=w*w
    for i in range(5,0,-1):
        X[i-1]=inverse(J[i]-i*X[i]*dw(E)+E*dw(X[i])-(i+1)*X[i+1]*qp,i-1)
        for m in X[i-1].to_dict():
            assert m[1]+(i-1)*(n-1)<=5*n-3
    X=sum((f*L**i for i,f in enumerate(X)),zero)
    H=L**3*w+k*L**2-u
    delta=X.derivative(0)*(qp+L*dw(E)+L**2)-dw(X)*(E+2*L*w)-(H**2+s*L*H+k*u*L**2)
    target=sum((lift(f,6*n-j) for j,f in res),zero)
    assert 64*w**4*delta==target
    print("unshifted determinant",len(delta.to_dict()),"terms",flush=True)


def certify(n,d0):
    z=sy.Symbol("z")
    d=4*n-3
    p=15*z**3-45*z*z-15*d*z-(8*n-5)*d
    # A cubic is irreducible if its reduction of degree 3 has no root.
    t=next(t for t in sy.primerange(7,4000) if all(
        (15*a**3-45*a*a-15*d*a-(8*n-5)*d)%t for a in range(t)))
    assert sy.Poly(p,z,modulus=t).is_irreducible
    print("n",n,"r",n-1,"irreducible at",t,flush=True)
    for j,(l,g) in enumerate(islice(fields(n),2)):
        assert sy.isprime(l) and int(p.subs(z,g))%l==0 and l>12*n
        print("field",l,"root",g,flush=True)
        result=solve(n,l,g)
        if j:
            direct(n,l,result)
        res=result[0]
        assert all(not m[n-2] for _,f in res for m in f.to_dict())
        active=tuple(i for i in range(1,n+1) if i!=n-1)
        low=d0
        while active:
            data=fx.restrict(res,active)
            for d in range(low,d0+1):
                if all(d%i for i in active):
                    continue
                if fx.rank_at(data,active,d,l):
                    active=tuple(i for i in active if d%i)
                    low=1
                    break
            else:
                raise AssertionError(("incomplete",n,active))
    assert j==1
    print("excluded n",n,flush=True)


if __name__=="__main__":
    ctx.threads=4
    for n,d in enumerate((4,8,14,21,29,38,48),2):
        certify(n,d)
