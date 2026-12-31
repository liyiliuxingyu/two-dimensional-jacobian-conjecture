"""Verify the entire rational elimination for the two trigonal cases (G5424-5430)."""
from sympy import Poly, Rational, cancel, expand, resultant, symbols
if not __debug__:
    raise RuntimeError("Enable assertions")

x,a,b,c,d,g,h,k,r,s,t,v,w = symbols("x a b c d g h k r s t v w")


def check(z):
    assert cancel(z) == 0, z


def pq(d, L, H):
    X = x-d
    return (Poly(a*L**2+X*L*H+a**2*H**2,x),
            Poly(X*L**3+6*a**2*L**2*H+3*a*X*L*H**2+(X**2-2*a**3)*H**3,x))


# Fourth degree. Replace d,c only after testing the equations fixing them.
P,Q = pq(d,x+b,c)
check(Q.nth(3)-(3*b-d))
check(P.nth(2)-(a+c))
P,Q = pq(3*b,x+b,r-a)
f = [P.nth(1),P.nth(0),Q.nth(2),Q.nth(1),Q.nth(0)]
z = [expand((F.xreplace({a:s+h,b:v+k})-F.xreplace({a:s-h,b:v-k}))/2) for F in f]
check(z[0]-4*h*v+2*k*(r-2*s))
check(z[2]-2*(-2*h**3+3*h*r*s-6*h*s**2-6*k*v))
check(z[4].subs({h:0,v:0}))
H4 = 3*(r-2*s)*(s-t**2)/2
R = [cancel(F.subs({k:h*t,v:t*(r/2-s)})/h) for F in z]
check(R[0])
check(R[2]+4*(h**2-H4))
check(R[1].subs(h**2,H4)+(r-2*s)*(s-t**2)*(r-4*s-6*t**2))
check(R[3].subs(h**2,H4)-6*t*(r-2*s)*(s-t**2)*(r-8*s-2*t**2))
print("degree 4: equal a, both reductions and residual factorizations ok")

# Fifth degree.
P,Q = pq(d,b*x+c,x+g)
check(P.nth(3)-b)
check(Q.nth(4)-(3*a*b+b**3-2*d+3*g))
d0 = (3*a*b+b**3+3*g)/2
c0 = r-a**2-a*b**2+b*(3*a*b+b**3+g)/2
check(P.nth(2).subs({d:d0,c:c0})-r)
P,Q = pq(d0,b*x+c0,x+g)
terms = [P.nth(1),P.nth(0),Q.nth(3),Q.nth(2),Q.nth(1),Q.nth(0)]


def diffrows(alpha,gamma):
    rows = []
    for F in terms:
        z = F.xreplace({a:s+alpha*h,g:v+gamma*h})
        odd = Poly(expand(2*(z-z.subs(h,-h))),h)
        assert all(i%2 == 1 for (i,),coef in odd.terms() if coef)
        rows.append(expand(sum(coef*w**((i-1)//2) for (i,),coef in odd.terms())))
    return rows


# a_+ = a_- and g_+ != g_-
p1,p0,q3,q2,q1,q0 = diffrows(0,1)
v1 = -b*(b**2+s)/5
r1 = 5*s**2-(3*b**4+8*b**2*s)/5
check(q3+30*(v-v1))
check(p1.subs(v,v1)+2*(r-r1))
check(q2.subs({v:v1,r:r1})+5*w)
print("degree 5: equal a forces h^2 = 0")

rows = diffrows(1,t)
p1,p0,q3,q2,q1,q0 = rows
r0 = -q3.subs(r,0)/12
check(q3-12*(r-r0))
test = [expand(z.subs(r,r0)) for z in rows]
D = 4*s-(b+t)**2
E = b**3+b*s+5*v
L = b+5*t
check(3*test[0]-4*L*w-3*D*E)
w0 = -3*D*E/(4*L)
v0 = (3*b**3+9*b**2*t-48*b*s-3*b*t**2-60*s*t-5*t**3)/20
check(test[3].subs(w,w0)-20*w0*(v0-v))
A = -7*b**3-9*b**2*t+44*b*s+3*b*t**2+60*s*t+5*t**3
B = -5*b**3-11*b**2*t+32*b*s+9*b*t**2+80*s*t+15*t**3
C = (3*b**5-29*b**4*t-96*b**3*s-104*b**3*t**2+48*b**2*s*t-52*b**2*t**3
     +480*b*s**2+640*b*s*t**2+45*b*t**4+800*s**2*t+400*s*t**3+25*t**5)
w1 = 3*D*A/(16*L)
check(w0.subs(v,v0)-w1)
check(test[1].subs({w:w1,v:v0})-2*w1*D*B/(3*L))
check(test[4].subs({w:w1,v:v0})+w1*D*C/L)
check(resultant(B,C,s)+32*(b+t)**2*L**3*(3*b+5*t)*(3*b+7*t))
s0 = -B.subs(s,0)/(16*(2*b+5*t))
check(B.subs(s,s0))
check(D.subs(s,s0)+(b+t)*L*(3*b+7*t)/(4*(2*b+5*t)))
sol = {b:5,t:-3,s:Rational(5,2),v:-Rational(45,2),w:Rational(45,4),r:-450}
for u in rows[:-1]:
    check(u.subs(sol))
check(q0.subs(sol)+24300)
print("degree 5: all five differences zero; constant row -24300")

# Singular pivot. r0 requires no variable denominator.
p1,p0,q3,q2,q1,q0 = [expand(z.subs({b:-5,t:1})) for z in test]
check(p1+20*(s-4)*(s-v+25))
check(q2.subs(s,4)+20*w*(v-29))
check(p0.subs(s,4)-4*w*(15*v+4*w-435)/9)
check(q2.subs(v,s+25)-160*w*(s-4))
p1,p0,q3,q2,q1,q0 = [expand(z.subs({b:0,t:0})) for z in test]
check(p1-20*s*v)
check(q2+20*v*(3*s**2+w))
check(p0.subs(v,0)-16*w*(15*s**2+w)/9)
check(q1.subs(v,0)+160*s*w*(3*s**2+w)/3)
print("degree 5: singular pivot with t=1 and t=0 verified")
