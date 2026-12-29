"""G130b. Coefficients and elimination for the contact of two quartic maps."""
import sympy as s

if not __debug__:
    raise RuntimeError("Enable Python assertions.")

p,q,a,b,c,d,e,f,g,h,r,t = s.symbols("p q a b c d e f g h r t")
A = lambda u,v: u*p**2+(u**2-2*v)*p-a
B = lambda u,v,w: v*p**3+u*v*p**2+(v**2-w)*p+a*v-w*u
L = (d-f)*p+d*d-f*f-2*(e-g)
W = B(d,e,b)-B(f,g,c)
assert s.expand(A(d,e)-A(f,g)-p*L)==0
H = s.expand(W**2-A(d,e)*W*L+B(d,e,b)*p*L**2)
coef = [s.expand(H.coeff(p,i)) for i in range(7)]
assert s.degree(H,p)==6
u=s.Symbol("u")
res=s.resultant(u*u+d*u+e,u*u+f*u+g,u)
assert s.expand(coef[6]-res)==0
assert s.expand(coef[5]-2*(d+f)*res)==0
assert s.expand((W+a*L).subs({p:0,f:-d})+a*(e-g)+d*(b+c))==0
sub = {d:1,f:-1,c:-a*(e-g)-b}
E = [s.expand(v.subs(sub).subs({e:h+r,g:h-r})) for v in coef]
assert E[6]==4*h+4*r**2
assert E[0]==0 and E[5]==0
gb = s.groebner(E[1:5]+[1-t*a*(h+r**2)],t,b,h,a,r,domain=s.QQ,order='grevlex')
assert list(gb)==[1]
print("G130b: top coefficients Res and 2(d+f)Res.")
print("G130b: Q-Groebner basis after scaling and saturation", list(gb))
assert s.factor(E[1]+8*r*(a+2*r)*(a*r-a+b))==0
assert s.expand(E[2].subs(r,0)+4*b*(a-b))==0
assert s.expand(E[3].subs(r,0)-8*h*(a-2*b))==0
assert s.expand(E[3].subs(b,a-a*r)+8*a*(h+r*r))==0
assert s.expand(E[3].subs(a,-2*r)-16*(-b*h+2*h*r*r-h*r+r**3))==0
tail = {a:-2*r,b:2*r*r-r+r**3/h}
assert s.cancel(E[2].subs(tail)-4*r*r*(h+r*r)*(-4*h*h+h+r*r)/h**2)==0
assert s.cancel(E[4].subs(tail)+4*(h+r*r)*(-4*h*h+h+2*r*r)/h)==0
print("G130b: direct elimination checked")
