"""Exact sign certificates over integer polynomial rings (G4719--4727)."""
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

def subpoly(P,sign,off,minimum,delta):
    a,b=map(int,P.degrees())
    t=sign*(T+off)
    low=minimum
    high=3*t**2-25*delta
    u=25*low+high*D
    v=25*(1+D)
    table=[u**j*v**(b-j) for j in range(b+1)]
    row=[0]*(b+1)
    for (i,j),c in P.terms():
        row[int(j)]+=c*t**int(i)*5**(a-int(i))
    return sum(row[j]*table[j] for j in range(b+1))

def fixed(r,s,D0,limit):
    N=6*T**2-1
    h=Rat(1,2*T-1)
    z={(0,0):1,(1,0):2,(2,0):1,(0,1):2,(1,1):2,(0,2):1}
    d={(0,0):h}
    out=[]
    for j in range(3):
        for i in range(limit+1):
            if not(i+j):continue
            L=1-2*N+i*r+j*D0
            S=Rat(0)
            for a in range(i+1):
                for b in range(j+1):
                    t=(a,b);u=(i-a,j-b)
                    S+=d.get(t,Rat(0))*L*d.get(u,0)+6*z.get(t,0)*d.get(u,0)+3*z.get(u,0)*z.get(t,0)
            if j==2 and i*r>=2*s+1:
                l=r*i-2*s-1
                ret=Rat(0)
                if l%r==0:
                    ret=d[l//r,0]*(1-2*(N-l))+3*z.get((l//r,0),0)
                out.append((S,ret))
            else:d[i,j]=-S/(2*(h*L+3))
    return out


def signcheck(p):
    a,b=map(int,p.degrees())
    assert p(0,0)>0
    assert all(x>0 for x in p.coeffs())
    # Include the top coefficient in D even when the variable T is zero.
    assert p.to_dict().get((0,b),0)>0
    return (a,b,len(p.coeffs()))

# Binomial: no D term is used.
d=topjets(1,5,0)
a,b,c=[d[i,0] for i in range(3,6)]
ratio=b*b/(a*c)
assert not (b*b*ratio.d-a*c*ratio.n).n
for p in (ratio.d,ratio.n-ratio.d):
    for sign in (-1,1):
        print("binomial",sign,signcheck(p.compose(sign*(T+1),D)))

# Trinomial: D ranges from 4 to 3*T**2-6, |T|>=9/5.
d=topjets(3)
a,b,c=[d[i,2] for i in range(1,4)]
ratio=b*b/(a*c)
assert not (b*b*ratio.d-a*c*ratio.n).n
for p in (ratio.d,ratio.n-ratio.d):
    deg=tuple(map(int,p.degrees()))
    for sign in (-1,1):
        f=subpoly(p,sign,9,4,6)
        assert f.degrees()[1]==deg[1]
        print("trinomial",sign,deg,signcheck(f))

# The omitted tail at k>=N. For s=2 or 3 only the first row is used.
for s in range(1,5):
    m=2*s//3+1
    both=(s==1 or s==4)
    out=fixed(3,s,3*T**2-1-s,m+int(both))
    a,b=out[0]
    if both:
        c,d=out[1]
        f=a*d-b*c
    else:
        assert b.n==0
        f=a
    for sign in (-1,1):
        p=f.n
        k=int(p.degrees()[0])
        v=sum(x*sign**int(i)*(T+13)**int(i)*10**(k-int(i))
              for (i,_),x in p.terms())
        sg=1 if v(0,0)>0 else -1
        print("boundary",s,sign,sg,signcheck(sg*v))
