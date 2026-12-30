"""Compare two local branches directly and check the homogeneous bracket formula."""
from sympy import symbols, expand, diff, simplify, factor, cancel, Matrix, Function, S


def local():
    s,t,c=symbols("s t c")
    p,q=Function("p")(s),Function("q")(s)
    E=Function("E")(s,t)
    F=E*(t-p)*(t-q)
    assert diff(F,t).subs(t,p)==E.subs(t,p)*(p-q)
    assert diff(F,t).subs(t,q)==E.subs(t,q)*(q-p)
    V,U=Function("V")(s,t),Function("U")(s,t)
    jac=diff(V,s)*diff(U,t)-diff(V,t)*diff(U,s)
    assert expand(jac+diff(V,t)*(diff(U,s)+diff(U,t)*diff(p,s))-
                  diff(U,t)*(diff(V,s)+diff(V,t)*diff(p,s)))==0
    assert Matrix([1/s,t/s]).jacobian([s,t]).det()==-1/s**3
    for k in range(1,12):
        a=-1+s+s**k
        b=-1+s-s**k
        f=(1+s+t**2)*(t-a)*(t-b)
        for x,eps in [(a,1),(b,-1)]:
            v=cancel(diff(f,t).subs(t,x)/(2*eps*s**k))
            assert v.subs(s,0)==2
    print("Two formal roots, relative derivative, plane Jacobian and contact 1 through 11")


def degrees():
    x,y,t=symbols("x y t")
    count=0
    for d in range(1,11):
        for e in range(1,12):
            for i in range(d+1):
                for j in range(e+1):
                    # Homogeneous monomials x^(d-i)y^i and x^(e-j)y^j
                    assert (d-i)*j-i*(e-j)==d*j-e*i
                    count+=1
    print("Homogeneous pairs",count)
    for h in range(1,26):
        a,b=3*h+1,h
        ell=t**b+t**a
        assert ell.subs(t,-1)==0
        assert diff(ell,t).subs(t,-1)!=0
        assert (t**(a-b)).subs(t,-1)==-1
    print("Top volume directions through degree 101")


def directions():
    from itertools import product
    t,z=symbols("t z")
    assert expand((1+t)*(1-z*t+t**2)*(1-(1-z)*t+t**2)
                  -(1+t**5)-(z-z**2+1)*(t**2+t**3))==0
    allrows={d:[] for d in range(4,8)}
    keep=[]
    for j in [1,2]:
        for h,u,v in product(range(3),repeat=3):
            d=2*j+h+2*u+2*v
            if d not in allrows:
                continue
            allrows[d].append((j,h,u,v))
            if h==2 and u==v==0:
                keep.append((d,j))
    assert [len(x) for x in allrows.values()]==[4,3,8,5]
    assert keep==[(4,1),(6,2)]
    print("Earlier directions",sum(map(len,allrows.values())),"with two fixed ends",keep)


if __name__=="__main__":
    local()
    degrees()
    directions()
