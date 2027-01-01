"""Exact scalar tests for G6988--7007. No construction of Keller maps."""
from fractions import Fraction as F
from math import gcd
import sympy as sp

if not __debug__:
    raise RuntimeError("Enable assertions")
e, d, b, h, S, v, u = sp.symbols("e d b h S v u")
def eq(x,y):
    assert sp.cancel(x-y)==0, (x,y)

D, B = e+d, 2*e+d
t = D/(d-1)
a = (D-1)*t
ell = sp.symbols("ell")
R = 1+(a-D)*ell/(D*ell-B)
eq((R-t).subs(ell,e+1),(t-1)/(e+d-1))
eq((R-t).subs(ell,2*e+1),-1/(2*e+2*d-1))
eq((a+e*R).subs({ell:e+1,d:3}),(e+1)*(e+4)*(2*e+3)/(2*(e+2)))
eq((e+d-1)*(t-1)-e*t,1)
eq((2*h-(2*e+3)*(h-1)/(2*e+1))-2,(2*e-1)*(h-1)/(2*e+1))
for n in (3,4):
    B = 2*e+n
    t = 1+(e+1)*b/(n-2)
    W = B*(t-1)/(e+1)
    eq(W-2*(t-1),b)
    eq(t-W/B,1+e*b/(n-2))
    eq(n*(t-1)-W,e*b)
    eq(2*t-W,2-b)
x = 2*e/(4*S-1)
eq(2*e-3*S*x,(2*e-3*x)/4)
eq(e-S*x,(2*e-x)/4)
eq(e-2*S*(x/2),(e-x/2)/2)
t = (2*e+4)/3
y = ((e+4)*(t-1)-t)/((e+4)*S-1)
eq(y,e*(2*e+7)/(3*((e+4)*S-1)))
eq(2*e-3*S*y,(e-3*y)/(e+4))
eq(v**2-u*v+(u**2-h)/2,((v-u)**2+v**2-h)/2)
print("Symbolic slopes, three central weights, one large center and correction verified.")
outer = short = big = ties = 0
for e in range(2,501):
    for d in range(3,e+2):
        D = e+d
        t = F(D,d-1)
        if t.denominator==1:
            assert gcd(e,D-1)==1
            assert (e*(t-1)/(D-1)).denominator>1
            outer += 1
    if e%3:
        B = 2*e+3
        assert all(F(B,B-ell).denominator>1 for ell in (e+1,2*e+1))
        assert (2*e+1)*2>B
        for b in (1,2):
            t = 1+(e+1)*b
            W = B*b
            assert B*t-W==B*(1+e*b) and 2*t-W==2-b
            short += 1
    if e%2==0 or e<5:
        continue
    for p in (e,2*e,7*e):
        for i in range(8):
            q = pow(4,-1,e)+i*e
            if q<2 or gcd(p,q)!=1:
                continue
            S = p+q
            x = F(2*e,4*S-1)
            assert 0<x<F(1,2) and 2*p*x<e
            assert e*(e-S*x)>2
            assert e*(e-2*S*(x/2))>e+4
            for b in (1,2):
                g = 2//b
                t = 1+(e+1)*b//2
                a = e+g
                assert g*t-a==1 and g*b*(e+2)==2*e+4
            if e%3!=1:
                continue
            assert e*(2*e-3*S*x)>e+4 and 3*p*x<2*e
            y = F(e*(2*e+7),3*((e+4)*S-1))
            l = 2*e-3*S*y
            assert 0<3*y<2 and 2<e*l<e
            c = e*(1-l)
            if c.denominator==1 and c%3==2 and (p*y).denominator==1:
                print("Potential correction tie",e,p,q,p*y,l,c)
                ties += 1
            big += 1
print("Integral outer tests",outer,"short double rows",short,"large centers",big,"potential ties",ties)
