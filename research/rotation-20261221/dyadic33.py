"""Exact identities in G765-772. GF(2) tests do not enumerate its algebraic closure."""
import sympy as sp

z,A,C,Z,tau,R,W,B,D,DB,DD=sp.symbols("z A C Z tau R W B D DB DD")
alpha,mu,lam,TA,TZ=sp.symbols("alpha mu lam TA TZ")
E,O,H,Y,I,J=sp.symbols("E O H Y I J")


def eq(a,b=0):
    assert sp.cancel(a-b)==0


def algebra():
    # W=w, DD=w D', R=rho
    delta=B**2-D
    L=3*(delta**2-W*delta-W**3-2*C*B*(delta-W**2))-2*D*(DD+W)
    eq(L,3*D**2-2*D*DD-(6*B**2-6*C*B-W)*D
       +3*(B**4-2*C*B**3-W*B**2+2*C*W**2*B-W**3))
    base=3*(Z**2-alpha*z*Z-C*A*Z+lam*z*z*A-mu*z**3)-(A**2-2*Z)*(A*TA-TZ+alpha*z)
    front=L.subs({W:tau*z,B:R*A,D:R**2*(A**2-2*Z),
                  DD:2*R**2*(A*TA-TZ),C:R*C},simultaneous=True)
    rhs=base.subs({alpha:tau/(2*R**2),mu:tau**3/(4*R**4),lam:C*tau*tau/(2*R**2)})
    eq(front,4*R**4*rhs)
    # Mod 2 expansion with H=theta(I) and O=odd part of A.
    u=base.subs({Z:A*O+C*A+alpha*z+I,TZ:E*O+C*O+alpha*z+H,TA:O}).subs(A,E+O)
    v=(I**2+alpha*z*I+C*A*I+alpha*z*A*O+lam*z*z*A+mu*z**3+A**2*H).subs(A,E+O)
    assert sp.Poly(u-v,modulus=2).is_zero
    TE,TO=2*H,2*Y+O
    a=E+O
    P=E**2-O**2
    W0=E*TE-O*TO
    sub=base.subs({Z:a*O+C*a+alpha*z+I,
                   TZ:(TE+TO)*(O+C)+a*TO+alpha*z+J,A:a,TA:TE+TO})
    residual=3*a*a*O*O-P*W0
    eq(residual,2*(2*E**2*O**2+3*E*O**3+O**4-P*(E*H-O*Y)))
    rem=6*a*O*I+3*alpha*z*I-3*mu*z**3+C*(3*a**2*O+P*(TE+TO))
    rem+=2*(I+C*a+alpha*z)*(W0-J-C*(TE+TO))
    eq(sub,3*I**2+P*J+3*C*a*I+residual+3*alpha*z*a*O+3*lam*z*z*a+rem)
    print("G765, G765a, G766, G769, G769a identities checked")


# Bit i is the coefficient of z^i in GF(2)[z].
def mul(a,b):
    r=0
    while b:
        if b&1:
            r ^= a
        b >>= 1
        a <<= 1
    return r


def div(a,b):
    q=0
    assert b
    while a.bit_length()>=b.bit_length():
        j=a.bit_length()-b.bit_length()
        q ^= 1<<j
        a ^= b<<j
    return q,a


def sq(a):
    return mul(a,a)


masks=[sum(1<<i for i in range(j,128,4)) for j in range(4)]
even=masks[0]|masks[2]
odd=masks[1]|masks[3]


def residual(A,a,h):
    e,o=A&even,A&odd
    e2,o3=e&masks[2],o&masks[3]
    den=sq(A)
    num=mul(sq(o),mul(e,o)*h ^ (a<<1))
    w,r=div(num,den)
    u=(sq(sq(o))^mul(den,mul(e,e2)^mul(o,o3)))*h
    u^=mul(e,o)*(a<<1)
    if (a,h)==(0,1):
        lhs=mul(sq(e),mul(e^e2,e2)^sq(o3))
        lhs^=mul(sq(o),sq(e2)^mul(o^o3,o3))
        assert (u & masks[2])==lhs
    return not (r or w&even or w&2 or u&~masks[0] or u&1)


def tests():
    counts=[0,0,0]
    for A in range(4,1<<16,4):
        ok=residual(A,1,0)
        assert ok==bool(not (A&odd))
        counts[0]+=int(ok)
        end=residual(A,1,1)
        if end:
            assert not (A&odd)
            assert not (A&masks[2] and A&masks[0])
        counts[1]+=int(end)
        outer=residual(A,0,1)
        if outer:
            if not (A&even and A&odd) or A.bit_count()<=2:
                assert sum(bool(A&m) for m in masks)==1
            # z*A'=O. For a squarefree nonconstant factor this would be a unit.
            assert not div(mul(A&even,mul(A&odd,sq(A&odd))),sq(A))[1]
        counts[2]+=int(outer)
    mixed=(1<<4)*mul(1+2,1+(1<<4))
    assert residual(mixed,0,1) and mixed&even and mixed&odd
    print("GF(2) nonzero z^2 multiples of degree <=15:",(1<<14)-1)
    print("pass counts (interval, endpoint, outer):",*counts)
    print("mixed example z^4*(1+z)^5 passes the outer layer")


if __name__=="__main__":
    algebra()
    tests()
