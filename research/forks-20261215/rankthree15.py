"""G204o-q. The two types AB and BC of horizontal pairs, rank three.
o=theta, D=Delta_+, E=Delta_-. Use the geometry from G204h-i.
"""
from sympy import QQ,sqrt
from sympy.polys.rings import ring
K=QQ.algebraic_field(sqrt(-2),sqrt(-6))
R,o,D,d=ring('o D d',K)
s=K.from_sympy(sqrt(-2))/4
A=5*s-K.one/2
B=s-K.one/2
C=4*s-K.one/2
z=3*K.from_sympy(sqrt(-6))/8
a=2*z

def jet(L,b,c,d,h,k,r,e=0,f=0,g=0,m=0,n=0,j0=0):
    p=(1,1-2*A,A*A-2*A,A*A)
    q=(1,1-A,-A)
    F={(0,3):1,(1,3):-C,(2,2):a,(3,2):b,(0,1):-1,(1,1):c,
       (2,1):d,(3,1):e,(4,1):f,(5,1):g,(1,0):h,(2,0):k}
    G={(0,2):1,(1,2):-B,(3,1):L,(0,0):-1,(1,0):r,(3,0):m,
        (4,0):n,(5,0):j0}
    J={}
    for (i,j),x0 in F.items():
        for (a0,l),y0 in G.items():
            deg=5-j-l
            for ip,x1 in enumerate(p):
                for iq,y1 in enumerate(q):
                    t=i+a0+ip+iq+2*deg-4
                    if t>5:continue
                    fac=(3-i+ip)*l-(2-a0+iq)*j
                    coeff=R.one*fac*x0*y0*x1*y1
                    J[t,deg]=J.get((t,deg),R.zero)+coeff
    assert not any(c0 for (t,l),c0 in J.items() if t<0)
    return {tl:c0 for tl,c0 in J.items() if c0}

def val(J,k,der=False):
    return sum(c*(l*z**(l-1) if der and l else (0 if der else z**l))
               for (n,l),c in J.items() if n==k)
