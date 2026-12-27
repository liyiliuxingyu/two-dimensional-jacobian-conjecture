"""Check discriminants and projection counts, including repeated linear limits."""
import sympy as sp
from collections import Counter
from math import gcd

u,w,v,t,z=sp.symbols("u w v t z")
counts=Counter()
for q in range(3,15):
    for p in range(q+1,80):
        if gcd(q,p)>1:
            continue
        rows=[]
        for m in range(1,16):
            for e in (0,1):
                for a in (1,2):
                    d,s=divmod(q*m-e,a)
                    if s or d<=m:
                        continue
                    b,s=divmod(p*m-1+e,d)
                    if s:
                        continue
                    n=p*q*m//d
                    if a==1:
                        rows.append((b,n,e))
                    else:
                        for extra in range(1,4) if e else (0,):
                            for h_poles in (1,2):
                                ram=q*(b+1)+n-(h_poles+extra)
                                dh=ram-2*n+2+h_poles
                                assert dh-q==2-(1-e)*q//d-extra
                                if dh<q or (dh-h_poles)%2:
                                    continue
                                assert dh<=q+1
                                assert (dh-h_poles)//2 >= 0
                                if dh>q and e:
                                    assert extra==1 and q%2 and m%2
                                    if m==1:
                                        counts["m1_before_contraction_test"]+=1
                                counts["one_class"]+=1
        for b1,n1,e1 in rows:
            for b2,n2,e2 in rows:
                k0=2-e1-e2
                if b1>b2:
                    continue
                if b1!=b2:
                    A=sp.Rational(p,q)
                    X=u-1
                    f=sum(sp.binomial(A,i)*X**i for i in range(b1+1))
                    g=sum(sp.binomial(A,i)*X**i for i in range(b2+1))
                    discr=sp.discriminant(sp.expand((v-f)*(v-g)),v)
                    nz=sp.Poly(discr.subs(u,w+1),w).as_dict()
                    assert min(i for (i,) in nz)==2*(b1+1)
                    counts["different"]+=1
                for extra in range(1,4) if k0!=2 else (0,):
                    for j in range(0,2*b1+3):
                        for h_poles in (1,2):
                            n=n1+n2
                            finite=q*(b1+b2+j)
                            dh=2+finite-n-extra
                            if (dh-h_poles)%2 or dh<q*j:
                                continue
                            assert dh-q*j==2-k0-extra
                            assert dh-q*j in (0,1)
                            counts["two_classes"]+=1

# Independent local example, w=z^2, two sheets exchanged around the circle.
# The sum of the finite critical orders of v minus that for w equals
# the order of the norm of dv/dw. Leading graphs coincide when t=0.
for b in range(1,15):
    for j in range(1,8,2):
        V=z**(2*b+2)+t*z**j
        dV=sp.diff(V,z)
        derivative=sp.cancel(dV/(2*z))
        norm=sp.expand(derivative*derivative.subs(z,-z))
        assert sp.expand(norm.subs(t,0)-(b+1)**2*z**(4*b))==0
        assert sp.expand(dV.subs(t,0)-(2*b+2)*z**(2*b+1))==0
        counts["exchanged_branches"]+=1
print(sorted(counts.items()))
print("No plane map or global cover is assumed to exist.")
