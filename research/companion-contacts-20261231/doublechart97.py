"""Exact checks for cubic charts and the integer implications, G6418--6427."""
from sympy import Matrix, Poly, diff, expand, symbols, gcd, factor
u, v, w, t, z = symbols("u v w t z")

def chart(f, g, b):
    assert Poly(f,u).degree() <= 3
    assert gcd(Poly(f,u),Poly(g,u)).degree() == 0
    a = Poly(b*b-f,u).exquo(Poly(g,u)).as_expr()
    Z = b+g*v
    W = a+2*b*v+g*v*v
    assert expand(Z*Z-f-g*W) == 0
    assert expand((Z-b)-v*g) == expand(W-a-v*(Z+b)) == 0
    assert expand(Matrix([u,W]).jacobian([u,v]).det()-2*Z) == 0
    print("g",g,"b",b,"a",a,"inverse and area OK")

chart(u**3+u+1, 1, 0)
chart(1+u+u**3, u, -1)
chart(1+2*u+u**3, u**2, 1+u)
chart(1+(u**2-1)*u, u**2-1, u)

# Cubic w=u^3, tangent at u=t. Its lift has one simple branch over infinity.
assert expand(u**3-(3*t*t*u-2*t**3)-(u-t)**2*(u+2*t)) == 0
# The limit t=0 is still a member, with triple contact.
assert expand((u-t)**2*(u+2*t)).subs(t,0) == u**3
print("nodal lift with a cuspidal limit",factor(u**3-3*t*t*u+2*t**3))

# Check the line through a fixed point, used to recover tangent degrees.
for f,g in [(u**3,1), (u**3+1,u), (u**3+u+1,u**2), (u**3,u**2-1)]:
    grad = expand(diff(f,u)*g-f*diff(g,u))
    tangent = expand(w*g*g-f*g-grad*(t-u))
    terms = [tangent.coeff(w),tangent.coeff(t),tangent.subs({w:0,t:0})]
    content = gcd(gcd(terms[0],terms[1]),terms[2])
    deg = Poly(tangent,u).degree()-Poly(content,u).degree()
    assert deg in {3,4}
    print("degree of tangent family",deg,"at g",g)

rows = 0
for n in range(2,129):
    for d in range(1,65):
        for delta in (0,1,2,3,17):
            dp = n*d+delta
            if d==1 and dp==n:
                continue
            assert dp-d >= max(n,(n-1)*d)
            rows += 1
print("tower rows after the strict degree-two step",rows)
print("Formal charts and inequalities only. No Keller pair constructed.")
