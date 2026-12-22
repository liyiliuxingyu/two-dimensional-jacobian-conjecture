"""G490--491. Exact Laurent truncations and long chains for nonconstant data."""
from sympy.polys.rings import ring
from sympy.polys.domains import QQ

R,y,x,T=ring("y,x,T",QQ)


def dy(f):
    return f.diff(y)


def dx(f):
    return f.diff(x)


def D(U,f):
    return dx(U)*dy(f)-dy(U)*dx(f)


def positive(U,j):
    n=U.degree(y)
    p=R.zero
    term=R.one
    coeff=QQ.one
    small=U-y**n
    for t in range(j+1):
        for (v,u,z),b in term.items():
            if v+j>=n*t:
                p+=b*coeff*x**u*y**(v+j-n*t)*T**z
        coeff*=QQ(j-n*t,n*(t+1))
        term*=small
    return p


def coefficients(f,k):
    return R.from_dict({(v,u,0):b for (v,u,t),b in f.items() if t==k})


def slice_y(f,k):
    return R.from_dict({(0,u,t):b for (v,u,t),b in f.items() if v==k})


def norm(f):
    return f-f.get((0,0,0),QQ.zero)


def total(f):
    return max((u+v for (v,u,t) in f),default=-1)


def verify(U,kind):
    n=U.degree(y)
    H=(n-1)**2+1
    assert total(U)==n and slice_y(U,n)==R.one
    count=steps=0
    P={i:positive(U,i) for i in range(1,n)}
    A={i:(x+1)**(n+1-i) for i in range(1,n)}
    b=x+x**3-3
    v=norm(b+sum(A[i]*P[i] for i in P))
    q,r=D(U,v).div(U-T)
    assert q==-sum(dx(A[i])*QQ(n,i)*dy(P[i]) for i in P)
    assert slice_y(r,n-1)==-n*dx(b)
    for i in P:
        assert dy(U)*P[i]//U==QQ(n,i)*dy(P[i])
        assert (dy(U)*P[i]).rem(U-T).degree(y)<=n-2
        assert D(U,P[i]).degree(y)<=n-2
    maximum=0
    for d in range(1,H-n+1):
        if d%n==0:
            continue
        maximum=max(maximum,d//n+1)
        p=positive(U,d)
        w=D(U,p)
        assert w and w.degree(y)<=n-2 and total(w)<=H-2
        for s in (0,-2,3):
            f=p.rem(U-(s+T))
            assert f.degree(T)==d//n
            k=d//n
            initial=w
            basis={}
            for j in range(k+1):
                assert initial and initial.degree(y)<=n-2 and total(initial)<=H-2
                z=initial
                while z and z.LM in basis:
                    z=z-basis[z.LM]*z.LC
                assert z
                basis[z.LM]=z.monic()
                layer=norm(coefficients(f,j))
                assert total(layer)<=H and layer.degree(y)<n and layer
                if j==k:
                    assert layer==norm(P[d%n])
                    assert initial==D(U,P[d%n])
                quotient,value=D(U,layer).div(U-s)
                assert value==initial
                initial=-quotient
                steps+=1
            assert not initial
            count+=1
    print(kind,n,"chains",count,"steps",steps,"longest",maximum)
    assert maximum==n-2
    return count,steps


if __name__=="__main__":
    tests=[]
    for n in range(3,9):
        tests.append(verify(x+y**n+y,"coordinate"))
    for n in range(3,7):
        tests.append(verify(x+y+(x+y)**2*y**(n-2),"submersion"))
    tests.append(verify(y+(x+y**2)**2,"two shears"))
    print("Exact chain and step totals",*(sum(u) for u in zip(*tests)))
