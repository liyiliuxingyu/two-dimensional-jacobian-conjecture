"""High even markers, last-order congruences and a separate expansion of G5679."""
from collections import Counter
from math import gcd
from sympy import Rational, expand, series, symbols

def divisors(n):
    return [i for i in range(1,n+1,2) if n%i == 0]

counts = Counter()
for g in range(2, 2001, 5):
    M, base = 16*g, (16*g+3)//5
    assert 5*base == 16*g+3
    odd = divisors(g)
    for v in range(1,61):
        E = 4*v+1
        s = g*E
        z = 4*g*v + (g-2)//5
        B = 4*z+1
        assert B == 4*s-base and B > 3*s
        for q in odd:
            if v == 1:
                m = 2*q if q>1 else (6 if g==2 else 10)
                assert 5*m-M-5*g < 5*m-B-2
                counts["E=5"] += 1
            else:
                power = 1
                while 2*q*E*power <= base:
                    power *= 5
                m = 4*g-2*q*power
                assert 2*g <= m < 4*g
                J = (m-g)*v
                assert J >= g
                R = m*E
                if power > 1:
                    assert B-R < M and R>2*s
                    counts["fifth step"] += 1
                if g%2 == 0 and power == 1:
                    assert R>=3*s
                    counts["upper row"] += 1
                counts["E>=9"] += 1
            assert m%4==2 and gcd(m,8*g)==2*q
            assert m>=4 and m*v<=z and m*E<B
        if v==1:
            continue
        if M%E == 0:
            assert B%E and (B+2)%E
        assert (B+2-M)%E or B%E
        if (B-M)%E == 0 and (B+2)%E == 0:
            assert E==9 and g%9==1
            assert (M+4)%E != 0
            if g%(2*v)==0:
                b=v*((B-M)//E)
                assert b>g+1 and b//v > 4
                counts["resonance"] += 1
                if counts["resonance"]==1:
                    print("first reserved degrees (g,v,b):", g,v,b)
for label,n in sorted(counts.items()):
    print(label,n)

# Independent order-four check. x=y^(-2), w is proportional to (1-x^2)^2/x^2.
# w times its derivative in W=y^4, divided by W, has factor (1-x^2)^3*(1+x^2).
x, alpha, beta, h = symbols('x alpha beta h')
t = x**2
jac = (1-t)**3*(1+t)
assert expand(jac).coeff(x,2)==-2
# Allow arbitrary higher terms of the shifted factor and of T_0.
unit = ((jac*(1+alpha*x**4))**Rational(1,5) *
        (1+beta*x**4)**h/(1+x))
head = series(unit,x,0,6).removeO().expand()
expected = 1-x+Rational(3,5)*x**2-Rational(3,5)*x**3+(
    alpha/5+beta*h-Rational(18,25)+1)*x**4-(
    alpha/5+beta*h-Rational(18,25)+1)*x**5
assert expand(head-expected) == 0, head
print("relative terms through order four:", head.coeff(x,0),head.coeff(x,1),head.coeff(x,2))

# In f=F/G the cubic terms cancel to first order.
f = symbols("f")
cub = series((1+f/2)*(1-f)**Rational(1,2), f, 0, 3).removeO()
assert cub == 1-3*f**2/8
print("cubic normalized through degree two:",cub)
print("All sample checks passed. No existence claim.")
