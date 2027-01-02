"""Symbolic coordinates for three disjoint supports, including the product model."""
from itertools import product
from sympy import symbols, Matrix, diff, expand, cancel, Function, Poly


def jac(p,q,x,y):
    return diff(p,x)*diff(q,y)-diff(p,y)*diff(q,x)


def conics():
    a,b,c,d=symbols("a b c d")
    f=a*b-1
    for i in (1,2):
        g=f+c*a**i
        assert expand(jac(f,g,a,b)+i*(g-f))==0
        for j in (1,2):
            h=f+d*b**j
            r=Poly(cancel(a**j*h.subs(b,(1-c*a**i)/a)),a)
            assert r.nth(0)==d and r.nth(i)==-d*j*c
    print("Conics: two brackets and four mixed directions")


def width():
    # P=(i,j,0) and h is the third coordinate of the permuted apex.
    count=0
    for h,z,A in product(range(2),range(1,14),range(-16,0)):
        B=z+1-h
        for i,j in product(range(11),repeat=2):
            if i+j==0:
                continue
            assert i*B>1-h or i==0
            assert abs(j*(B-2*A))>1-h or j==0
            if i and j:
                assert j*B-i*A>1-h
                if i+2*j<=3:
                    assert (i,j)==(1,1)
            count+=1
    print("Widths and distinct leading orders",count)


def product_surface():
    a,w,c,d,l,s,t,v,f=symbols("a w c d l s t v f")
    p=a*w+c
    z=a*p
    assert cancel(jac(z,p,a,w)/z)==1
    assert jac(1/s,v*s**2-c*s,s,v)==-1
    for b,j in product(range(1,6),repeat=2):
        g=v+d
        F=l*v**(b+2)*g**j/f
        S=f/v
        T=F/v
        assert cancel(F.subs(f,F)-f)==0
        assert cancel(jac(v,F,v,f)+F/f)==0
        assert cancel((S*T-l*v**b*g**j))==0
        assert cancel(T.subs(f,v*s).diff(s)+T.subs(f,v*s)/s)==0
        C=s*t-l*v**b*g**j
        assert (C.diff(v).subs(v,0)==0)==(b>1)
        assert (C.diff(v).subs(v,-d)==0)==(j>1)
    print("Product surfaces: 25 changes, inverses, volume signs and singularities")
    # Simultaneously test the two possible leading constants of S/v.
    for k in (1,-1):
        V=1/t
        X=k*V+2
        Y=V*(V+3)/X
        x=lambda u: V*u**2-c*u-1/u
        e=cancel(-Y*x(Y)/(X*x(X)))
        assert e.subs(t,0)==-1
    print("Equal pole directions give ratio -1")


def identity():
    a,f,g=symbols("a f g")
    G=Function("G")(a,f)
    # First two rows dlog a and df, third row dR in log coordinates.
    A=Matrix([[1,0,0],[0,f,0],[-a*G.diff(a),-f*G.diff(f),g]])
    assert A.det()==f*g
    print("Ambient logarithmic determinant f*g")


if __name__=="__main__":
    conics()
    identity()
    width()
    product_surface()
