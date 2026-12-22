"""Small potential: threefold examples and the isolated critical points in degree six."""
from sympy import Poly, QQ, Rational as Q, symbols, expand, factor, diff, hessian
z,t=symbols("z t")


def potential(n,terms):
    a=symbols("a:"+str(n-1))
    b=[0,0]+list(a[::-1])
    value=0
    for j,h in terms:
        k=n+j
        w=[1]
        for d in range(1,k+2):
            part=sum((((k+n)*i)-n*d)*b[i]*w[d-i] for i in range(2,min(d,n)+1))
            w.append(expand(Q(1,n*d)*part))
        value+=h*Q(n,k)*w[-1]
    return a,expand(value)


for n in (2,3):
    terms=[(3,1),(-1,-Q(3,8))] if n==2 else [(4,1),(-1,-Q(4,9))]
    a,f=potential(n,terms)
    print("n",n,"potential",f)
    if n==2:
        x,=a
        assert 8*f==x**3-3*x
        for root in [1,-1]:
            assert diff(f,x).subs(x,root)==0 and diff(f,x,2).subs(x,root)!=0
    else:
        x,y=a
        assert expand(f-2*x*x*y/9+y**4/81+4*x/9)==0
        assert expand(diff(f,x)-Q(4,9)*(x*y-1))==0
        def normal(g):
            p,q=factor(g.subs({x:1/t,y:t})).as_numer_denom()
            assert Poly(q,t).gcd(Poly(2*t**5-9,t)).degree()==0
            return Poly(p,t,domain=QQ).rem(Poly(2*t**5-9,t,domain=QQ)).as_expr()
        assert normal(diff(f,y))==0 and normal(f+Q(5,18)/t)==0
        print("critical x=1/t, y=t, 2*t^5=9, Hessian remainder",normal(hessian(f,a).det()))
        assert Poly(normal(hessian(f,a).det()),t).gcd(Poly(2*t**5-9,t)).degree()==0


a,f=potential(6,[(9,1),(-3,-Q(3,8))])
point=dict(zip(a,[0,0,t,0,0]))
mod=Poly(t**3+6,t,domain=QQ)
def red(g):
    return Poly(g.subs(point),t,domain=QQ).rem(mod).as_expr()
assert all(red(diff(f,v))==0 for v in a)
D=red(hessian(f,a).subs(point).det())
V=red(f)
print("six U=w^6+t*w^2, t^3=-6, potential",V,"Hessian",D)
for g in [V,D]:
    assert Poly(g,t,domain=QQ).gcd(mod).degree()==0