def shift(J,x,uorder):
    from math import comb
    Y={}
    for (n,l),c in J.items():
        for a in range(min(l,(5-n)//uorder)+1):
            t=(n+uorder*a,l-a)
            Y[t]=Y.get(t,R.zero)+c*comb(l,a)*x**a
    return Y
for sigma in (-1,0):
    r=B-2*o
    c=C-2*o+D
    h=D

    def solve(L):
        x=-L/(sigma-B)/2-sigma*(2*o+D)/2-sigma**2-(1+sigma)*D/2
        b=(A-C)*(A**2+o*A+x+2*L/(A-B))-a*A
        return x,b,val(jet(L,b,c,0,h,0,r),1)

    J=solve(0*o)[2]
    dt=solve(R.one)[2]-J
    assert dt.is_ground and dt
    L=-J/dt
    x,b,J=solve(L)
    assert not J
    y=x+(1+sigma)*D
    def HA(t):return t**2+o*t+x
    def HB(t):return t**2+(o+D)*t+y
    assert HB(o)-HA(o)==D*(o+1+sigma)
    assert (HB(sigma)+HA(sigma))*(sigma-B)==-L
    assert (A*a+b-(A-C)*HA(A))*(A-B)==2*(A-C)*L
    k=-(3*o**2+o*(-3*C+c)+a+2*y-2*D*(2-3*A))-d
    e=f=g=m=n=j0=0
    for v in (K.zero,-K.one,A):
        b1=HB(v)
        b2=-L/(v-B)-b1
        if v==sigma:assert b2==HA(v)
        key=K.one
        for j in (K.zero,-K.one,A):
            if v!=j:key=key*(v-j)
        m0=((v-B)*b1*b2+v**5-r*v**4)/key
        if v==A:
            hA=HA(A)
            tt=(v-C)*((hA-(b1+b2))**2+2*b1*b2)
        else:
            tt=(v-C)*b1*b2-(b1+b2)*(a*v+b+(v-C)*(b1+b2))
        e0=(tt+v**5-c*v**4-d*v**3)/key
        e+=e0
        f+=e0*(v+1-A)
        g+=e0*(v**2+(1-A)*v-A)
        m+=m0
        n+=m0*(v+1-A)
        j0+=m0*(v**2+(1-A)*v-A)
    J=jet(L,b,c,d,h,k,r,e,f,g,m,n,j0)
    assert not val(J,1) and not val(J,0) and not val(J,0,True)
    for t in (1,2):
        J=shift(J,-val(J,t,True)/4,t)

    p=val(J,3)
    assert p.diff(d).is_ground and p.diff(d)
    d0=d-p/p.diff(d).LC
    eq=[val(J,t).compose(d,d0).compose(D,D-o) for t in (2,4,5)]
    p=eq[0]
    assert p.diff(o).is_ground and p.diff(o)
    o0=o-p/p.diff(o).LC
    p,q=[v.compose(o,o0) for v in eq[1:]]
    assert p.degrees()==(0,4,0) and q.degrees()==(0,5,0)
    assert p.gcd(q)==R.one
    print('AB sigma, degrees, gcd',sigma,p.degrees(),q.degrees(),p.gcd(q).as_expr())

for sigma in (-1,0):
    tau=-1-sigma
    E=2*o+D+2*(A+tau)
    r=B-2*o
    c=C-2*o+D-E
    h=D+E

    def solve(L):
        y=-L/(sigma-B)/2-sigma*(D+E)/2+A*tau
        b=(A-C)*(-(A**2+(o+D)*A+y)+L/(A-B))-a*A
        return y,b,val(jet(L,b,c,0,h,0,r),1)

    J=solve(0*o)[2]
    dt=solve(R.one)[2]-J
    assert dt.is_ground and dt
    L=-J/dt
    y,b,J=solve(L)
    assert not J
    x=y-2*A*tau
    def HC(t):return -t**2+(-o+E)*t+x
    def HB(t):return t**2+(o+D)*t+y
    assert HB(o)-HC(o)==2*(o-A)*(o-tau)
    assert (HB(sigma)+HC(sigma))*(sigma-B)==-L
    assert (A*a+b+(A-C)*HB(A))*(A-B)==(A-C)*L
    def dk(f,DP,DM,q):
        return -(3*f*o**2+f*o*(-3*C+c)+a+2*q-2*DP*(2-3*A)+f*DM**2)
    d=(dk(1,D,E,y)-dk(-1,E,D,x))/2
    k=dk(1,D,E,y)-d
    e=f=g=m=n=j0=0
    for v in (K.zero,-K.one,A):
        b1=HB(v)
        b2=-L/(v-B)-b1
        if v==sigma:assert b2==HC(v)
        key=K.one
        for j in (K.zero,-K.one,A):
            if v!=j:key=key*(v-j)
        m0=((v-B)*b1*b2+v**5-r*v**4)/key
        tt=(v-C)*b1*b2-(b1+b2)*(a*v+b+(v-C)*(b1+b2))
        e0=(tt+v**5-c*v**4-d*v**3)/key
        e+=e0
        f+=e0*(v+1-A)
        g+=e0*(v**2+(1-A)*v-A)
        m+=m0
        n+=m0*(v+1-A)
        j0+=m0*(v**2+(1-A)*v-A)
    J=jet(L,b,c,d,h,k,r,e,f,g,m,n,j0)
    assert not val(J,1) and not val(J,0) and not val(J,0,True)
    for t in (1,2):
        J=shift(J,-val(J,t,True)/4,t)
    eq=[val(J,t).compose(D,D-o) for t in (2,3,4,5)]

    p=eq[0]
    assert p.diff(D).is_ground and p.diff(D)
    D0=D-p/p.diff(D).LC
    p,q=[v.compose(D,D0) for v in eq[1:3]]
    assert p.degrees()==(4,0,0) and q.degrees()==(5,0,0)
    assert p.gcd(q)==R.one
    print('BC sigma, degrees, gcd',sigma,p.degrees(),q.degrees(),p.gcd(q).as_expr())
