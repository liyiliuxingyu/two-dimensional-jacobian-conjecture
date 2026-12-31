"""Exact coefficient elimination and a good-prime nonvanishing test."""
import sympy as s
x,a,b,c,h,g,r=s.symbols('x a b c h g r')
def pq(a,x,d,L,H):
    u=x-d
    return ((a*L**2+u*L*H+a**2*H**2).expand(),(u*L**3+6*a**2*L**2*H+3*a*u*L*H**2+(u**2-2*a**3)*H**3).expand())

b=5
r=-450
D=(3*a*b+b**3+3*g)/2
c=r-a**2-a*b**2+b*(3*a*b+b**3+g)/2
P,Q=pq(a,x,D,b*x+c,x+g)
P0=5*x**3-450*x**2+12825*x-111375
Q0=x**5-12150*x**3+850500*x**2-22416750*x+s.Rational(422364375,2)
eqs=[(P-P0).coeff(x,i) for i in (1,0)]+[(Q-Q0).coeff(x,i) for i in (3,2)]
E=[4*j for j in eqs]
r=3*a**4-41*a**3+195*a*a-375*a+245
u=(a-4)*(a*a-5*a-5)*r
v=48*a**6-878*a**5+5944*a**4-17560*a**3+17690*a**2+10595*a-16325
G=s.groebner([E[0],E[2]],g,a,domain=s.QQ)
assert [p.as_expr() for p in G.polys]==[s.expand(g+v/165),s.expand(u/3)]
assert s.degree(s.gcd(u,s.diff(u,a)),a)==0
assert s.rem(v+165*(2*a*a-15*a-5),r,a)==0
assert s.rem(v-165*(3*a+15),(a-4)*(a*a-5*a-5),a)==0
assert s.degree(s.gcd(r,s.rem(E[3].subs(g,2*a*a-15*a-5),r,a)),a)==0
print("Q basis on seven points: g+v/165, u/3")
print("quartic component: g=2a^2-15a-5, all have a nonzero quadratic correction")

from itertools import combinations
def certify(p,roots):
    assert s.isprime(p) and (2*3*5*7*11)%p
    assert len(roots)==len(set(roots))==7 and all(int(u.subs(a,j))%p==0 for j in roots)
    def pol(z,v=x):
        return s.Poly(z,v,modulus=p)
    def graph(j):
        g=-(48*j**6-878*j**5+5944*j**4-17560*j**3+17690*j**2+10595*j-16325)*pow(165,-1,p)%p
        D=(15*j+125+3*g)*pow(2,-1,p)%p
        c=(-450-j*j-25*j+5*(15*j+125+g)*pow(2,-1,p))%p
        L=pol(5*x+c)
        H=pol(x+g)
        W=pol(x-D)
        J=L**3-3*j*L*H**2-W*H**3
        Pt=j*L**2+W*L*H+j*j*H**2
        Qt=W*L**3+6*j*j*L**2*H+3*j*W*L*H**2+(W**2-2*j**3)*H**3
        assert J.degree()==4 and J.gcd(J.diff()).degree()==0
        assert J.gcd(W**2-4*j**3).degree()==0
        X=pol(x**3-3*j*x+D)
        Y=L.compose(X)*pol(x)+H.compose(X)*pol(x**2-2*j)
        assert X.diff().gcd(Y.diff()).degree()==0
        return j,X,Y,J,Pt,Qt
    V=[graph(j) for j in roots]
    count={}
    for i,X,Y,J,U,V0 in V:
        H=[]
        for j,_,_,K,Pj,Qj in V:
            if i==j:
                continue
            h=3*(U-Pj).compose(X)*Y+(V0-Qj).compose(X)
            if h.degree()==0:
                assert not h.is_zero
            else:
                assert h.gcd(h.diff()).degree()==0,(p,i,j,"multiple")
                assert h.gcd(K.compose(X)).degree()==0 and h.gcd(J.compose(X)).degree()==0,(p,i,j,"node")
                H.append((j,h))
            tag=lambda z0: (z0*z0-5*z0-5)%p==0
            if tag(i) and tag(j):
                assert h.degree()==0
            elif (tag(i) and j==4) or (tag(j) and i==4):
                assert h.degree()==5
            else:
                assert h.degree()==6
            count[h.degree()]=count.get(h.degree(),0)+1
        for (j,h),(k,v) in combinations(H,2):
            assert h.gcd(v).degree()==0,(p,i,j,k,"triple")
    print(p,roots,"ordered pair counts",sorted(count.items()))
    return count

assert certify(919,[4,33,426,457,557,718,891])=={0:2,5:4,6:36}
print("good reduction at 919: 7 nodal curves, all pairwise tests and triple exclusions passed")
