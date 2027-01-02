"""G3150--3157, exact algebra and finite checks independent of phase comparison."""
from fractions import Fraction as Fr
from math import isqrt
import sympy as s

assert __debug__
u, v, x, t, J, c, l, R, n, m, r, p, i, j = s.symbols("u v x t J c l R n m r p i j")
a, b, h, nu, k = s.symbols("a b h nu k")
# The first two power sums after shifting the marked roots.
assert s.expand(-j*(R-1)+s.binomial(j,2).expand(func=True)-j*(j-(2*R-1))/2)==0
assert s.expand((-a+b*x)**2/x+(-a+b/x)**2*x-(x+1/x)*(a*a+b*b)+4*a*b)==0
# Formal PDE and raising identity with E = u d/du.
N=1-2*t*u+u**2
E=lambda f:u*s.diff(f,u)
Q=N**(-nu)
assert s.factor((s.diff(Q,u)-t*(E(Q)+2*nu*Q)+(1-t**2)*s.diff(Q,t))/Q)==0
assert s.factor(((1-t*t)*s.diff(Q,t,2)-(2*nu+1)*t*s.diff(Q,t)+E(E(Q))+2*nu*E(Q))/Q)==0
print("G3151, G3153, G3154: exact trace, substitution and generating PDE")
# Differentiation with t=sin(x); eliminate f'' and check the phase identity.
w=s.Function('w')(x)
z=s.cos(x)**(-nu)*w
eq=s.diff(z,x,2)-2*nu*s.tan(x)*s.diff(z,x)+l*(l+2*nu)*z
tar=s.diff(w,x,2)+((l+nu)**2+nu*(1-nu)/s.cos(x)**2)*w
assert s.trigsimp(s.factor(eq/z*w-tar))==0
omega=(k*k+h)
assert s.cancel((a*(omega*a/k)+b*b/k)/(a*a+b*b/k**2)-k-h*a*a/k/(a*a+b*b/k**2))==0
poly=s.expand(t*((t+c*J)**2+1)-2*(t+c*J))
assert s.rem(poly-c*c*(t*J**2-2*c*J-t),c*c+t*t-1,c)==0
assert s.rem(s.expand(t*(t*J**2-2*c*J-t)-(t*J-c+1)*(t*J-c-1)),c*c+t*t-1,c)==0
print("G3155, G3156: exact transformed ODE, angle and quadratic tests")
# Conservative rational bounds; no floating point evaluations.
assert Fr(99,70)**2>2 and (2-Fr(99,70))/4>Fr(381,1000)**2
assert Fr(619,1381)<Fr(67,100)**2
assert 6>Fr(24494,10000)**2 and 3*(Fr(24494,10000)-Fr(99,70))>Fr(31,10)
assert Fr(33,40)+(1+Fr(99,70))*Fr(67,1000)<1
assert Fr(737,1000)+Fr(8,31)<1 and 16*6<11*9
print("G3156: exact rational margins for both angle ranges")
sig=s.Rational(1,3)
for ll in range(2,22,2):
    a0=(ll+1)*s.gegenbauer(ll+1,-sig,t)
    b0=(ll-2*sig)*s.gegenbauer(ll,-sig,t)
    pos=s.gegenbauer(ll,sig,t)
    test=t*(a0**2+b0**2)-2*a0*b0
    assert s.gcd(pos,test,t)==1
    if ll==2:
        assert s.rem(test,pos,t)==-5*t/72
    tr=sum(s.gegenbauer(k0,-sig,t)*u**k0 for k0 in range(ll+1))
    assert s.expand(N*s.diff(tr,u)-sig*s.diff(N,u)*tr-u**ll*(-a0+u*b0))==0
print("G3153, G3156: QQ[t] l=2,4,...,20, all gcd 1, exact truncations")
# Separate finite cross-check modulo a prime, retaining polynomial degrees.
prime=1000003
assert all(prime%d for d in range(2,isqrt(prime)+1))
def trim(f):
    while f and f[-1]==0:
        f.pop()
    return f
def add(f,g):
    return trim([(z+w)%prime for z,w in zip(f+[0]*max(0,len(g)-len(f)),g+[0]*max(0,len(f)-len(g)))])
def scale(f,a):
    return trim([z*a%prime for z in f])
def mul(f,g):
    h=[0]*(len(f)+len(g)-1)
    for i0,x0 in enumerate(f):
        if x0:
            for j0,y0 in enumerate(g):
                h[i0+j0]+=x0*y0
    return trim([z%prime for z in h])
def gcdlen(f,g):
    while g:
        inv=pow(g[-1],-1,prime)
        while len(f)>=len(g):
            f=add(f,scale([0]*(len(f)-len(g))+g,-f[-1]*inv))
        f,g=g,f
    return len(f)
def polyseq(sgn,limit):
    h0,h1=[],[1]
    seq=[h1]
    for j0 in range(limit):
        tmp=add(scale([0]+h1,2*(3*j0+sgn)),scale(h0,-(3*j0+2*sgn-3)))
        h0,h1=h1,scale(tmp,pow(3*j0+3,-1,prime))
        assert len(h1)==j0+2
        seq.append(h1)
    return seq
limit=192
plus,minus=(polyseq(z,limit+1) for z in [1,-1])
for ll in range(2,limit+1,2):
    aa=scale(minus[ll+1],3*(ll+1))
    bb=scale(minus[ll],3*ll-2)
    test=add([0]+add(mul(aa,aa),mul(bb,bb)),scale(mul(aa,bb),-2))
    assert len(test)==2*ll+4 and gcdlen(plus[ll],test)==1
print("G3156 finite: mod",prime,"l=2,4,...,",limit,"retained degrees, all gcd 1")
count=0
for mm in range(7,150):
    if mm%2==0 or mm%3==0:
        continue
    for rr in range(1,80):
        if (rr*mm+1)%6!=0:
            continue
        pp=(rr*mm+1)//6
        for rr0 in range((mm+4)//3,75):
            if rr0%2 and 3*rr0-mm>=2:
                assert 2*(pp//rr)<rr0
                assert (rr0*(6*pp-1))%2==1 and (1-6*pp)%2==1
                assert 2*(3*rr0-mm)<6*(2*rr0-2)
                count+=1
print("G3157 finite: W=6 K=2 necessary integer tests",count)
print("No finite run replaces the phase or formal-series proofs.")
