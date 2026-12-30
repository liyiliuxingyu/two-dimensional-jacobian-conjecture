"""Trace discriminant tests on ramified surface maps, without a Keller assumption."""
import sympy as sp
from math import gcd
from itertools import product
x,y,t,z,u,v=sp.symbols("x y t z u v")
def sq(A):
    N,D=sp.fraction(sp.cancel(A))
    assert N!=0
    for B in (N,D):
        assert all(e%2==0 for _,e in sp.factor_list(B,t)[1])

def germ(P,e,add):
    f=sp.integrate(sp.expand((x-P)**(e-1)),v)+add
    a=P.subs(v,t)
    b=sp.expand(f.subs({x:a,v:t}))
    g=sp.resultant(x-a,y-b,t)
    assert len(sp.factor_list(g)[1])==1 and sp.factor_list(g)[1][0][1]==1
    c=sp.cancel(sp.diff(g,y).subs({x:a,y:b})/sp.diff(a,t))
    assert sp.denom(c).is_number
    D=sp.discriminant(f-y,v)
    assert sp.cancel(D/g**(e-1)).is_number
    return (e,f,a,b,g,c)

families=[germ(v**2+v,2,0),germ(v**3-3*v,2,x**2),
    germ(v**4-v,3,x-1),germ(v**3-2*v**2,4,2*x+5)]
for i,(e,f,a,b,g,c) in enumerate(families):
    R=sp.cancel((f.subs(x,a)-b)/(v-t)**e)
    assert sp.denom(R).is_number and R.subs(v,t).expand()!=0
    D=sp.discriminant(R,v)
    sq(D/c**(e-1))
    ds=[sp.degree(c,t)]
    for j,(h,H,_,_,G,_) in enumerate(families):
        if j==i: continue
        # Test a second finite source separately on the first parameter.
        I=sp.expand(G.subs({x:a,y:b}))
        d2=sp.discriminant(H.subs(x,a)-b,v)
        assert I!=0 and sp.cancel(d2/I**(h-1)).is_number
        sq(D*d2/(c**(e-1)*I**(h-1)))
        ds.append(sp.degree(I,t))
    print("axis",i,"e",e,"ordinary degree",sp.degree(R,v),"conductor and intersection degrees",ds)
F=v**4+v*u
G=v**6+sp.Rational(3,2)*v**3*u+sp.Rational(3,8)*u**2
assert sp.expand(sp.diff(F,u)*sp.diff(G,v)-sp.diff(F,v)*sp.diff(G,u)+3*u**2/4)==0
assert sp.expand(-8*v**2*(G.subs(u,(t**2-v**4)/v)-t**3)-(v**2-t)**3*(v**2+3*t))==0
for s in range(1,31):
    count=gcd(s,3)
    assert (2*s-count)%2==1
    if s%2:
        assert count==gcd(s,(3-s)//2) and (s-count)%2==0
print("cusp: 30 smooth cases, 15 quotient cases")
total=0
for j,e,k,m in product(range(1,13),range(2,17),range(1,7),range(1,10)):
    if gcd(e,j)!=1:
        continue
    a=pow(e,-1,j)
    L,u0=divmod(j*k*m-1+e*a,j)
    assert u0==0
    b=list(range(k*e))
    # k blocks with an L-step rotation after a full trip through the blocks.
    cycle=[]
    for i in range(k*e):
        if b[i]<0: continue
        r=i
        n=0
        while b[r]>=0:
            b[r]=-1
            n+=1
            r=r+e if r<(k-1)*e else (r+L)%e
        assert r==i
        cycle.append(n)
    g=gcd(e,j*k*m-1)
    assert cycle==[k*e//g]*g
    assert (k*e-g-e*(k-1)-(e-1)*L)%2==0
    assert (k*(e-1)*(m-1)-k*e+g-(k-1))%2==0
    total+=1
print("axial permutations checked",total)
