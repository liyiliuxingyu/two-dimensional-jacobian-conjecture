"""Exact symbolic identities for G4688--4699 and finite support checks."""
from itertools import combinations
import sympy as S

w,B,p,P,Z,c,T,r,Y,U,d,v,z=S.symbols("w B p P Z c T r Y U d v z")
X=w*B**2
E=p*(p-2*T)-(6*X-4)*p+3*X**2-12*X+48*c*w
assert S.expand(E+p*(6*X-4-p+2*T)-3*w*(w*B**4-4*B**2+16*c))==0
base=P*(P-1+6*Z-2*T)+3*Z**2-3*Z+3*c*w
assert S.expand(E.subs({p:-4*P,T:-4*T,B**2:4*Z/w})-16*base)==0
shift=Y**2+(1+2*r+3*z)*Y+(z-2-2*Y)*T+(2-z)*(z+r)+3*c*w
assert S.expand(base.subs({P:Y+1-z/2,Z:z/2,T:T-z/2-r})-shift)==0
res=U**2+(1+3*z-2*d-2*v)*U-(2+z+2*r)*v+3*c*w-(2+z+2*r)*d-r**2+2*r*z-r+2*z**2+z
assert S.expand(shift.subs({Y:U+z+r,T:v+z+2*r+d})-res)==0
print("OK elimination, normalization, two exact shifts")

A,H,y,u,k,D=S.symbols("A H y u k D")
b=A**2+w*H**2
zz=w*b**2
yy=y**2+w*u**2
def char2(f):
    assert S.Poly(f,A,H,y,u,k,w,D,modulus=2).is_zero
lhs=yy**2+yy+zz*(yy+w*u**2)+zz*(zz+w**2*b*H**2)+k**2*w
char2(lhs-(yy+y+w*b*A**2)**2-w*(u+b*(y+w*A*H)+k)**2)
char2((yy+y+w*b*A**2).subs({y:D+w*A*H,u:b*D+k})-
      ((1+zz)*D**2+D+w*(A**4+A*H+k**2)))
for case in [{A:0},{H:A**3}]:
    char2(lhs.subs({y:w*A*H,u:0,k:0}).subs(case))
char2((lhs-yy-k**2*w).subs({y:w*A*H,u:A**2}))
print("OK char 2 split, collapse, two solutions and homogeneous limit")

N,j,h=S.symbols("N j h")
top=(1-2*N)*h**2+6*h+3
L=N+j-1
assert S.cancel(top.subs(h,3/L)*L**2/3-L**2-6*j+3)==0
assert S.cancel(top.subs(h,3/(2*N-1))-9/(2*N-1)-3)==0
print("OK two exceptional coefficients incompatible with the top equation")
for q in [8,16,24,32]:
    def passes(supp):
        delta={q-x for x in supp}
        reach={0}
        for i in range(1,2*q+2):
            if any(i-x in reach for x in delta):
                reach.add(i)
        return all(i in reach for i in range(2*(q-min(supp))+1,2*q+2))
    assert [s for s in range(1,q) if passes((s,q))]==[q-1]
    if q==8:
        assert not passes((1,3,8))
    print("q",q,"triples passing interval only",sum(passes(u+(q,)) for u in combinations(range(1,q),2)))
