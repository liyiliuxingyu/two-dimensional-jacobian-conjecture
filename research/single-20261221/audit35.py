"""G922. Rebuild all generators for N=8 directly from a polynomial ODE."""
from flint import nmod_mpoly_ctx
from quartic35 import check

def independent(n,p,r):
    ring=nmod_mpoly_ctx.get(tuple(["w"]+["a"+str(i) for i in range(n-2)]+["b"]),p)
    w,*variables,b=ring.gens()
    B=w**n+sum(a*w**(n-j) for j,a in enumerate(variables,1))-b*pow(2,-1,p)
    def extract(P,i):
        return ring.from_dict({(0,)+m[1:]:int(c) for m,c in P.to_dict().items() if m[0]==i})

    def ode(D,g=0,t=0):
        # theta applied to the whole square
        return (3*D**2-w*(D**2).derivative(0)-(6*B**2+3*b*B-g*w)*D
                +3*(B**4+b*B**3-g*w*B**2-t*b*w**2*B-t*g*w**3))

    def solve(f,i):
        C=extract(f(0),i)
        slope=extract(f(1),i)-C
        assert slope.is_constant() and slope
        a=int(slope.leading_coefficient())
        return -C*pow(a,-1,p)

    D=r*w**(2*n)
    for i in range(2*n-1,1,-1):
        D+=solve(lambda u:ode(D+u*w**i),2*n+i)*w**i
    D-=b**2*pow(4,-1,p)
    G=solve(lambda v:ode(D-v*w,v),2*n+1)
    D-=G*w
    A=ode(D,G)
    C=A-ode(D,G,1)
    assert A.degrees()[0]<=2*n and C.degrees()[0]<=n+2
    def table(P):
        assert all(m[0]==0 for m in P.monoms())
        return {m[1:]:int(c) for m,c in P.to_dict().items()}

    W,E,g,rows=check(n,p,r)
    assert table(G)==g
    raw=[(i,extract(A,4*n-i),extract(C,4*n-i)) for i in range(2*n,4*n+1)]
    assert rows==[(i,table(a),table(c)) for i,a,c in raw if a or c]
    actual=[]
    for i,a,c in raw:
        if i<3*n-2 and a:
            assert not c
            actual.append((i,table(a)))
        if c:
            for j,b,d in raw:
                if j<i and d:
                    z=a*d-b*c
                    if z:
                        actual.append((i+j-2*n+2,table(z)))
    assert E==actual
    print(n,p,r,len(g),len(rows),len(E),sum(len(h) for _,h in E))

if __name__=="__main__":
    assert __debug__
    print("N p root gamma_terms input_rows generators terms")
    for r in range(71):
        if (-29*r*r-6*r+3)%71==0:
            independent(8,71,r)
