"""Uniform bounds for the two recurrences, using outward integer endpoints.
Uses python-flint only to generate the initial rational functions.
"""
if not __debug__:
    raise RuntimeError("This certificate requires assertions")
from flint import fmpz_mpoly_ctx
C=fmpz_mpoly_ctx.get(('T','D'))
T,D=C.gens()
unit=1+T*0
class Rat:
    def __init__(s,n,d=1):
        n,d=unit*n,unit*d
        assert d
        g=n.gcd(d)
        if d.leading_coefficient()<0:g=-g
        s.n,s.d=n//g,d//g
    def __neg__(s):return Rat(-s.n,s.d)
    def __mul__(s,b):
        if isinstance(b,Rat):return Rat(s.n*b.n,s.d*b.d)
        return Rat(s.n*b,s.d)
    __rmul__=__mul__
    def __add__(s,b):
        if isinstance(b,Rat):return Rat(s.n*b.d+s.d*b.n,s.d*b.d)
        return Rat(s.n+b*s.d,s.d)
    __radd__=__add__
    def __truediv__(s,b):
        if isinstance(b,Rat):return Rat(s.n*b.d,s.d*b.n)
        return Rat(s.n,s.d*b)
    def __sub__(s,b):return s+(-b)

def topjets(r,I=3,J=2):
    N=6*T**2-1
    h=Rat(1,2*T-1)
    z={(0,0):1,(1,0):2,(2,0):1,(0,1):2,(1,1):2,(0,2):1}
    d={(0,0):h}
    for i in range(I+1):
        for j in range(J+1):
            if not(i+j):continue
            L=1-2*N+i*r+j*D
            S=Rat(0)
            for a in range(i+1):
                for b in range(j+1):
                    t=(a,b);u=(i-a,j-b)
                    S+=d.get(t,Rat(0))*L*d.get(u,0)+6*z.get(t,0)*d.get(u,0)+3*z.get(u,0)*z.get(t,0)
            d[i,j]=-S/(2*(h*L+3))
    return d


d=topjets(2,4,1)
f={(i,j):x*(2*T-1)*((-1)**(i+j)) for (i,j),x in d.items()}
q=3*T**2-1
de=-f[1,0]-2
et=f[2,0]-1-de
dD=-f[0,1]-2
M=f[1,1]-2-dD
a=-f[3,0]
coeffs={'A':de*q, 'B':et*q*q,'C':a*q*q*q,'K':(f[4,0]/f[3,0]-1)*q,'D':dD,'M':M*q,'X':-f[2,1]/(a*q),'V':(f[2,1]-f[3,1])/a}


