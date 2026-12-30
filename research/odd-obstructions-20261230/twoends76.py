"""Signs for the finite widths D=3 and D=5 on the two half-lines."""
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

def topjets(r,E,I=3,J=2):
    N=6*T**2-1
    h=Rat(1,2*T-1)
    z={(0,0):1,(1,0):2,(2,0):1,(0,1):2,(1,1):2,(0,2):1}
    d={(0,0):h}
    for i in range(I+1):
        for j in range(J+1):
            if not(i+j):continue
            L=1-2*N+i*r+j*E
            S=Rat(0)
            for a in range(i+1):
                for b in range(j+1):
                    t=(a,b);u=(i-a,j-b)
                    S+=d.get(t,Rat(0))*L*d.get(u,0)+6*z.get(t,0)*d.get(u,0)+3*z.get(u,0)*z.get(t,0)
            d[i,j]=-S/(2*(h*L+3))
    return d


def get(e,I,J):
    d=topjets(2,e,I,J)
    return {k:v*(-1)**(k[0]+k[1]+1)*(2*T-1) for k,v in d.items()}
def check(name,elist):
    for index,v in enumerate(elist):
        print(name,index+1,end=' ')
        for sign in [-1,1]:
            a,b=(p.compose(sign*(T+6),D) for p in (v.n,v.d))
            assert a(0,0)*b(0,0)>0
            assert all(y*a(0,0)>0 for y in a.coeffs())
            assert all(y*b(0,0)>0 for y in b.coeffs())
            print((int(a.degrees()[0]),int(b.degrees()[0])),end=' ' if sign<0 else '')
        print()
d=get(5,7,2)
u,v,a,b,c,e=[d[i] for i in [(3,1),(4,1),(6,0),(1,2),(7,0),(2,2)]]
check("five",[u,v,a,b,a*e-b*c])
d=get(3,5,3)
a,b,c,e,f,G,H,J,K=[d[i] for i in [(2,1),(3,1),(0,3),(4,1),(1,3),(4,0),(1,2),(5,0),(2,2)]]
R=f*b-e*c
S=H*b-G*c
U=K*b-J*c
check("three",[a,b,c,e,f,G,H,f*b-2*e*c,b*b-a*e,S,(S+K*a)*R-a*f*U])
