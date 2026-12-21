"""Exact tests of the rectangular recurrence and of its failure for general data."""
from math import gcd
from sympy.polys.rings import ring
from sympy.polys.domains import QQ

R,x,y=ring("x,y",QQ)


def bracket(u,f):
    return u.diff(x)*f.diff(y)-u.diff(y)*f.diff(x)


def check(v,b,c,extra):
    assert v
    assert all(h<=b-extra and i-h<c for i,h in v)


def step_chain(A,B,q,r,k,s):
    c=q*(A-B)
    a,b=q*A,q*B
    t=x**A*y**B
    U=t**q+x
    d=k*q+r
    assert k+1<(q-r)*(A-B)
    V=R.zero
    coef=QQ.one
    for i in range(k+1):
        V+=coef*x**i*t**(d-i*q)
        coef*=QQ(d-i*q,q*(i+1))
    w=bracket(U,V)
    assert w==coef*q*(k+1)*B*x**(k+r*A)*y**(r*B-1)
    assert w.rem(x)==0
    assert V.degree(x)==d*A and V.degree(y)==d*B
    H=V
    basis={}
    for j in range(k+1):
        check(w,b,c,1)
        p=w
        while p and p.LM in basis:
            p=p-basis[p.LM]*p.LC
        assert p
        basis[p.LM]=p.monic()
        # Division over QQ[x,y] with leading monomial x^a y^b.
        # The displayed expansion guarantees the stronger remainder bound.
        H,f=H.div(U-s)
        check(f,b,c,0)
        assert f.degree(x)<a and f.get((0,0),0)==0
        if j==k:
            assert f==t**r
        wnext=bracket(U,H)
        assert bracket(U,f)+(U-s)*wnext==w
        w=wnext
    assert not H and not w
    return k+1


def projection(A,B,q,terms):
    # Projection of (t^q+x)^(d/q) in x. Negative powers of y are kept explicitly.
    out=[]
    a=q*A
    for d in range(1,terms+1):
        f={}
        coeff=QQ.one
        for i in range(d*A//(a-1)+1):
            if coeff:
                f[d*A-(a-1)*i,B*(d-q*i)]=coeff
            coeff*=QQ(d-i*q,q*(i+1))
        if any(h<0 for u,h in f):
            out.append((d,min(f)))
            break
    assert out
    return out[0]


if __name__=="__main__":
    count=steps=0
    for k in range(1,21):
        for s in (0,-2,1):
            steps+=step_chain(k+3,1,2,1,k,s)
            count+=1
    for q in range(3,8):
        for r in range(1,q):
            if gcd(q,r)>1:
                continue
            for k in (1,2,4):
                steps+=step_chain(10,3,q,r,k,3)
                count+=1
    print("Exact rectangular chains",count,"verified steps",steps,"longest",21)
    for A,B,q in ((3,1,2),(4,2,3),(6,3,5),(7,4,2)):
        d,term=projection(A,B,q,2*A*q)
        # In these examples x+x^(qA)y^(qB) is a submersion, but not a Keller coordinate.
        print("first nonpolynomial x projection",(A,B,q),d,term)
        assert d==A*q-1 and term==(0,-B)
    print("All tests passed.")
