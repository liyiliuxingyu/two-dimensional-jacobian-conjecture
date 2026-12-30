"""Local Taylor checks for G4837-G4843 and all columns on sample short intervals."""
from sympy import symbols, diff, cancel, expand, series, factorial, Rational as Q
from math import comb
H,u,v,w,b,x,y=symbols("H u v w b x y")
def theta(f):
    return sum(diff(f,z)*dz for z,dz in [(H,u),(u,v),(v,w)])
F=[H**2]
for n in range(1,4):
    T=sum(F[i]*F[n-1-i] for i in range(n))
    J=sum(F[i]*F[n-i] for i in range(1,n))
    F.append(cancel((theta(T)-J)/(2*(1-b)*H**2)))
A=2/(1-b)
B=(6*A-A*A)/(2*(1-b))
C=A/(1-b)
E=(2*B+A**2-A*B)/(1-b)
assert cancel(F[1]-A*H*u)==0 and cancel(F[2]-B*u**2-C*H*v)==0
R=cancel(F[3]-E*u**3/H)
assert cancel(H*diff(F[3],u,3)/6-E)==0
assert cancel(diff(R,H,2))==0
assert R.subs(b,0).expand()==2*H*w+14*u*v
assert E.subs(b,0)==4 and F[3].subs(b,0).expand()==2*H*w+14*u*v+4*u**3/H
print("leading pole",cancel(E))
# Direct division by 1-x-m x^D, using the full four numerator terms.
rows=0
for D in range(2,125):
    z=[0]*(3*D)
    for j in range(4):
        k=3+(D-1)*j
        if k<len(z):z[k]=comb(3,j)*(D*y)**j
    for k in range(1,3*D):
        z[k]=expand(z[k]+z[k-1]+(y*z[k-D] if k>=D else 0))
        if k>2*D:
            assert expand(z[k]-1-(k+2*D-2)*y-
                          (k*(k-3)//2+D*k-D*D+1)*y*y)==0
            rows+=1
print("short interval coefficient identities",rows)
V=1-x+3*x**2/4-3*x**3/8+3*x**4/32
S=series(V**Q(1,2),x,0,11).removeO().expand()
a,c,e=[S.coeff(x,i) for i in (3,4,5)]
assert (a,c,e)==(-Q(1,16),-Q(1,64),Q(1,128))
assert a*e-c*c==-Q(3,4096)
print("pure curvature",a*e-c*c)
assert expand((1-x/2)**2-(1-x+x**2/4))==0
assert expand((1-2*x/3)**2*(1+x/3)-(1-x+4*x**3/27))==0
print("double limits at D=2,3 checked")
