"""Finite calculations for G159. Does not check resolution or global hypotheses."""
from fractions import Fraction as F
from math import gcd
from itertools import product
import sympy as sy

expected = ((F(1,2),F(2,3),F(5,6)), (F(2,3),F(3,4)), (F(3,4),F(5,6)))
for idx,(p,q,h,k,f,arms,rank_min) in enumerate(
        [(3,2,6,1,5,2,4),(3,2,6,2,2,2,3),(4,3,4,1,3,1,5)]):
    w=p+q+1
    assert F(6,p*q)==F(arms,2)==F(h,w)
    assert 10+1-k-arms-4==rank_min
    denom = (4,6) if k==1 else (2,3,4)
    slopes = {F(t,d) for d in denom for t in range(1,d)}
    keep = []
    for r in sorted(slopes):
        N=r.denominator
        orbit=N//gcd(N,f)
        assert orbit==(f*r).denominator
        if h%orbit or orbit==1:
            continue
        assert (f*r <= p+q-1 or (f==5 and r==F(5,6)))
        rank = 12*r-1-k
        if rank>=rank_min:
            keep.append(r)
    assert tuple(keep)==expected[idx]
    print("G159g p,k",p,k,"(lambda, exceptional count)",
          [(str(r),int(12*r-1-k)) for r in keep])

x,y,a,b,c,A,B,C,t = sy.symbols("x y a b c A B C t")
U=(y+x*x+A/2)/2
T=U*x+B/8
difference=sy.expand(T**2-U**3+A*U**2/2-(A**2/16-C/4)*U-B**2/64)
assert sy.expand(4*difference+U*(y*y-x**4-A*x**2-B*x-C))==0
print("G159f quartic-to-cubic identity checked")

def polar(poly, fun):
    return sy.expand(2*y*sy.diff(fun,x)+sy.diff(poly,x)*sy.diff(fun,y))

assert sy.expand(polar(x**3+B,x*(y+c)).subs(x**3,y**2-B)-
                 (5*y*y+2*c*y-3*B))==0
assert sy.discriminant(5*y**2+2*c*y-3*B,y)==4*c*c+60*B
p=polar(x**4+B*x,a*x*x+b*y)
disc=sy.resultant(y**2-x**4-B*x,p,y).expand().subs(x**6,t*t).subs(x**3,t)
assert sy.expand(disc-(16*(b*b-a*a)*t*t+8*(b*b-2*a*a)*B*t+b*b*B*B))==0
assert sy.expand(sy.discriminant(disc,t)-64*a*a*(4*a*a-3*b*b)*B**2)==0
assert sy.expand(polar(x**4+C,a*x*x+b*y)-4*x*(a*y+b*x*x))==0
print("G159g critical equations and discriminants checked")

for degree,ex,ey,w,arms,bound in [(6,10,15,6,2,15),(4,6,9,8,1,6)]:
    powers=sorted(i*ex+j*ey for i,j in product(range(degree//2),range(2)))
    assert len({n%degree for n in powers})==degree
    val=F(2*sum(powers),degree)
    delta=(val-degree+1)/2
    genera=[1-j+F(w*w*arms,4) for j in range(1,arms+1)]
    assert bound==delta<min(genera)
    print("G159h",powers,"ord",val,"delta",delta,"global",list(map(int,genera)))

matrix=2*sy.eye(5)
for i,j in ((0,1),(0,2),(0,3),(3,4)):
    matrix[i,j]=matrix[j,i]=-1
assert matrix.det()==4 and matrix.inv()[0,0]==3
for k,c in product([1,2],range(3)):
    value=F(17+c,2)
    if k==1:
        assert value.denominator!=1 or (1+(value-1)/2)>3
    else:
        assert value-3!=-1
print("G159i correction",matrix.inv()[0,0],"and genus checks passed")