prec=10**12
class I:
    __slots__=('l','h')
    def __init__(s,l,h=None):
        s.l=l
        s.h=l if h is None else h
        assert s.l<=s.h
    def __neg__(s):return I(-s.h,-s.l)
    def __add__(s,b):
        if isinstance(b,int):return I(s.l+b*prec,s.h+b*prec)
        return I(s.l+b.l,s.h+b.h)
    __radd__=__add__
    def __sub__(s,b):return s+(-b)
    def __rsub__(s,b):return (-s)+b
    def __mul__(s,b):
        if isinstance(b,int):
            return I(s.l*b,s.h*b) if b>=0 else I(s.h*b,s.l*b)
        v=(s.l*b.l,s.l*b.h,s.h*b.l,s.h*b.h)
        return I(min(v)//prec,-((-max(v))//prec))
    __rmul__=__mul__
    def __truediv__(s,b):
        if isinstance(b,int):
            assert b>0
            return I(s.l//b,-((-s.h)//b))
        assert b.l>0
        return s*I(prec**2//b.h,-((-prec**2)//b.l))
    def hull(s,b):return I(min(s.l,b.l),max(s.h,b.h))
    def widen(s,rate=10):
        a=(s.h-s.l)//rate+100
        return I(s.l-a,s.h+a)
    def contains(s,b):return s.l<=b.l and s.h>=b.h
    def __repr__(s):return str((s.l,s.h))

def unitval(n):return I(n*prec)

def trans(R,m):
    out=0
    for (i,j),a in R.terms():
        assert m>=i+2*j
        out+=a*T**int(m-i-2*j)*(3-T*T)**int(j)*D**int(j)
    return [(int(i),int(j),int(a)) for (i,j),a in out.terms()]

def setup(c):
    v=max(int(i+2*j) for i,j in c.d.monoms())
    return trans(c.n,v),trans(c.d,v)
sets=[setup(c) for c in coeffs.values()]

def bound(t,d,steps=16,show=False):
    t2=t*t
    # t interval should not straddle zero
    e=t2/(3-t2)
    assert e.l>=0
    TP=[unitval(1)];DP=[unitval(1)]
    for _ in range(12):TP.append(TP[-1]*t);DP.append(DP[-1]*d)
    def evalp(f):return sum(TP[i]*DP[j]*c for i,j,c in f)
    A,B,C,K,Z,M,X,V=[evalp(n)/evalp(b) for n,b in sets]
    assert C.l>0
    dt=unitval(1)/(2*steps)
    assert 2*e.h<=dt.l
    # j=1 at time zero; values j=0 live at -e.
    p=[1+e*K,K,X+e*V,V]
    prev=[p[0].hull(unitval(1)),K,p[2].hull(X),V]
    old=prev
    final=(d-e)/2
    def hull(a,b):return [x.hull(y) for x,y in zip(a,b)]
    def contains(a,b):return all(x.contains(y) for x,y in zip(a,b))
    def step(a,b,h):return [x+y*h for x,y in zip(a,b)]
    for i in range(steps):
        u=I(i*dt.l,(i+1)*dt.h)
        if u.l>final.h:break
        length=I(max(0,u.l-e.h),u.h)
        # r_k=(4q+1-k)/(4q+1-k-b), b=6T-3.
        beta=(6*t-3*t2)/(3-t2)
        def R(k):return 1+beta/(4+e-k-beta)
        # g(j): power 2*(j+3); x(j): power D+2*(j+2).
        rg=R(2*length+10*e);rx=R(d+2*length+8*e)
        box=p
        for rep in range(20):
            g,k,x,v=hull(prev,box)
            G,_,Y,_=hull(old,box)
            U=rg*(A*k-B*g+C*length*G*G/2)
            W=rx*(A*v-B*x+Z*k-M*g+C*length*G*Y)+2*k
            deriv=[k+e*U,U,v+e*W,W]
            want=step(p,deriv,I(0,dt.h))
            if contains(box,want):break
            box=[x.widen(20) for x in hull(box,want)]
        else:raise AssertionError("enclosure")
        assert dt.l==dt.h
        if u.h>=final.l:
            det=v*(v+e*W)-x*W
            if det.l<=0:return False
        p=step(p,deriv,dt)
        old=hull(old,box)
        prev=box
    return True


def boundg(t,steps=32,show=False):
    e=t*t/(3-t*t)
    assert e.l>=0
    TP=[unitval(1)]
    for _ in range(12):TP.append(TP[-1]*t)
    def evalp(f):return sum(TP[i]*c for i,j,c in f)
    A,B,C,K=[evalp(n)/evalp(b) for n,b in sets[:4]]
    assert C.l>0
    dt=unitval(1)/steps
    assert dt.l==dt.h
    assert 2*e.h<=dt.l
    p=[1+e*K,K]
    prev=[p[0].hull(unitval(1)),K]
    old=prev
    final=1-2*e
    def hull(a,b):return [x.hull(y) for x,y in zip(a,b)]
    def contains(a,b):return all(x.contains(y) for x,y in zip(a,b))
    def step(a,b,h):return [x+y*h for x,y in zip(a,b)]
    for i in range(steps):
        u=I(i*dt.l,(i+1)*dt.h)
        if u.l>final.h:break
        length=I(max(0,u.l-e.h),u.h)
        beta=(6*t-3*t*t)/(3-t*t)
        rg=1+beta/(4+e-(2*length+10*e)-beta)
        box=p
        for rep in range(20):
            g,k=hull(prev,box)
            G,_=hull(old,box)
            U=rg*(A*k-B*g+C*length*G*G/2)
            deriv=[k+e*U,U]
            want=step(p,deriv,I(0,dt.h))
            if contains(box,want):break
            box=[x.widen(20) for x in hull(box,want)]
        else:raise AssertionError("enclosure")
        if u.h>=final.l:
            if show:print(t,i,p,box)
            if k.h>=0 or g.l<=0:return False
        p=step(p,deriv,dt)
        old=hull(old,box)
        prev=box
    return True


for s in (1,2):
    jets=topjets(2,s+2,2)
    lo,hi=(jets[i,2] for i in [s+1,s+2])
    diff=-hi/lo-1
    for pol in (diff.n,diff.d):
        p=pol.compose(T,3*T**2-1-s)
        for sign in [-1,1]:
            t=p.compose(sign*(T+6),D)
            assert t(0,0)!=0 and all(sign**int(s-1)*c>0 for c in t.coeffs())
            print("fixed",s,sign,int(t.degrees()[0]),len(t.coeffs()))


def scan(t,d,level=0):
    try:
        passed=level>=5 and bound(t,d,16)
    except AssertionError:
        passed=False
    if passed:return 1,level
    if level>=20:
        raise AssertionError((t,d,level))
    either=(t.h-t.l)*5>=d.h-d.l
    a=t if either else d
    m=(a.l+a.h)//2
    left,right=I(a.l,m),I(m,a.h)
    k1,f1=scan(left,d,level+1) if either else scan(t,left,level+1)
    k2,f2=scan(right,d,level+1) if either else scan(t,right,level+1)
    return k1+k2,max(f1,f2)

def sweep(t,level=0):
    if level>=4 and boundg(t):
        return 1,level
    if level>=18:
        raise ArithmeticError(t)
    m=(t.l+t.h)//2
    a,b=sweep(I(t.l,m),level+1)
    c,d=sweep(I(m,t.h),level+1)
    return a+c,max(b,d)

for sign in (-1,1):
    t=sign*I(0,167*prec//1000)
    print("pure",sign,"leaves and max depth",sweep(t))
    print("mixed",sign,"leaves and max depth",scan(t,I(0,prec)))
