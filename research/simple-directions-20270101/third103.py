"""G6868--6887. Candidate arithmetic and a direct symbolic quadratic remainder."""
from fractions import Fraction as F
from math import gcd
import sympy as sp

inner=0
for e in range(3,62,2):
    D=e+2
    for m in range(1,2001):
        l=1+e*m
        rho=F(2*D-l,D*m)
        if rho>=1 or e+D*rho<=0 or (e*rho).denominator!=1:
            continue
        assert l==D*(2*e+rho)/(e+D*rho)
        assert l%D==0
        inner+=1
print("Integral inner slopes forcing a forbidden multiple",inner)

hits=pre=equal=0
for e in range(3,84,2):
    D=e+2
    for u in range(1,91):
        for v in range(1,92,2):
            p=e*u
            q=(e*v+1)//2
            if gcd(p,q)>1:
                continue
            M=2*u+v
            a=F(2*(2*e+3),D*M+1)
            l=F(e*M-3,D*M+1)
            c=e*(1-l)
            assert a==e-D*l and (p+q)*a==2*e-l
            assert e*l>1 and 1<c<F(10,3) and c==a+2*l
            k=p*a
            if c.denominator==1:
                assert (e,M,p,q,k,l)==(21,3,21,11,27,F(6,7))
                hits+=1
            if k.denominator!=1:
                continue
            pre+=1
            if k==e:
                equal+=1
                h=p-q
                r,rem=divmod(u-(e+1)//2,D)
                assert r>=0 and rem==0 and h==(e-1)//2+e*r
                assert l==F(h,u) and l>=F(1,2) and 1<c<2
assert hits==1
print("Tied cases, integer k, then k=e",hits,pre,equal)

jets=0
for e in range(3,34,2):
    D=e+2
    for j in range(6):
        u=(e+1)//2+D*j
        h=(e-1)//2+e*j
        l=F(h,u)
        c=e*(1-l)
        for delta in (0,1):
            out=[]
            for b in range(10):
                for i in range(e):
                    for r in range(-4,(2*b-i-delta)//e+1):
                        if i+c*b-e*l*r>e:
                            continue
                        assert r>=-2
                        if r==-2:
                            assert (e,j,b,i)==(3,0,0,0)
                        if r==-1:
                            assert (i,b) in [(0,1),(0,0),(1,0)]
                        if r>=0 and b<2:
                            assert r==0 and i<=2*b-delta
                        if i+e*b==e and r+b==0:
                            out.append((i,b,r))
                        jets+=1
            assert out==[(0,1,-1)]
print("Admissible monomial samples, including the double-pole edge",jets)

s,A,C,f,g,e,Ap,Cp,fp,gp,t,u,v,b=sp.symbols("s A C f g e Ap Cp fp gp t u v b")
T=s**2+A*s+C
P=s+A+b+f*T+u*T**2
R=s+A+g*T+v*T**2
def derivative(x):
    return sum(sp.diff(x,a)*d for a,d in [(A,Ap),(C,Cp),(f,fp),(g,gp)])
det=derivative(P)*(R+e*s*sp.diff(R,s))-e*s*sp.diff(P,s)*derivative(R)
remainder=sp.rem(sp.expand(det),T,s)
want=(Ap+f*Cp)*(s+A)-Ap*C*(f+e*(g-f))-e*s*(g-f)*Cp
assert sp.expand(remainder-want)==0
assert sp.expand(remainder.coeff(s,1)-Ap-Cp*((e+1)*f-e*g))==0
print("Direct determinant modulo T equals both displayed coefficients")
w,x,y,j=sp.symbols("w x y j")
for n in range(3,24,2):
    a=w**n+3*w**(n-1)+2
    c=x*w+y
    value=sp.expand(remainder.subs({s:0,A:a,Ap:sp.diff(a,w),C:c,Cp:x,
                          f:j*w**(n-1)+2*w+1,g:w+1,e:n}))
    assert value.coeff(w,2*n-1)==n+(n*n-n+1)*x*j
assert 3+7*F(-3,4)==F(-9,4)
print("Highest constant-row coefficient sampled for 11 odd orders; e=3 gives -9/4")
for n in range(3,120,2):
    for a in range(1,51):
        t=1+(2*n+1)*a
        W=(2*n+2)*a
        assert 2*t-W==2+2*n*a and 2*t-W>2
print("Fourth row: 2950 high vertices of vertical degree two")
# Resonant weights. First reduce P and R correctly modulo T before
# applying the identity R = T * (g + O(T)).
ffp=sp.Symbol("Fp")
p0=f*(s+A)
D=sp.expand(s*((ffp*(s+A)+f*Ap)*(2*s+A)-f*(Ap*s+Cp)))
red=sp.rem(D,T,s)
assert sp.expand(red+(2*C*ffp+Cp*f)*s+C*(A*ffp+Ap*f))==0
out=[]
for delta,top in ((0,27),(1,15)):
    for i in range(21):
        for b in range(100):
            for r in range(-4,(2*b-i-delta)//21+1):
                if i+3*b-18*r>top:
                    continue
                if r<0:
                    assert delta==0 and r==-1 and i+3*b<=9
                if delta==1 and b<2:
                    assert b==1 and r==0 and i<=1
                out.append((delta,i,b,r))
assert 1+3+21+6-1<41
print("Tied e=21 case: remainder verified; sampled admissible monomials",len(out))
print("Coefficient checks only. No global realization assumed.")
