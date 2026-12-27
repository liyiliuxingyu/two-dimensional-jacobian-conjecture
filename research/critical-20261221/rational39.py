"""G1194--1197: symbolic elimination, independent of the degree argument."""
from sympy import Symbol, symbols, cancel, factor

B = Symbol("B")
x, L, Lp, xp, v, a, m, y, sig = symbols("x L Lp xp v a m y sig")
b = B*(B-1)/2
e, f, nu = 2/B, 3/B, (B+1)/2
C3 = B**3*e*(e-1)*(e-2)/6
C4 = B**4*f*(f-1)*(f-2)*(f-3)/24
U = b*(v-a)
# y is the local parameter F, xp is dx/dt, etc.
# y F' = y x^2/L modulo y^2.
J2 = x**2+(a-v)*y
Fp = (x**2-y*v)/L
Dprime = Lp*x+L*xp
J3 = Fp*L*x-e*y*Dprime
V = factor((C3*(J3-x**3)-y*e*(e-1)*B*x*U)/(y*e))
assert cancel(V + C3*L*xp - B*(B-1)*(B-2)*v*x/6 +
              (C3*Lp+(B-2)*b*a)*x) == 0

# Compare the two expressions before extracting the unknown polynomial m.
z = x**4+y/C4*(f*(f-1)*B*x*V+f*(f-1)*(f-2)/2*B**2*x**2*U)
j2p = 2*x*xp+(a-v)*x**2/L
p = Fp*L*J2+y*(-(Lp*x**2+L*j2p)/nu+x**2*m/L)
equation = cancel((z-p)/y).subs(y, 0)
R = factor(C3*f*(f-1)*B/C4)
# p includes F'L J2 in place of F'L x^2. The extra y*(a-v)*x^2
# changes the coefficient by +1 unless m is adjusted.
R0 = 2/nu-R
Cv = 4*(B-2)/(3*(2*B-3))-1/nu
eq0 = cancel((equation-R0*L*x*xp)/x**2)
assert cancel(eq0.diff(v)-Cv)==0
assert cancel(R-16*(B-2)/(3*B*(2*B-3)))==0
assert cancel(eq0-Cv*v+m/L-(1/nu-R)*Lp-(1+1/nu-4*(B-2)/(2*B-3))*a)==0
print("V =", factor(V))
print("R =", R, "2/nu-R =", factor(R0))
print("v multiplier =", factor(Cv))
print("remainder =", factor(eq0-Cv*v))
print("shift by B=6:", factor(Cv.subs(B,sig+6)))
print("Symbolic first-order comparison passed.")
