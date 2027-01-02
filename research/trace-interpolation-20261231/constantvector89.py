"""Vector projection in the polar algebra, constant slopes."""
import sympy as s
t,x,y=s.symbols("t x y")
P6=x**2+s.Rational(3,64)
Q6=x**4+9*x**2/8
P8=5*x**3-450*x**2+12825*x-111375
Q8=x**5-12150*x**3+850500*x**2-22416750*x+s.Rational(422364375,2)
C6=s.Rational(27,65536)
C8=s.Rational(1660753125,4)

X,Y=x,y
C,T=s.symbols('C T')
def basis(m,P,Q,K):
    f=y**3-3*P*y-Q
    J=f.diff(y)
    G=f.diff(x)+C*J
    nxt1=s.expand(x**(m-1)+G/m)
    nxt2=T+3*P*y+Q
    from functools import lru_cache
    @lru_cache(None)
    def redmono(i,j):
        if i>=m-1:
            return red(x**(i-m+1)*y**j*nxt1)
        if j>=3:
            return red(x**i*y**(j-3)*nxt2)
        return {(i,j):s.S.One}
    def red(p):
        r={}
        for (i,j),v in s.Poly(p,x,y).terms():
            for key,c in redmono(i,j).items():
                r[key]=r.get(key,0)+c*v
        return {a:s.expand(b) for a,b in r.items() if s.expand(b)!=0}
    def lam(p):
        return red(p).get((m-2,2),s.S.Zero)
    return f,J,red,lam,None

from itertools import combinations
def test(m,p,q,k,d):
    f,J,red,lam,L=basis(m,p,q,k)
    W=y-C*x
    Z=[(i,j) for j in range(3) for i in range(m-1)]
    N=len(Z)
    from functools import lru_cache
    @lru_cache(None)
    def get(i,j):
        r=red(J**i*W**j)
        return s.Matrix([r.get(a,s.S.Zero) for a in Z])
    def v(i,j,b):
        return get(i,j).applyfunc(lambda u:u.coeff(T,b))
    def span(i,j):
        return [v(i,j,t) for t in range((2*i+j)//3+1)]
    common=span(2,0)+span(2,1)+span(1,0)+[v(0,0,0)]
    if d==m-1:
        src=common
        target=[d*v(2,2,1)-2*v(1,1,0)]
    if d==m-2:
        src=common+[v(2,2,1),v(1,1,0)]
        target=[v(2,2,0)]
    if d==m-3:
        src=common+span(2,2)+span(1,1)+[v(0,1,0),v(2,3,2),v(1,2,1)]
        target=[d*v(2,3,1)-2*v(1,2,0)]
    M=s.Matrix.hstack(*src)
    A=s.Matrix.hstack(M,*target)
    from sympy.polys.matrices import DomainMatrix as DM
    ranks=[DM.from_Matrix(U).rank() for U in [M,A]]
    assert v(2,2,2)==9*v(0,0,0) and v(1,1,1)==3*v(0,0,0)
    assert ranks[1]==ranks[0]+1
    I=M.subs(C,13).rref()[1]
    assert len(I)==ranks[0]
    U=s.Matrix.hstack(*([src[i] for i in I]+target))
    h=s.S.Zero
    goal={(4,3):C,(5,2):C*(C+15)**4,(5,3):(C+15)**2,(5,4):1}[(m,d)]
    rows=[]
    for jj in combinations(range(N),len(I)+1):
        det=U[list(jj),:].det(method="domain-ge")
        if det==0:continue
        rr=s.gcd(h,det)
        if h!=rr:rows.append(jj)
        h=rr
        if s.expand(h-goal)==0:break
    print(m,d,"ranks",ranks,"columns",I,"gcd",s.factor(h),"rows",rows)
    assert s.expand(h-goal)==0
    if m==5 and d==2:
        rank0=[U.subs(C,0).rank() for U in (M,A)]
        assert rank0==[9,10]
        print("additional test at zero",rank0)
for d in [2,3,4]:test(5,P8,Q8,C8,d)
test(4,P6,Q6,C6,3)
print("constant slope necessary exceptions: m=4,C=0 and m=5,C=-15")
