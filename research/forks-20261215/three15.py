"""G204j. Three horizontal sections. Exact field Q(sqrt(-2),sqrt(-6))."""
from sympy import QQ,sqrt
from sympy.polys.rings import ring
K=QQ.algebraic_field(sqrt(-2),sqrt(-6))
R,o=ring('o',K)
s=K.from_sympy(sqrt(-2))/4
A=5*s-K.one/2
B=s-K.one/2
C=4*s-K.one/2
z=3*K.from_sympy(sqrt(-6))/8
a=2*z


def jet(L,b,c,d,e,h,r,m):
    # Form p^2 q^2 times the scaled Jacobian as in G204i.
    # Extract the terms of u^{-4} W(u,u^2 Z) through degree three.
    # Translate Y to set [u^2 V^0]G=0. Unknown terms in F,G
    # and horizontal partial fractions start too late for this jet.
    p=(1,1-2*A,A*A-2*A,A*A)
    q=(1,1-A,-A)
    F={(0,3):1,(1,3):-C,(2,2):a,(3,2):b,(0,1):-1,(1,1):c,
       (2,1):d,(3,1):e,(1,0):h}
    G={(0,2):1,(1,2):-B,(3,1):L,(0,0):-1,(1,0):r,(3,0):m}
    value=[R.zero]*4
    deriv=[R.zero]*4
    quadratic=R.zero
    negatives={}
    for (i,j),x0 in F.items():
        for (k,l),y0 in G.items():
            deg=5-j-l
            if deg<0:
                continue
            for ip,x1 in enumerate(p):
                for iq,y1 in enumerate(q):
                    n=i+k+ip+iq+2*deg-4
                    if n>3:
                        continue
                    fac=(3-i+ip)*l-(2-k+iq)*j
                    coeff=R.one*fac*x0*y0*x1*y1
                    if n<0:
                        key=(n,deg)
                        negatives[key]=negatives.get(key,R.zero)+coeff
                        continue
                    value[n]+=coeff*z**deg
                    if deg:
                        deriv[n]+=coeff*deg*z**(deg-1)
                    if n==1 and deg==2:
                        quadratic+=coeff
    assert not any(negatives.values())
    assert not value[0] and not deriv[0]
    return value,deriv,quadratic


for sigma in (-1,0):
    DL=-2*(A+(-sigma))
    DR=2*o-2
    r=B-2*o
    c=C-2*o+DL-DR
    h=DL+DR

    def solve(L):
        x=-L/(sigma-B)/2-sigma*(DL+DR)/2-(1+sigma)*DL/2
        b=(A-C)*(A**2+o*A+x+2*L/(A-B))-a*A
        return x,b,jet(L,b,c,0,0,h,r,0)[0][1]

    J=solve(0*o)[2]
    dt=solve(R.one)[2]-J
    assert dt.is_ground and dt
    L=-J/dt
    x,b,J=solve(L)
    assert not J
    y=x+(1+sigma)*DL
    def HA(t): return t**2+o*t+x
    def HB(t): return t**2+(o+DL)*t+y
    def HC(t): return -t**2+(-o+DR)*t+x
    assert HA(o)-HC(o)==2*o*(o+1)
    assert HB(o)-HC(o)==2*(o-A)*(o+1+sigma)
    assert HB(o)-HA(o)==DL*(o+1+sigma)
    assert (HB(sigma)+HC(sigma))*(sigma-B)==-L
    assert (A*a+b-(A-C)*HA(A))*(A-B)==2*(A-C)*L

    def dk(E,DP,DM,Q):
        j=E*o
        return -(3*E*o**2+j*(-3*C+c)+a+2*Q-2*DP*(2-3*A)+E*DM**2)

    d=(dk(1,DL,DR,y)-dk(-1,DR,DL,x))/2
    k0=dk(1,DL,DR,y)-d
    assert dk(-1,DR,DL,x)==k0-d
    # Interpolate [U]P and [1]T in the finite fibers 0,-1,A.
    e,m=0,0
    for v in (K.zero,-K.one,A):
        b1=v**2+v*(o+DL)+y
        b2=-L/(v-B)-b1
        key=K.one
        for j in (K.zero,-K.one,A):
            if v!=j:
                key=key*(v-j)
        m+=((v-B)*b1*b2+v**5-r*v**4)/key
        if v==A:
            hA=A**2+o*A+x
            k=(v-C)*((hA-(b1+b2))**2+2*b1*b2)
        else:
            k=(v-C)*b1*b2-(b1+b2)*(a*v+b+(v-C)*(b1+b2))
        e+=(k+v**5-c*v**4-d*v**3)/key
    J,D,Q1=jet(L,b,c,d,e,h,r,m)
    assert not J[1]
    crit2=J[2]-D[1]**2/8
    crit3=J[3]-D[1]*D[2]/4+Q1*D[1]**2/16
    print("sigma, degrees, gcd degree",sigma,crit2.degree(),crit3.degree(),
          crit2.gcd(crit3).degree())
    assert (crit2.degree(),crit3.degree())==(2,3)
    assert crit2.gcd(crit3)==R.one
