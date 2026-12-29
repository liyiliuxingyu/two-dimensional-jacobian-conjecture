"""Exact subsidiary checks for G3158--3172. No finite search proves the theorem."""
from sympy import symbols, Function, diff, factor, expand, cancel, simplify
from math import gcd

assert __debug__
z,w,u,v,t,X,Y,A,B,F,G,lam,k,c,d,e,U,V,Q,T,C,h0=symbols(
    "z w u v t X Y A B F G lam k c d e U V Q T C h0")
h=Function("h")
s=Function("s")
f=-diff(h(w),w)
g=h(w)+w*f
assert simplify(diff(g,w)-w*diff(f,w))==0
g0=-z*h(1/z)
assert simplify(-diff(g0,z)-g.subs(w,1/z))==0
assert simplify(g0-z*diff(g0,z)-f.subs(w,1/z))==0
t0=lam+1/t
H=-t*h(t0)
assert simplify((diff(H,t)+h(t0)+X/t) - (X+diff(h(w),w).subs(w,t0))/t)==0
print("G3158, G3169: rational differential identities, reciprocal swap and translation")
# At a projective root, the homogeneous gradient includes eta to degree k.
b0=Function("b0")
Phi=v**(k+1)*b0(u/v)*(h(u/v)+X*u/v-Y)
evalY=h(u/v)+X*u/v
gamma=X+diff(h(w),w).subs(w,u/v)
for deriv,co in [(u,v),(v,-u)]:
    expr=diff(Phi,deriv).subs(Y,evalY)
    rem=expr*v*v/v**(k+1)/b0(u/v)-co*gamma
    assert cancel(rem)==0
print("G3161: both homogeneous derivatives at a root")
# Bracket degree and divisorial direction identities.
a,c,B,D,M,N,K,s0,b1,l=symbols("a c B D M N K s0 b1 l")
assert expand(a*D-B*c+(B*c-a*D))==0
assert expand(c+B*(c-a)-a*(D-B)-(c+B*c-a*D))==0
assert expand((D+c+B*c-a*D)-(B+1)*(c-a)-D-a*(1+B-D))==0
assert expand(2*s0*e*D-(D+K*e+D*l)-
    ((s0-1)*e*D-D-e+(s0*D+1-K)*e+D*(e-l)))==0
assert expand(D+K*e+D*l-2*e*D-(e*(K-D)+D*(l-e+1)))==0
assert expand(K*e*D*M-(K-1)*e*(D*M-b1)-e*D*M-(K-1)*e*b1)==0
print("G3164, G3165, G3167, G3171: exact degree expansions")
# Test actual rational functions with repeated poles and common zeros.
def order(r,loc):
    if loc is None:
        y=cancel(r.subs(w,1/t))
    else:
        y=cancel(r.subs(w,t+loc))
    num,den=y.as_numer_denom()
    val=lambda p:min(m[0] for m in p.as_poly(t).monoms())
    return val(num)-val(den)
nchecks=0
for j in range(1,6):
    for b in range(2,5):
        for fun,loc,expected in [
            ((w+2)**b/(w-1)**j,1,(-j-1,-j-1)),
            ((w+2)**b/w**j,0,(-j-1,-j)),
            (w**(j+1)+(w+1)**(-b),None,(-j,-j-1)),
            ((w-1)**b/(w+3)**j,1,(b-1,b-1)),
            (w**b/(w+3)**j,0,(b-1,b)),
            ((w+2)**(1-b),None,(b,b-1))]:
            ff=-diff(fun,w)
            gg=fun+w*ff
            assert (order(ff,loc),order(gg,loc))==expected
            nchecks+=1
print("G3160: local rational polar and zero orders",nchecks)
# Recompute necessary endpoint inequalities over finite integer boxes.
multi=set()
for s1 in range(2,9):
    for DD in range(1,33):
        for kk in range(s1+1,s1*DD+2):
            for ee in range(1,23):
                for ell in range(1,ee+1):
                    if 2*s1*ee*DD<DD+kk*ee+DD*ell:
                        multi.add((s1,DD,kk,ee,ell))
assert multi=={(2,DD,2*DD+1,ee,ee) for DD in range(1,33)
               for ee in range(1,23) if DD==1 or ee==1}
print("G3167: finite endpoint rows",len(multi),"all s=2, K=2D+1, l=e, min(D,e)=1")
for DD in range(1,11):
    for ee in range(1,4):
        v0=C+h0*C**(2*DD+1)*T**DD
        H=T*(C*X**ee-lam*v0)*(C*X**ee-B*v0)
        assert expand(diff(H,T)).coeff(X,2*ee)==C**2
print("G3168: 30 endpoint chain-rule coefficients")
rows=0
for DD in range(2,85):
    for kk in range(2,DD+1):
        if DD%kk:
            continue
        for K0 in range(2,kk+1):
            for ee in range(1,21):
                for ell in range(1,ee+1):
                    rhs=DD+K0*ee+DD*ell-2*ee*DD
                    if kk*rhs>2*(K0-1)*ee*DD*(kk-K0):
                        assert ell==ee and kk==K0
                        N0=DD*ee
                        assert N0//gcd(N0,(kk+1)*ee)>1 and N0//gcd(N0,(kk-1)*ee)>1
                        rows+=1
print("G3171, G3172: finite endpoint rows",rows,"both required fibres fully ramified")
print("Divisor, envelope, and degree arguments require the written proofs.")
