"""Exact separation of the real intervals and the imaginary axis."""
from sympy import symbols,expand,factor,Rational as Q,Poly
t,v=symbols("t v")
p=72*t**2+49
q=432*t**4+8568*t**2-2038
qp=q-1024*t
qm=q+1024*t
q0=q+4096
j=27*t**3+54*t**2-207*t+8
m=9-(t-2)**2
jm=-j.subs(t,-t)
for f in qp,qm,q0:
    print(factor(36*p**3-f**2))
print("j",[(a,j.subs(t,a)) for a in (-4,-3,0,Q(1,10),1,2)])
print("q+",qp.subs(t,1),qp.subs(t,Q(1,10)))
pi=p.subs(t**2,-v)
qi=q0.subs(t**2,-v)
print(pi,qi,factor(36*pi**3-qi**2))
print("ends",qi.subs(v,Q(1,3)),pi.subs(v,Q(1,3)))
assert expand(36*p**3-qp**2-256*m*j**2)==0
assert expand(36*p**3-qm**2-256*(1-t)*(5+t)*jm**2)==0
assert expand(36*p**3-q0**2+6912*t**2*(3*t**2-49)**2*(3*t**2+1))==0
assert expand(36*pi**3-qi**2-6912*v*(1-3*v)*(3*v+49)**2)==0
assert qi.subs(v,Q(1,3))==-750 and pi.subs(v,Q(1,3))==25
assert q0-qm==4096-1024*t and qm-qp==2048*t
for left,right in [(-4,-3),(0,Q(1,10)),(1,2)]:
    assert j.subs(t,left)*j.subs(t,right)<0 and Poly(j,t).count_roots(left,right)==1
assert qp.subs(t,1)==5938
assert all(c>0 for c in Poly(qp.subs(t,t+1),t).all_coeffs())
assert 432*Q(1,10)**4+8568*Q(1,10)**2-2038 < 0
assert 3*4**2<49
assert q0.subs(t,0)==6*7**3
assert qm.subs(t,1)==6*11**3
y,z=symbols("y z")
assert expand((z**3-3*p*z)-(y**3-3*p*y)-(z-y)*(z**2+z*y+y**2-3*p))==0
assert expand((y**3-3*p*y-q0/3).subs({t:0,y:14}))==0
assert expand((y**3-3*p*y-qm/3).subs({t:1,y:-11}))==0
print("All sign, ordering, and endpoint identities passed.")
